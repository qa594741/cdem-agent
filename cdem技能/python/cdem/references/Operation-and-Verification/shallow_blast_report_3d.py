# 浅埋爆炸仿真报告（三维）：固定后处理脚本
# 用法：python shallow_blast_report_3d.py <算例目录> [--times 25 50 100] [--deform-times 1 2 5 10 20 40 70 100]
#       [--out 图片目录] [--charge-group 2] [--boundary 无反射边界] [--log 日志] [--max-frames 40] [--light]
# 读取 <算例目录>/Result/ 下的 MonitorInfo.dat（只用 gv_spring_crack_ratio，报告中称"模型毁伤程度"）、
# paraview_blkdyn_<步号>.vtk、<算例目录>/块体级配曲线.dat（有则画碎块级配），以及 <算例目录>/运行日志/ 下最新的 .out.log，
# 生成报告用的图，并把报告用的 Markdown 表格和日志节选写入 <图片目录>/tables.md。只读结果文件，不改动、不删除。
# 坐标约定：y 竖直向上，原地表为岩土体初始坐标的最大 y，x、z 为水平方向。剖面图都取过炸药中心的 z = zc 平面，
# 三维图保留 z <= zc 的一半单元，从剖面一侧斜上方看。
# 三维 vtk 每帧上百 MB、读取约 5 s。加 --light 时读取全部帧，并在 <算例目录>/Result_light/ 写一份压缩的轻量结果
# （只含位移、速度、组号、是否抛出，约为原文件的 8%）和 blast.pvd，可在 ParaView 中直接打开 blast.pvd 按时间播放。
# 适用范围：三维四面体块体模型，装药单独成组。二维模型用 shallow_blast_report.py。
# 本脚本不依赖 shallow_blast_report.py，可以单独拷贝使用。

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
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False
pv.OFF_SCREEN = True

SOIL_COLOR = (0.80, 0.75, 0.60, 1.0)     # 岩土体
CHARGE_COLOR = (0.85, 0.20, 0.20, 1.0)   # 炸药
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


def tet_volume(P, c):
    """四面体体积"""
    a = P[c[:, 0]]
    return np.abs(np.einsum("ij,ij->i", P[c[:, 1]] - a, np.cross(P[c[:, 2]] - a, P[c[:, 3]] - a))) / 6


def load_frame(path, charge_group):
    """读一帧 vtk。POINTS 是变形后坐标，初始坐标 = POINTS - Displacement。
    炸药单元在作用结束后会从结果中消失，所以每帧单独区分炸药和岩土体，不跨帧对应单元编号"""
    m = pv.read(path)
    ct = np.asarray(m.celltypes)
    if not np.all(ct == 10):
        sys.exit(f"{os.path.basename(path)} 中有非四面体单元，本脚本只处理四面体网格")
    conn = np.asarray(m.cells).reshape(-1, 5)[:, 1:]
    P = np.asarray(m.points, dtype=float)
    D = np.asarray(m.point_data["Displacement"], dtype=float)
    P0 = P - D
    grp = np.asarray(m.cell_data["Group"])
    soil = grp != charge_group
    return dict(P=P, P0=P0, D=D, Vel=np.asarray(m.point_data["Velocity"], dtype=float), conn=conn,
                grp=grp, soil=soil, soil_nodes=np.unique(conn[soil]),
                V0=tet_volume(P0, conn), C0=P0[conn].mean(1), C=P[conn].mean(1),
                dcell=np.linalg.norm(D, axis=1)[conn].mean(1), ylow=P[conn][:, :, 1].min(1))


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


def read_gradation(path):
    """读 块体级配曲线.dat：列为 编号、体积、等效尺寸、最大尺寸、通过率、三向速度。没有文件时返回 None"""
    if not os.path.exists(path):
        return None
    with open(path, encoding="gb18030", errors="replace") as f:
        lines = f.read().splitlines()
    d = np.loadtxt(lines[1:], ndmin=2)
    return dict(vol=d[:, 1], deq=d[:, 2], dmax=d[:, 3], vel=d[:, 5:8])


# ---------- 指标 ----------

def surface_nodes(f, ys, tol):
    """原地表节点：岩土体节点中初始 y 与 ys 相差不超过 tol"""
    s = np.zeros(len(f["P"]), bool)
    s[f["soil_nodes"]] = True
    return s & (np.abs(f["P0"][:, 1] - ys) < tol)


def ejection(f, ys):
    """抛出地面判据：岩土体单元的最低点也高于原地表 ys，即整块单元离开地面"""
    return f["soil"] & (f["ylow"] > ys)


def weighted_quantile(x, w, q):
    """按权重 w 取 x 的 q 分位数"""
    o = np.argsort(x)
    c = np.cumsum(w[o]) / w.sum()
    return float(x[o][min(np.searchsorted(c, q), len(x) - 1)])


def crater_metrics(f, geo, total_soil, tol, q=0.05):
    """按抛出单元算漏斗指标，半径、深度基于抛出单元的初始位置。
    漏斗半径：抛出单元初始形心到炸药竖直轴线的水平距离，按体积加权取 90% 分位。
    它对应二维脚本中 5% ~ 95% 分位范围的一半，不受个别被掀起的远处地表薄层单元影响。
    x、z 两个方向另按 5% ~ 95% 分位范围的一半给出，用来看漏斗是否对称。
    抛掷高度取原地表节点的最大抬升；个别碎块的最高点另记为 frag_h"""
    ys = geo["ys"]
    ej = ejection(f, ys)
    sn = surface_nodes(f, ys, tol)
    res = dict(n_ej=int(ej.sum()), vol_ej=float(f["V0"][ej].sum()),
               frac=float(f["V0"][ej].sum() / total_soil),
               throw_h=float(f["P"][sn, 1].max() - ys),
               frag_h=float(f["P"][f["soil_nodes"], 1].max() - ys),
               dy_max=float(f["D"][sn, 1].max()),
               v_surf=float(np.linalg.norm(f["Vel"][sn], axis=1).max()))
    if ej.any():
        x0, y0, z0, V = f["C0"][ej, 0], f["C0"][ej, 1], f["C0"][ej, 2], f["V0"][ej]
        rr = np.hypot(x0 - geo["xc"], z0 - geo["zc"])
        res.update(r=weighted_quantile(rr, V, 1 - 2 * q), r_max=float(rr.max()),
                   rx=(weighted_quantile(x0, V, 1 - q) - weighted_quantile(x0, V, q)) / 2,
                   rz=(weighted_quantile(z0, V, 1 - q) - weighted_quantile(z0, V, q)) / 2,
                   depth=float(ys - y0.min()))
    return res


def first_reach(t, y, p):
    """y 首次达到最大值 p 倍的时刻"""
    if y.max() <= 0:
        return None
    return float(t[np.argmax(y >= p * y.max())])


def fmt(v, nd=3):
    if v is None:
        return "—"
    return f"{v:.{nd}g}"


def nice_ceil(v):
    """向上取整到 1、1.5、2、3、5 × 10^k，用作色标上限"""
    if v <= 0:
        return 1.0
    e = 10 ** np.floor(np.log10(v))
    for k in (1, 1.5, 2, 3, 5, 10):
        if v <= k * e:
            return k * e
    return 10 * e

# ---------- 剖面与三维渲染 ----------

def make_grid(f, cells, initial=False):
    """用指定单元建四面体网格，cell_data["cid"] 为原单元编号"""
    c = f["conn"][cells]
    g = pv.UnstructuredGrid(np.hstack([np.full((len(c), 1), 4), c]).ravel(),
                            np.full(len(c), pv.CellType.TETRA, dtype=np.uint8),
                            f["P0"] if initial else f["P"])
    g.cell_data["cid"] = np.asarray(cells)
    return g


def section(f, cells, zc, initial=False):
    """过 z = zc 的剖面。返回 (多边形 xy 列表, 每个多边形对应的原单元编号)"""
    s = make_grid(f, cells, initial).slice(normal="z", origin=(0, 0, zc))
    if s.n_cells == 0:
        return [], np.zeros(0, int)
    fa, pts, polys, i = np.asarray(s.faces), np.asarray(s.points), [], 0
    while i < len(fa):
        n = fa[i]
        polys.append(pts[fa[i + 1:i + 1 + n], :2])
        i += n + 1
    return polys, np.asarray(s.cell_data["cid"])


def draw_polys(ax, polys, colors=None, values=None, cmap="viridis", clim=None, lw=0.0, ec="none"):
    pc = PolyCollection(polys, edgecolors=ec, linewidths=lw)
    if values is not None:
        pc.set_array(np.asarray(values))
        pc.set_cmap(cmap)
        if clim:
            pc.set_clim(*clim)
    else:
        pc.set_facecolors(colors)
    ax.add_collection(pc)
    return pc


def camera(geo, ytop, zoom=False):
    """固定相机：从剖面（z = zc 一侧）斜上方看，各帧相同，便于对比。
    zoom 时只对着炸药周围 geo["h"] 范围的局部块体"""
    if zoom:
        L = 2 * geo["h"]
        fp = (geo["xc"], 0.5 * (max(geo["ymin"], geo["ys"] - 1.6 * geo["h"]) + ytop), geo["zc"] - 0.5 * geo["h"])
    else:
        L = max(geo["xmax"] - geo["xmin"], geo["zmax"] - geo["zmin"])
        fp = (geo["xc"], 0.5 * (geo["ymin"] + ytop), 0.5 * (geo["zmin"] + geo["zc"]))
    return [(fp[0] + 0.7 * L, fp[1] + 0.8 * L, fp[2] + 1.6 * L), fp, (0, 1, 0)]


def render_half(f, geo, cam, initial=False, values=None, clim=None, rgb=None, edges=False, zoom=False,
                size=(1400, 1000)):
    """沿 z = zc 平面切开，渲染 z <= zc 的一半。values 为单元标量（配 clim，用 viridis），rgb 为单元颜色（N×4，0~1）。
    画变形后形态时不画炸药单元：起爆后被拉伸，会盖住空腔。
    zoom 时只取初始形心在炸药周围 geo["h"] 范围内的单元，切出一块局部块体。返回图像数组"""
    cells = np.arange(len(f["grp"]))
    if values is not None or not initial:
        cells = cells[f["soil"][cells]]
    # 在初始构形中用平面切出规整的块体，再按节点位移变形到当前时刻。
    # 这样外侧面都是平整的切面，不会出现按单元形心筛选时的锯齿边；
    # 切面上新增节点的位移按线性四面体插值，与单元内的位移场一致
    g = make_grid(f, cells, initial=True)
    if not initial:
        g.point_data["D"] = f["P"] - f["P0"]
    planes = [("z", (0, 0, geo["zc"]))]                      # 保留 z <= zc 的一半
    if zoom:
        h = geo["h"]
        planes += [("x", (geo["xc"] + h, 0, 0)), ("-x", (geo["xc"] - h, 0, 0)),
                   ("-z", (0, 0, geo["zc"] - h)), ("-y", (0, geo["ys"] - 1.6 * h, 0))]
    for n, o in planes:
        g = g.clip(normal=n, origin=o, invert=True)
    if not initial:
        g.points = g.points + g.point_data["D"]
    cid = np.asarray(g.cell_data["cid"])
    pl = pv.Plotter(off_screen=True, window_size=size)
    pl.set_background("white")
    kw = dict(show_edges=edges, edge_color="#666666", line_width=0.3)
    if values is not None:
        g.cell_data["v"] = np.asarray(values)[cid]
        pl.add_mesh(g, scalars="v", cmap="viridis", clim=clim, show_scalar_bar=False, **kw)
    else:
        g.cell_data["rgb"] = (np.asarray(rgb)[cid, :3] * 255).astype(np.uint8)
        pl.add_mesh(g, scalars="rgb", rgb=True, **kw)
    pl.camera_position = cam
    pl.add_axes(xlabel="x", ylabel="y", zlabel="z")
    img = pl.screenshot(return_img=True)
    pl.close()
    return img


def crop_common(imgs, pad=10):
    """按所有图像共同的非白色范围裁边，保证各子图比例一致"""
    m = np.zeros(imgs[0].shape[:2], bool)
    for im in imgs:
        m |= im[:, :, :3].min(2) < 250
    r, c = np.nonzero(m)
    r0, r1 = max(r.min() - pad, 0), min(r.max() + pad, m.shape[0])
    c0, c1 = max(c.min() - pad, 0), min(c.max() + pad, m.shape[1])
    return [im[r0:r1, c0:c1] for im in imgs]


def cell_colors(f, ej=None):
    """炸药红色，抛出单元橙色，其余岩土体土黄色"""
    col = np.tile(SOIL_COLOR, (len(f["grp"]), 1))
    col[~f["soil"]] = CHARGE_COLOR
    if ej is not None:
        col[ej] = EJECT_COLOR
    return col

# ---------- 画图 ----------

def fig_model(f, geo, boundary, path):
    """(a) 三维半模型与网格；(b) 过炸药中心的剖面；(c) 炸药附近放大"""
    xmin, xmax, ymin, ys = geo["xmin"], geo["xmax"], geo["ymin"], geo["ys"]
    xc, yc, W, Rc = geo["xc"], geo["yc"], geo["W"], geo["Rc"]
    Lx, Ly = xmax - xmin, ys - ymin
    img = crop_common([render_half(f, geo, camera(geo, ys), initial=True, rgb=cell_colors(f), edges=True)])[0]
    polys, cid = section(f, np.arange(len(f["grp"])), geo["zc"], initial=True)
    colors = [SOIL_COLOR if f["soil"][k] else CHARGE_COLOR for k in cid]
    fig = plt.figure(figsize=(17, 5.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1.3, 0.75])
    a0, a1, a2 = (fig.add_subplot(gs[0, i]) for i in range(3))
    a0.imshow(img)
    a0.axis("off")
    a0.set_title(f"(a) 三维模型（只显示 z ≤ {geo['zc']:.3g} m 的一半）")
    for ax in (a1, a2):
        draw_polys(ax, polys, colors=colors, lw=0.2, ec="0.4")
        ax.set_aspect("equal")
        ax.set(xlabel="x (m)", ylabel="y (m)")
    a1.set_title(f"(b) 过炸药中心的剖面 z = {geo['zc']:.3g} m")
    xa = xc - 0.12 * Lx
    a1.annotate("", xy=(xa, ys), xytext=(xa, yc), arrowprops=dict(arrowstyle="<->"))
    a1.text(xa - 0.01 * Lx, (ys + yc) / 2, f"埋深 {W:.2g} m", ha="right", va="center")
    a1.text((xmin + xmax) / 2, ys + 0.03 * Ly, "自由地表", ha="center", va="bottom")
    for x_ in (xmin - 0.08 * Lx, xmax + 0.08 * Lx):
        a1.text(x_, (ys + ymin) / 2, boundary.replace("边界", "\n边界"), ha="center", va="center")
    a1.text((xmin + xmax) / 2, ymin - 0.06 * Ly, "底部" + boundary, ha="center", va="top")
    a1.set_xlim(xmin - 0.16 * Lx, xmax + 0.16 * Lx)
    a1.set_ylim(ymin - 0.2 * Ly, ys + 0.13 * Ly)
    h = max(6 * Rc, 0.05 * Lx)
    a1.add_patch(plt.Rectangle((xc - h, yc - h), 2 * h, 2 * h, fill=False, ec="C0", lw=1.2))
    a2.set_xlim(xc - h, xc + h)
    a2.set_ylim(yc - h, yc + h)
    a2.set_title(f"(c) 炸药附近放大：R ≈ {Rc:.2g} m，中心 ({xc:.2f}, {yc:.2f}, {geo['zc']:.2f})", fontsize=10)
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


def grid_shape(n):
    """不超过 6 个排成 2×3，7~8 个排成 2×4"""
    return 2, (3 if n <= 6 else 4)


def fig_deform(frames, geo, vmax, path):
    """变形组图（过炸药中心的剖面）：只画岩土体，起爆后的炸药单元被拉伸，画出来会盖住破坏区"""
    nr, nc = grid_shape(len(frames))
    ytop = max(f["P"][f["soil_nodes"], 1].max() for _, _, f in frames)
    y0 = max(geo["ymin"], geo["ys"] - 1.6 * geo["h"])
    asp = (ytop - y0) * 1.03 / (2 * geo["h"])
    fig, axs = plt.subplots(nr, nc, figsize=(4.4 * nc, (3.6 * asp + 0.7) * nr))
    for ax, (step, tms, f) in zip(axs.flat, frames):
        polys, cid = section(f, np.nonzero(f["soil"])[0], geo["zc"])
        draw_polys(ax, polys, values=f["dcell"][cid], clim=(0, vmax), lw=0.15, ec="face")
        ax.set_xlim(geo["xc"] - geo["h"], geo["xc"] + geo["h"])
        ax.set_ylim(y0, ytop + 0.03 * (ytop - y0))
        ax.set_aspect("equal")
        ax.set_title(f"t = {tms:.3g} ms")
    for ax in list(axs.flat)[len(frames):]:
        ax.axis("off")
    fig.colorbar(ScalarMappable(Normalize(0, vmax), "viridis"), ax=axs,
                 label=f"位移大小 (m)，超过 {vmax:g} m 显示为黄色", shrink=0.8)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig_deform_3d(frames, geo, vmax, path):
    """变形组图（三维半模型）：相机各帧相同"""
    nr, nc = grid_shape(len(frames))
    ytop = max(f["P"][f["soil_nodes"], 1].max() for _, _, f in frames)
    cam = camera(geo, ytop, zoom=True)
    imgs = crop_common([render_half(f, geo, cam, values=f["dcell"], clim=(0, vmax), zoom=True, size=(1200, 1000))
                        for _, _, f in frames])
    h, w = imgs[0].shape[:2]
    fig, axs = plt.subplots(nr, nc, figsize=(4.4 * nc, 4.4 * nc * h / w / nc * nr + 0.6))
    for ax, im, (step, tms, f) in zip(axs.flat, imgs, frames):
        ax.imshow(im)
        ax.set_title(f"t = {tms:.3g} ms")
    for ax in axs.flat:
        ax.axis("off")
    fig.colorbar(ScalarMappable(Normalize(0, vmax), "viridis"), ax=axs,
                 label=f"位移大小 (m)，超过 {vmax:g} m 显示为黄色", shrink=0.8)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig_surface(frames, geo, tol, band, path):
    """原地表节点的高程：(a) 沿 x 方向（|z0 - zc| < band 的条带）；(b) 沿 z 方向（|x0 - xc| < band）"""
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.2), sharey=True)
    for step, tms, f in frames:
        s = surface_nodes(f, geo["ys"], tol)
        for ax, k, kc, c0 in ((axs[0], 0, 2, geo["zc"]), (axs[1], 2, 0, geo["xc"])):
            m = s & (np.abs(f["P0"][:, kc] - c0) < band)
            ax.plot(f["P"][m, k], f["P"][m, 1], ".", ms=2.5, label=f"t = {tms:.3g} ms")
    for ax, nm, lo, hi in ((axs[0], "x", geo["xmin"], geo["xmax"]), (axs[1], "z", geo["zmin"], geo["zmax"])):
        ax.axhline(geo["ys"], color="k", lw=0.8, ls="--", label="原地表")
        ax.set(xlabel=f"{nm} (m)", xlim=(lo, hi))
        ax.grid(alpha=0.3)
    axs[0].set_ylabel("地表节点高程 y (m)")
    axs[0].set_title(f"(a) 沿 x 方向，z = {geo['zc']:.3g} ± {band:.2g} m")
    axs[1].set_title(f"(b) 沿 z 方向，x = {geo['xc']:.3g} ± {band:.2g} m")
    axs[1].legend(fontsize=8, ncol=2)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def surface_tris(f, ys, tol):
    """原地表三角面：岩土体四面体中三个顶点都在原地表上的面"""
    s = surface_nodes(f, ys, tol)
    c = f["conn"][f["soil"]]
    tris = [c[:, idx][s[c[:, idx]].all(1)] for idx in ([0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3])]
    return np.vstack(tris)


def fig_surface_map(frames, geo, tol, path):
    """原地表竖向位移平面分布：横轴 x、纵轴 z，按初始位置画，只画炸药周围 geo["h"] 范围"""
    from matplotlib.tri import Triangulation
    n = len(frames)
    vmax = nice_ceil(max(f["D"][surface_nodes(f, geo["ys"], tol), 1].max() for _, _, f in frames))
    fig, axs = plt.subplots(1, n, figsize=(4.6 * n, 4.4), squeeze=False)
    tp = None
    h = geo["h"]
    for ax, (step, tms, f) in zip(axs[0], frames):
        tri = Triangulation(f["P0"][:, 0], f["P0"][:, 2], surface_tris(f, geo["ys"], tol))
        tp = ax.tripcolor(tri, np.clip(f["D"][:, 1], 0, None), shading="gouraud", cmap="viridis", vmin=0, vmax=vmax)
        ax.plot(geo["xc"], geo["zc"], "r+", ms=10)
        ax.set(xlim=(geo["xc"] - h, geo["xc"] + h), ylim=(geo["zc"] - h, geo["zc"] + h),
               xlabel="x (m)", ylabel="z (m)", title=f"t = {tms:.3g} ms")
        ax.set_aspect("equal")
    sc = tp
    fig.colorbar(sc, ax=axs, label=f"原地表竖向位移 (m)，超过 {vmax:g} m 显示为黄色", shrink=0.85)
    fig.savefig(path, dpi=150, bbox_inches="tight")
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


def fig_eject_map(items, geo, f0, path):
    """items：统计时刻 [(t, 帧, 指标)]，每个时刻一行：
    (a) 被抛出岩土体初始形心的平面分布，颜色为初始深度，圆为漏斗半径；
    (b) 过炸药中心的初始剖面，橙色为被抛出的岩土体；(c) 该时刻三维半模型，橙色为被抛出的岩土体"""
    xmin, xmax, ymin, ys = geo["xmin"], geo["xmax"], geo["ymin"], geo["ys"]
    ytop = max(f["P"][f["soil_nodes"], 1].max() for _, f, _ in items)
    cam = camera(geo, ytop, zoom=True)
    imgs = crop_common([render_half(f, geo, cam, rgb=cell_colors(f, ejection(f, ys)), zoom=True, size=(1200, 1000))
                        for _, f, _ in items])
    h = geo["h"]
    y0 = max(ymin, ys - 1.6 * h)
    n = len(items)
    fig = plt.figure(figsize=(18, 5.0 * n))
    gs = fig.add_gridspec(n, 3, width_ratios=[1.0, 1.25, 1.3])
    lab = "abcdefghijklmnopqrstuvwxyz"
    sm = None
    for i, (tms, f, met) in enumerate(items):
        ej = ejection(f, ys)
        a0, a1, a2 = (fig.add_subplot(gs[i, j]) for j in range(3))
        # (a) 平面分布
        o = np.argsort(-f["C0"][ej, 1])
        sm = a0.scatter(f["C0"][ej, 0][o], f["C0"][ej, 2][o], c=(ys - f["C0"][ej, 1])[o], s=3,
                        cmap="plasma_r", vmin=0, vmax=max(geo["W"] * 1.5, 1e-6))
        if "r" in met:
            a0.add_patch(plt.Circle((geo["xc"], geo["zc"]), met["r"], fill=False, ec="k", lw=1.2))
        a0.plot(geo["xc"], geo["zc"], "k+", ms=8)
        a0.set(xlim=(geo["xc"] - h, geo["xc"] + h), ylim=(geo["zc"] - h, geo["zc"] + h), xlabel="x (m)", ylabel="z (m)")
        a0.set_aspect("equal")
        a0.grid(alpha=0.3)
        a0.set_title(f"({lab[3 * i]}) t = {tms:.3g} ms 被抛出岩土体的初始平面位置", fontsize=10)
        fig.colorbar(sm, ax=a0, label="初始深度 (m)", shrink=0.85)
        # (b) 初始剖面：用本帧的单元，剖面上炸药用首帧的位置画轮廓
        polys, cid = section(f, np.nonzero(f["soil"])[0], geo["zc"], initial=True)
        draw_polys(a1, polys, colors=[EJECT_COLOR if ej[k] else SOIL_COLOR for k in cid], lw=0.1, ec="0.55")
        cp, _ = section(f0, np.nonzero(~f0["soil"])[0], geo["zc"], initial=True)
        draw_polys(a1, cp, colors=[CHARGE_COLOR] * len(cp))
        if "r" in met:
            a1.plot([geo["xc"] - met["r"], geo["xc"] + met["r"]], [ys, ys], "k-", lw=2)
            a1.annotate("", xy=(geo["xc"], ys), xytext=(geo["xc"], ys - met["depth"]),
                        arrowprops=dict(arrowstyle="<->"))
            a1.text(geo["xc"] + 0.02 * (xmax - xmin), ys - met["depth"] / 2,
                    f"半径 {met['r']:.3g} m\n深度 {met['depth']:.3g} m", va="center")
        a1.set(xlim=(geo["xc"] - h, geo["xc"] + h), ylim=(y0, ys + 0.05 * (ys - y0)), xlabel="x (m)", ylabel="y (m)")
        a1.set_aspect("equal")
        a1.set_title(f"({lab[3 * i + 1]}) 初始剖面 z = {geo['zc']:.3g} m，橙色为被抛出的岩土体", fontsize=10)
        # (c) 三维
        a2.imshow(imgs[i])
        a2.axis("off")
        a2.set_title(f"({lab[3 * i + 2]}) t = {tms:.3g} ms 时刻，橙色为整块离开原地表的岩土体", fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=130, bbox_inches="tight")
    plt.close(fig)


def gradation_stats(gd):
    """碎块级配：最大一块是未破碎的岩体主体，单独列出，其余为碎块"""
    k = np.argmax(gd["vol"])
    frag = np.ones(len(gd["vol"]), bool)
    frag[k] = False
    v, d = gd["vol"][frag], gd["deq"][frag]
    o = np.argsort(d)
    cum = np.cumsum(v[o]) / v.sum() if v.sum() > 0 else np.zeros(0)
    d50 = float(d[o][np.searchsorted(cum, 0.5)]) if len(cum) else None
    return dict(n=len(gd["vol"]), v_all=float(gd["vol"].sum()), v_main=float(gd["vol"][k]),
                n_frag=int(frag.sum()), v_frag=float(v.sum()), d50=d50,
                d_max=float(d.max()) if len(d) else None, d_sorted=d[o], cum=cum,
                vel_max=float(np.linalg.norm(gd["vel"][frag], axis=1).max()) if frag.any() else None)


def fig_gradation(gs_, path):
    """碎块级配曲线：去掉未破碎的岩体主体后，按体积累计的通过率"""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.semilogx(gs_["d_sorted"], gs_["cum"] * 100, color="C2")
    if gs_["d50"]:
        ax.axvline(gs_["d50"], color="0.5", ls=":", lw=0.8)
        ax.annotate(f"d50 = {gs_['d50']:.3g} m", (gs_["d50"], 50), xytext=(6, 0), textcoords="offset points",
                    fontsize=9, va="center")
    ax.set(xlabel="碎块等效直径 (m)", ylabel="通过率（按体积，%）", ylim=(0, 100))
    ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)

# ---------- 轻量结果 ----------

def write_light(f, ys, path):
    """写压缩的 .vtu：单精度坐标、位移、速度、位移大小，单元组号和是否抛出"""
    c = f["conn"]
    g = pv.UnstructuredGrid(np.hstack([np.full((len(c), 1), 4), c]).ravel(),
                            np.full(len(c), pv.CellType.TETRA, dtype=np.uint8), f["P"].astype(np.float32))
    g.point_data["Displacement"] = f["D"].astype(np.float32)
    g.point_data["Velocity"] = f["Vel"].astype(np.float32)
    g.point_data["DispMag"] = np.linalg.norm(f["D"], axis=1).astype(np.float32)
    g.cell_data["Group"] = f["grp"].astype(np.int32)
    g.cell_data["Ejected"] = ejection(f, ys).astype(np.uint8)
    g.save(path, binary=True, compression="zlib")


def write_pvd(items, path):
    """items：[(时刻 ms, 相对文件名)]，ParaView 中时间轴单位为 ms"""
    with open(path, "w", encoding="utf-8") as fp:
        fp.write('<?xml version="1.0"?>\n<VTKFile type="Collection" version="0.1">\n<Collection>\n')
        for tm, name in items:
            fp.write(f'  <DataSet timestep="{tm:.6g}" file="{name}"/>\n')
        fp.write("</Collection>\n</VTKFile>\n")


# ---------- 主流程 ----------

def main():
    ap = argparse.ArgumentParser(description="浅埋爆炸仿真报告后处理（三维）")
    ap.add_argument("case", help="算例目录（含 Result/）")
    ap.add_argument("--out", default=None, help="图片输出目录，默认 <算例目录>/fig")
    ap.add_argument("--charge-group", type=int, default=2, help="装药组号，默认 2")
    ap.add_argument("--boundary", default="无反射边界", help="x 两侧和底面边界名称，只用于模型图标注")
    ap.add_argument("--max-frames", type=int, default=40, help="抛出量时程最多读取的帧数")
    ap.add_argument("--times", type=float, nargs="+", default=None,
                    help="统计漏斗指标的时刻（ms），如 25 50 100；默认只取末帧")
    ap.add_argument("--deform-times", type=float, nargs="+", default=None,
                    help="变形组图的时刻（ms），6 或 8 个；默认取总时长的 1.5%%、5%%、10%%、25%%、50%%、100%%")
    ap.add_argument("--log", default=None, help="求解日志 .out.log，默认取 <算例目录>/运行日志/ 下最新一个")
    ap.add_argument("--light", action="store_true",
                    help="读取全部帧，并在 <算例目录>/Result_light/ 写压缩的轻量结果和 blast.pvd")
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
    if np.ptp(f0["P0"][:, 2]) < 1e-9:
        sys.exit("这是二维模型，用 shallow_blast_report.py")
    if f0["soil"].all():
        sys.exit(f"第一帧中找不到装药组 {a.charge_group}，用 --charge-group 指定")
    Ps = f0["P0"][f0["soil_nodes"]]
    ch = ~f0["soil"]
    xc, yc, zc = (f0["C0"][ch] * f0["V0"][ch, None]).sum(0) / f0["V0"][ch].sum()
    geo = dict(xmin=Ps[:, 0].min(), xmax=Ps[:, 0].max(), ymin=Ps[:, 1].min(), ys=Ps[:, 1].max(),
               zmin=Ps[:, 2].min(), zmax=Ps[:, 2].max(), xc=xc, yc=yc, zc=zc,
               Rc=np.cbrt(3 * f0["V0"][ch].sum() / (4 * np.pi)))
    geo["W"] = geo["ys"] - yc
    tol = 1e-4 * (geo["ys"] - geo["ymin"])
    band = 0.03 * max(geo["xmax"] - geo["xmin"], geo["zmax"] - geo["zmin"])
    total_soil = f0["V0"][f0["soil"]].sum()

    # 需要的帧：抛出量时程均匀抽取不超过 max-frames 帧（含末帧），统计时刻和组图时刻取最接近的结果帧
    T = frames[-1][1]
    pick = lambda tq: min(frames, key=lambda x: abs(x[1] - tq))
    uniq = lambda xs: list(dict.fromkeys(xs))
    key_steps = uniq(pick(tq)[0] for tq in (a.times if a.times else [T]))
    sel_steps = uniq(pick(tq)[0] for tq in (a.deform_times if a.deform_times
                                             else [fr * T for fr in (0.015, 0.05, 0.1, 0.25, 0.5, 1.0)]))
    hist_idx = np.unique(np.linspace(0, len(frames) - 1, min(a.max_frames, len(frames))).astype(int))
    hist_steps = set(frames[i][0] for i in hist_idx)
    keep = set(key_steps) | set(sel_steps)
    todo = [(s, tm) for s, tm in frames if a.light or s in hist_steps or s in keep]

    light_dir = os.path.join(a.case, "Result_light")
    if a.light:
        os.makedirs(light_dir, exist_ok=True)
    cache, hist, light_items, n_charge = {}, [], [], []
    for i, (s, tm) in enumerate(todo):
        print(f"\r读取结果帧 {i + 1}/{len(todo)}（t = {tm:.3g} ms）", end="", file=sys.stderr, flush=True)
        f = f0 if s == frames[0][0] else load_frame(vtk(s), a.charge_group)
        n_charge.append((tm, int((~f["soil"]).sum())))
        if s in hist_steps:
            hist.append((s, tm, crater_metrics(f, geo, total_soil, tol)))
        if a.light:
            name = f"blast_{s}.vtu"
            write_light(f, geo["ys"], os.path.join(light_dir, name))
            light_items.append((tm, name))
        if s in keep:
            cache[s] = f
    print(file=sys.stderr)
    if a.light:
        write_pvd(light_items, os.path.join(light_dir, "blast.pvd"))

    tm_of = dict(frames)
    key = [(s, tm_of[s], cache[s], crater_metrics(cache[s], geo, total_soil, tol)) for s in key_steps]
    sel = [(s, tm_of[s], cache[s]) for s in sel_steps]
    s_end, t_end, f_end, met = key[-1]
    surf = [(s, tm, f) for s, tm, f, _ in key] if a.times else [x for x in sel if x[1] >= 0.04 * T]
    # 局部图的半宽 h：末个统计时刻原地表抬升超过最大值 5% 的水平范围，放大 1.3 倍，至少 2.5 倍埋深，不超过模型一半
    sn = surface_nodes(f_end, geo["ys"], tol)
    dy = f_end["D"][sn, 1]
    rr = np.hypot(f_end["P0"][sn, 0] - xc, f_end["P0"][sn, 2] - zc)
    r_up = rr[dy > 0.05 * dy.max()].max() if dy.max() > 0 else 0.0
    geo["h"] = min(max(1.3 * r_up, 2.5 * geo["W"]),
                   0.5 * max(geo["xmax"] - geo["xmin"], geo["zmax"] - geo["zmin"]))
    gd = read_gradation(os.path.join(a.case, "块体级配曲线.dat"))
    gst = gradation_stats(gd) if gd is not None else None

    # 出图
    print("出图……", file=sys.stderr, flush=True)
    vmax = nice_ceil(0.5 * f_end["dcell"][f_end["soil"]].max())
    fig_model(f0, geo, a.boundary, os.path.join(out, "fig1_model.png"))
    fig_damage(t, dmg, os.path.join(out, "fig2_damage.png"))
    fig_deform(sel, geo, vmax, os.path.join(out, "fig3_deform.png"))
    fig_deform_3d(sel, geo, vmax, os.path.join(out, "fig3b_deform_3d.png"))
    fig_surface(surf, geo, tol, band, os.path.join(out, "fig4_surface.png"))
    fig_surface_map(surf, geo, tol, os.path.join(out, "fig4b_surface_map.png"))
    fig_eject_map([(tm, f, m_) for _, tm, f, m_ in key], geo, f0, os.path.join(out, "fig5_eject_map.png"))
    fig_eject_curve([h[1] for h in hist], [h[2]["frac"] for h in hist], [h[2]["throw_h"] for h in hist],
                    os.path.join(out, "fig6_eject_curve.png"),
                    marks=[(tm, m_["frac"], m_["throw_h"]) for _, tm, _, m_ in key])
    if gst and gst["n_frag"] > 1:
        fig_gradation(gst, os.path.join(out, "fig7_gradation.png"))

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
    v_max = max(h[2]["v_surf"] for h in hist)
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
    dmg_at = lambda tm: dmg[min(np.searchsorted(t, tm - 1e-9), len(t) - 1)]

    print("\n## 表：计算信息\n")
    print("| 项目 | 数值 |\n| --- | --- |")
    print(f"| 计算维度 | 三维，四面体单元 |")
    print(f"| 模型尺寸（x × y × z） | {geo['xmax'] - geo['xmin']:.3g} m × {geo['ys'] - geo['ymin']:.3g} m × "
          f"{geo['zmax'] - geo['zmin']:.3g} m（y 竖直向上） |")
    print(f"| 单元数（岩体 / 装药） | {len(f0['grp'])}（{int(f0['soil'].sum())} / {int(ch.sum())}） |")
    print(f"| 节点数（切割接触面后） | {len(f0['P'])} |")
    print(f"| 计算时步 | {M[-1, 1] / M[-1, 0]:.3g} s |")
    print(f"| 总步数 / 物理时长 | {int(M[-1, 0])} / {t[-1]:.3g} ms |")
    print(f"| 结果帧数 | {len(frames)} |")
    for k, v in log_info(a.log).items():
        print(f"| {k} | {v} |")
    if not a.log:
        print("| 求解日志 | 未找到 |")
    gone = [tm for tm, nc in n_charge if nc == 0]
    left = [tm for tm, nc in n_charge if nc > 0]
    if gone:
        print(f"\n（辅助：炸药单元在 {max(x for x in left if x < gone[0]):.3g} ms 的结果帧中还在，"
              f"{gone[0]:.3g} ms 起不再出现在结果中。只按已读取的帧判断）")

    print("\n## 表：主要结果\n")
    print("| 指标 | 数值 |\n| --- | --- |")
    if "r" in met:
        print(f"| 漏斗半径 | {met['r']:.3g} m（x 向 {met['rx']:.3g} m，z 向 {met['rz']:.3g} m） |")
        print(f"| 漏斗深度 | {met['depth']:.3g} m |")
    else:
        print("| 漏斗半径 / 深度 | 未形成抛掷漏斗 |")
    print(f"| 漏斗作用指数 n（漏斗半径 / 埋深） | {fmt(n)}，{kind} |")
    print(f"| 抛掷高度 | {met['throw_h']:.3g} m |")
    print(f"| 抛出土体体积占比 | {met['frac'] * 100:.3g}%（{met['vol_ej']:.3g} m³） |")
    print(f"| 模型毁伤程度（峰值 / 终值） | {pct(dmg.max())}（{t[np.argmax(dmg)]:.3g} ms）/ {pct(dmg[-1])} |")
    print(f"| 地表节点最大速度 | {v_max:.3g} m/s |")
    print(f"\n（辅助：漏斗半径取抛出单元初始形心到炸药竖直轴线水平距离的体积加权 90% 分位，"
          f"全部抛出单元的最大水平距离为 {met.get('r_max', float('nan')):.3g} m；x 向、z 向半径取 5%~95% 分位范围的一半；"
          f"岩土体总体积 {total_soil:.4g} m³；炸药中心 ({xc:.3g}, {yc:.3g}, {zc:.3g}) m，等效半径 {geo['Rc']:.3g} m；"
          f"埋深 {geo['W']:.3g} m；末帧原地表最大竖向位移 {met['dy_max']:.3g} m；个别碎块最高点 {met['frag_h']:.3g} m）")

    print("\n## 表：各统计时刻漏斗指标\n")
    print("| 时刻 | 漏斗半径 | 漏斗深度 | 漏斗作用指数 n | 抛掷高度 | 抛出土体体积占比 | 模型毁伤程度 |\n"
          "| --- | --- | --- | --- | --- | --- | --- |")
    for s, tm, f, m_ in key:
        if "r" in m_:
            rr, dd, nn = f"{m_['r']:.3g} m", f"{m_['depth']:.3g} m", f"{m_['r'] / geo['W']:.3g}"
        else:
            rr = dd = nn = "未形成"
        print(f"| {tm:.3g} ms | {rr} | {dd} | {nn} | {m_['throw_h']:.3g} m | {m_['frac'] * 100:.3g}% | "
              f"{pct(dmg_at(tm))} |")

    print("\n## 表：模型毁伤程度特征值\n")
    print("| 开始出现 | 达到峰值 50% | 达到峰值 90% | 峰值（时刻） | 终值 |\n| --- | --- | --- | --- | --- |")
    t0 = t[np.argmax(dmg > 0)] if (dmg > 0).any() else None
    print(f"| {fmt(t0)} ms | {fmt(first_reach(t, dmg, 0.5))} ms | {fmt(first_reach(t, dmg, 0.9))} ms | "
          f"{pct(dmg.max())}（{t[np.argmax(dmg)]:.3g} ms） | {pct(dmg[-1])} |")

    print("\n## 表：组图各时刻数值（写图 5-1 每个时刻的一句话时用）\n")
    print("| 时刻 | 模型毁伤程度 | 地表最大竖向位移 | 抛出占比 | 抛掷高度 | 地表最大速度 |\n"
          "| --- | --- | --- | --- | --- | --- |")
    for s, tm, f in sel:
        m_ = crater_metrics(f, geo, total_soil, tol)
        print(f"| {tm:.3g} ms | {pct(dmg_at(tm))} | {m_['dy_max']:.3g} m | {m_['frac'] * 100:.3g}% | "
              f"{m_['throw_h']:.3g} m | {m_['v_surf']:.3g} m/s |")

    if gst:
        print("\n## 表：碎块级配（计算结束时）\n")
        print("| 项目 | 数值 |\n| --- | --- |")
        print(f"| 块体总数 | {gst['n']} |")
        print(f"| 未破碎的岩体主体 | {gst['v_main']:.4g} m³（占 {gst['v_main'] / gst['v_all'] * 100:.3g}%） |")
        print(f"| 碎块数 / 碎块总体积 | {gst['n_frag']} / {gst['v_frag']:.3g} m³ |")
        print(f"| 碎块等效直径 d50 / 最大 | {fmt(gst['d50'])} m / {fmt(gst['d_max'])} m |")
        print(f"| 碎块最大速度 | {fmt(gst['vel_max'])} m/s |")

    if a.log:
        print("\n## 求解日志节选\n")
        print("```text")
        print(log_excerpt(a.log, t[-1] * 1e-3, at=[x * 1e-3 for x in a.times] if a.times else None))
        print("```")

    sys.stdout = sys.__stdout__
    tf.close()
    print(f"\n图片和 tables.md 已写入 {out}")
    if a.light:
        print(f"轻量结果已写入 {light_dir}，在 ParaView 中打开 blast.pvd")


if __name__ == "__main__":
    main()
