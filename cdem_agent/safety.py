"""写入前的危险调用检查（1.7）。1.5 算东西、1.6 局部修改共用这一份规则。
用语法树查，认得别名：import os as o、from os import system、__import__("subprocess")、importlib.import_module(...)。
保留 os.chdir、os.path、os.makedirs、os.listdir 等常用安全调用。
2026-12-09 按用户要求放宽（对齐通用智能体）：放开 subprocess、os.remove/unlink/rmdir、shutil.move/copy、os.rename；
继续禁止 shutil.rmtree、eval/exec/compile、ctypes、网络库、os.system/popen/exec*/spawn*（跑命令请用 subprocess）。
加一条规则：模块整个禁用加进 BANNED_MODULES；只禁某个函数加进 BANNED_FUNCS。"""
import ast

# 整个模块禁止导入（进程、网络、底层调用）
BANNED_MODULES = {
    "socket", "ssl", "urllib", "urllib2", "urllib3", "requests", "httpx", "aiohttp",
    "http", "ftplib", "smtplib", "poplib", "imaplib", "telnetlib", "xmlrpc", "websocket", "websockets",
    "paramiko", "ctypes", "multiprocessing", "pty", "winreg", "webbrowser",
}

# 模块里只禁这些函数
BANNED_FUNCS = {
    "os": {"system", "popen", "removedirs", "kill", "killpg",
           "execl", "execle", "execlp", "execlpe", "execv", "execve", "execvp", "execvpe",
           "spawnl", "spawnle", "spawnlp", "spawnlpe", "spawnv", "spawnve", "spawnvp", "spawnvpe",
           "startfile", "fork", "forkpty", "posix_spawn", "posix_spawnp"},
    "shutil": {"rmtree"},
}

BANNED_BUILTINS = {"eval", "exec", "compile"}


def _top(name):
    return (name or "").split(".")[0]


def _mod_problem(mod, lineno):
    if _top(mod) in BANNED_MODULES:
        return f"第 {lineno} 行导入了 {mod}：不允许在脚本里启动进程、联网或调用底层接口。"
    return None


def check(content):
    """返回问题列表；空列表表示没发现危险调用。语法错误交给 precheck 报，这里不重复。"""
    try:
        tree = ast.parse(content or "")
    except (SyntaxError, ValueError):
        return []
    probs = []
    alias = {}      # 本地名字 -> 模块名（import os as o → o: os）
    funcs = {}      # 本地名字 -> (模块, 函数)（from os import system as s → s: (os, system)）
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                p = _mod_problem(a.name, node.lineno)
                if p:
                    probs.append(p)
                alias[a.asname or _top(a.name)] = a.name if a.asname else _top(a.name)
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            p = _mod_problem(node.module, node.lineno)
            if p:
                probs.append(p)
                continue
            mod = _top(node.module)
            for a in node.names:
                if a.name == "*" and mod in BANNED_FUNCS:
                    probs.append(f"第 {node.lineno} 行 from {node.module} import *：会带进 {mod} 里的危险函数，请按名字导入需要的函数。")
                elif a.name in BANNED_FUNCS.get(mod, ()):
                    probs.append(f"第 {node.lineno} 行导入了 {mod}.{a.name}：不允许删除文件或启动进程。")
                else:
                    funcs[a.asname or a.name] = (mod, a.name)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        if isinstance(f, ast.Name):
            if f.id in BANNED_BUILTINS:
                probs.append(f"第 {node.lineno} 行调用了 {f.id}()：不允许动态执行代码。")
            elif f.id == "__import__" or f.id == "import_module":
                arg = node.args[0] if node.args else None
                if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                    p = _mod_problem(arg.value, node.lineno)
                    if p:
                        probs.append(p)
                else:
                    probs.append(f"第 {node.lineno} 行用变量动态导入模块：不允许。")
        elif isinstance(f, ast.Attribute):
            base = f.value
            if isinstance(base, ast.Name):
                mod = _top(alias.get(base.id, base.id if base.id in BANNED_FUNCS else ""))
                if f.attr in BANNED_FUNCS.get(mod, ()):
                    probs.append(f"第 {node.lineno} 行调用了 {mod}.{f.attr}：不允许删除文件或启动进程。需要清理旧结果请告诉用户手动处理。")
                if base.id in alias and f.attr == "import_module":
                    arg = node.args[0] if node.args else None
                    if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                        p = _mod_problem(arg.value, node.lineno)
                        if p:
                            probs.append(p)
                    else:
                        probs.append(f"第 {node.lineno} 行用变量动态导入模块：不允许。")
    return list(dict.fromkeys(probs))
