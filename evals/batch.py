"""批量跑题库并判分（测试专用）。在 agent 目录下运行：
  python -X utf8 -m evals.batch --profile qwen [--tasks T01 T02] [--tag r7]
  python -X utf8 -m evals.batch --group B --model qwen2 --selfeval --tag s2   （技能对比实验）
（重构前的原型 proto/batch.py 仍可用，结果在 proto/runs/）
结果：evals/runs/<tag>/<名字>/<题号>/，汇总 summary.json。"""
import argparse
import glob
import json
import os
import traceback

from cdem_agent import agent, llm as L, profiles
from . import bank, groups

HERE = os.path.dirname(os.path.abspath(__file__))

SELFEVAL = """（实验自评，不再调用工具，直接用文字回答）
1. 你读了技能里的哪些文档？哪些对写出这个脚本真正有帮助，具体帮在哪一步？
2. 哪些内容你觉得没必要看，本来就知道？
3. 哪些地方说得不清楚、互相矛盾，或者让你写错了？
4. 你有没有跳过某个技能要求你做的步骤？为什么？"""


def selfeval(res, workdir):
    mws = res.ctx and agent.MW.build(res.ctx.profile.middlewares)
    try:
        items = agent.prepare_items(res.ctx, mws, res.items) + [{"role": "user", "content": SELFEVAL}]
        out, _ = res.client.respond(res.system, items, [])
        text, _, _ = L.split_output(out)
    except Exception as e:  # 自评失败不影响主结果
        text = f"（自评请求失败：{e}）"
    with open(os.path.join(workdir, "selfeval.md"), "w", encoding="utf-8") as f:
        f.write(f"# 自评（{res.client.model}，{res.summary['group']} 组）\n\n读过的文档：{res.summary['docs_read']}\n\n{text}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", choices=list(profiles.PROFILES), help="产品配置档")
    ap.add_argument("--group", choices=list(groups.GROUPS), help="技能对比实验分组（和 --model 一起用）")
    ap.add_argument("--model", help="llm.MODELS 里的名字；配合 --group，或覆盖 --profile 的模型")
    ap.add_argument("--tasks", nargs="*", default=sorted(bank.FILES))
    ap.add_argument("--tag", default="r7")
    ap.add_argument("--selfeval", action="store_true")
    a = ap.parse_args()
    if a.group:
        prof, label = groups.profile_for(a.group, a.model), a.group
        name = f"{a.group}_{a.model}"
    else:
        prof = profiles.get(a.profile or "qwen")
        if a.model:
            prof = prof.with_(model=a.model)
        label, name = prof.name, f"{prof.name}_{prof.model}"
    out_dir = os.path.join(HERE, "runs", a.tag, name)
    os.makedirs(out_dir, exist_ok=True)
    sum_path = os.path.join(out_dir, "summary.json")
    results = json.load(open(sum_path, encoding="utf-8")) if os.path.exists(sum_path) else {}
    for tid in a.tasks:
        path = bank.task_file(tid)
        files = [os.path.join(bank.CASE_ROOT, f) for f in bank.FILES[tid]]
        wd = os.path.join(out_dir, tid)
        print(f"===== {name} {tid} =====", flush=True)
        try:
            res = agent.run(prof, bank.task_text(path, files), wd, files, label=label)
            s = res.summary
            if a.selfeval and prof.skill_docs:
                selfeval(res, wd)
        except Exception:
            s = {"finished": False, "error": traceback.format_exc()[-1500:]}
        # 题库每题都要交脚本：拒答、只回文字都算没交付
        s["finished"] = bool(s.get("finished") and s.get("script"))
        script = ""
        if s.get("script"):
            script = open(os.path.join(wd, s["script"]), encoding="utf-8").read()
        else:  # 没交付：拿最后写的 .py 来判分，看差多少
            pys = sorted(glob.glob(os.path.join(wd, "*.py")), key=os.path.getmtime)
            if pys:
                script = open(pys[-1], encoding="utf-8").read()
        s["checkpoints"], s["missed"] = bank.score_script(tid, script)
        results[tid] = s
        json.dump(results, open(sum_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"----- {tid}: finished={s.get('finished')} auto={s.get('auto')} runs={s.get('runs')} cp={s['checkpoints']} "
              f"tokens={s.get('input_tokens')} sec={s.get('sec')} work={s.get('work_sec')} "
              f"ready_work={s.get('ready_work_sec')}", flush=True)


if __name__ == "__main__":
    main()
