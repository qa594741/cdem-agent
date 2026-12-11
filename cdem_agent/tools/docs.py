"""技能文档工具。只在配置档 skill_docs 不为空时出现（技能对比实验的 B/C/D 组）。"""
from .. import skilldocs
from .registry import tool

S = {"type": "string"}


def _has_docs(profile):
    return bool(profile.skill_docs)


@tool("list_docs", "列出 CDEM 技能文档（相对路径）。folder 可选，只列某个目录下的。", {"folder": S}, [],
      available=_has_docs)
def list_docs(ctx, folder=""):
    docs = skilldocs.skill_docs(ctx.profile.skill_docs)
    if folder:
        docs = [d for d in docs if d.startswith(folder.strip("/"))]
    return "\n".join(docs) or "没有这个目录。"


@tool("read_doc", "读取一份 CDEM 技能文档，path 用 list_docs 返回的相对路径。", {"path": S}, ["path"],
      available=_has_docs)
def read_doc(ctx, path):
    path = path.replace("\\", "/").lstrip("./")
    if path not in skilldocs.skill_docs(ctx.profile.skill_docs):
        return "没有这个文档（或本组不提供）。先用 list_docs 查路径。"
    ctx.session.docs_read.append(path)
    return skilldocs.read_skill_doc(path)
