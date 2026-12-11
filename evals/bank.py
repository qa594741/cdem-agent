"""题库读取和检查点判分。测试专用。"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # D:\File\CDEM\agent
BANK = os.path.join(ROOT, "题库", "codex")
REF = os.path.join(ROOT, "题库", "参考脚本")
CASE_ROOT = r"E:\File\CDEM\skill\work\参考资料\CDEM Suite 案例库 (V2.0.1.402)\CDyna案例\块体模块案例"

# 题号 -> 需要提供给 Agent 的网格（来自 题库/README.md）
FILES = {
    "T01": [r"基本案例\RockBlast\circleblast.msh"],
    "T02": [],
    "T03": [r"扩展案例\露天矿二维平面爆破\surface.msh"],
    "T04": [r"扩展案例\二维边坡与杆件爆源模型\2dslope.msh"],
    "T05": [],
    "T06": [r"扩展案例\柱状药包爆破破岩\boreblast.msh"],
    "T07": [],
    "T08": [r"扩展案例\落锤冲击模拟\CDEM.msh"],
    "T09": [r"扩展案例\含切槽半圆盘冲击劈裂过程模拟\171107-circle.msh"],
    "T10": [],
}


def task_file(tid):
    return glob.glob(os.path.join(BANK, tid + "_*.md"))[0]


def task_text(path, files):
    text = open(path, encoding="utf-8").read()
    t = text.split("## 1. 题面", 1)[1].split("\n## ", 1)[0].strip()
    if files:
        t += "\n\n（我已把以下文件放在工作目录里：" + "、".join(os.path.basename(f) for f in files) + "）"
    return t


def checkpoints(path):
    text = open(path, encoding="utf-8").read()
    sec = text.split("## 4. 检查点", 1)[1].split("\n## ", 1)[0]
    return [l.strip() for l in sec.splitlines() if re.match(r"\s*\d+\.", l)]


# 作用相同、只是赋值范围写法不同的接口，判分时视为等效
EQUIV = [
    {"SetMat", "SetMatByGroup", "SetMatByGroupRange"},
    {"SetIMat", "SetIMatByGroupInterface"},
    {"SetIModel", "SetIModelByGroupInterface", "SetIModelByGroup"},
    {"CrtIFace", "CrtIFaceByGroup"},
    {"SetModel", "SetModelByGroup"},
    {"FixV", "FixVByCoord"},
]


def grade(cps, script):
    """检查点判分：每条检查点里点名的函数（`xxx(` 形式）都在脚本里出现，就算命中。等效接口见 EQUIV。"""
    code = "\n".join(l.split("#")[0] for l in script.splitlines())
    used = set(re.findall(r"\.\s*(\w+)\s*\(", code))
    for g in EQUIV:
        if used & g:
            used |= g
    rows = []
    for cp in cps:
        fns = set(re.findall(r"(?:\w+\.)?([A-Z]\w+)\s*\(", cp))
        if not fns:
            rows.append((cp, None, []))
            continue
        miss = sorted(f for f in fns if f not in used)
        rows.append((cp, not miss, miss))
    return rows


def score_script(tid, script):
    rows = grade(checkpoints(task_file(tid)), script)
    hit = sum(1 for _, ok, _ in rows if ok)
    total = sum(1 for _, ok, _ in rows if ok is not None)
    return f"{hit}/{total}", [f"{cp[:60]} 缺 {m}" for cp, ok, m in rows if ok is False]
