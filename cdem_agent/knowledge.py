"""CDEM 知识来源：真实 API 签名、技能里的 API 手册、案例库。都是只读的事实，不经过模型。"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKILL = os.path.join(ROOT, "cdem技能", "python", "cdem")
API_DIR = os.path.join(SKILL, "references", "api")
CASE_DIR = os.path.join(SKILL, "references", "Case-Library", "Module-Classification-Case-Library", "Case-Library-Script")

# 测试题对应的案例，检索时排除（防泄题）。按案例标题里的关键词匹配。
EXCLUDE_CASES = ["RockBlast", "多点起爆", "露天矿二维平面爆破", "二维边坡与杆件爆源模型",
                 "围压作用下爆炸诱发裂缝", "柱状药包爆破破岩", "爆炸与网格", "落锤冲击",
                 "含切槽半圆盘", "霍普金森杆"]

# ---------- 真实签名 ----------
SIG = json.load(open(os.path.join(HERE, "api_signatures.json"), encoding="utf-8"))
CLASS_BY_LOWER = {}
for c in SIG:
    CLASS_BY_LOWER.setdefault(c.lower(), c)
CLASS_BY_LOWER.update({"imeshing": "imeshing", "skwave": "SKWave", "heatcd": "HeatCond", "heatcond": "HeatCond"})

# 手册文件名里的关键词 → 类名
DOC_CLASS_HINT = [("api-blkdyn", "BlkDyn"), ("api-dyna-common", "Dyna"), ("igeo", "igeo"),
                  ("imeshing", "imeshing"), ("pargen", "pargen"), ("Bar-", "Bar"), ("Link-", "Link"),
                  ("Trff-", "TRFF"), ("api-rdface", "RdFace"), ("api-skwave", "SKWave"),
                  ("Fracsp", "Fracsp"), ("Heatcd", "HeatCond"), ("Poresp", "Poresp"),
                  ("api-pdyna", "PDyna"), ("Mpm", "MPM"), ("Pcmm", "PCMM"), ("Pfly", "PFly")]


def resolve(name):
    """'blkdyn.FixV' / 'BlkDyn.FixV' → ('BlkDyn', 'FixV')；找不到返回 None"""
    if "." not in name:
        hits = [(c, name) for c in SIG if name in SIG[c]]
        return hits[0] if len(hits) == 1 else None
    obj, meth = name.split(".", 1)
    cls = CLASS_BY_LOWER.get(obj.lower())
    if cls and meth in SIG[cls]:
        return cls, meth
    return None


# ---------- 手册索引 ----------
def _build_manual():
    idx = {}  # (类名, 方法名) -> [(文件相对路径, 正文)]
    for d, _, files in os.walk(API_DIR):
        for fn in files:
            if not fn.endswith(".md") or "index" in fn:
                continue
            path = os.path.join(d, fn)
            text = open(path, encoding="utf-8").read()
            cls = next((c for key, c in DOC_CLASS_HINT if key in path), None)
            parts = re.split(r"(?m)^### ", text)
            for p in parts[1:]:
                m = re.match(r"([A-Za-z_]\w*)方法", p)
                if not m:
                    continue
                body = "### " + p.split("<!--HJS")[0].strip()
                idx.setdefault((cls, m.group(1)), []).append((os.path.relpath(path, SKILL), body))
    return idx


MANUAL = _build_manual()


def manual_text(cls, meth):
    hits = MANUAL.get((cls, meth)) or [v for (c, m), vs in MANUAL.items() if m == meth for v in vs]
    return hits


# ---------- 全局变量（dyna.Set 的关键字） ----------
GV_DIR = os.path.join(API_DIR, "api-global-variables")


def _build_globals():
    gv = {}
    for fn in sorted(os.listdir(GV_DIR)):
        if not fn.endswith(".md") or "index" in fn:
            continue
        text = open(os.path.join(GV_DIR, fn), encoding="utf-8").read()
        # markdown 表格行：变量名在第一列，后面紧跟的空名行是它的第 2、3… 个参数
        cur = None
        for line in text.splitlines():
            m = re.match(r"^\|\s*\**`?([A-Z][A-Za-z0-9_]+)`?\**\s*\|", line)
            if m:
                cur = m.group(1)
                gv.setdefault(cur, [fn, []])[1].append(line.strip())
            elif cur and re.match(r"^\|\s*\|", line):
                gv[cur][1].append(line.strip())
            elif not line.startswith("|"):
                cur = None
        # html 表格：一个 <tr> 为一行
        for tr in re.findall(r"<tr>(.*?)</tr>", text, re.S):
            cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            if cells and re.fullmatch(r"[A-Z][A-Za-z0-9_]+", cells[0]):
                cur = cells[0]
                gv.setdefault(cur, [fn, []])[1].append(" | ".join(cells))
            elif cells and cur and cells[0] == "" :
                gv[cur][1].append(" | ".join(cells))
    return {k: (v[0], "\n".join(v[1])[:1500]) for k, v in gv.items()}


GLOBALS = _build_globals()

# ---------- 对象字段（GetElemValue / GetNodeValue 等用的关键词） ----------
APX_DIR = os.path.join(API_DIR, "api-appendix-full")


def _build_fields():
    rows = []  # (附表标题, 关键词, 整行)
    for fn in sorted(os.listdir(APX_DIR)):
        if not fn.startswith("api-appendix-tables-"):
            continue
        title = ""
        for line in open(os.path.join(APX_DIR, fn), encoding="utf-8"):
            if line.startswith("###"):
                title = line.strip("# \n")
                continue
            m = re.match(r"^\|\s*\d+\s*\|\s*\**`?([A-Za-z_][A-Za-z0-9_]*)`?\**\s*\|", line)
            if m:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                rows.append((title, m.group(1), " | ".join(cells)[:400]))
    return rows


FIELDS = _build_fields()


# ---------- Monitor 监测量名（手册表 2.4.1～2.4.12） ----------
MONITOR_DOC = os.path.join(API_DIR, "api-dyna-common", "api-dyna-common-Result-Set.md")


def _build_monitor():
    """解析 Monitor 方法备注里的 HTML 表：strType -> [(监测量名, 物理意义)]。"""
    text = open(MONITOR_DOC, encoding="utf-8").read()
    sec = text.split("### Monitor方法", 1)[1].split("<!--HJS_dyna_RegionMonitor-->", 1)[0]
    out = {}
    for tbl in re.findall(r"<tbody>(.*?)</tbody>", sec, re.S):
        stype = None
        for tr in re.findall(r"<tr>(.*?)</tr>", tbl, re.S):
            tds = [re.sub(r"<[^>]+>", "", t).strip() for t in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            if len(tds) < 2:
                continue
            if stype is None:
                stype = tds[0]
            out.setdefault(stype, []).append((tds[-2], tds[-1]))
    return out


MONITOR = _build_monitor()

# ---------- 案例库 ----------
def _build_cases():
    cases = []
    for fn in sorted(os.listdir(CASE_DIR)):
        text = open(os.path.join(CASE_DIR, fn), encoding="utf-8").read()
        lib = fn.replace(".md", "")
        for p in re.split(r"(?m)^### ", text)[1:]:
            title = p.splitlines()[0].strip()
            if any(k in title for k in EXCLUDE_CASES):
                continue
            summary = "\n".join(l for l in p.splitlines()[1:12] if l.startswith(">"))
            m = re.search(r"```python\n(.*?)```", p, re.S)
            cases.append({"id": f"{lib}#{title.split('.')[0]}", "title": title, "lib": lib,
                          "summary": summary, "script": m.group(1) if m else ""})
    return cases


CASES = _build_cases() if os.environ.get("CDEM_KB_PARSE") or not os.path.isfile(os.path.join(HERE, "kb", "_meta.json")) else None


# ---------- 结构化资料 kb/（build_kb.py 导出）：有就读它，数据形状与上面的解析结果一致 ----------
def _load_kb():
    kb = os.path.join(HERE, "kb")
    ld = lambda n: json.load(open(os.path.join(kb, n + ".json"), encoding="utf-8"))
    api, manual = ld("api"), {}
    for c, meths in api.items():
        for m, e in meths.items():
            if e["manual"]:
                manual[(c, m)] = [(os.path.normpath(x["source"]), x["text"]) for x in e["manual"]]
    for e in ld("manual_only"):
        manual[(e["cls"], e["method"])] = [(os.path.normpath(x["source"]), x["text"]) for x in e["manual"]]
    gv = {k: (os.path.basename(v["source"]), "\n".join(v["rows"])[:1500]) for k, v in ld("globals").items()}
    fields = [(r["table"], r["key"], r["row"][:400]) for r in ld("fields")]
    mon = {t: [(x["name"], x["meaning"]) for x in v] for t, v in ld("monitor").items()}
    cases = [{k: c[k] for k in ("id", "title", "lib", "summary", "script")} for c in ld("cases")]
    return manual, gv, fields, mon, cases


KB_LOADED = CASES is None
if KB_LOADED:
    MANUAL, GLOBALS, FIELDS, MONITOR, CASES = _load_kb()

# 用户确认有问题、暂不使用的函数（kb/excluded.json）：检索不列出，get_api 直接提示
EXCLUDED = {}
_exf = os.path.join(HERE, "kb", "excluded.json")
if KB_LOADED and os.path.isfile(_exf):
    for _e in json.load(open(_exf, encoding="utf-8")):
        EXCLUDED[(_e["cls"], _e["method"])] = _e["reason"]
        MANUAL.pop((_e["cls"], _e["method"]), None)


def excluded(name):
    """name 形如 imeshing.importAnsys 或 importAnsys；命中排除清单返回 (cls, meth, reason)。"""
    cls, _, meth = name.rpartition(".")
    for (c, m), r in EXCLUDED.items():
        if m == meth and (not cls or cls == c):
            return c, m, r
    return None


def _bigrams(s):
    s = re.sub(r"\s+", "", s.lower())
    return {s[i:i + 2] for i in range(len(s) - 1)} | set(re.findall(r"[a-z]\w+", s))


def score(query, text):
    q = _bigrams(query)
    return len(q & _bigrams(text)) / (len(q) or 1)
