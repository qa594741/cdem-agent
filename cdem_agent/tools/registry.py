"""工具注册表。加一个工具 = 写一个带 @tool 装饰的函数，放进 tools/ 下的模块（新模块要在 tools/__init__.py 导入一行）。

每个工具声明：名字、给模型看的说明、参数、必填参数、风险等级、在哪些配置档里可用。
风险等级给阶段 D 的权限规则用（现在只登记，不拦截）：
- read        只读（查 API、读文件）
- state       只改会话状态（提交计划、交付）
- write_local 在任务目录内写文件
- run_local   在本机运行求解器试跑
"""
from dataclasses import dataclass, field
from typing import Callable

RISKS = ("read", "state", "write_local", "run_local")


@dataclass
class Tool:
    name: str
    description: str
    params: dict
    required: list
    risk: str
    fn: Callable
    available: Callable = field(default=lambda profile: True)
    variant: Callable = None   # fn(profile) -> {"description":..., "params":...} 或 None；按配置档改说明/参数，实验组保持原样

    def spec(self, profile=None):
        """Responses 接口的工具定义格式。"""
        v = (self.variant(profile) if self.variant and profile is not None else None) or {}
        desc, params = v.get("description", self.description), v.get("params", self.params)
        return {"type": "function", "name": self.name, "description": desc,
                "parameters": {"type": "object", "properties": params, "required": list(self.required)}}


REGISTRY: dict = {}   # 名字 -> Tool，按注册顺序排列（也就是给模型看的顺序）


def tool(name, description, params=None, required=(), risk="read", available=None, variant=None):
    """把函数注册成工具。函数签名为 fn(ctx, **参数)，返回给模型看的文字。"""
    assert risk in RISKS, f"未知风险等级 {risk}"

    def deco(fn):
        REGISTRY[name] = Tool(name, description, params or {}, list(required), risk, fn,
                              available or (lambda profile: True), variant)
        return fn
    return deco


def get(name, profile):
    t = REGISTRY.get(name)
    return t if t and t.available(profile) else None


def specs(profile):
    return [t.spec(profile) for t in REGISTRY.values() if t.available(profile)]
