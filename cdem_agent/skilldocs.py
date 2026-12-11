"""技能文档的列出和读取。API 手册不在这里（已由 get_api 等工具提供）。"""
import os
import re

from . import knowledge as K

WORKFLOW_DIR = "references/Modeling-Guide/CDEM-Script-Workflow/"


def skill_docs(mode):
    """mode: None 不提供；"all" 全部技能文档；"no_workflow" 去掉 13 个工作步文档。"""
    if not mode:
        return []
    out = []
    for dp, _, fs in os.walk(K.SKILL):
        for f in fs:
            if f.endswith(".md"):
                rel = os.path.relpath(os.path.join(dp, f), K.SKILL).replace("\\", "/")
                if rel.startswith("references/api/"):
                    continue
                if mode == "no_workflow" and rel.startswith(WORKFLOW_DIR):
                    continue
                out.append(rel)
    return sorted(out)


def read_skill_doc(rel, limit=15000):
    """读技能文档。案例库脚本文件里去掉测试题对应的案例（防泄题，名单见 knowledge.EXCLUDE_CASES）。"""
    text = open(os.path.join(K.SKILL, rel), encoding="utf-8").read()
    if "Case-Library-Script" in rel:
        parts = re.split(r"(?m)^(?=### )", text)
        text = "".join(p for p in parts
                       if not (p.startswith("### ") and any(k in p.splitlines()[0] for k in K.EXCLUDE_CASES)))
    if limit and len(text) > limit:
        text = text[:limit] + f"\n…（文档共 {len(text)} 字，只显示前 {limit} 字；案例脚本请用 get_case 读单个案例）"
    return text
