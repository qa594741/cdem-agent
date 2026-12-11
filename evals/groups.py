"""技能对比实验的分组（实验设计_技能对比.md 第 3.1 节），用配置档开关表达。测试专用，不进核心包。"""
from cdem_agent.profiles import P_PARTS, Profile

INJECT_D = ("SKILL.md", "references/Modeling-Guide/CDEM-Script-Workflow/CDEM-Workflow.md")

GROUPS = {
    "P": "原型默认：注入 13 工作步要点，不给技能文档",
    "A": "无技能：只有查 API、搜案例等工具",
    "B": "完整技能：可用 list_docs/read_doc 自由读技能文档",
    "C": "去工作步：同 B，但拿掉 CDEM-Script-Workflow 目录",
    "D": "程序注入：同 B，另把 SKILL.md 和 CDEM-Workflow.md 直接放进系统提示",
}


def profile_for(group, model):
    base = Profile(name=f"{group}_{model}", model=model)
    return {
        "P": base.with_(prompt_parts=P_PARTS),
        "A": base,
        "B": base.with_(skill_docs="all"),
        "C": base.with_(skill_docs="no_workflow"),
        "D": base.with_(skill_docs="all", inject_docs=INJECT_D),
    }[group]
