# 浅埋爆炸仿真报告：固定后处理脚本
# 用法：python shallow_blast_report.py <算例目录> [--times 10 20 30] [--deform-times 0.3 1 2 5 10 20 30]
#       [--out 图片目录] [--charge-group 2] [--boundary 无反射边界] [--log 日志]
# 读取 <算例目录>/Result/ 下的 MonitorInfo.dat（只用 gv_spring_crack_ratio，报告中称"模型毁伤程度"）、
# paraview_blkdyn_<步号>.vtk，以及 <算例目录>/运行日志/ 下最新的 .out.log，
# 生成报告用的图，并在屏幕打印报告用的 Markdown 表格和日志节选。只读结果文件，不改动、不删除。
# 时刻都用 ms 指定，取最接近的结果帧；不指定时 --times 只取末帧，--deform-times 取总时长的 1.5%、5%、10%、25%、50%、100%。
# 漏斗半径、深度、抛掷高度等指标只在 --times 的各个时刻计算，不取全程最大值。
# 适用范围：二维块体模型（z 坐标全为 0），装药单独成组。三维模型用 shallow_blast_report_3d.py。

import argparse
import glob
import os
import re
import sys

import numpy as np
import pyvista as pv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

SOIL_COLOR = (0.80, 0.75, 0.60, 1.0)     # 土体 / 岩体
CHARGE_COLOR = (0.85, 0.20, 0.20, 1.0)   # 装药
EJECT_COLOR = (0.90, 0.45, 0.10, 1.0)    # 抛出地面的单元


# ---------- 读取 ----------

def read_monitor(path):
    """读 MonitorInfo.dat：前 3 行是表头，第 2 行是字段名。返回 (数据, {字段名: 列号})"""
    with open(path, encoding="gb18030") as f:
        lines = f.read().splitlines()
    names = [s.strip() for s in lines[1].split("\t")]
    data = np.loadtxt(lines[3:], ndmin=2)
    cols = {n: i for i, n in enumerate(names) if n}
    return data, cols


def cell_polys(m):
    """把单元拆成顶点编号。全三角形或全四边形时返回二维数组，混合单元时返回列表"""
    ct = np.asarray(m.celltypes)
    c = np.asarray(m.cells)
    if np.all(ct == 5):
        return c.reshape(-1, 4)[:, 1:]
    if np.all(ct == 9):
        return c.reshape(-1, 5)[:, 1:]
    out, i = [], 0
    while i < len(c):
        n = c[i]
        out.append(c[i + 1:i + 1 + n])
        i += n + 1
    return out


def poly_xy(P, conn):
    """按单元取出顶点的 xy 坐标，返回列表（每个元素 k×2）"""
    if isinstance(conn, np.ndarray):
        return list(P[conn][:, :, :2])
    return [P[c][:, :2] for c in conn]


def area_centroid(polys):
    """鞋带公式算面积；形心取顶点平均"""
    A = np.empty(len(polys))
    C = np.empty((len(polys), 2))
    for k, q in enumerate(polys):
        x, y = q[:, 0], q[:, 1]
        A[k] = 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
        C[k] = q.mean(0)
    return A, C


def load_frame(path, charge_group):
    """读一帧 vtk。POINTS 是变形后坐标，初始坐标 = POINTS - Displacement"""
    m = pv.read(path)
    D = np.asarray(m.point_data["Displacement"])
    P = np.asarray(m.points)
    P0 = P - D
    conn = cell_polys(m)
    grp = np.asarray(m.cell_data["Group"])
    polys = poly_xy(P, conn)
    polys0 = poly_xy(P0, conn)
    A0, C0 = area_centroid(polys0)
    _, C = area_centroid(polys)
    dmag = np.linalg.norm(D, axis=1)
    soil = grp != charge_group
    if isinstance(conn, np.ndarray):
        dcell = dmag[conn].mean(1)
        soil_nodes = np.unique(conn[soil])
    else:
        dcell = np.array([dmag[c].mean() for c in conn])
        soil_nodes = np.unique(np.concatenate([conn[k] for k in np.nonzero(soil)[0]]))
    ylow = np.array([q[:, 1].min() for q in polys])
    return dict(P=P, P0=P0, D=D, V=np.asarray(m.point_data["Velocity"]), conn=conn,
                grp=grp, soil=soil, soil_nodes=soil_nodes, polys=polys, polys0=polys0,
                A0=A0, C0=C0, C=C, dcell=dcell, ylow=ylow)

def read_log(path):
    """读求解日志（GB18030）。返回全部行"""
    with open(path, encoding="gb18030", errors="replace") as f:
        return f.read().splitlines()


STEP_RE = re.compile(r"时步\s*=\s*(\d+)\s+时间\s*=\s*([-+0-9.eE]+)")


def log_info(path):
    """从日志取模型规模、求解耗时和结束标志；没有日志时返回空字典"""
    if not path:
        return {}
    lines = read_log(path)
    info = {}
    for ln in lines:
        m = re.search(r"版本:\s*(\S+)", ln)
        if m:
            info["求解器版本"] = f"CDEM {m.group(1)}（Python 绑定）"
        m = re.search(r"并行线程数设置为(\d+)个", ln)
        if m:
            info["并行线程数"] = m.group(1)
        m = re.search(r"求解耗时为\s*([-+0-9.eE]+)\s*秒", ln)
        if m:
            info["求解耗时"] = f"{float(m.group(1)):.0f} s"
    info["结束状态"] = "正常结束（Solution Finished）" if any("Solution Finished" in l for l in lines) else "未见结束标志"
    return info


def log_excerpt(path, t_end, n_each=3, at=None):
    """在起始和 at 各时刻（s）附近各取 n_each 行步进记录，前后加上模型规模和结束行。
    at 为空时取 25%、50%、75%、100% 物理时长"""
    lines = read_log(path)
    head = [l for l in lines if l.startswith("本模型含有总节点") or l.startswith("begin dynamic")]
    rows = [(i, float(m.group(2))) for i, l in enumerate(lines) if (m := STEP_RE.search(l))]
    if not rows:
        return "\n".join(head)
    out, used = list(head), set()
    targets = [0.0] + (list(at) if at else [fr * t_end for fr in (0.25, 0.5, 0.75, 1.0)])
    for tq in targets:
        k = min(range(len(rows)), key=lambda j: abs(rows[j][1] - tq))
        k = min(max(k - n_each // 2, 0), len(rows) - n_each) if tq > 0 else 0
        idx = [rows[j][0] for j in range(max(k, 0), max(k, 0) + n_each) if rows[j][0] not in used]
        if idx:
            if len(out) > len(head):
                out.append("……")
            out += [lines[i].rstrip() for i in idx]
            used.update(idx)
    out += [l.strip() for l in lines if "求解耗时" in l or "Solution Finished" in l]
    return "\n".join(out)


# ---------- 指标 ----------

def ejection(f, ys):
    """抛出地面判据：土体单元的最低点也高于原地表 ys，即整块单元离开地面。
    只用形心判断时，地表那层单元整体鼓起十几厘米就会被算进去，漏斗半径会被放大到接近模型宽度。
    返回 抛出单元掩码（对 f 中全部单元）"""
    return f["soil"] & (f["ylow"] > ys)


def weighted_quantile(x, w, q):
    """按权重 w 取 x 的 q 分位数"""
    o = np.argsort(x)
    c = np.cumsum(w[o]) / w.sum()
    return float(x[o][min(np.searchsorted(c, q), len(x) - 1)])


def crater_metrics(f, ys, total_soil_area, tol, q=0.05):
    """按抛出单元算漏斗指标。半径、深度基于抛出单元的初始位置。
    漏斗半径取抛出土体初始形心按面积加权的 q ~ 1-q 分位范围的一半：
    直接取最小、最大值时，模型两端地表个别被掀起几十厘米的薄层单元会把半径拉到接近模型宽度。
    抛掷高度取原地表节点的最大抬升：原地表是抛掷体的上表面，不受个别高速小碎块影响；
    个别碎块的最高点另记为 frag_h"""
    ej = ejection(f, ys)
    soil_top = f["P"][f["soil_nodes"], 1].max()
    sn = surface_nodes(f, ys, tol)
    res = dict(n_ej=int(ej.sum()), area_ej=float(f["A0"][ej].sum()),
               frac=float(f["A0"][ej].sum() / total_soil_area),
               throw_h=float(f["P"][sn, 1].max() - ys), frag_h=float(soil_top - ys))
    if ej.any():
        x0, y0, A = f["C0"][ej, 0], f["C0"][ej, 1], f["A0"][ej]
        xl, xr = weighted_quantile(x0, A, q), weighted_quantile(x0, A, 1 - q)
        res.update(x_left=xl, x_right=xr, x_min=float(x0.min()), x_max=float(x0.max()),
                   r=(xr - xl) / 2, depth=float(ys - y0.min()))
    return res


def surface_nodes(f, ys, tol):
    """原地表节点：初始 y 与 ys 相差不超过 tol"""
    return np.abs(f["P0"][:, 1] - ys) < tol


def first_reach(t, y, p):
    """y 首次达到最大值 p 倍的时刻"""
    if y.max() <= 0:
        return None
    return float(t[np.argmax(y >= p * y.max())])


def fmt(v, nd=3):
    if v is None:
        return "—"
    return f"{v:.{nd}g}"


# ---------- 画图 ----------

def draw_cells(ax, polys, colors=None, values=None, cmap="viridis", clim=None, lw=0.0, ec="none"):
    pc = PolyCollection(polys, edgecolors=ec, linewidths=lw)
    if values is not None:
        pc.set_array(values)
        pc.set_cmap(cmap)
        if clim:
            pc.set_clim(*clim)
    else:
        pc.set_facecolors(colors)
    ax.add_collection(pc)
    return pc


def fig_model(f, geo, boundary, path):
    xmin, xmax, ymin, ys = geo["xmin"], geo["xmax"], geo["ymin"], geo["ys"]
    xc, yc, W, Rc = geo["xc"], geo["yc"], geo["W"], geo["Rc"]
    Lx, Ly = xmax - xmin, ys - ymin
    fig, ax = plt.subplots(figsize=(8, 8 * (Ly + 0.3 * Ly) / (Lx + 0.32 * Lx)))
    colors = [CHARGE_COLOR if not s else SOIL_COLOR for s in f["soil"]]
    draw_cells(ax, f["polys0"], colors=colors, lw=0.15, ec="0.4")
    ax.annotate(f"炸药 R≈{Rc:.2g} m\n中心 ({xc:.2f}, {yc:.2f})", xy=(xc, yc),
                xytext=(xc + 0.16 * Lx, yc - 0.2 * Ly), arrowprops=dict(arrowstyle="->"))
    xa = xc - 0.08 * Lx
    ax.annotate("", xy=(xa, ys), xytext=(xa, yc), arrowprops=dict(arrowstyle="<->"))
    ax.text(xa - 0.01 * Lx, (ys + yc) / 2, f"埋深 {W:.2g} m", ha="right", va="center")
    ax.text((xmin + xmax) / 2, ys + 0.03 * Ly, "自由地表", ha="center", va="bottom")
    ax.text(xmin - 0.08 * Lx, (ys + ymin) / 2, boundary.replace("边界", "\n边界"), ha="center", va="center")
    ax.text(xmax + 0.08 * Lx, (ys + ymin) / 2, boundary.replace("边界", "\n边界"), ha="center", va="center")
    ax.text((xmin + xmax) / 2, ymin - 0.05 * Ly, "底部" + boundary, ha="center", va="top")
    ax.set_xlim(xmin - 0.16 * Lx, xmax + 0.16 * Lx)
    ax.set_ylim(ymin - 0.13 * Ly, ys + 0.13 * Ly)
    ax.set_aspect("equal")
    ax.set(xlabel="x (m)", ylabel="y (m)")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_damage(t, dmg, path):
    """模型毁伤程度时程：已完全断开的接触面占全部接触面的比例"""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(t, dmg * 100, color="C3")
    ax.set(xlabel="时间 (ms)", ylabel="模型毁伤程度 (%)", xlim=(0, t[-1]), ylim=(0, None))
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)

def nice_ceil(v):
    """向上取整到 1、1.5、2、3、5 × 10^k，用作色标上限"""
    if v <= 0:
        return 1.0
    e = 10 ** np.floor(np.log10(v))
    for k in (1, 1.5, 2, 3, 5, 10):
        if v <= k * e:
            return k * e
    return 10 * e


def fig_deform(frames, geo, vmax, path):
    """变形组图：不超过 6 个时刻排成 2×3，7~8 个排成 2×4"""
    nc = 3 if len(frames) <= 6 else 4
    fig, axs = plt.subplots(2, nc, figsize=(4.4 * nc, 6.8))
    xmin, xmax, ymin = geo["xmin"], geo["xmax"], geo["ymin"]
    ytop = max(f["P"][f["soil_nodes"], 1].max() for _, _, f in frames)
    pc = None
    for ax, (step, tms, f) in zip(axs.flat, frames):
        # 只画土体：装药单元起爆后被爆生气体拉伸成大三角形，画出来会盖住破坏区
        soil = np.nonzero(f["soil"])[0]
        pc = draw_cells(ax, [f["polys"][k] for k in soil], values=f["dcell"][soil], clim=(0, vmax))
        ax.set_xlim(xmin, xmax)
        ax.set_ylim(ymin, ytop + 0.03 * (ytop - ymin))
        ax.set_aspect("equal")
        ax.set_title(f"t = {tms:.3g} ms")
    for ax in list(axs.flat)[len(frames):]:
        ax.axis("off")
    fig.colorbar(pc, ax=axs, label=f"位移大小 (m)，超过 {vmax:g} m 显示为黄色", shrink=0.8)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig_surface(frames, geo, tol, path):
    fig, ax = plt.subplots(figsize=(9, 4))
    for step, tms, f in frames:
        s = surface_nodes(f, geo["ys"], tol)
        ax.plot(f["P"][s, 0], f["P"][s, 1], ".", ms=2.5, label=f"t = {tms:.3g} ms")
    ax.axhline(geo["ys"], color="k", lw=0.8, ls="--", label="原地表")
    ax.set(xlabel="x (m)", ylabel="地表节点高程 y (m)", xlim=(geo["xmin"], geo["xmax"]))
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8, ncol=3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_eject_curve(tt, frac, hh, path, marks=()):
    """marks：统计时刻 [(t, 占比, 高度)]，在曲线上加竖线和数值标注"""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    l1 = ax.plot(tt, np.asarray(frac) * 100, "-o", ms=3, color="C1", label="抛出土体体积占比")
    ax.set(xlabel="时间 (ms)", ylabel="抛出土体体积占比 (%)", xlim=(0, tt[-1]))
    ax2 = ax.twinx()
    l2 = ax2.plot(tt, hh, "-s", ms=3, color="C0", label="抛掷高度")
    ax2.set_ylabel("抛掷高度 (m)")
    for tm, fr, h in marks:
        ax.axvline(tm, color="0.5", lw=0.8, ls=":")
        ax.annotate(f"{fr * 100:.3g}%", (tm, fr * 100), xytext=(-4, 6), textcoords="offset points",
                    ha="right", fontsize=8, color="C1")
        ax2.annotate(f"{h:.3g} m", (tm, h), xytext=(-4, -12), textcoords="offset points",
                     ha="right", fontsize=8, color="C0")
    ax.grid(alpha=0.3)
    ax.legend(l1 + l2, [l.get_label() for l in l1 + l2], fontsize=9, loc="upper left")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_eject_map(items, geo, path):
    """items：统计时刻 [(t, 帧, 指标)]，每个时刻一行：左为抛出岩土体在初始模型中的位置，右为该时刻的位置"""
    xmin, xmax, ymin, ys = geo["xmin"], geo["xmax"], geo["ymin"], geo["ys"]
    ytop = max(f["P"][:, 1].max() for _, f, _ in items)
    fig, axs = plt.subplots(len(items), 2, figsize=(13, 4.8 * len(items)), squeeze=False)
    for i, (tms, f, met) in enumerate(items):
        ej = ejection(f, ys)
        colors = [CHARGE_COLOR if not s else (EJECT_COLOR if e else SOIL_COLOR) for s, e in zip(f["soil"], ej)]
        a0, a1 = axs[i]
        lab = "abcdefghijklmnopqrstuvwxyz"
        draw_cells(a0, f["polys0"], colors=colors, lw=0.1, ec="0.5")
        a0.set_title(f"({lab[2 * i]}) t = {tms:.3g} ms 被抛出岩土体在初始模型中的位置")
        a0.set_ylim(ymin, ys + 0.05 * (ys - ymin))
        if "r" in met:
            a0.plot([met["x_left"], met["x_right"]], [ys, ys], "k-", lw=2)
            a0.annotate("", xy=(geo["xc"], ys), xytext=(geo["xc"], ys - met["depth"]),
                        arrowprops=dict(arrowstyle="<->"))
            a0.text(geo["xc"] + 0.02 * (xmax - xmin), ys - met["depth"] / 2,
                    f"半径 {met['r']:.3g} m\n深度 {met['depth']:.3g} m", va="center")
        # 当前位置只画岩土体：起爆后的炸药单元被拉伸变形，画出来会盖住空腔
        soil = np.nonzero(f["soil"])[0]
        draw_cells(a1, [f["polys"][k] for k in soil], colors=[colors[k] for k in soil], lw=0.1, ec="0.5")
        a1.axhline(ys, color="k", lw=0.8, ls="--")
        a1.set_title(f"({lab[2 * i + 1]}) t = {tms:.3g} ms 时刻，橙色为整块离开原地表的岩土体")
        a1.set_ylim(ymin, ytop + 0.03 * (ytop - ymin))
    for ax in axs.flat:
        ax.set_xlim(xmin, xmax)
        ax.set_aspect("equal")
        ax.set(xlabel="x (m)", ylabel="y (m)")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)

# ---------- 主流程 ----------

def main():
    ap = argparse.ArgumentParser(description="浅埋爆炸仿真报告后处理")
    ap.add_argument("case", help="算例目录（含 Result/）")
    ap.add_argument("--out", default=None, help="图片输出目录，默认 <算例目录>/fig")
    ap.add_argument("--charge-group", type=int, default=2, help="装药组号，默认 2")
    ap.add_argument("--boundary", default="无反射边界", help="左、右、底边界名称，只用于模型图标注")
    ap.add_argument("--max-frames", type=int, default=40, help="抛出量时程最多读取的帧数")
    ap.add_argument("--times", type=float, nargs="+", default=None,
                    help="统计漏斗指标的时刻（ms），如 10 20 30；默认只取末帧")
    ap.add_argument("--deform-times", type=float, nargs="+", default=None,
                    help="变形组图的时刻（ms），6 或 8 个；默认取总时长的 1.5%%、5%%、10%%、25%%、50%%、100%%")
    ap.add_argument("--log", default=None, help="求解日志 .out.log，默认取 <算例目录>/运行日志/ 下最新一个")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    if a.log is None:
        logs = sorted(glob.glob(os.path.join(a.case, "运行日志", "*.out.log")), key=os.path.getmtime)
        a.log = logs[-1] if logs else None
    R = os.path.join(a.case, "Result")
    out = a.out or os.path.join(a.case, "fig")
    os.makedirs(out, exist_ok=True)

    # 监测数据：只用模型毁伤程度（gv_spring_crack_ratio，已完全断开的接触面占比）
    M, cols = read_monitor(os.path.join(R, "MonitorInfo.dat"))
    t = M[:, 1] * 1e3
    if "gv_spring_crack_ratio" not in cols:
        sys.exit("MonitorInfo.dat 中没有 gv_spring_crack_ratio，检查脚本是否监测了它")
    dmg = M[:, cols["gv_spring_crack_ratio"]]
    step_of = lambda s: float(np.interp(s, M[:, 0], t))

    # 帧列表：按步号排序，物理时间相同的只留一帧
    files = glob.glob(os.path.join(R, "paraview_blkdyn_*.vtk"))
    steps = sorted(int(re.findall(r"_(\d+)\.vtk$", p)[0]) for p in files)
    frames, seen = [], set()
    for s in steps:
        tm = round(step_of(s), 9)
        if tm not in seen:
            seen.add(tm)
            frames.append((s, tm))
    vtk = lambda s: os.path.join(R, f"paraview_blkdyn_{s}.vtk")
    if not frames:
        sys.exit("Result/ 中没有 paraview_blkdyn_*.vtk，检查脚本是否打开 Paraview_Out")

    # 几何：由第一帧初始坐标得到
    f0 = load_frame(vtk(frames[0][0]), a.charge_group)
    if np.ptp(f0["P0"][:, 2]) > 1e-9:
        sys.exit("这是三维模型，用 shallow_blast_report_3d.py")
    if f0["soil"].all():
        sys.exit(f"第一帧中找不到装药组 {a.charge_group}，用 --charge-group 指定")
    Ps = f0["P0"][f0["soil_nodes"]]
    ch = ~f0["soil"]
    xc, yc = (f0["C0"][ch] * f0["A0"][ch, None]).sum(0) / f0["A0"][ch].sum()
    geo = dict(xmin=Ps[:, 0].min(), xmax=Ps[:, 0].max(), ymin=Ps[:, 1].min(), ys=Ps[:, 1].max(),
               xc=xc, yc=yc, Rc=np.sqrt(f0["A0"][ch].sum() / np.pi))
    geo["W"] = geo["ys"] - yc
    tol = 1e-4 * (geo["ys"] - geo["ymin"])
    total_soil = f0["A0"][f0["soil"]].sum()

    # 抛出量时程：均匀抽取不超过 max-frames 帧，并保证含末帧
    idx = np.unique(np.linspace(0, len(frames) - 1, min(a.max_frames, len(frames))).astype(int))
    hist = []
    for i in idx:
        s, tm = frames[i]
        f = load_frame(vtk(s), a.charge_group)
        hist.append((s, tm, crater_metrics(f, geo["ys"], total_soil, tol), f))
    # 按时刻（ms）取最接近的结果帧，同一帧只取一次
    pick = lambda tq: min(frames, key=lambda x: abs(x[1] - tq))
    def pick_frames(tqs):
        sel_ = []
        for tq in tqs:
            s, tm = pick(tq)
            if s not in [x[0] for x in sel_]:
                sel_.append((s, tm, load_frame(vtk(s), a.charge_group)))
        return sel_

    # 统计时刻：漏斗指标只在这些时刻计算，报告主要结果取最后一个
    key = pick_frames(a.times if a.times else [frames[-1][1]])
    key = [(s, tm, f, crater_metrics(f, geo["ys"], total_soil, tol)) for s, tm, f in key]
    s_end, t_end, f_end, met = key[-1]

    # 组图帧：默认总时长的 1.5%、5%、10%、25%、50%、100%
    T = frames[-1][1]
    sel = pick_frames(a.deform_times if a.deform_times else [fr * T for fr in (0.015, 0.05, 0.1, 0.25, 0.5, 1.0)])
    # 地表高程图：指定了统计时刻就画这些时刻，否则画组图中 4% 总时长以后的时刻
    surf = [(s, tm, f) for s, tm, f, _ in key] if a.times else [x for x in sel if x[1] >= 0.04 * T]

    # 出图
    fig_model(f0, geo, a.boundary, os.path.join(out, "fig1_model.png"))
    fig_damage(t, dmg, os.path.join(out, "fig2_damage.png"))
    fig_deform(sel, geo, nice_ceil(0.5 * f_end["dcell"][f_end["soil"]].max()), os.path.join(out, "fig3_deform.png"))
    fig_surface(surf, geo, tol, os.path.join(out, "fig4_surface.png"))
    fig_eject_map([(tm, f, m_) for _, tm, f, m_ in key], geo, os.path.join(out, "fig5_eject_map.png"))
    fig_eject_curve([h[1] for h in hist], [h[2]["frac"] for h in hist],
                    [h[2]["throw_h"] for h in hist], os.path.join(out, "fig6_eject_curve.png"),
                    marks=[(tm, m_["frac"], m_["throw_h"]) for _, tm, _, m_ in key])

    # ---------- 打印报告用表格，同时写入 <图片目录>/tables.md ----------
    class Tee:
        def __init__(self, *fs):
            self.fs = fs
        def write(self, s):
            for f_ in self.fs:
                f_.write(s)
        def flush(self):
            for f_ in self.fs:
                f_.flush()
    tf = open(os.path.join(out, "tables.md"), "w", encoding="utf-8")
    sys.stdout = Tee(sys.__stdout__, tf)
    sn = surface_nodes(f_end, geo["ys"], tol)
    dy_max = f_end["D"][sn, 1].max()
    v_max = max(np.linalg.norm(h[3]["V"][surface_nodes(h[3], geo["ys"], tol)], axis=1).max() for h in hist)
    n = met["r"] / geo["W"] if "r" in met else None
    if n is None:
        kind = "未形成抛掷漏斗"
    elif n > 1.05:
        kind = "加强抛掷漏斗"
    elif n >= 0.95:
        kind = "标准抛掷漏斗"
    elif n > 0.75:
        kind = "减弱抛掷漏斗"
    else:
        kind = "松动爆破"
    pct = lambda v: "—" if v is None else f"{v * 100:.3g}%"

    print("\n## 表：计算信息\n")
    print("| 项目 | 数值 |\n| --- | --- |")
    print(f"| 单元数（岩体 / 装药） | {len(f0['grp'])}（{int(f0['soil'].sum())} / {int(ch.sum())}） |")
    print(f"| 节点数（切割接触面后） | {len(f0['P'])} |")
    print(f"| 计算时步 | {M[-1, 1] / M[-1, 0]:.3g} s |")
    print(f"| 总步数 / 物理时长 | {int(M[-1, 0])} / {t[-1]:.3g} ms |")
    print(f"| 结果帧数 | {len(frames)} |")
    for k, v in log_info(a.log).items():
        print(f"| {k} | {v} |")

    print("\n## 表：主要结果\n")
    print("| 指标 | 数值 |\n| --- | --- |")
    if "r" in met:
        print(f"| 漏斗半径 | {met['r']:.3g} m |")
        print(f"| 漏斗深度 | {met['depth']:.3g} m |")
    else:
        print("| 漏斗半径 / 深度 | 未形成抛掷漏斗 |")
    print(f"| 漏斗作用指数 n（漏斗半径 / 埋深） | {fmt(n)}，{kind} |")
    print(f"| 抛掷高度 | {met['throw_h']:.3g} m |")
    print(f"| 抛出土体体积占比 | {met['frac'] * 100:.3g}%（{met['area_ej']:.3g} m²，单位厚度） |")
    print(f"| 模型毁伤程度（峰值 / 终值） | {pct(dmg.max())}（{t[np.argmax(dmg)]:.3g} ms）/ {pct(dmg[-1])} |")
    print(f"| 地表节点最大速度 | {v_max:.3g} m/s |")
    print(f"\n（辅助：漏斗半径取抛出土体初始形心按面积 5%~95% 的 x 范围 {met.get('x_left', float('nan')):.3g} ~ {met.get('x_right', float('nan')):.3g} m 的一半，"
          f"全部抛出单元的 x 范围为 {met.get('x_min', float('nan')):.3g} ~ {met.get('x_max', float('nan')):.3g} m；"
          f"土体总面积 {total_soil:.3g} m²；埋深 {geo['W']:.3g} m；末帧原地表最大竖向位移 {dy_max:.3g} m；"
          f"抛掷高度取原地表节点的最大抬升，即抛掷体上表面的高度；个别碎块最高点 {met['frag_h']:.3g} m）")

    print("\n## 表：各统计时刻漏斗指标\n")
    print("| 时刻 | 漏斗半径 | 漏斗深度 | 漏斗作用指数 n | 抛掷高度 | 抛出土体体积占比 | 模型毁伤程度 |\n"
          "| --- | --- | --- | --- | --- | --- | --- |")
    for s, tm, f, m_ in key:
        k = min(np.searchsorted(t, tm - 1e-9), len(t) - 1)
        if "r" in m_:
            rr, dd, nn = f"{m_['r']:.3g} m", f"{m_['depth']:.3g} m", f"{m_['r'] / geo['W']:.3g}"
        else:
            rr = dd = nn = "未形成"
        print(f"| {tm:.3g} ms | {rr} | {dd} | {nn} | {m_['throw_h']:.3g} m | {m_['frac'] * 100:.3g}% | {pct(dmg[k])} |")

    print("\n## 表：模型毁伤程度特征值\n")
    print("| 开始出现 | 达到峰值 50% | 达到峰值 90% | 峰值（时刻） | 终值 |\n| --- | --- | --- | --- | --- |")
    t0 = t[np.argmax(dmg > 0)] if (dmg > 0).any() else None
    print(f"| {fmt(t0)} ms | {fmt(first_reach(t, dmg, 0.5))} ms | {fmt(first_reach(t, dmg, 0.9))} ms | "
          f"{pct(dmg.max())}（{t[np.argmax(dmg)]:.3g} ms） | {pct(dmg[-1])} |")

    print("\n## 表：组图各时刻数值（写图 3 每个时刻的一句话时用）\n")
    print("| 时刻 | 模型毁伤程度 | 地表最大竖向位移 | 抛出占比 | 抛掷高度 |\n| --- | --- | --- | --- | --- |")
    for s, tm, f in sel:
        m_ = crater_metrics(f, geo["ys"], total_soil, tol)
        k = min(np.searchsorted(t, tm - 1e-9), len(t) - 1)
        dy = f["D"][surface_nodes(f, geo["ys"], tol), 1].max()
        print(f"| {tm:.3g} ms | {pct(dmg[k])} | {dy:.3g} m | {m_['frac'] * 100:.3g}% | {m_['throw_h']:.3g} m |")

    if a.log:
        print("\n## 求解日志节选\n")
        print("```text")
        print(log_excerpt(a.log, t[-1] * 1e-3, at=[x * 1e-3 for x in a.times] if a.times else None))
        print("```")

    sys.stdout = sys.__stdout__
    tf.close()
    print(f"\n图片和 tables.md 已写入 {out}")


if __name__ == "__main__":
    main()
