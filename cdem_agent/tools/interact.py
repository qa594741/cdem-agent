"""和用户交互的工具。只在有用户在线的配置档（interactive=True，例如 chat）里开放。"""
from .registry import tool

S = {"type": "string"}


@tool("ask_user", "向用户提问，用于缺少关键参数（材料、边界、载荷、尺寸、计算时长等）、要求有歧义、或有几种做法需要用户选的时候。"
      "options 给出 2～4 个具体选项（用户也可以自己输入别的答案）。一次只问一件事；能从资料里查到、或可以选常用值并在答复里说明的，不要问。",
      {"question": S, "options": {"type": "array", "items": S}}, ["question"], risk="state",
      available=lambda profile: profile.interactive)
def ask_user(ctx, question, options=()):
    ctx.state["asked"] = ctx.state.get("asked", 0) + 1
    if ctx.state["asked"] > 5:
        return "这次任务已经问了 5 个问题。剩下的不确定项选合理值，在最后的答复里说明。"
    ans = ctx.ask_user(question, list(options or []))
    if ans is None:
        return "（现在没有用户可以回答）选一个合理值继续做，在最后的答复里说明你的假设。"
    return f"用户回答：{ans}"
