"""读取 CDEM 求解结果：监测文件、不平衡率、ParaView 的 vtk 结果；画曲线和二维云图；确定性的合理性检查。
只读不改结果文件。结果目录只认任务目录里的：Result/ 或试跑隔离的 _trial/run_NN/Result/。

文件格式（按 proto/runs 里 113 个真实结果核对过）：
- MonitorInfo.dat：前 3 行表头（对象类型、监测量名、坐标），之后每行 迭代步 时间 各监测值，Tab 分隔
- MonitorRegionInfo.dat：同上；没有区域监测时只有 迭代步 时间 两列
- UnbalRatio.dat：GBK 编码，"时步 = 10	时间 = …	固体不平衡率 = …"，每个求解阶段前有一段 *** 分隔
- paraview_blkdyn_N.vtk / paraview_bar_N.vtk：VTK 3.0 ASCII 非结构网格，N 是输出时的步号
"""
import mmap
import os
import re

import numpy as np

MONITOR_FILES = ("MonitorInfo.dat", "MonitorRegionInfo.dat")
UNBAL_FILE = "UnbalRatio.dat"
_VTK = re.compile(r"^paraview_(\w+?)_(\d+)\.vtk$")
_HDR = re.compile(rb"^(POINTS|CELLS|CELL_TYPES|POINT_DATA|CELL_DATA|SCALARS|VECTORS|TENSORS|LOOKUP_TABLE|FIELD)\b([^\n]*)$", re.M)
TENSOR_COMP = {"xx": 0, "xy": 1, "xz": 2, "yy": 4, "yz": 5, "zz": 8}
VECTOR_COMP = {"x": 0, "y": 1, "z": 2, "0": 0, "1": 1, "2": 2}


# ---------- 结果目录 ----------
def result_dirs(workdir):
    """任务目录里所有结果目录，最新的在前。"""
    out = []
    d = os.path.join(workdir, "Result")
    if os.path.isdir(d):
        out.append(d)
    trial = os.path.join(workdir, "_trial")
    if os.path.isdir(trial):
        for r in os.listdir(trial):
            d = os.path.join(trial, r, "Result")
            if os.path.isdir(d):
                out.append(d)
    return sorted(out, key=os.path.getmtime, reverse=True)


def resolve_dir(workdir, where=""):
    """where 为空取最新的结果目录；否则是任务目录里的相对路径。不允许指到任务目录外。"""
    if not where:
        ds = result_dirs(workdir)
        return ds[0] if ds else None
    root = os.path.normcase(os.path.abspath(workdir))
    p = os.path.abspath(os.path.join(workdir, where))
    if not os.path.normcase(p).startswith(root):
        raise ValueError("结果目录只能在任务目录里")
    if os.path.isdir(os.path.join(p, "Result")):
        p = os.path.join(p, "Result")
    return p if os.path.isdir(p) else None


def vtk_files(d):
    """{类型: [(步号, 文件名), ...]}，按步号排序。类型如 blkdyn、bar。"""
    out = {}
    for f in os.listdir(d):
        m = _VTK.match(f)
        if m:
            out.setdefault(m.group(1), []).append((int(m.group(2)), f))
    return {k: sorted(v) for k, v in out.items()}


def _read_text(p):
    raw = open(p, "rb").read()
    for enc in ("utf-8", "gbk"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    return raw.decode("utf-8", errors="replace")


def _is_num(s):
    try:
        float(s)
        return True
    except ValueError:
        return False


# ---------- 监测文件 ----------
def read_monitor(p):
    """返回 {"columns": [{"type","name","loc"}...], "data": 二维数组（第 0 列迭代步、第 1 列时间、之后各监测量）}。"""
    lines = [l for l in _read_text(p).splitlines() if l.strip()]
    head = []
    while lines and not _is_num(lines[0].split()[0]):
        head.append(lines.pop(0).split("\t"))
    rows = []
    for l in lines:
        try:
            rows.append([float(x) for x in l.split()])
        except ValueError:
            continue
    # 多阶段计算中途才加的监测：表头只写第一阶段的列，后面的行会多出几列。缺的位置补 NaN，这不是结果里的 NaN
    width = max((len(r) for r in rows), default=2)
    data = np.array([r + [np.nan] * (width - len(r)) for r in rows]) if rows else np.zeros((0, 2))
    lens = np.array([len(r) for r in rows])
    cols = []
    for j in range(2, width):
        get = lambda k: head[k][j].strip() if len(head) > k and len(head[k]) > j else ""
        first = int(np.argmax(lens > j)) if len(lens) else 0
        cols.append({"type": get(0), "name": get(1) or "（表头没写名字，中途加的监测）", "loc": get(2),
                     "from_row": first})
    return {"columns": cols, "data": data}


def read_unbalance(p):
    """返回 [(阶段号, 时步, 时间, 不平衡率), ...]。"""
    out, stage, prev_star = [], 0, False
    for l in _read_text(p).splitlines():
        if l.startswith("*"):
            if not prev_star:
                stage += 1
            prev_star = True
            continue
        prev_star = False
        nums = re.findall(r"=\s*([-+\d.eE]+)", l)
        if len(nums) >= 3:
            out.append((max(stage, 1), int(float(nums[0])), float(nums[1]), float(nums[2])))
    return out


def _g(x):
    return f"{x:.4g}" if np.isfinite(x) else str(x)


def monitor_summary(p, columns=None, rows=0):
    m = read_monitor(p)
    d, cols = m["data"], m["columns"]
    name = os.path.basename(p)
    if not len(d):
        return f"{name}：没有数据行。"
    lines = [f"{name}：{len(d)} 行，迭代步 {int(d[0, 0])}～{int(d[-1, 0])}，时间 {_g(d[0, 1])}～{_g(d[-1, 1])} s，监测量 {len(cols)} 个。"]
    if not cols:
        lines.append("（只有迭代步和时间两列，没有设置这类监测）")
    pick = range(len(cols)) if not columns else [c - 1 for c in columns if 1 <= c <= len(cols)]
    if cols:
        lines.append("| 序号 | 对象 | 监测量 | 位置 | 初值 | 终值 | 最小值（时间） | 最大值（时间） |")
        lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for j in pick:
        v = d[:, j + 2]
        c = cols[j]
        if np.all(np.isnan(v)):
            lines.append(f"| {j + 1} | {c['type']} | {c['name']} | {c['loc']} | 无数据 | | | |")
            continue
        imin, imax = int(np.nanargmin(v)), int(np.nanargmax(v))
        f0 = c["from_row"]
        start = _g(v[f0]) + (f"（从迭代步 {int(d[f0, 0])} 起才有）" if f0 else "")
        lines.append(f"| {j + 1} | {c['type']} | {c['name']} | {c['loc']} | {start} | {_g(v[-1])} | "
                     f"{_g(v[imin])}（{_g(d[imin, 1])}） | {_g(v[imax])}（{_g(d[imax, 1])}） |")
    if rows:
        idx = np.unique(np.linspace(0, len(d) - 1, min(int(rows), len(d))).astype(int))
        lines.append(f"\n抽取 {len(idx)} 行（迭代步、时间、" + "、".join(str(j + 1) for j in pick) + " 列）：")
        for i in idx:
            lines.append("\t".join([str(int(d[i, 0])), _g(d[i, 1])] + [_g(d[i, j + 2]) for j in pick]))
    return "\n".join(lines)


def unbalance_summary(p):
    u = read_unbalance(p)
    if not u:
        return f"{os.path.basename(p)}：没有读到不平衡率。"
    lines = [f"{os.path.basename(p)}：{len(u)} 条记录，{u[-1][0]} 个求解阶段。"]
    for s in sorted({r[0] for r in u}):
        r = [x for x in u if x[0] == s]
        v = np.array([x[3] for x in r])
        lines.append(f"- 阶段 {s}：时步 {r[0][1]}～{r[-1][1]}，不平衡率 初 {_g(v[0])}、终 {_g(v[-1])}、最大 {_g(v.max())}")
    return "\n".join(lines)


# ---------- vtk ----------
class Vtk:
    """按需解析：先只建段落索引，用到哪个量才解析哪个量（230MB 的文件建索引约 1 秒，解析一个应力张量约 2 秒）。"""

    def __init__(self, p):
        self.path = p
        self._f = open(p, "rb")
        self._mm = mmap.mmap(self._f.fileno(), 0, access=mmap.ACCESS_READ)
        hs = [(m.start(), m.end(), m.group(1).decode(), m.group(2).decode().strip()) for m in _HDR.finditer(self._mm)]
        self._hs = hs
        self.fields = {}       # 名字 -> (point/cell, 类型 SCALARS/VECTORS/TENSORS, 数据起止)
        where = ""
        for i, (s, e, kw, rest) in enumerate(hs):
            if kw == "POINT_DATA":
                where = "point"
            elif kw == "CELL_DATA":
                where = "cell"
            elif kw in ("SCALARS", "VECTORS", "TENSORS"):
                j = i + 1
                if kw == "SCALARS" and j < len(hs) and hs[j][2] == "LOOKUP_TABLE":
                    j += 1                                   # 数据从 LOOKUP_TABLE 行之后开始
                start = hs[j - 1][1]
                end = hs[j][0] if j < len(hs) else len(self._mm)
                self.fields[rest.split()[0]] = (where, kw, start, end)
        self._cache = {}

    def close(self):
        self._mm.close()
        self._f.close()

    def _block(self, kw):
        for i, (s, e, k, rest) in enumerate(self._hs):
            if k == kw:
                end = self._hs[i + 1][0] if i + 1 < len(self._hs) else len(self._mm)
                return np.fromstring(self._mm[e:end], sep=" "), rest.decode().strip() if isinstance(rest, bytes) else rest
        return None, ""

    def points(self):
        if "points" not in self._cache:
            a, _ = self._block("POINTS")
            self._cache["points"] = a.reshape(-1, 3)
        return self._cache["points"]

    def cells(self):
        """返回每个单元的节点号列表。"""
        if "cells" not in self._cache:
            a, _ = self._block("CELLS")
            a = a.astype(np.int64)
            out, i = [], 0
            while i < len(a):
                k = a[i]
                out.append(a[i + 1:i + 1 + k])
                i += k + 1
            self._cache["cells"] = out
        return self._cache["cells"]

    def field(self, name):
        if name not in self._cache:
            where, kw, s, e = self.fields[name]
            a = np.fromstring(self._mm[s:e], sep=" ")
            ncomp = {"SCALARS": 1, "VECTORS": 3, "TENSORS": 9}[kw]
            self._cache[name] = a.reshape(-1, ncomp)
        return self._cache[name]

    def component(self, name, comp=""):
        """取一个分量：标量直接取；矢量 x/y/z 或 mag（默认 mag）；张量 xx/yy/zz/xy/xz/yz（默认 xx）。返回 (数组, 分量名)。"""
        where, kw, _, _ = self.fields[name]
        a = self.field(name)
        comp = (comp or "").lower()
        if kw == "SCALARS":
            return a[:, 0], ""
        if kw == "VECTORS":
            if comp in ("", "mag"):
                return np.linalg.norm(a, axis=1), "mag"
            if comp not in VECTOR_COMP:
                raise ValueError(f"{name} 是矢量，分量只能是 x、y、z、mag，不能是 {comp}")
            return a[:, VECTOR_COMP[comp]], comp
        comp = comp or "xx"
        if comp not in TENSOR_COMP:
            raise ValueError(f"{name} 是张量，分量只能是 xx、yy、zz、xy、xz、yz，不能是 {comp}")
        return a[:, TENSOR_COMP[comp]], comp

    def locations(self, where):
        p = self.points()
        if where == "point":
            return p
        if "centroids" not in self._cache:
            self._cache["centroids"] = np.array([p[c].mean(axis=0) for c in self.cells()])
        return self._cache["centroids"]

    def is_2d(self):
        p = self.points()
        return bool(len(p)) and float(np.ptp(p[:, 2])) == 0.0


def _xyz(p):
    return "(" + ", ".join(_g(x) for x in p) + ")"


def vtk_overview(p):
    v = Vtk(p)
    try:
        pts = v.points()
        lo, hi = pts.min(axis=0), pts.max(axis=0)
        ncell = next((h[3].split()[0] for h in v._hs if h[2] == "CELL_TYPES"), "?")
        lines = [f"{os.path.basename(p)}：节点 {len(pts)} 个，单元 {ncell} 个，"
                 f"{'二维（z 全为 0）' if v.is_2d() else '三维'}；范围 x {_g(lo[0])}～{_g(hi[0])}，y {_g(lo[1])}～{_g(hi[1])}，z {_g(lo[2])}～{_g(hi[2])}。",
                 "可读的量（节点量 point / 单元量 cell）："]
        for n, (where, kw, _, _) in v.fields.items():
            kind = {"SCALARS": "标量", "VECTORS": "矢量（x/y/z/mag）", "TENSORS": "张量（xx/yy/zz/xy/xz/yz）"}[kw]
            lines.append(f"- {n}：{where}，{kind}")
        return "\n".join(lines)
    finally:
        v.close()


def field_summary(p, names, comp=""):
    v = Vtk(p)
    try:
        lines = [f"{os.path.basename(p)}："]
        for n in names:
            if n not in v.fields:
                lines.append(f"- {n}：没有这个量。可读的量：{', '.join(v.fields)}")
                continue
            where, kw, _, _ = v.fields[n]
            default = {"SCALARS": [""], "VECTORS": ["mag", "x", "y"],
                       "TENSORS": ["xx", "yy", "xy"] + ([] if v.is_2d() else ["zz"])}[kw]
            # 一次读几个量时 comp 只对类型相符的量生效（例如 comp=xx 只用于张量），其余按默认分量
            valid = {"SCALARS": ("",), "VECTORS": tuple(VECTOR_COMP) + ("mag",), "TENSORS": tuple(TENSOR_COMP)}[kw]
            comps = [comp.lower()] if comp and comp.lower() in valid else default
            loc = v.locations(where)
            for c in comps:
                a, cn = v.component(n, c)
                bad = int((~np.isfinite(a)).sum())
                ok = np.isfinite(a)
                if not ok.any():
                    lines.append(f"- {n}{'.' + cn if cn else ''}：全是 NaN/Inf")
                    continue
                aa = np.where(ok, a, np.nan)
                imin, imax = int(np.nanargmin(aa)), int(np.nanargmax(aa))
                lines.append(f"- {n}{'.' + cn if cn else ''}（{where}）：最小 {_g(a[imin])} 在 {_xyz(loc[imin])}；"
                             f"最大 {_g(a[imax])} 在 {_xyz(loc[imax])}；平均 {_g(float(np.nanmean(aa)))}"
                             + (f"；有 {bad} 个 NaN/Inf" if bad else ""))
            if kw == "SCALARS" and n in ("State", "Group"):
                vals, cnt = np.unique(v.field(n)[:, 0], return_counts=True)
                if len(vals) <= 20:
                    lines.append("  各取值的个数：" + "，".join(f"{int(x)}: {c}" for x, c in zip(vals, cnt)))
        return "\n".join(lines)
    finally:
        v.close()


# ---------- 画图 ----------
def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    return plt


def plot_monitor(p, columns, out, x="time", title=""):
    m = read_monitor(p)
    d, cols = m["data"], m["columns"]
    plt = _plt()
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=120)
    xs = d[:, 1] if x == "time" else d[:, 0]
    for j in columns:
        c = cols[j - 1]
        ax.plot(xs, d[:, j + 1], label=f"{j}: {c['name']} {c['loc']}")
    restart = x == "time" and len(xs) > 1 and np.any(np.diff(xs) < 0)
    ax.set_xlabel("迭代步" if x != "time" else ("时间 (s)（多阶段计算，各阶段时间从 0 重新计，建议改用迭代步）" if restart else "时间 (s)"))
    ax.set_title(title or os.path.basename(p))
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def plot_unbalance(p, out):
    u = read_unbalance(p)
    plt = _plt()
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=120)
    for s in sorted({r[0] for r in u}):
        r = [x for x in u if x[0] == s]
        ax.semilogy([x[1] for x in r], [max(x[3], 1e-300) for x in r], label=f"阶段 {s}")
    ax.set_xlabel("时步")
    ax.set_ylabel("固体不平衡率")
    ax.grid(alpha=0.3, which="both")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def plot_field(p, name, comp, out, deform=0.0):
    """二维云图。节点量插值着色，单元量按单元着色；四边形拆成两个三角形。deform>0 时按位移放大画变形后形状。"""
    v = Vtk(p)
    try:
        if not v.is_2d():
            raise ValueError("三维结果画不了云图，请用 ParaView 打开 vtk 文件")
        where, kw, _, _ = v.fields[name]
        a, cn = v.component(name, comp)
        xy = v.points()[:, :2].copy()
        if deform and "Displacement" in v.fields:
            xy += deform * v.field("Displacement")[:, :2]
        tris, owner = [], []
        for ci, c in enumerate(v.cells()):
            for k in range(1, len(c) - 1):       # 扇形三角化：三角形、四边形、多边形都适用
                tris.append((c[0], c[k], c[k + 1]))
                owner.append(ci)
        import matplotlib.tri as mtri
        plt = _plt()
        tri = mtri.Triangulation(xy[:, 0], xy[:, 1], np.array(tris))
        fig, ax = plt.subplots(figsize=(7, 5.5), dpi=130)
        if where == "point":
            pc = ax.tripcolor(tri, np.nan_to_num(a), shading="gouraud", cmap="jet")
        else:
            pc = ax.tripcolor(tri, facecolors=np.nan_to_num(a[np.array(owner)]), cmap="jet")
        fig.colorbar(pc, ax=ax, shrink=0.8)
        step = _VTK.match(os.path.basename(p))
        ax.set_title(f"{name}{'.' + cn if cn else ''}" + (f"（第 {step.group(2)} 步）" if step else "")
                     + (f"，变形放大 {deform:g} 倍" if deform else ""))
        ax.set_aspect("equal")
        fig.tight_layout()
        fig.savefig(out)
        plt.close(fig)
    finally:
        v.close()


# ---------- 合理性检查（确定性，初稿：阈值要和用户商量） ----------
HUGE = 1e15          # 监测值、结果值绝对值超过它，基本可以认为算炸了
DISP_FRAC = 0.5      # 最大位移超过模型尺寸的这个比例，提醒可能发散或块体飞出


def check(d):
    """返回 [(级别, 说明)]，级别：问题 / 提醒 / 正常。"""
    out = []
    for f in MONITOR_FILES:
        p = os.path.join(d, f)
        if not os.path.isfile(p):
            continue
        m = read_monitor(p)
        data, cols = m["data"], m["columns"]
        if not len(data):
            out.append(("提醒", f"{f} 没有数据行"))
            continue
        for j, c in enumerate(cols):
            v = data[c["from_row"]:, j + 2]
            tag = f"{f} 第 {j + 1} 列（{c['name']} {c['loc']}）"
            if (~np.isfinite(v)).any():
                out.append(("问题", f"{tag} 出现 NaN/Inf"))
            elif np.nanmax(np.abs(v)) > HUGE:
                out.append(("问题", f"{tag} 绝对值达到 {_g(np.nanmax(np.abs(v)))}，可能发散"))
            elif np.all(v == 0):
                out.append(("提醒", f"{tag} 全程为 0：监测点可能不在模型里、监测量没有被激活，或载荷没传到这里"))
    p = os.path.join(d, UNBAL_FILE)
    if os.path.isfile(p):
        u = read_unbalance(p)
        vals = np.array([x[3] for x in u]) if u else np.array([])
        if len(vals) and (~np.isfinite(vals)).any():
            out.append(("问题", "不平衡率出现 NaN/Inf"))
        elif len(vals):
            out.append(("正常", f"不平衡率 终值 {_g(vals[-1])}（静力问题应逐渐变小；动力问题只作参考）"))
    vf = vtk_files(d)
    for kind, lst in vf.items():
        p = os.path.join(d, lst[-1][1])
        v = Vtk(p)
        try:
            pts = v.points()
            size = float(np.linalg.norm(np.ptp(pts, axis=0))) or 1.0
            # 只查最能反映发散的几个量：大文件每个量解析要 1～2 秒，全查太慢
            for n in [f for f in ("Displacement", "Displace", "Velocity", "Stress") if f in v.fields]:
                a = v.field(n)
                if (~np.isfinite(a)).any():
                    out.append(("问题", f"{lst[-1][1]} 的 {n} 有 NaN/Inf"))
                elif np.abs(a).max() > HUGE:
                    out.append(("问题", f"{lst[-1][1]} 的 {n} 绝对值达到 {_g(np.abs(a).max())}，可能发散"))
            for dn in ("Displacement", "Displace"):
                if dn in v.fields:
                    dmax = float(np.linalg.norm(v.field(dn), axis=1).max())
                    if dmax > DISP_FRAC * size:
                        out.append(("提醒", f"{lst[-1][1]} 最大位移 {_g(dmax)}，超过模型尺寸 {_g(size)} 的 {DISP_FRAC:g} 倍，可能发散或有块体飞出"))
                    else:
                        out.append(("正常", f"{lst[-1][1]} 最大位移 {_g(dmax)}（模型尺寸 {_g(size)}）"))
        finally:
            v.close()
    if not out:
        out.append(("提醒", "结果目录里没有可检查的文件"))
    return out
