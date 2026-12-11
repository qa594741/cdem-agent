"""命令行入口：python -m cdem_agent --profile qwen --task 题面.md --workdir 目录 [--files 网格...]"""
import argparse
import json
import os

from . import agent, profiles


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", default="qwen", choices=list(profiles.PROFILES))
    ap.add_argument("--model", help="覆盖配置档里的模型名（llm.MODELS 里的名字）")
    ap.add_argument("--task", required=True, help="题面 md 文件或直接一段文字")
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--files", nargs="*", default=[])
    ap.add_argument("--resume", action="store_true", help="接着 workdir 里保存的会话做；--task 作为用户的新消息")
    a = ap.parse_args()
    prof = profiles.get(a.profile)
    if a.model:
        prof = prof.with_(model=a.model)
    task = a.task
    if os.path.isfile(task):
        text = open(task, encoding="utf-8").read()
        if "## 1. 题面" in text:   # 题库文件只取"题面"一节
            text = text.split("## 1. 题面", 1)[1].split("\n## ", 1)[0].strip()
        task = text
    if a.files:
        task += "\n\n（我已把以下文件放在工作目录里：" + "、".join(os.path.basename(f) for f in a.files) + "）"
    r = agent.run(prof, task, a.workdir, a.files, resume=a.resume)
    print(json.dumps(r.summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
