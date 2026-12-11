"""在本机 CDEM473 里试跑脚本，并判断是否通过。"""
import os
import subprocess
import time

from . import knowledge as K

PYTHON = r"E:\Program\Anaconda3\envs\CDEM473\python.exe"
WRAPPER = os.path.join(K.HERE, "run_wrapper.py")

# 求解器的静默错误靠这些词发现（加一类新错误就在这里加一条）
BAD_PATTERNS = ["no element", "Error. Command", "error!", "Failed to run", "Usage:", "这样的Set变量", "请检查", "计算发散"]

# 不传给脚本进程的环境变量（模型密钥等）。阶段 D 做完整的任务目录隔离时再扩充。
_SECRET_PREFIXES = ("KEY_", "BASE_", "CDEM_LLM_", "OPENAI_", "ANTHROPIC_")


def _decode(b):
    out = []
    for line in b.split(b"\n"):
        try:
            out.append(line.decode("utf-8"))
        except UnicodeDecodeError:
            out.append(line.decode("gbk", "replace"))
    return "\n".join(out)


def _child_env():
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(_SECRET_PREFIXES)}
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def run(path, cwd, timeout):
    t = time.time()
    try:
        r = subprocess.run([PYTHON, "-X", "utf8", WRAPPER, path], cwd=cwd, capture_output=True, timeout=timeout,
                           env=_child_env())
        return {"code": r.returncode, "stdout": _decode(r.stdout), "stderr": _decode(r.stderr), "raw": r.stdout,
                "sec": time.time() - t, "timeout": False}
    except subprocess.TimeoutExpired as e:
        return {"code": None, "stdout": _decode(e.stdout or b""), "stderr": _decode(e.stderr or b""),
                "sec": timeout, "timeout": True}


def judge(res):
    out, err = res["stdout"], res["stderr"]
    lines = [l for l in out.splitlines() if l.strip() and not l.startswith("时步 =")]
    alt = res.get("raw", b"").decode("gbk", "replace")  # 求解器的中文警告是 GBK，常和 UTF-8 混在同一行
    bad = [l.strip() for l in (out + "\n" + alt).splitlines() if any(b in l for b in BAD_PATTERNS)]
    bad = list(dict.fromkeys(bad))
    finished = "求解结束" in out
    ok = res["code"] == 0 and finished and not bad and not res["timeout"]
    rep = [f"退出码 {res['code']}，用时 {res['sec']:.0f} 秒" + ("（超时被终止）" if res["timeout"] else "")]
    if err.strip():
        rep.append("【Python 报错】\n" + "\n".join(err.strip().splitlines()[-25:]))
    if bad:
        rep.append("【求解器报错/警告】\n" + "\n".join(bad[:15]))
    if res["code"] == 0 and not finished and not res["timeout"]:
        rep.append("【注意】输出里没有“本次求解结束”，求解没有真正执行。")
    # 1.8：首个报错前 5 行、后 10 行 + 末尾 12 行；两段相邻或重叠就合并
    tail_from = max(0, len(lines) - 12)
    idx = next((i for i, l in enumerate(lines) if any(b in l for b in BAD_PATTERNS)), None)
    if idx is not None:
        s, e = max(0, idx - 5), idx + 11
        if e >= tail_from:
            tail_from = min(tail_from, s)
        else:
            rep.append("【首个报错前后】\n" + "\n".join(lines[s:e]))
            rep.append(f"…（省略 {tail_from - e} 行）…")
    rep.append("【输出末尾】\n" + "\n".join(lines[tail_from:]))
    return ok, "\n".join(rep)
