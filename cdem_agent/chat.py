"""命令行多轮对话：python -X utf8 -m cdem_agent.chat --profile qwen_chat --workdir 任务目录 [--files 网格...]
每次输入一段话，Agent 做完一轮任务后等你的下一句（例如"把网格加密一倍"）。输入 /exit 退出。
Agent 要问你问题或要你确认操作时，会列出编号选项：输入编号选，也可以直接打字回答。
会话每轮存档，下次用同一个 --workdir 再启动就接着上次的对话。"""
import argparse
import os

from . import agent, profiles
from .session import Session


def ask_console(question, options):
    print("\n【Agent 提问】" + question)
    for i, o in enumerate(options, 1):
        print(f"  {i}. {o}")
    ans = input("你的回答> ").strip()
    if ans.isdigit() and 1 <= int(ans) <= len(options):
        return options[int(ans) - 1]
    return ans


def show(ev):
    t = ev["type"]
    if t == "tool":
        print(f"  · {ev['name']} {ev['args'][:80]}")
    elif t == "compact":
        print(f"  · （较早的对话已总结，原文存在 {ev['history_file']}）")
    elif t == "permission" and ev["effect"] == "deny":
        print(f"  · 已拦截：{ev['reason']}")
    elif t == "show_file":
        print(f"  · 【图片】{ev['path']}")
    elif t == "auto_finish":
        print(f"  · 脚本 {ev['script']} 已通过全部检查，自动交付")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", default="qwen_chat", choices=[n for n, p in profiles.PROFILES.items() if p.interactive])
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--files", nargs="*", default=[])
    a = ap.parse_args()
    prof = profiles.get(a.profile)
    resume = os.path.isfile(os.path.join(a.workdir, Session.STATE_FILE))
    if resume:
        print(f"接着 {a.workdir} 里上次的对话。")
    files = a.files
    while True:
        try:
            text = input("\n你> ").strip()
        except EOFError:
            break
        if text in ("/exit", "/quit"):
            break
        if not text:
            continue
        if files:
            text += "\n\n（我已把以下文件放在工作目录里：" + "、".join(os.path.basename(f) for f in files) + "）"
        r = agent.run(prof, text, a.workdir, files, resume=resume, on_event=show, on_ask=ask_console)
        files, resume = [], True
        s = r.summary
        if s["kind"] == "timeout_or_turns":
            print(f"\nAgent> （本轮用完 {s['turns']} 轮还没做完，进度已存档。输入“继续”接着做，或补充要求。）")
        else:
            print("\nAgent> " + (s["answer"] or "（没有给出答复）"))
        if s["script"]:
            print(f"（交付的脚本：{os.path.join(a.workdir, s['script'])}）")
        if s.get("report"):
            print(f"（交付的报告：{os.path.join(a.workdir, s['report'])}）")


if __name__ == "__main__":
    main()
