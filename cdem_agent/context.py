"""上下文管理（阶段 B，参考 deepagents、Claude Code、Codex、opencode、DeerFlow 的做法，见 调研_Agent架构组成.md 3.2 节）。

三层，由轻到重：
1. 大结果卸载：单个工具结果超过 OFFLOAD_CHARS，原文写到任务目录的文件里，对话里只留头尾和文件名（永久替换）。
2. 旧工具结果清理：只在发给模型的那份里，把较早的、非事实类的长工具结果截短；对话原文不动。
3. 对话压缩：估计用量达到窗口的 TRIGGER 比例时，让模型按固定模板总结较早的对话，最近的部分原样保留；
   完整原文另存到任务目录；计划、脚本状态、已核对函数等"固定内容"由程序重新注入，不靠摘要。
   压缩后仍然超限就不再反复压缩（防死循环），改为强行截短。
"""
import json
import os

from . import prompts

OFFLOAD_CHARS = 12000      # 约 6～8k token
OFFLOAD_HEAD, OFFLOAD_TAIL = 2500, 1500
KEEP_RECENT_OUTPUTS = 10   # 最近几条工具结果原样发给模型
OLD_LIMIT = 800
FACT_TOOLS = {"get_api", "get_global_var", "get_fields", "get_monitor_names", "workflow_step", "get_case",
              "open_doc", "read_doc"}
TRIGGER = 0.85             # 用到窗口的 85% 压缩（deepagents 默认）
KEEP_FRAC = 0.15           # 最近 15% 的内容原样保留
TRANSCRIPT_CLIP = 2000     # 给摘要模型看的记录里，每条工具结果最多这么长（opencode）
MAX_COMPACT_IN_A_ROW = 2
HEAD_FRAC = 0.6           # 截短时开头留 60%，结尾留 40%（1.8）


def head_tail(text, limit, note=""):
    """超过 limit 字时保留头尾、省略中间；没超就原样返回。"""
    if len(text) <= limit:
        return text
    h = int(limit * HEAD_FRAC)
    t = limit - h
    return text[:h] + f"\n…（中间省略 {len(text) - limit} 字{note}）…\n" + text[-t:]


def estimate_tokens(items):
    """粗估：中文约 1.5 字/token，英文和代码约 3.5 字符/token，取中间值按 2 字符/token 算。"""
    return len(json.dumps(items, ensure_ascii=False)) // 2


# ---------- 1. 大结果卸载 ----------
def offload(session, call_id, tool_name, result):
    if len(result) <= OFFLOAD_CHARS or tool_name in ("read_file",):
        return result
    fn = f"ctx_{tool_name}_{call_id[-8:]}.txt"
    with open(session.path(fn), "w", encoding="utf-8") as f:
        f.write(result)
    return (result[:OFFLOAD_HEAD] + f"\n\n…（结果共 {len(result)} 字，中间部分已存到文件 {fn}，需要时用 read_file 读）…\n\n"
            + result[-OFFLOAD_TAIL:])


# ---------- 2. 旧工具结果清理（只改发给模型的副本） ----------
def clear_old_results(items):
    names = {it["call_id"]: it["name"] for it in items if it.get("type") == "function_call"}
    outs = [i for i, it in enumerate(items) if it.get("type") == "function_call_output"]
    old = set(outs[:-KEEP_RECENT_OUTPUTS])
    cut = outs[-KEEP_RECENT_OUTPUTS] if len(outs) > KEEP_RECENT_OUTPUTS else 0
    res = []
    for i, it in enumerate(items):
        if i in old and len(it["output"]) > OLD_LIMIT and names.get(it["call_id"]) not in FACT_TOOLS:
            it = {**it, "output": head_tail(it["output"], OLD_LIMIT, "；较早的工具返回，发给你时已截短，需要时重新查询")}
        elif it.get("type") == "function_call" and it.get("name") == "write_file" and i < cut:
            try:
                a = json.loads(it["arguments"])
                if len(a.get("content", "")) > 300:
                    a["content"] = a["content"][:200] + "\n…（内容已写入文件，需要时 read_file）"
                    it = {**it, "arguments": json.dumps(a, ensure_ascii=False)}
            except (json.JSONDecodeError, TypeError):
                pass
        res.append(it)
    return res


# ---------- 3. 对话压缩 ----------
def _split_point(items, keep_chars):
    """从后往前留够 keep_chars 字的原文；切点必须落在"用户消息或模型调用之前"，不能把工具调用和它的结果拆开。"""
    total = 0
    for i in range(len(items) - 1, 0, -1):
        total += len(json.dumps(items[i], ensure_ascii=False))
        if total >= keep_chars and items[i].get("type") != "function_call_output":
            return i
    return 1


def render_transcript(items, clip=TRANSCRIPT_CLIP):
    lines = []
    for it in items:
        if it.get("type") == "function_call":
            lines.append(f"[调用工具] {it['name']}({it.get('arguments', '')[:clip]})")
        elif it.get("type") == "function_call_output":
            out = it["output"]
            lines.append("[工具结果] " + (out if len(out) <= clip else out[:clip] + f"…（共 {len(out)} 字）"))
        else:
            lines.append(f"[{it.get('role', '?')}] {it.get('content', '')}")
    return "\n".join(lines)


def fixed_state(session):
    """压缩后由程序重新注入的固定内容（不靠摘要）。"""
    s = session
    lines = ["（系统提示）较早的对话已被总结，下面是程序记录的当前状态，以此为准："]
    lines.append("- 建模计划：" + (json.dumps(s.plan, ensure_ascii=False) if s.plan else "还没有提交"))
    scripts = sorted(f for f in os.listdir(s.dir) if f.endswith(".py"))
    if scripts:
        st = []
        for f in scripts:
            tag = "已试跑通过" if f in s.passed else ("写过还没通过试跑" if f in s.dirty_scripts else "未试跑")
            st.append(f"{f}（{tag}）")
        lines.append("- 工作目录里的脚本：" + "、".join(st) + "。需要看内容用 read_file。")
    lines.append(f"- 已试跑 {s.runs} 次。")
    if s.queried:
        lines.append("- 已用 get_api 核对过的函数（不必重查，忘了签名再查一次即可）：" +
                     "、".join(sorted(f"{c}.{m}" for c, m in s.queried)))
    if s.ready:
        lines.append(f"- {s.ready} 已通过全部检查，现在就用 finish 交付。")
    return "\n".join(lines)


def compact(ctx, items):
    """把较早的对话总结掉。返回新的对话（ctx.items 会被替换）。"""
    sess, client = ctx.session, ctx.client
    budget_chars = ctx.profile.context_tokens * 2
    cut = _split_point(items, int(budget_chars * KEEP_FRAC))
    old, recent = items[:cut], items[cut:]
    n = ctx.state.get("compactions", 0) + 1
    hist = f"history_{n:02d}.jsonl"
    with open(sess.path(hist), "w", encoding="utf-8") as f:
        for it in old:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    transcript = render_transcript(old)
    if len(transcript) > budget_chars * 0.6:
        transcript = render_transcript(old, clip=300)
    transcript = transcript[-int(budget_chars * 0.6):]
    summary = None
    if client is not None:
        try:
            out, _ = client.respond(prompts.part("compact"), [{"role": "user", "content": transcript}], [])
            from . import llm as L
            summary, _, _ = L.split_output(out)
        except Exception as e:     # 摘要失败就退回"只保留最近 + 固定状态"
            ctx.emit({"type": "compact_failed", "error": str(e)[:200]})
    task = items[0] if items and items[0].get("role") == "user" else None
    head = [task] if task and cut > 0 else []
    body = [{"role": "user", "content": f"（系统提示）以下是较早对话的摘要（原文存在 {hist}）：\n{summary or '（摘要生成失败，只保留最近的对话）'}"},
            {"role": "user", "content": fixed_state(sess)}]
    ctx.state["compactions"] = n
    ctx.emit({"type": "compact", "n": n, "kept_items": len(recent), "history_file": hist})
    return head + body + recent


def manage(ctx):
    """每次调模型前：必要时压缩 ctx.items（永久），再返回发给模型的副本（清理旧结果）。"""
    limit = ctx.profile.context_tokens * TRIGGER
    est = max(estimate_tokens(ctx.items), ctx.state.get("last_input_tokens", 0))
    if est > limit:
        if ctx.state.get("compact_streak", 0) < MAX_COMPACT_IN_A_ROW:
            ctx.items[:] = compact(ctx, ctx.items)
            ctx.state["compact_streak"] = ctx.state.get("compact_streak", 0) + 1
            ctx.state["last_input_tokens"] = 0
        else:   # 压缩了还超限：不再循环压缩，强行把除最近几条外的工具结果截短
            ctx.emit({"type": "compact_thrash"})
            for it in ctx.items[:-6]:
                if it.get("type") == "function_call_output" and len(it["output"]) > 300:
                    it["output"] = head_tail(it["output"], 300, "；上下文超限，已截短")
    else:
        ctx.state["compact_streak"] = 0
    return clear_old_results(ctx.items)
