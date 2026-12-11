"""权限：每次调用工具前按规则表判定 允许 / 询问 / 拒绝（参考 Claude Code、opencode、Codex，调研_Agent架构组成.md 3.4 节）。
规则在 permissions.json：命中多条取最严（deny > ask > allow）；一条都没命中，按工具的风险等级取默认值。
"询问"时弹给用户三个选项：允许 / 总是允许 / 拒绝；"总是允许"在本会话里记住，同类操作不再问。
没有用户在线（批量测试）时，"询问"一律按拒绝处理，并告诉模型换个做法。

加一条规则：在 permissions.json 加一行；需要新的判断条件时，在 CONDITIONS 里加一个函数。
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = {"allow": 0, "ask": 1, "deny": 2}
ALWAYS = "总是允许"
OPTIONS = ("允许", ALWAYS, "拒绝")


def _load():
    with open(os.path.join(HERE, "permissions.json"), encoding="utf-8") as f:
        return json.load(f)


# ---------- 判断条件：fn(ctx, args) -> bool ----------
def _target(ctx, args):
    return ctx.session.path(str(args.get("name", "")))


def path_in_name(ctx, args):
    n = str(args.get("name", ""))
    return bool(re.search(r"[\\/]|\.\.|^[A-Za-z]:", n))


def overwrite_user_file(ctx, args):
    n = os.path.basename(str(args.get("name", "")))
    return n in ctx.session.user_files and os.path.isfile(_target(ctx, args))


def overwrite_other_file(ctx, args):
    n = os.path.basename(str(args.get("name", "")))
    s = ctx.session
    return (os.path.isfile(_target(ctx, args)) and n not in s.agent_files and n not in s.user_files)


_ABS = re.compile(r"""["']((?:[A-Za-z]:[\\/]|\\\\|/)[^"'\n]*)["']""")


def script_uses_outside_path(ctx, args):
    """脚本字符串里出现任务目录以外的绝对路径（C:\\…、\\\\server\\…、/…）。Windows 路径不区分大小写。"""
    if not str(args.get("name", "")).endswith(".py"):
        return False
    root = os.path.normcase(os.path.abspath(ctx.session.dir))
    text = str(args.get("content", "")) + "\n" + str(args.get("new", ""))   # write_file 看全文，edit_file 看新加的部分
    for m in _ABS.finditer(text):
        p = m.group(1)
        if p in ("/",) or p.startswith("//"):     # 除法、注释里的 // 之类不算
            continue
        if not os.path.normcase(os.path.abspath(p)).startswith(root):
            return True
    return False


CONDITIONS = {f.__name__: f for f in (path_in_name, overwrite_user_file, overwrite_other_file,
                                      script_uses_outside_path)}


def decide(ctx, tool, args):
    """返回 (效果, 理由, 规则键)。"""
    cfg = _load()
    hits = []
    for r in cfg["rules"]:
        if r["tool"] in (tool.name, "*") and CONDITIONS[r["when"]](ctx, args):
            hits.append((r["effect"], r.get("reason", ""), f"{tool.name}:{r['when']}"))
    if not hits:
        return cfg["risk_default"].get(tool.risk, "ask"), "", f"{tool.name}:risk"
    return max(hits, key=lambda h: ORDER[h[0]])


def check(ctx, tool, args):
    """返回 None 表示放行；否则返回给模型看的拒绝说明。"""
    effect, reason, key = decide(ctx, tool, args)
    if effect == "allow" or key in ctx.session.always_allow:
        return None
    if effect == "deny":
        ctx.emit({"type": "permission", "tool": tool.name, "effect": "deny", "reason": reason})
        return f"拒绝：{reason}。"
    target = args.get("name") or ""
    q = f"Agent 要调用 {tool.name}" + (f"（{target}）" if target else "") + f"：{reason}。是否允许？"
    ans = ctx.ask_user(q, OPTIONS)
    ctx.emit({"type": "permission", "tool": tool.name, "effect": "ask", "reason": reason, "answer": ans})
    if ans == ALWAYS:
        ctx.session.always_allow.add(key)
        return None
    if ans == "允许":
        return None
    if ans is None:
        return f"拒绝：{reason}，需要用户确认，但现在没有用户可以确认。不要做这个操作，换个做法（例如换一个新文件名）。"
    return f"拒绝：用户不同意（{reason}）。换个做法，或在答复里说明。"
