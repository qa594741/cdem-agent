"""把 knowledge.py 从 md 手册里解析出的资料导出成结构化 JSON（cdem_agent/kb/）。

手册或签名改了以后重跑：python -m cdem_agent.build_kb
每条记录都带 source（相对技能目录的手册文件），_meta.json 记录条数和来源文件哈希。
格式约定（Python 版；JS、Studio 版以后按同一格式另出一套 kb_js/、kb_studio/）：
  api.json      {类名: {方法名: {signature, manual: [{source, text}]}}}
  globals.json  {变量名: {source, rows: [行文本]}}
  fields.json   [{table, key, row, source}]
  monitor.json  {strType: [{name, meaning}]}，source 写在 _meta
  cases.json    [{id, title, lib, summary, script, source}]
"""
import datetime
import hashlib
import json
import os
import re

os.environ["CDEM_KB_PARSE"] = "1"   # 导出时必须从 md 手册解析，不能读旧 kb
from . import knowledge as K  # noqa: E402

OUT = os.path.join(K.HERE, "kb")

# 用户测试过有问题，暂不纳入（2026-12-09 决定）：不进 manual_only，检索不列出，get_api 提示暂不使用
EXCLUDED = {("imeshing", m): "已知有问题，暂不使用" for m in (
    "importAnsys", "importGid", "importMidas", "importGmsh", "importStl", "importFlac3d",
    "importPatran", "importAbaqus", "importPDyna", "exportGenvi", "exportAnsysBlkdyn", "exportPDyna")}

_SIG_RE = re.compile(r"(\w+)\((.*)\)\s*->\s*(.+)$")


def _split_top(s):
    """按顶层逗号切分（忽略 [] () 里的逗号）。"""
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch in "[(":
            depth += 1
        elif ch in "])":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def _norm_type(t):
    t = t.strip()
    if "SupportsFloat" in t or t == "float":
        return "float"
    if "SupportsInt" in t or t == "int":
        return "int"
    if t.startswith(("list", "typing.List", "collections.abc.Sequence")):
        return "list"
    if t == "str":
        return "str"
    if t == "bool":
        return "bool"
    return "any"


def _params(sig):
    """从签名提取参数表；有重载时返回多组。每组 [{name, type, raw, default?}]，去掉 self。"""
    groups = []
    for line in (sig or "").splitlines():
        line = re.sub(r"^\s*\d+\.\s*", "", line).strip()
        m = _SIG_RE.match(line)
        if not m:
            continue
        ps = []
        for p in _split_top(m.group(2)):
            if p in ("*", "/") or p.startswith("*"):
                continue
            name, _, rest = p.partition(":")
            typ, _, default = rest.partition("=")
            name = name.strip()
            if name == "self":
                continue
            e = {"name": name, "type": _norm_type(typ), "raw": typ.strip()}
            if default.strip():
                e["default"] = default.strip()
            ps.append(e)
        groups.append({"params": ps, "returns": m.group(3).strip()})
    return groups


def _rel(path):
    return os.path.relpath(path, K.SKILL).replace("\\", "/")


def _api():
    out = {}
    for cls, meths in K.SIG.items():
        out[cls] = {}
        for m, sig in meths.items():
            hits = K.MANUAL.get((cls, m), [])
            out[cls][m] = {"signature": sig, "overloads": _params(sig),
                           "manual": [{"source": s.replace("\\", "/"), "text": t} for s, t in hits]}
    return out


def _globals():
    # 重新解析一遍，不截断（knowledge.GLOBALS 截在 1500 字）
    gv = {}
    for fn in sorted(os.listdir(K.GV_DIR)):
        if not fn.endswith(".md") or "index" in fn:
            continue
        text = open(os.path.join(K.GV_DIR, fn), encoding="utf-8").read()
        src = _rel(os.path.join(K.GV_DIR, fn))
        cur = None
        for line in text.splitlines():
            m = re.match(r"^\|\s*\**`?([A-Z][A-Za-z0-9_]+)`?\**\s*\|", line)
            if m:
                cur = m.group(1)
                gv.setdefault(cur, {"source": src, "rows": []})["rows"].append(line.strip())
            elif cur and re.match(r"^\|\s*\|", line):
                gv[cur]["rows"].append(line.strip())
            elif not line.startswith("|"):
                cur = None
        for tr in re.findall(r"<tr>(.*?)</tr>", text, re.S):
            cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            if cells and re.fullmatch(r"[A-Z][A-Za-z0-9_]+", cells[0]):
                cur = cells[0]
                gv.setdefault(cur, {"source": src, "rows": []})["rows"].append(" | ".join(cells))
            elif cells and cur and cells[0] == "":
                gv[cur]["rows"].append(" | ".join(cells))
    return gv


def _fields():
    rows = []
    for fn in sorted(os.listdir(K.APX_DIR)):
        if not fn.startswith("api-appendix-tables-"):
            continue
        src, title = _rel(os.path.join(K.APX_DIR, fn)), ""
        for line in open(os.path.join(K.APX_DIR, fn), encoding="utf-8"):
            if line.startswith("###"):
                title = line.strip("# \n")
                continue
            m = re.match(r"^\|\s*\d+\s*\|\s*\**`?([A-Za-z_][A-Za-z0-9_]*)`?\**\s*\|", line)
            if m:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                rows.append({"table": title, "key": m.group(1), "row": " | ".join(cells), "source": src})
    return rows


def _monitor():
    return {t: [{"name": n, "meaning": d} for n, d in v] for t, v in K.MONITOR.items()}


def _cases():
    return [dict(c, source=_rel(os.path.join(K.CASE_DIR, c["lib"] + ".md"))) for c in K.CASES]


def _manual_only():
    """手册里有、473 真实签名里没有的条目（search_api、browse_api 仍会列出，get_api 判为查无此函数）。"""
    return [{"cls": c, "method": m, "manual": [{"source": s.replace("\\", "/"), "text": t} for s, t in v]}
            for (c, m), v in K.MANUAL.items()
            if not (c in K.SIG and m in K.SIG[c]) and (c, m) not in EXCLUDED]


def _excluded():
    return [{"cls": c, "method": m, "reason": r} for (c, m), r in sorted(EXCLUDED.items())]


def _hash_sources():
    h = {}
    for root in (K.API_DIR, K.CASE_DIR):
        for d, _, files in os.walk(root):
            for fn in sorted(files):
                if fn.endswith(".md"):
                    p = os.path.join(d, fn)
                    h[_rel(p)] = hashlib.sha1(open(p, "rb").read()).hexdigest()[:12]
    sig = os.path.join(K.HERE, "api_signatures.json")
    h["api_signatures.json"] = hashlib.sha1(open(sig, "rb").read()).hexdigest()[:12]
    return h


def build():
    os.makedirs(OUT, exist_ok=True)
    data = {"api": _api(), "globals": _globals(), "fields": _fields(),
            "monitor": _monitor(), "cases": _cases(), "manual_only": _manual_only(),
            "excluded": _excluded()}
    for name, obj in data.items():
        json.dump(obj, open(os.path.join(OUT, name + ".json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
    api = data["api"]
    counts = {
        "api_methods": sum(len(v) for v in api.values()),
        "api_with_manual": sum(1 for v in api.values() for e in v.values() if e["manual"]),
        "globals": len(data["globals"]),
        "fields": len(data["fields"]),
        "monitor_types": len(data["monitor"]),
        "monitor_names": sum(len(v) for v in data["monitor"].values()),
        "cases": len(data["cases"]),
    }
    meta = {"version": "python", "built": datetime.datetime.now().isoformat(timespec="seconds"),
            "counts": counts, "monitor_source": _rel(K.MONITOR_DOC),
            "excluded_cases": K.EXCLUDE_CASES, "sources": _hash_sources()}
    json.dump(meta, open(os.path.join(OUT, "_meta.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return counts


if __name__ == "__main__":
    print(build())
