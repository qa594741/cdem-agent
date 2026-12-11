"""任务目录里的文件、建模计划、写脚本、试跑、交付。关口在这里由程序强制，模型绕不过。"""
import os

from .. import runner
from ..session import content_hash
from .registry import tool

S = {"type": "string"}
PLAN_REQUIRED = ["modules", "geometry_mesh", "materials", "boundaries_loads", "solve"]


@tool("list_files", "列出当前工作目录里的文件（用户提供的网格等）。", {}, [])
def list_files(ctx):
    return "\n".join(sorted(os.listdir(ctx.session.dir))) or "（工作目录为空）"


@tool("read_file", "读取工作目录里的文件。", {"name": S}, ["name"])
def read_file(ctx, name):
    p = ctx.session.path(name)
    if not os.path.isfile(p):
        return "文件不存在。"
    if p.endswith((".msh", ".dat", ".vtk")):
        with open(p, encoding="utf-8", errors="replace") as f:
            head = "".join(f.readline() for _ in range(30))
        return f"（网格/数据文件，大小 {os.path.getsize(p)} 字节，前 30 行）\n{head}"
    return open(p, encoding="utf-8", errors="replace").read()[:20000]


@tool("submit_plan", "写脚本之前提交建模计划。每项写清做法，不涉及的写“无”并说明原因。",
      {"task_summary": S, "modules": S, "geometry_mesh": S, "materials": S, "interfaces": S,
       "initial_conditions": S, "boundaries_loads": S, "sources": S, "damping_monitor": S,
       "solve": S, "outputs": S}, PLAN_REQUIRED, risk="state")
def submit_plan(ctx, **plan):
    missing = [k for k in PLAN_REQUIRED if not str(plan.get(k, "")).strip()]
    if missing:
        return f"计划不完整，缺少：{', '.join(missing)}。补全后重新提交（不涉及的项写“无”并说明原因）。"
    ctx.session.plan = plan
    return "计划已登记。可以开始写脚本；写完必须用 run_script 试跑。"


@tool("write_file", "把脚本或其他文本写入工作目录（覆盖同名文件）。", {"name": S, "content": S}, ["name", "content"],
      risk="write_local")
def write_file(ctx, name, content):
    # "先计划后写"的关口在中间件 plan_before_script 里
    # 覆盖用户文件、带路径等由中间件 permissions 按 permissions.json 判定
    sess = ctx.session
    name = os.path.basename(name)
    with open(sess.path(name), "w", encoding="utf-8") as f:
        f.write(content)
    sess.agent_files.add(name)
    if name.endswith(".md") and "results" in ctx.profile.extra_tools:
        ctx.state["report_written"] = name      # 写了报告：finish 不带脚本也可以交付（kind=report）
    if name.endswith(".py"):
        sess.dirty_scripts.add(name)
        sess.save_version(name, content)    # 每个版本都留档，可以回退
    return f"已写入 {name}（{len(content)} 字符）。"


@tool("edit_file", "局部修改工作目录里的文件：把 old 换成 new。old 必须和原文逐字一致，并且在文件里只出现一次（不够唯一就多带几行上下文）。"
      "改 .py 时会对改后的全文做写入前检查，不通过就不改。",
      {"name": S, "old": S, "new": S}, ["name", "old", "new"], risk="write_local",
      available=lambda profile: getattr(profile, "finish_assumptions", False))   # 1.6：只给产品配置档，实验组保持和原型一致
def edit_file(ctx, name, old, new):
    # 权限（覆盖用户文件、带路径、目录外路径）由中间件 permissions 按 permissions.json 判定
    sess = ctx.session
    name = os.path.basename(name)
    p = sess.path(name)
    if not os.path.isfile(p):
        return "文件不存在。新文件请用 write_file。"
    text = open(p, encoding="utf-8").read()
    if not old:
        return "没有修改：old 不能为空。"
    n = text.count(old)
    if n == 0:
        return "没有修改：文件里找不到 old 这段原文。先用 read_file 看当前内容，old 要逐字一致（包括空格和缩进）。"
    if n > 1:
        return f"没有修改：old 在文件里出现了 {n} 次。多带几行上下文，让它只出现一次。"
    content = text.replace(old, new, 1)
    if name.endswith(".py"):
        from .. import precheck, safety
        danger = safety.check(content)
        if danger:
            return "没有修改，改后的脚本里有不允许的调用（1.7 写入安全）：\n- " + "\n- ".join(danger[:15])
        probs = precheck.check(content)
        if probs:
            return "没有修改，改后的脚本有确定的错误：\n- " + "\n- ".join(probs[:15])
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    sess.agent_files.add(name)
    if name.endswith(".py"):
        sess.dirty_scripts.add(name)
        sess.save_version(name, content)
    return f"已修改 {name}（替换 1 处，改后 {len(content)} 字符）。"


def _clip(s, head=3000, tail=2000):
    return s if len(s) <= head + tail else s[:head] + f"\n……（中间省略 {len(s) - head - tail} 字符）……\n" + s[-tail:]


@tool("calc_python", "跑一小段 Python 算东西（换算单位、估算时步、读结果文件做统计等），限时 60 秒，返回打印输出。"
      "不能导入 cdem、不能求解；不能删文件、启动进程或联网。要看结果就用 print。",
      {"code": S}, ["code"], risk="run_local",
      available=lambda profile: getattr(profile, "finish_assumptions", False))   # 1.5：只给产品配置档
def calc_python(ctx, code, timeout=60):
    import subprocess
    import time
    from .. import checks, precheck, safety
    syn = [p for p in precheck.check(code) if "语法错误" in p]
    if syn:
        return "没有运行：" + syn[0]
    if checks.is_cdem_script(code):
        return "没有运行：calc_python 不能导入 cdem 或求解。建模计算请写脚本，用 run_script 试跑。"
    danger = safety.check(code)
    if danger:
        return "没有运行，代码里有不允许的调用（1.7 写入安全）：\n- " + "\n- ".join(danger[:15])
    sess = ctx.session
    d = os.path.join(sess.dir, "_calc")
    os.makedirs(d, exist_ok=True)
    n = len([f for f in os.listdir(d) if f.startswith("calc_")]) + 1
    p = os.path.join(d, f"calc_{n:02d}.py")
    with open(p, "w", encoding="utf-8") as f:
        f.write(code)
    t = time.time()
    try:
        r = subprocess.run([runner.PYTHON, "-I", "-X", "utf8", p], cwd=sess.dir, capture_output=True,
                           timeout=timeout, env=runner._child_env())
    except subprocess.TimeoutExpired:
        return f"超时：运行超过 {timeout} 秒被终止。把计算拆小，或减少循环次数。"
    out, err = runner._decode(r.stdout).strip(), runner._decode(r.stderr).strip()
    rep = [f"退出码 {r.returncode}，用时 {time.time() - t:.1f} 秒"]
    if out:
        rep.append("【输出】\n" + _clip(out))
    if err:
        rep.append("【报错】\n" + "\n".join(err.splitlines()[-20:]))
    if not out and not err:
        rep.append("（没有输出：要看结果请用 print）")
    return "\n".join(rep)


@tool("run_script", "在 CDEM473 里试跑脚本。求解步数/时长会被自动压缩（小网格 1000 步，大网格跑约 30 秒、至少 50 步），只检查能否跑通，不用自己改步数。",
      {"name": S}, ["name"], risk="run_local")
def run_script(ctx, name, timeout=900):
    sess, lim = ctx.session, ctx.profile.limits
    name = os.path.basename(name)
    p = sess.path(name)
    if not os.path.isfile(p):
        return "文件不存在。"
    max_runs = lim.max_runs + sess.extra_runs
    if sess.runs >= max_runs:
        return f"已达到试跑上限 {max_runs} 次。停止修改，把当前情况和卡住的报错如实告诉用户。"
    sess.runs += 1
    content = open(p, encoding="utf-8").read()
    # 试跑隔离：在 _trial/run_NN/ 里跑，求解输出不落在任务目录根下
    cwd = sess.trial_dir(sess.runs) if ctx.profile.trial_isolation else sess.dir
    target = os.path.join(cwd, name)
    res = None
    for attempt in range(2):  # CDEM 偶发 DLL 加载失败，自动重试一次
        res = runner.run(target, cwd, timeout)
        sess.run_sec += res["sec"]
        if "DLL load failed" not in res["stderr"]:
            break
    ok, report = runner.judge(res)
    if ctx.profile.trial_isolation:
        report += f"\n（本次试跑的输出在 {os.path.relpath(cwd, sess.dir)}）"
    if ok:
        sess.passed[name] = content_hash(content)
        sess.passed_content[name] = content
        sess.dirty_scripts.discard(name)
    report = f"第 {sess.runs}/{max_runs} 次试跑：{'通过' if ok else '未通过'}\n" + report
    if ok:
        probs = sess.gate(content)
        if probs:
            report += "\n\n试跑通过，但交付前还要处理：\n- " + "\n- ".join(probs)
        else:
            # 用户 2026-12-05：跑通就立刻停，不许再改（deepseek 通过后继续改坏过 T04、T07）
            sess.ready = name
            report += (f"\n\n【已通过全部检查】现在立刻调用 finish 交付（script 填 {name}），不要再修改脚本。"
                       "下一轮如果不调用 finish，程序会直接交付这个通过的版本。")
    return report


def _finish_variant(profile):
    if not getattr(profile, "finish_assumptions", False):
        return None
    return {"description": "任务完成时调用，给出给用户的最终答复。交付脚本时 script 填文件名，程序会检查是否试跑通过、函数是否都核对过；"
                           "交付 CDEM 脚本时 assumptions 必须列出你自己假设的参数（名称、取值、理由），用户全给了就写“无”。",
            "params": {"answer": S, "script": S, "assumptions": S}}


@tool("finish", "任务完成时调用，给出给用户的最终答复。交付脚本时 script 填文件名，程序会检查是否试跑通过、函数是否都核对过。",
      {"answer": S, "script": S}, ["answer"], risk="state", variant=_finish_variant)
def finish(ctx, answer, script="", assumptions=""):
    from ..checks import is_cdem_script
    sess = ctx.session
    problems = []
    if script:
        script = os.path.basename(script)
        p = sess.path(script)
        if not os.path.isfile(p):
            return "拒绝交付：脚本文件不存在。"
        content = open(p, encoding="utf-8").read()
        if is_cdem_script(content):   # 1.2：普通 Python 脚本不走 CDEM 试跑和交付检查
            if sess.passed.get(script) != content_hash(content):
                problems.append("这个脚本的当前内容还没有试跑通过（改过之后要重新 run_script）。")
            problems += sess.gate(content)
            if ctx.profile.finish_assumptions and not str(assumptions).strip():   # 1.4（只在产品配置档）
                problems.append("缺少假设参数清单：在 assumptions 里列出你自己假设的参数（名称、取值、理由）；用户全给了就写“无”。")
    elif ctx.state.get("handback"):
        # 限额用完、用户选了"停下"：如实说明进展，交还给用户，不算失败也不算交付
        sess.finished = {"answer": answer, "script": "", "kind": "handback"}
        return "已交还给用户。"
    elif ctx.state.get("report_written") and (not sess.started_script_work() or sess.passed):
        # 写脚本的任务不能用一份报告顶替脚本：开始写脚本但还没有任何脚本通过时，不走这里
        # 这一轮的任务是写报告或分析结果（阶段 F），交付的是报告文件
        sess.finished = {"answer": answer, "script": "", "kind": "report", "report": ctx.state["report_written"]}
        return "交付通过。"
    elif sess.started_script_work():
        # 已经开始写脚本却不交脚本：第一次拒绝；第二次接受，但记为"没做成"，不算交付
        if not sess.gave_up_warned:
            sess.gave_up_warned = True
            return ("拒绝交付：这是写脚本的任务，你已经提交了计划或写了脚本，finish 必须带上试跑通过的脚本。"
                    "如果确实做不到，再调用一次 finish，在 answer 里如实说明卡在哪里。")
        sess.finished = {"answer": answer, "script": "", "kind": "failed"}
        return "已记录：没有交付脚本。"
    if problems:
        return "拒绝交付：\n- " + "\n- ".join(problems)
    sess.finished = {"answer": answer, "script": script, "kind": "script" if script else "answer",
                     "report": ctx.state.get("report_written", ""), "assumptions": str(assumptions).strip()}
    return "交付通过。"
