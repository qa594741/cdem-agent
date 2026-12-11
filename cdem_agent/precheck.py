"""写入脚本时的静态检查（参考 SWE-agent：编辑时跑 linter，不通过就不让写入）。
查三样：Python 语法、CDEM 函数是否存在、参数个数是否和真实签名对得上。
只报确定的错误；拿不准的（*args 调用、签名是 *args 的函数）一律放过，交给试跑。"""
import ast
import json
import os
import re

from . import knowledge as K

_OVL = None


def _overloads(cls, meth):
    """kb/api.json 里的参数类型表（1.15）；没有 kb 时返回空，不做类型检查。"""
    global _OVL
    if _OVL is None:
        p = os.path.join(K.HERE, "kb", "api.json")
        _OVL = json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else {}
    return _OVL.get(cls, {}).get(meth, {}).get("overloads", [])


_NAMES = {"str": "字符串", "int": "整数", "float": "数", "list": "列表", "bool": "布尔值"}


def _lit_type(node):
    """字面量的类型；不是字面量返回 None（放过）。负数 -1 也算。"""
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        node = node.operand
    if isinstance(node, ast.Constant):
        v = node.value
        if isinstance(v, bool):
            return "bool"
        if isinstance(v, int):
            return "int"
        if isinstance(v, float):
            return "float"
        if isinstance(v, str):
            return "str"
        return None
    if isinstance(node, (ast.List, ast.Tuple)):
        return "list"
    return None


_OK = {"float": {"float", "int", "bool"}, "int": {"int", "bool"}, "bool": {"bool", "int"},
       "str": {"str"}, "list": {"list"}}


def _type_errors(node, group):
    """按一组签名核对字面量类型，返回不匹配的 [(位置说明, 参数名, 期望, 实际)]。"""
    ps = group["params"]
    bad = []
    pairs = [(i, ps[i], a) for i, a in enumerate(node.args) if i < len(ps)]
    byname = {p["name"]: p for p in ps}
    pairs += [(None, byname[k.arg], k.value) for k in node.keywords if k.arg in byname]
    for i, p, a in pairs:
        t = _lit_type(a)
        if t is None or p["type"] == "any" or t in _OK.get(p["type"], {t}):
            continue
        bad.append((f"第 {i + 1} 个参数" if i is not None else "参数", p["name"], p["type"], t))
    return bad


def _split_top(s):
    parts, depth, cur = [], 0, ""
    for ch in s:
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return [p.strip() for p in parts]


def _arities(meth, sig):
    """返回签名的 [(必填个数, 最多个数, 参数名集合)]；有 *args 的返回 None（不检查）。"""
    out = []
    for m in re.finditer(re.escape(meth) + r"\(", sig):
        i, depth = m.end(), 1
        j = i
        while j < len(sig) and depth:
            depth += {"(": 1, ")": -1}.get(sig[j], 0)
            j += 1
        params = _split_top(sig[i:j - 1])
        if params and params[0].startswith("self"):
            params = params[1:]
        if any(p.startswith("*") for p in params):
            if sig.strip().startswith(meth + "(*args"):
                continue          # 重载函数的总签名行，具体重载在下面
            return None
        names = {p.split(":")[0].split("=")[0].strip() for p in params}
        out.append((sum(1 for p in params if "=" not in p), len(params), names))
    return out or None


def _var_classes(tree):
    var = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name):
            cls = K.CLASS_BY_LOWER.get(node.value.func.id.lower())
            if cls:
                for t in node.targets:
                    if isinstance(t, ast.Name):
                        var[t.id] = cls
    return var


def check(content):
    try:
        tree = ast.parse(content)
    except SyntaxError as e:
        return [f"第 {e.lineno} 行语法错误：{e.msg}" + (f"（{e.text.strip()}）" if e.text else "")]
    var = _var_classes(tree)
    probs = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)):
            continue
        v, meth = node.func.value.id, node.func.attr
        cls = var.get(v) or K.CLASS_BY_LOWER.get(v.lower())
        if not cls or cls not in K.SIG:
            continue
        if meth not in K.SIG[cls]:
            probs.append(f"第 {node.lineno} 行 {v}.{meth}：CDEM473 的 {cls} 没有这个函数，用 search_api 或 browse_api 找正确的名字。")
            continue
        if any(isinstance(a, ast.Starred) for a in node.args) or any(k.arg is None for k in node.keywords):
            continue
        ar = _arities(meth, K.SIG[cls][meth])
        if not ar:
            continue
        n = len(node.args) + len(node.keywords)
        if not any(lo <= n <= hi for lo, hi, _ in ar):
            want = "或".join(f"{lo}" if lo == hi else f"{lo}～{hi}" for lo, hi, _ in ar)
            probs.append(f"第 {node.lineno} 行 {v}.{meth}：传了 {n} 个参数，真实签名要 {want} 个。用 get_api 核对签名。")
            continue
        groups = [g for g in _overloads(cls, meth) if len(g["params"]) >= n]
        if not groups:
            continue
        errs = [_type_errors(node, g) for g in groups]
        if all(errs):
            pos, name, want, got = min(errs, key=len)[0]
            probs.append(f"第 {node.lineno} 行 {v}.{meth}：{pos} {name} 应该是{_NAMES.get(want, want)}，传的是{_NAMES.get(got, got)}。用 get_api 核对签名。")
    return probs
