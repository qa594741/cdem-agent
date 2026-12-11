"""查询类工具：API、全局变量、字段、监测量、案例。都是只读事实，不经过模型。"""
import re

from .. import knowledge as K
from .registry import tool

S = {"type": "string"}


@tool("search_api", "按功能描述模糊搜索 CDEM 接口函数，返回候选函数名和一句话说明。", {"query": S}, ["query"])
def search_api(ctx, query, limit=12):
    q = query.lower()
    rows = []
    for (cls, meth), hits in K.MANUAL.items():
        if cls is None:
            continue
        desc = re.search(r"#### 说明\s*\n+(.+)", hits[0][1])
        desc = desc.group(1).strip() if desc else ""
        words = " ".join(re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])", meth)).lower()
        sc = K.score(query, meth + " " + words + " " + desc)
        if meth.lower() in q:
            sc += 1.0          # 直接点名了函数
        if cls.lower() in q:
            sc += 0.15         # 点名了模块
        rows.append((sc, f"{cls}.{meth}", desc[:80]))
    rows.sort(reverse=True)
    out = [f"{name} —— {d}" for s, name, d in rows[:limit] if s > 0]
    return "候选接口（按相关度）：\n" + "\n".join(out) if out else "没有找到相关接口，换个说法再搜。"


@tool("get_api", "查询接口的完整定义：CDEM473 真实签名 + 手册说明。脚本里用到的每个 CDEM 函数都必须先用它查过。",
      {"names": {"type": "array", "items": S, "description": "如 [\"blkdyn.FixV\", \"dyna.Solve\"]，一次最多 8 个"}},
      ["names"])
def get_api(ctx, names):
    sess = ctx.session
    if isinstance(names, str):
        names = [names]
    parts = []
    for n in names[:8]:
        ex = K.excluded(n.strip())
        if ex:
            parts.append(f"## {ex[0]}.{ex[1]}\n{ex[2]}：用户测试过这个函数有问题，不要在脚本里使用，换别的做法。")
            continue
        r = K.resolve(n.strip())
        if r and r in sess.queried:
            parts.append(f"## {r[0]}.{r[1]}\n前面已经查过，完整签名在对话里，直接往上看，不要重复查。")
            continue
        if not r:
            parts.append(f"## {n}\n查无此函数（CDEM473 真实模块里不存在）。不要使用它，换别的接口或用 search_api 搜。")
            continue
        cls, meth = r
        sess.queried.add((cls, meth))
        sig = K.SIG[cls][meth] or "(无签名信息)"
        man = K.manual_text(cls, meth)
        text = f"## {cls}.{meth}\n【CDEM473 真实签名，以此为准】\n{sig[:2500]}"
        if man:
            text += f"\n【手册说明，来源 {man[0][0]}】\n{man[0][1][:2500]}"
        else:
            text += "\n（手册里没有这个函数的说明，只能按签名使用）"
        parts.append(text)
    return "\n\n".join(parts)


@tool("get_global_var", "查询 dyna.Set 使用的全局变量。知道名字用 names 精确查（如 Large_Displace、If_Virtural_Mass、Time_Step）；不知道名字用 query 写中文用途搜（如“保存结果文件”“接触更新”），不要猜名字。",
      {"names": {"type": "array", "items": S}, "query": S}, [])
def get_global_var(ctx, names=(), query=""):
    if isinstance(names, str):
        names = [names]
    parts = []
    if query:
        rows = sorted(K.GLOBALS.items(), key=lambda kv: -K.score(query, kv[0] + " " + kv[1][1]))[:8]
        parts.append(f"## 按用途“{query}”搜到的变量\n" + "\n".join(
            f"- {k}：{re.sub(r'\s+', ' ', v[1].splitlines()[0])[:160]}" for k, v in rows))
    for n in names[:15]:
        n = n.strip().split()[0] if n.strip() else n
        if n in K.GLOBALS:
            fn, row = K.GLOBALS[n]
            parts.append(f"## {n}（来源 {fn}）\n| 变量名 | 参数序号 | 类型 | 取值 | 说明 | 默认值 |\n{row}")
        else:
            near = sorted(K.GLOBALS, key=lambda g: -K.score(n, g))[:5]
            parts.append(f"## {n}\n没有这个全局变量。写错了名字 dyna.Set 不会报错但会静默无效。相近的有：{'、'.join(near)}")
    return "\n\n".join(parts)


@tool("get_fields", "查询对象字段关键词表：GetElemValue、GetNodeValue、SetElemValue 等函数里 msValueName 能填什么、每个字段有几个分量。table 填“单元”“节点”“半弹簧”“颗粒”“杆件”等。",
      {"table": S}, ["table"])
def get_fields(ctx, table):
    groups = {}
    for title, key, row in K.FIELDS:
        groups.setdefault(title, []).append(row)
    hits = [t for t in groups if table and (table in t or K.score(table, t) > 0.3)]
    if not hits:
        return "可选的附表：\n" + "\n".join(groups) + "\n用附表标题里的词（如“单元”“节点”“半弹簧”“颗粒”“杆件”）再查。"
    out = []
    for t in hits[:2]:
        out.append(f"## {t}\n| 序号 | 关键词 | 含义 | 分量ID个数 | 各分量ID的含义 | 可设置 |\n" + "\n".join(groups[t]))
    return "\n\n".join(out)[:9000]


@tool("get_monitor_names", "查询 dyna.Monitor 的监测类型（block、spring、bar、gvalue 等）和每类可用的监测量名，如 gvalue 下的 gv_spring_crack_ratio。不填 type 列出所有类型。",
      {"type": S}, [])
def get_monitor_names(ctx, type=""):
    if not type or type not in K.MONITOR:
        return ("dyna.Monitor 可用的监测类型（strType）：" + "、".join(K.MONITOR) +
                "\n用 type 参数查某一类可用的监测量名（strName）。gvalue 是全局监测，写 dyna.Monitor(\"gvalue\", 名字)，不传坐标。")
    rows = K.MONITOR[type]
    head = f"## dyna.Monitor(\"{type}\", strName{'' if type == 'gvalue' else ', x, y, z'}) 可用的 strName"
    return head + "\n" + "\n".join(f"- {names}：{mean}" for names, mean in rows)


@tool("search_cases", "按工况描述搜索相似的 CDEM 案例，返回案例编号和摘要。", {"query": S}, ["query"])
def search_cases(ctx, query, limit=6):
    rows = sorted(((K.score(query, c["title"] + c["summary"]), c) for c in K.CASES),
                  key=lambda x: -x[0])[:limit]
    return "\n\n".join(f"[{c['id']}] {c['title']}\n{c['summary']}" for s, c in rows if s > 0) \
        or "没有找到相似案例。"


@tool("get_case", "读取一个案例的完整脚本，只作组织方式参考。case_id 填 search_cases 返回的编号，完整编号或 014 这样的短编号都行。",
      {"case_id": S}, ["case_id"])
def get_case(ctx, case_id):
    q = str(case_id).strip()
    hits = [c for c in K.CASES if c["id"] == q]
    if not hits:
        short = q.split("#")[-1].strip().lstrip("0") or "0"
        hits = [c for c in K.CASES if c["id"].split("#")[-1].strip().lstrip("0") == short]
    if not hits and q:
        hits = [c for c in K.CASES if q in c["title"]]
    if len(hits) == 1:
        c = hits[0]
        return f"[{c['id']}] {c['title']}\n案例只能参考组织方式，函数参数必须用 get_api 核对。\n```python\n{c['script'][:12000]}\n```"
    if len(hits) > 1:
        return "这个编号对应多个案例，请用完整编号再查：\n" + "\n".join(f"[{c['id']}] {c['title']}" for c in hits[:10])
    return "没有这个案例编号（或该案例不可用）。用 search_cases 返回的方括号里的编号查。"
