"""脚本静态检查：找出脚本用到的 CDEM 函数、硬规则检查、交付关口要查的项目。
加一条硬规则：在 rule_check 里加；加一类交付前检查：写一个 check(session, content) -> [问题] 函数放进 GATE_CHECKS。"""
import ast
import re

from . import knowledge as K


def _is_cdem_mod(name):
    return isinstance(name, str) and (name == "cdem" or name.startswith("cdem."))


def is_cdem_script(content):
    """脚本是否用了 cdem（1.2）。用语法树认：import cdem [as x]、from cdem[.xx] import ...、
    __import__("cdem")、importlib.import_module("cdem")。解析失败时退回正则，宁可判成 CDEM 脚本。"""
    try:
        tree = ast.parse(content or "")
    except (SyntaxError, ValueError):
        return bool(re.search(r"\b(import\s+cdem\b|from\s+cdem\b|['\"]cdem['\"])", content or ""))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import) and any(_is_cdem_mod(a.name) for a in node.names):
            return True
        if isinstance(node, ast.ImportFrom) and node.level == 0 and _is_cdem_mod(node.module):
            return True
        if isinstance(node, ast.Call) and node.args and isinstance(node.args[0], ast.Constant):
            f = node.func
            fname = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
            if fname in ("__import__", "import_module") and _is_cdem_mod(node.args[0].value):
                return True
    return False


def script_calls(content):
    """找出脚本里用到的 CDEM (类, 方法)。变量名→类 来自 `x = Class()` 赋值，没赋值的用常见名字推断。"""
    var = {}
    for v, c in re.findall(r"(\w+)\s*=\s*(\w+)\(\s*\)", content):
        cls = K.CLASS_BY_LOWER.get(c.lower())
        if cls:
            var[v] = cls
    calls = set()
    for v, m in re.findall(r"\b(\w+)\s*\.\s*(\w+)\s*\(", content):
        cls = var.get(v) or K.CLASS_BY_LOWER.get(v.lower())
        if cls and m in K.SIG.get(cls, {}):
            calls.add((cls, m))
    return calls


def rule_check(content):
    """从真实踩坑里总结的硬规则。发现一条加一条。"""
    probs = []
    code = "\n".join(l.split("#")[0] for l in content.splitlines())
    last_crt = max((m.end() for m in re.finditer(r"\.CrtIFace\s*\(", code)), default=-1)
    if last_crt >= 0 and not re.search(r"\.UpdateIFaceMesh\s*\(", code[last_crt:]):
        probs.append("切了交界面（CrtIFace）之后没有调用 UpdateIFaceMesh()。")
    # dyna.Set 变量名不在这里静态查：求解器认别名（如 Monitor_Iter = Moniter_Iter），手册附表不全。
    # 写错的名字由试跑输出里的"没有X这样的Set变量，请检查!"拦下（见 runner.BAD_PATTERNS）。
    if re.search(r"\.GetMesh\s*\(", code):
        probs.append("Python 版里 blkdyn.GetMesh 会导致崩溃，网格请用 ImportGrid 导入。")
    # 2026-12-05 实测：先设单元/交界面本构材料、后切交界面，计算会发散（切割会重建交界面，之前的设置作废）
    # 只查第一次求解之前（第一阶段的建模部分）；多阶段脚本后面阶段再切割、再改本构是正常的
    first_solve = min((m.start() for m in re.finditer(r"\.\s*(Solve|DynaCycle)\s*\(", code)), default=len(code))
    crt = [m.start() for m in re.finditer(r"\.\s*(CrtIFace\w*|UpdateIFaceMesh)\s*\(", code) if m.start() < first_solve]
    mat = [m.start() for m in re.finditer(r"blkdyn\s*\.\s*(SetModel|SetMat\w*|SetIModel\w*|SetIMat\w*|SetIFracEnergy\w*)\s*\(", code) if m.start() < first_solve]
    if crt and mat and min(mat) < max(crt):
        probs.append("本构和材料（SetModel、SetMat、SetIModel、SetIMat 等）必须写在切交界面（CrtIFace…UpdateIFaceMesh）之后，否则切割会让前面的设置失效、计算发散。")
    return probs


def check_queried(session, content):
    unq = sorted(f"{c}.{m}" for c, m in script_calls(content) if (c, m) not in session.queried)
    return ["这些函数没有用 get_api 核对过：" + "、".join(unq)] if unq else []


def check_rules(session, content):
    return rule_check(content)


# 交付关口（试跑通过之外的部分）依次执行的检查
GATE_CHECKS = [check_queried, check_rules]


def gate(session, content):
    probs = []
    for chk in GATE_CHECKS:
        probs += chk(session, content)
    return probs
