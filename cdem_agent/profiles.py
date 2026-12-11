"""配置档：同一套核心，按模型换提示片段、工具组合、限额、中间件。
加一个模型 = 在 PROFILES 里加一项（模型名见 llm.MODELS）。"""
from dataclasses import dataclass, field, replace


@dataclass(frozen=True)
class Limits:
    max_turns: int = 40      # 测试用限额；产品里用完应停下来问用户（阶段 D）
    max_runs: int = 6        # 试跑次数上限
    max_sec: int = 300       # 模型工作时间上限（不含试跑求解时间）
    warn_frac: float = 0.7   # 用到这个比例时提醒交付


@dataclass(frozen=True)
class Profile:
    name: str
    model: str                                  # llm.MODELS 里的名字
    # 系统提示片段（prompts/ 下的文件名，按顺序拼接）
    prompt_parts: tuple = ("role", "python_rules", "workflow")
    skill_docs: str = ""                        # "" 不提供技能文档；"all"；"no_workflow"（旧的 list_docs/read_doc，实验用）
    inject_docs: tuple = ()                     # 直接注入系统提示的技能文档（相对路径）
    libraries: tuple = ()                       # 开放的资料库名；"*" 表示全部（libraries.py）
    extra_tools: tuple = ()                     # 默认不开放、按配置档打开的工具（browse_api 等）
    context_tokens: int = 128000                # 模型上下文窗口估计值，压缩按它的比例触发
    interactive: bool = False                   # 有用户在线：开放 ask_user、限额用完时问用户是否继续（chat 打开，批量测试关闭）
    finish_assumptions: bool = False            # 1.4：finish 交付 CDEM 脚本必须带假设参数清单（产品打开；实验组关闭，保持和原型一致）
    trial_isolation: bool = False              # 试跑放到任务目录的 _trial/run_NN/ 里，输出不落在任务目录根下
    limits: Limits = field(default_factory=Limits)
    # 依次挂在循环上的中间件（middleware.MIDDLEWARES 里的名字）
    middlewares: tuple = ("plan_before_script", "compact_v0", "ready_autofinish", "time_limit", "plan_nudge")

    def with_(self, **kw):
        return replace(self, **kw)


P_PARTS = ("role", "python_rules", "steps13", "workflow")   # 重构前原型（r5 的 P 组）的提示

# 阶段 B 起的产品配置：系统提示只放方向和硬规则，细节由工具和资料库按需取
PRODUCT_TOOLS = ("browse_api", "workflow_step", "browse_docs", "open_doc", "results")   # results：阶段 F 的读结果、画图、报告工具
PRODUCT_MW = ("permissions", "plan_before_script", "precheck_write", "untrusted_wrap", "context_v1",
              "runs_handback", "ready_autofinish", "time_limit", "plan_nudge")
_product = Profile(name="", model="", finish_assumptions=True,prompt_parts=("role", "python_rules", "workflow_v2"),
                   libraries=("*",), extra_tools=PRODUCT_TOOLS, middlewares=PRODUCT_MW, trial_isolation=True)

PROFILES = {
    # qwen 需要 13 工作步提示：s1 里去掉后试跑次数从 11 次涨到 20 次（实验结果/对比报告.md）。
    # 现在只放步骤顺序（steps_brief），各步常用函数改由 workflow_step 工具按需查
    "qwen": _product.with_(name="qwen", model="qwen2", prompt_parts=("role", "python_rules", "steps_brief", "workflow_v2")),
    # gpt 不依赖 13 步提示：s1 A 组 10 题每题 1 次试跑通过，检查点 85/89（r5 注入时 87/89）
    "gpt": _product.with_(name="gpt", model="gpt6.1q"),
    # 有用户在线的对话版（命令行 chat）：开放 ask_user，限额用完问用户，覆盖用户文件要确认
    "qwen_chat": _product.with_(name="qwen_chat", model="qwen2", interactive=True,
                                prompt_parts=("role", "python_rules", "steps_brief", "workflow_v2")),
    "gpt_chat": _product.with_(name="gpt_chat", model="gpt6.1q", interactive=True),
    # 重构前原型的原样配置，阶段 C 回归时作对照
    "qwen_proto": Profile(name="qwen_proto", model="qwen2", prompt_parts=P_PARTS),
}


def get(name):
    return PROFILES[name]
