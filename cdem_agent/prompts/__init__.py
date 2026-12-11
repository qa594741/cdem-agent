"""系统提示由 prompts/ 下的片段拼成，拼哪些由配置档决定。
片段：role（角色与场景）、python_rules（违反必出错的写法规则）、steps13（13 工作步要点）、
workflow（工作方式，程序会强制检查）、doc_hint（有技能文档时的说明）。"""
import os

from .. import libraries, skilldocs

HERE = os.path.dirname(os.path.abspath(__file__))


def part(name):
    with open(os.path.join(HERE, name + ".md"), encoding="utf-8", newline="") as f:
        return f.read()


def build(profile):
    text = "".join(part(p) for p in profile.prompt_parts)
    if "results" in profile.extra_tools:
        text += part("results")                     # 结果分析和报告（阶段 F）
    if profile.interactive:
        text += part("interact")                    # 有用户在线时才有的说明（ask_user、多轮修改）
    if profile.libraries:
        text += libraries.prompt_section(profile)   # 资料库第 1 级：只放库名和一句话说明
    if profile.skill_docs:
        text += part("doc_hint")
    if profile.inject_docs:
        text += "\n\n## 程序注入的必读文档"
        for i, rel in enumerate(profile.inject_docs):
            text += ("\n" if i == 0 else "\n\n") + f"### {os.path.basename(rel)}\n" + skilldocs.read_skill_doc(rel, limit=None)
    return text
