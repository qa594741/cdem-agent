"""模型接口：公司转发站的 Responses 接口（/v1/responses）。key 从 agent\\.env 读取，不打印。"""
import json
import os
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # D:\File\CDEM\agent

MODELS = {
    # 2026-12-05 用户指定：以后测试用 qwen4-max 和 deepseek-v4-pro-0813
    "qwen": ("KEY_QWEN", "qwen4-max"),
    "deepseek": ("KEY_DEEPSEEK", "deepseek-v4-pro-0813"),
    # 旧模型，留着做对照
    "qwen3.7": ("KEY_QWEN", "qwen3.7-plus"),
    "deepseek-v4": ("KEY_DEEPSEEK", "deepseek-v4-pro"),
    "deepseek-flash": ("KEY_DEEPSEEK", "deepseek-v4.1-flash"),
    "gpt": ("KEY_GPT", "gpt-6.2-sol"),
    # 2026-12-05 用户要求下一轮再测这三个
    "ds-flash1017": ("KEY_DEEPSEEK", "deepseek-v4.1-flash-1017"),
    "gpt6.1": ("KEY_GPT", "gpt-6.1-sol"),
    "gpt6": ("KEY_GPT", "gpt-6-sol"),
    # 2026-12-06 原转发站因代理关闭不可用，换新站（第三项是 .env 里的地址变量名）
    "qwen2": ("KEY_QWEN2", "Qwen4-Max", "BASE_QWEN2"),
    "gpt6.1b": ("KEY_GPT2", "gpt-6.1-sol", "BASE_GPT2"),
    # gpt 站 2026-12-06 返回 502 上游不可用；qwen 站也提供 GPT-6.1-Sol，先用它
    "gpt6.1q": ("KEY_QWEN2", "GPT-6.1-Sol", "BASE_QWEN2"),
}


def load_env():
    env = {}
    with open(os.path.join(ROOT, ".env"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k] = v
    return env


class LLM:
    def __init__(self, name):
        env = load_env()
        spec = MODELS[name]
        keyname, self.model = spec[0], spec[1]
        self.name = name
        self.key = env[keyname]
        self.base = env[spec[2]] if len(spec) > 2 else env["CDEM_LLM_BASE_URL"]

    def respond(self, instructions, input_items, tools, timeout=300):
        """发一次请求，返回 (输出条目列表, usage)。限流/网关错误自动重试。"""
        body = {"model": self.model, "instructions": instructions,
                "input": input_items, "tools": tools}
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        last = None
        for attempt in range(5):
            req = urllib.request.Request(
                self.base + "/responses", data=data,
                headers={"Authorization": "Bearer " + self.key, "Content-Type": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=timeout) as f:
                    out = json.load(f)
                return out.get("output", []), out.get("usage", {})
            except urllib.error.HTTPError as e:
                last = f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:500]}"
                # 404 也重试：2026-12-05 转发站(frp)临时返回过 404 错误页
                if e.code not in (404, 429, 500, 502, 503, 504):
                    break
            except Exception as e:  # 超时、断线
                last = repr(e)
            time.sleep(5 * (attempt + 1))
        raise RuntimeError("模型请求失败: " + str(last))


def split_output(items):
    """把模型输出拆成 (文字, 工具调用列表, 需要放回对话的条目)。
    推理条目不放回，避免部分模型拒收。"""
    texts, calls, keep = [], [], []
    for it in items:
        t = it.get("type")
        if t == "message":
            txt = "".join(c.get("text", "") for c in it.get("content", []) if c.get("type") in ("output_text", "text"))
            if txt:
                texts.append(txt)
                keep.append({"role": "assistant", "content": txt})
        elif t == "function_call":
            calls.append(it)
            keep.append({"type": "function_call", "call_id": it["call_id"],
                         "name": it["name"], "arguments": it.get("arguments", "{}")})
    return "\n".join(texts), calls, keep
