"""读结果、画图、检查结果的工具（阶段 F）。读写都只在任务目录里；图片存到任务目录的 figures/，并发"展示文件"事件给界面。
具体读取逻辑在 cdem_agent/results.py。"""
import os

from .. import results as R
from .registry import tool

S = {"type": "string"}
I = {"type": "integer"}
WHERE = {"type": "string", "description": "结果目录（任务目录里的相对路径，如 Result、_trial/run_02）。不填用最新的一个"}


def _available(profile):
    return "results" in profile.extra_tools


def _dir(ctx, where):
    try:
        d = R.resolve_dir(ctx.session.dir, where)
    except ValueError as e:
        return None, f"拒绝：{e}。"
    if not d:
        return None, "没有找到结果目录（任务目录里没有 Result/，也没有试跑结果）。"
    return d, ""


def _rel(ctx, p):
    return os.path.relpath(p, ctx.session.dir).replace("\\", "/")


def _vtk(ctx, d, step, kind):
    vf = R.vtk_files(d)
    if kind not in vf:
        return None, f"没有 {kind} 的 vtk 结果。有的类型：{', '.join(vf) or '无'}"
    lst = vf[kind]
    if not step:
        return os.path.join(d, lst[-1][1]), ""
    for s, f in lst:
        if s == int(step):
            return os.path.join(d, f), ""
    return None, f"没有第 {step} 步的结果。有的步号：{', '.join(str(s) for s, _ in lst)}"


@tool("list_results", "列出任务目录里的求解结果：有哪些结果目录（Result/、试跑的 _trial/run_NN/Result/），每个目录里有哪些监测文件和哪些步号的 vtk 结果。"
      "注意：试跑结果是程序缩短求解后的，只能看趋势和是否正常，不代表完整计算的结果。",
      {}, [], available=_available)
def list_results(ctx):
    ds = R.result_dirs(ctx.session.dir)
    if not ds:
        return "没有找到结果目录。"
    lines = []
    for d in ds:
        rel = _rel(ctx, d)
        lines.append(f"## {rel}" + ("（试跑，求解已缩短）" if rel.startswith("_trial") else ""))
        for f in R.MONITOR_FILES + (R.UNBAL_FILE,):
            if os.path.isfile(os.path.join(d, f)):
                lines.append(f"- {f}")
        for kind, lst in R.vtk_files(d).items():
            steps = [s for s, _ in lst]
            show = steps if len(steps) <= 12 else steps[:5] + ["…"] + steps[-5:]
            lines.append(f"- vtk {kind}：{len(steps)} 个，步号 {', '.join(map(str, show))}")
    return "\n".join(lines)


@tool("read_monitor", "读监测文件，返回每个监测量的位置、初值、终值、最小最大值及出现时间。file 填 MonitorInfo.dat（默认）、MonitorRegionInfo.dat 或 UnbalRatio.dat；"
      "columns 只看其中几列（序号从 1 起）；rows 填数字时再均匀抽这么多行原始数据。",
      {"file": S, "columns": {"type": "array", "items": I}, "rows": I, "where": WHERE}, [], available=_available)
def read_monitor(ctx, file="MonitorInfo.dat", columns=None, rows=0, where=""):
    d, err = _dir(ctx, where)
    if err:
        return err
    p = os.path.join(d, os.path.basename(file or "MonitorInfo.dat"))
    if not os.path.isfile(p):
        return f"{_rel(ctx, d)} 里没有 {file}。"
    if os.path.basename(p) == R.UNBAL_FILE:
        return R.unbalance_summary(p)
    return R.monitor_summary(p, columns, int(rows or 0))


@tool("read_field", "读某一步 vtk 结果里的场量：不填 names 时列出节点数、单元数、模型范围和可读的量；填 names（如 [\"Displacement\", \"Stress\", \"State\"]）"
      "返回各量（矢量的大小和分量、张量的分量）的最小值、最大值及所在位置和平均值。step 不填取最后一步；kind 是 blkdyn（块体，默认）或 bar（杆件）等；comp 只看一个分量（x、y、mag、xx、yy、xy…）。",
      {"step": I, "kind": S, "names": {"type": "array", "items": S}, "comp": S, "where": WHERE}, [], available=_available)
def read_field(ctx, step=0, kind="blkdyn", names=None, comp="", where=""):
    d, err = _dir(ctx, where)
    if err:
        return err
    p, err = _vtk(ctx, d, step, kind or "blkdyn")
    if err:
        return err
    if not names:
        return R.vtk_overview(p)
    return R.field_summary(p, list(names), comp or "")


@tool("plot_result", "画图并存到任务目录的 figures/，界面会把图展示给用户。what：monitor（监测曲线，columns 选列，x 填 time 或 step）、unbalance（不平衡率曲线）、"
      "field（二维云图，需要 name，如 Stress、Displacement、State，可选 comp、step、kind、deform 变形放大倍数）。三维结果画不了云图。",
      {"what": S, "columns": {"type": "array", "items": I}, "x": S, "name": S, "comp": S, "step": I, "kind": S,
       "deform": {"type": "number"}, "file": S, "where": WHERE}, ["what"], risk="write_local", available=_available)
def plot_result(ctx, what, columns=None, x="time", name="", comp="", step=0, kind="blkdyn", deform=0.0, file="", where=""):
    d, err = _dir(ctx, where)
    if err:
        return err
    fig_dir = os.path.join(ctx.session.dir, "figures")
    os.makedirs(fig_dir, exist_ok=True)
    try:
        if what == "monitor":
            p = os.path.join(d, os.path.basename(file or "MonitorInfo.dat"))
            m = R.read_monitor(p)
            cols = list(columns or range(1, len(m["columns"]) + 1))[:8]
            if not cols:
                return "这个监测文件里没有监测量。"
            out = os.path.join(fig_dir, f"monitor_{'_'.join(map(str, cols))}.png")
            R.plot_monitor(p, cols, out, x=x or "time")
        elif what == "unbalance":
            out = os.path.join(fig_dir, "unbalance.png")
            R.plot_unbalance(os.path.join(d, R.UNBAL_FILE), out)
        elif what == "field":
            if not name:
                return "画云图要填 name（用 read_field 看有哪些量）。"
            p, err = _vtk(ctx, d, step, kind or "blkdyn")
            if err:
                return err
            s = R._VTK.match(os.path.basename(p)).group(2)
            out = os.path.join(fig_dir, f"{kind}_{name}{'_' + comp if comp else ''}_{s}.png")
            R.plot_field(p, name, comp or "", out, float(deform or 0))
        else:
            return "what 只能是 monitor、unbalance、field。"
    except (KeyError, ValueError, OSError) as e:
        return f"画图失败：{e}"
    rel = _rel(ctx, out)
    ctx.session.agent_files.add(rel)
    ctx.emit({"type": "show_file", "path": out, "kind": "image"})
    return f"图已存到 {rel}（已展示给用户）。写报告时用 ![说明]({rel}) 引用。"


TEMPLATE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "templates", "report.md")


@tool("report_template", "要写计算报告时调用：返回报告模板，以及程序已知的事实（建模计划、脚本名、已画的图、结果目录）。"
      "按模板把各节写完整，用 write_file 存成 .md 文件；数值以 read_monitor / read_field 读到的为准，不要编造。",
      {}, [], available=_available)
def report_template(ctx):
    s = ctx.session
    facts = []
    if s.plan:
        facts.append("建模计划：\n" + "\n".join(f"- {k}：{v}" for k, v in s.plan.items() if str(v).strip()))
    scripts = sorted(f for f in os.listdir(s.dir) if f.endswith(".py"))
    if scripts:
        facts.append("任务目录里的脚本：" + "、".join(scripts) + (f"（试跑通过：{'、'.join(s.passed)}）" if s.passed else ""))
    figs = os.path.join(s.dir, "figures")
    if os.path.isdir(figs):
        facts.append("已画的图：" + "、".join(f"figures/{f}" for f in sorted(os.listdir(figs))))
    ds = R.result_dirs(s.dir)
    if ds:
        facts.append("结果目录：" + "、".join(_rel(ctx, d) + ("（试跑，求解已缩短）" if _rel(ctx, d).startswith("_trial") else "")
                                          for d in ds))
    return (open(TEMPLATE, encoding="utf-8").read() + "\n\n---\n程序已知的事实：\n" + ("\n\n".join(facts) or "（无）"))


@tool("check_results", "对结果做确定性的合理性检查：监测值和场量有没有 NaN/Inf 或大到发散、监测量是否全程为 0、最大位移相对模型尺寸是否过大、不平衡率终值。"
      "只是初筛，结论要结合工况判断。",
      {"where": WHERE}, [], available=_available)
def check_results(ctx, where=""):
    d, err = _dir(ctx, where)
    if err:
        return err
    items = R.check(d)
    return f"{_rel(ctx, d)} 的检查结果：\n" + "\n".join(f"- 【{lv}】{msg}" for lv, msg in items)
