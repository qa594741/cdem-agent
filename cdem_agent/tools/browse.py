"""按目录浏览的工具：API 手册目录、工作步常用函数、资料库。默认不开放，由配置档的 extra_tools 打开。"""
import os
import re

from .. import catalog, libraries
from .. import knowledge as K
from .registry import tool

S = {"type": "string"}
STEP_DIR = os.path.join(K.SKILL, "references", "Modeling-Guide", "CDEM-Script-Workflow")
_PROMPTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "prompts")


def _extra(name):
    return lambda profile: name in profile.extra_tools


@tool("browse_api", "按目录浏览 CDEM API 手册：不填参数列出全部模块；填 module（如 blkdyn、dyna、bar、igeo）列出该模块的功能分类；再填 category（分类名里的词，如“边界”“接触面模型”）列出该分类下全部函数和一句话用途。不知道函数名时用它，知道了再用 get_api 查签名。",
      {"module": S, "category": S}, [], available=_extra("browse_api"))
def browse_api(ctx, module="", category=""):
    return catalog.browse(module, category)


def _step_lines():
    """13 工作步要点（prompts/steps13.md）按步号拆开。"""
    text = open(os.path.join(_PROMPTS, "steps13.md"), encoding="utf-8").read()
    return {m.group(1): m.group(0).strip() for m in re.finditer(r"^- (\d\d) .*$", text, re.M)}


@tool("workflow_step", "查 13 个工作步中某一步的常用函数、用途和对应的 API 文档。step 填两位步号（01～13）。函数参数仍要用 get_api 查。",
      {"step": S}, ["step"], available=_extra("workflow_step"))
def workflow_step(ctx, step):
    n = re.sub(r"\D", "", str(step)).zfill(2)[-2:]
    lines = _step_lines()
    if n not in lines:
        return "步号要填 01～13。"
    out = [lines[n]]
    f = next((x for x in os.listdir(STEP_DIR) if x.startswith(f"Step{n}")), None)
    if f:
        text = open(os.path.join(STEP_DIR, f), encoding="utf-8").read()
        sec = re.search(r"^## 常用接口\s*\n(.*?)(?=^## )", text, re.S | re.M)
        if sec:
            body = re.sub(r"\]\([^)]*\)", "]", sec.group(1)).strip()
            out.append(body)
        out.append(f"（完整写法：browse_docs 打开 cdem-skill/references/Modeling-Guide/CDEM-Script-Workflow/{f}）")
    return "\n\n".join(out)


@tool("browse_docs", "浏览资料库目录（技能文档、方法说明、报错处理、案例库等）：不填参数列出所有资料库；填 library 看该库的分类和文档；再填 folder 进入分类；填 query 按关键词找文档，填 tag 按标签筛选。返回文档路径、标题和一句话摘要。",
      {"library": S, "folder": S, "query": S, "tag": S}, [], available=_extra("browse_docs"))
def browse_docs(ctx, library="", folder="", query="", tag=""):
    return libraries.browse(ctx.profile, library, folder, query, tag)


@tool("open_doc", "打开资料库里的一篇文档。path 用 browse_docs 返回的完整路径（库名/相对路径）；文档很长时用 start 继续往下读。",
      {"path": S, "start": {"type": "integer"}}, ["path"], available=_extra("open_doc"))
def open_doc(ctx, path, start=0):
    text = libraries.open_doc(ctx.profile, path, int(start or 0))
    if text is None:
        return "没有这篇文档。先用 browse_docs 查路径（格式：库名/相对路径）。"
    ctx.session.docs_read.append(path)
    return text
