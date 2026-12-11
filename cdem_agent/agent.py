"""核心循环：调模型 → 执行工具 → 结果回传 → 再调模型。关口、提醒、瘦身都在中间件里，循环本身不放业务规则。

留给后续阶段的接口（现在是简单实现）：
- emit(event)：过程事件。现在只打印；阶段 G 接界面的事件流。
- ask_user(question, options)：向用户提问。现在没有用户可问，返回 None；阶段 D 做多轮对话时实现。
- session.save(items)：每轮存档。阶段 B 做恢复。
"""
import json
import os
import shutil
import time
from dataclasses import dataclass, field

from . import llm as L
from . import middleware as MW
from . import prompts
from . import tools as T
from .session import Session


@dataclass
class Context:
    session: Session
    profile: object
    items: list
    t0: float
    turn: int = 0
    state: dict = field(default_factory=dict)   # 中间件之间共享的小状态
    on_event: object = None
    client: object = None                        # 压缩时要调模型写摘要
    on_ask: object = None                        # fn(question, options) -> 用户的回答；None 表示没有用户在线

    def emit(self, event):
        event = {"t": round(time.time() - self.t0, 1), "turn": self.turn, **event}
        if self.on_event:
            self.on_event(event)

    def ask_user(self, question, options=()):
        """向用户提问。没有用户在线（批量测试）返回 None。等用户回答的时间不算模型工作时间。"""
        self.emit({"type": "ask_user", "question": question, "options": list(options)})
        if not (self.on_ask and self.profile.interactive):
            return None
        t = time.time()
        ans = self.on_ask(question, list(options))
        self.state["wait_sec"] = self.state.get("wait_sec", 0) + (time.time() - t)
        self.emit({"type": "user_answer", "answer": ans})
        return ans


@dataclass
class RunResult:
    summary: dict
    items: list
    system: str
    client: object
    ctx: Context


def _print_event(ev):
    if ev["type"] == "tool":
        print(f"[{ev['turn']}] {ev['name']}({ev['args'][:150]}) -> {ev['result'][:150]!r}")
    elif ev["type"] == "text":
        print(f"[{ev['turn']}] (文字) {ev['text'][:200]}")
    elif ev["type"] == "auto_finish":
        print(f"[{ev['turn']}] 脚本已就绪但模型没有 finish，程序自动交付 {ev['script']}")
    elif ev["type"] == "limit":
        print(f"[{ev['turn']}] 达到限额（{ev['what']}），停止")


def call_tool(ctx, mws, name, args):
    t = T.get(name, ctx.profile)
    if t is None:
        return f"没有这个工具：{name}"
    for m in mws:
        refusal = m.before_tool(ctx, name, args)
        if refusal:
            return refusal
    try:
        result = str(t.fn(ctx, **args))
    except TypeError as e:
        result = f"工具参数错误：{e}"
    except Exception as e:
        # 工具内部出错不能让整个任务崩掉：把错误告诉模型，让它换参数或换做法
        result = f"工具出错（{type(e).__name__}）：{e}。检查参数后重试，或换个做法。"
    for m in mws:
        result = m.after_tool(ctx, name, args, result)
    return result


def prepare_items(ctx, mws, items):
    for m in mws:
        items = m.before_model(ctx, items)
    return items


def run(profile, task_text, workdir, files=(), log_name="log.jsonl", on_event=_print_event, label=None,
        resume=False, client=None, on_ask=None):
    """resume=True：从 workdir 里的 session_state.json 接着做；task_text 不为空时作为用户的新消息追加。
    on_ask：有用户在线时传入 fn(问题, 选项) -> 回答（配置档 interactive=True 才会用到）。"""
    system = prompts.build(profile)
    specs = T.specs(profile)
    mws = MW.build(profile.middlewares)
    client = client or L.LLM(profile.model)
    if resume:
        sess, items, saved_state = Session.load(workdir, profile)
        if task_text:
            # 用户提了新要求：上一次的"就绪/已交付"作废，重新走一遍关口；计划、查过的函数、通过记录保留
            items.append({"role": "user", "content": task_text})
            sess.ready = None
            sess.gave_up_warned = False
            for k in ("ready_turn", "time_warned", "compact_streak", "handback", "wait_sec", "granted_sec", "asked",
                      "report_written"):
                saved_state.pop(k, None)
        sess.finished = None
    else:
        sess, items, saved_state = Session(workdir, profile), [{"role": "user", "content": task_text}], {}
    for f in files:
        shutil.copy(f, workdir)
        sess.user_files.add(os.path.basename(f))
    ctx = Context(sess, profile, items, time.time(), state=saved_state, on_event=on_event, client=client,
                  on_ask=on_ask)
    log = open(os.path.join(workdir, log_name), "a" if resume else "w", encoding="utf-8")
    usage_total = {"input_tokens": 0, "output_tokens": 0}
    nudged = 0
    first_ready = None     # 脚本第一次就绪那一刻的 (总用时, 模型工作用时)
    turn = 0
    for turn in range(1, profile.limits.max_turns + 1):
        ctx.turn = turn
        out, usage = client.respond(system, prepare_items(ctx, mws, ctx.items), specs)
        for k in usage_total:
            usage_total[k] += usage.get(k, 0) or 0
        ctx.state["last_input_tokens"] = usage.get("input_tokens", 0) or 0
        text, calls, keep = L.split_output(out)
        ctx.items += keep
        rec = {"turn": turn, "text": text, "calls": [], "usage": usage}
        if not calls:
            log.write(json.dumps(rec, ensure_ascii=False) + "\n")
            ctx.emit({"type": "text", "text": text})
            # 1.3：对话版里只回文字就算答完（没开始写 CDEM 脚本时）；批量测试照旧催 finish
            if profile.interactive and not sess.started_script_work():
                sess.finished = {"answer": text, "script": "", "kind": "answer", "text_only": True}
                sess.save(ctx.items, ctx.state)
                break
            if nudged >= 2:
                break
            nudged += 1
            ctx.items.append({"role": "user", "content": "（系统提示）请继续用工具完成任务；完成时必须调用 finish。"})
            continue
        for c in calls:
            try:
                args = json.loads(c.get("arguments") or "{}")
            except json.JSONDecodeError:
                args = {}
                result = "工具参数不是合法 JSON，请重新调用。"
            else:
                result = call_tool(ctx, mws, c["name"], args)
            ctx.items.append({"type": "function_call_output", "call_id": c["call_id"], "output": result})
            short = {k: (v[:300] + "…" if isinstance(v, str) and len(v) > 300 else v) for k, v in args.items()}
            rec["calls"].append({"name": c["name"], "args": short, "result": result[:3000]})
            ctx.emit({"type": "tool", "name": c["name"], "args": json.dumps(short, ensure_ascii=False), "result": result})
        # 逐轮时间戳：总用时、试跑累计用时（模型工作用时 = 二者之差）
        rec["t"] = round(time.time() - ctx.t0, 1)
        rec["run_t"] = round(sess.run_sec, 1)
        log.write(json.dumps(rec, ensure_ascii=False) + "\n")
        log.flush()
        sess.check_ready()
        if sess.ready and first_ready is None:
            first_ready = (time.time() - ctx.t0, time.time() - ctx.t0 - sess.run_sec)
        sess.save(ctx.items, ctx.state)
        if sess.finished:
            break
        if any([m.end_of_turn(ctx) == "stop" for m in mws]):
            break
    fin = sess.finished or {}
    now = time.time()
    summary = {"model": client.model,
               # finished：交了脚本，或者是纯问答；"开始写脚本后放弃"不算
               "finished": bool(fin) and fin.get("kind") != "failed",
               "kind": fin.get("kind", "timeout_or_turns"), "auto": bool(fin.get("auto")),
               "turns": turn, "runs": sess.runs,
               "sec": round(now - ctx.t0), "run_sec": round(sess.run_sec),
               "work_sec": round(now - ctx.t0 - sess.run_sec - ctx.state.get("wait_sec", 0)),
               "wait_sec": round(ctx.state.get("wait_sec", 0)),
               "ready_sec": round(first_ready[0]) if first_ready else None,
               "ready_work_sec": round(first_ready[1]) if first_ready else None,
               **usage_total,
               "profile": profile.name, "group": label or profile.name, "docs_read": sess.docs_read,
               "script": fin.get("script", ""), "report": fin.get("report", ""), "answer": fin.get("answer", "")}
    log.write(json.dumps({"summary": summary}, ensure_ascii=False) + "\n")
    log.close()
    sess.save(ctx.items, ctx.state)
    return RunResult(summary, ctx.items, system, client, ctx)
