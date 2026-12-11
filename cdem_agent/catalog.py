"""API 手册目录：总索引 → 模块 → 功能分类 → 函数（一句话用途）。给 browse_api 工具用。
手册本身已经按这个层级分好（references/api/api-index.md、各模块 *-index.md），这里只是把它读成数据。"""
import os
import re

from . import knowledge as K

INDEX = os.path.join(K.API_DIR, "api-index.md")
LINK = r"\[[^\]]*\]\(([^)]+)\)"
# 这几个目录不是函数接口，交给专门的工具
SPECIAL = {"api-global-variables": "get_global_var", "api-appendix-full": "get_fields"}


def _modules():
    """api-index.md 第 3 节的表：| `dyna` | [目录](...) | [index](...) | 说明 |"""
    text = open(INDEX, encoding="utf-8").read()
    sec = text.split("## 3.", 1)[1].split("\n## ", 1)[0]
    mods = []
    for line in sec.splitlines():
        m = re.match(r"^\|\s*(`[^|]+)\|\s*" + LINK + r"\s*\|\s*" + LINK + r"\s*\|\s*([^|]*)\|", line)
        if m:
            names = re.findall(r"`(\w+)`", m.group(1))
            mods.append({"names": names, "dir": m.group(2).strip("/"),
                         "index": os.path.join(K.API_DIR, m.group(3)), "desc": m.group(4).strip()})
    return mods


def _categories(index_path):
    """模块 index 里的章节路由表：| 功能分类 | [文件](文件) | 什么时候进入 |"""
    out = []
    folder = os.path.dirname(index_path)
    for line in open(index_path, encoding="utf-8"):
        m = re.match(r"^\|\s*([^|]+?)\s*\|\s*" + LINK + r"\s*\|\s*([^|]*)\|", line)
        if m and m.group(2).endswith(".md") and "index" not in m.group(2):
            out.append({"name": m.group(1).strip("` "), "file": os.path.normpath(os.path.join(folder, m.group(2))),
                        "when": m.group(3).strip()})
    return out


def _functions(path):
    rel = os.path.relpath(path, K.SKILL)
    rows = []
    for (cls, meth), hits in K.MANUAL.items():
        for r, body in hits:
            if r == rel:
                d = re.search(r"#### 说明\s*\n+(.+)", body)
                rows.append((body.find(meth), cls, meth, d.group(1).strip()[:70] if d else ""))
    order = open(path, encoding="utf-8").read()
    rows.sort(key=lambda x: order.find(f"### {x[2]}方法"))
    return [(c, m, d) for _, c, m, d in rows]


MODULES = _modules()
for _m in MODULES:
    _m["categories"] = _categories(_m["index"]) if os.path.isfile(_m["index"]) else []


def find_module(name):
    n = name.strip().lower().strip("`")
    for m in MODULES:
        if n in [x.lower() for x in m["names"]] or n == m["dir"].lower():
            return m
    return None


def browse(module="", category=""):
    if not module:
        lines = ["CDEM API 手册目录（模块 → 功能分类 → 函数）。用 browse_api(module=…) 看某模块的功能分类。"]
        for m in MODULES:
            lines.append(f"- {' / '.join(m['names'])}：{m['desc']}")
        lines.append("另有：dyna.Set 的全局变量 → get_global_var；单元/节点等字段名 → get_fields；监测量名 → get_monitor_names。")
        return "\n".join(lines)
    m = find_module(module)
    if not m:
        return f"没有模块 {module}。可选：" + "、".join(n for x in MODULES for n in x["names"])
    if not category:
        lines = [f"{' / '.join(m['names'])} 的功能分类（用 browse_api(module=\"{module}\", category=分类名) 列出函数）："]
        for c in m["categories"]:
            lines.append(f"- {c['name']}（{len(_functions(c['file']))} 个函数）：{c['when']}")
        return "\n".join(lines)
    cats = [c for c in m["categories"] if category in c["name"] or category.lower() in os.path.basename(c["file"]).lower()]
    if not cats:
        return f"{module} 没有分类“{category}”。可选：" + "、".join(c["name"] for c in m["categories"])
    out = []
    for c in cats[:2]:
        fns = _functions(c["file"])
        out.append(f"## {c['name']}（{len(fns)} 个函数；参数用 get_api 查）\n" +
                   "\n".join(f"- {cls}.{meth}：{d}" for cls, meth, d in fns))
    return "\n\n".join(out)
