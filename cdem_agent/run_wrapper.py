"""试跑包装器：在 CDEM473 里运行用户脚本，但把求解压短，只看能不能跑通。
用法: python run_wrapper.py 脚本.py [最大步数]

压缩规则（用户 2026-12-05 定）：
- 小网格跑满 MAX_STEPS 步（默认 1000）。
- 大网格只要能跑起来就行：分段求解，每段 CHUNK 步；一次求解调用累计超过 TIME_BUDGET 秒就停，
  但至少跑 MIN_STEPS 步。这样不用事先知道网格多大，跑得慢的模型自动少跑。
"""
import runpy
import sys
import time

import cdem

MAX_STEPS = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
MIN_STEPS = 50
CHUNK = 50
TIME_BUDGET = 30  # 秒，每次 Solve/DynaCycle 调用的试跑时间上限
_solve, _cycle = cdem.Dyna.Solve, cdem.Dyna.DynaCycle


def _run_chunks(step_fn, total):
    """分段跑 total 步；超时就提前停（至少 MIN_STEPS 步）。返回实际步数。"""
    done, t0, ret = 0, time.time(), None
    while done < total:
        n = min(CHUNK, total - done)
        ret = step_fn(n)
        done += n
        if done >= MIN_STEPS and time.time() - t0 > TIME_BUDGET:
            break
    return done, time.time() - t0, ret


def solve(self, *args):
    want = int(args[0]) if args else MAX_STEPS
    total = min(want, MAX_STEPS)
    done, sec, ret = _run_chunks(lambda n: _solve(self, n), total)
    print(f"[试跑] Solve({args[0] if args else ''}) 压缩为 {done} 步（{sec:.0f} 秒）", flush=True)
    return ret


def dyna_cycle(self, t, *rest):
    # 按步数分段（Solve），不按时长分段：开了自动时步时实际时步远小于 Time_Step 读数，
    # 按"n×dt 秒"跑会远超 n 步（2026-12-06 qwen T08 一次试跑跑了 1400+ 步、9 分钟停不下来）
    dt = self.GetValue("Time_Step", 1)
    if dt and dt > 0:
        total = max(1, min(int(round(t / dt)), MAX_STEPS))
        done, sec, ret = _run_chunks(lambda n: _solve(self, n), total)
        print(f"[试跑] DynaCycle({t}) 压缩为 {done} 步（时步读数 {dt:g}，用时 {sec:.0f} 秒）", flush=True)
        return ret
    done, sec, ret = _run_chunks(lambda n: _solve(self, n), MAX_STEPS)
    print(f"[试跑] DynaCycle({t}) 自动时步，改为求解 {done} 步（{sec:.0f} 秒）", flush=True)
    return ret


cdem.Dyna.Solve = solve
cdem.Dyna.DynaCycle = dyna_cycle
sys.argv = [sys.argv[1]]
runpy.run_path(sys.argv[0], run_name="__main__")
