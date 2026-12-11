"""资料库：把技能文档、以后加的论文、规范等按"库 → 目录 → 文档"组织起来，每篇文档有标题、一句话摘要和标签。
Agent 先看库清单和目录，再按需打开文档，不会一次全塞进上下文（技能的三级加载：名字和描述 → 目录 → 正文）。

加一个资料库：在 agent\\资料库\\ 下建一个文件夹，放一个 _library.json（{"description": "一句话说明这个库是什么、什么时候查"}），
再放 md 文档。子文件夹就是分类；文档开头可以写 YAML 头 `tags: [标签1, 标签2]` 加标签。不用改代码。
"""
import json
import os
import re
from dataclasses import dataclass, field

from . import knowledge as K
from . import skilldocs

USER_ROOT = os.path.join(K.ROOT, "资料库")


@dataclass
class Doc:
    path: str          # 库内相对路径（/ 分隔）
    title: str
    summary: str
    tags: list


@dataclass
class Library:
    name: str
    description: str
    root: str
    exclude_prefix: tuple = ()
    reader: object = None          # fn(相对路径) -> 文本；默认直接读文件
    docs: list = field(default_factory=list)

    def read(self, rel):
        if self.reader:
            return self.reader(rel)
        return open(os.path.join(self.root, rel), encoding="utf-8").read()


def _frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    return (m.group(1), text[m.end():]) if m else ("", text)


def _doc_info(root, rel):
    text = open(os.path.join(root, rel), encoding="utf-8", errors="replace").read()
    fm, body = _frontmatter(text)
    tags = []
    m = re.search(r"^tags:\s*\[(.*?)\]", fm, re.M)
    if m:
        tags = [t.strip(" '\"") for t in m.group(1).split(",") if t.strip()]
    title = next((l[2:].strip() for l in body.splitlines() if l.startswith("# ")), os.path.basename(rel))
    summary = ""
    for l in body.splitlines():
        s = l.strip().lstrip(">").strip()
        if s and not s.startswith(("#", "|", "<!--", "---", "```", "!")):
            summary = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)[:90]
            break
    folders = rel.split("/")[:-1]
    return Doc(rel, title, summary, folders + tags)


def _scan(lib):
    docs = []
    for dp, _, fs in os.walk(lib.root):
        for f in fs:
            if f.endswith(".md") and not f.startswith("_"):
                rel = os.path.relpath(os.path.join(dp, f), lib.root).replace("\\", "/")
                if not rel.startswith(lib.exclude_prefix):
                    docs.append(_doc_info(lib.root, rel))
    lib.docs = sorted(docs, key=lambda d: d.path)
    return lib


def _skill_library():
    fm, _ = _frontmatter(open(os.path.join(K.SKILL, "SKILL.md"), encoding="utf-8").read())
    m = re.search(r"description:\s*>-?\s*\n((?:\s+.+\n?)+)", fm)
    desc = " ".join(l.strip() for l in m.group(1).splitlines()) if m else "CDEM 技能文档"
    # API 手册不在这里，用 browse_api / get_api 查
    return _scan(Library("cdem-skill", desc, K.SKILL, exclude_prefix=("references/api/",),
                         reader=lambda rel: skilldocs.read_skill_doc(rel, limit=None)))


def _user_libraries():
    libs = []
    if not os.path.isdir(USER_ROOT):
        return libs
    for name in sorted(os.listdir(USER_ROOT)):
        root = os.path.join(USER_ROOT, name)
        meta = os.path.join(root, "_library.json")
        if os.path.isfile(meta):
            desc = json.load(open(meta, encoding="utf-8")).get("description", "")
            libs.append(_scan(Library(name, desc, root)))
    return libs


def load_all(extra_roots=()):
    libs = [_skill_library()] + _user_libraries()
    for root in extra_roots:
        meta = json.load(open(os.path.join(root, "_library.json"), encoding="utf-8"))
        libs.append(_scan(Library(os.path.basename(root), meta.get("description", ""), root)))
    return {l.name: l for l in libs}


LIBRARIES = load_all()


def available(profile):
    if "*" in profile.libraries:
        return list(LIBRARIES.values())
    return [LIBRARIES[n] for n in profile.libraries if n in LIBRARIES]


def prompt_section(profile):
    """第 1 级：系统提示里只放每个库的名字和一句话说明。"""
    libs = available(profile)
    if not libs:
        return ""
    lines = ["\n## 资料库", "需要方法说明、工作步写法、报错处理、案例做法时，用 browse_docs 浏览目录（库 → 分类 → 文档标题和摘要），再用 open_doc 打开需要的那一篇；不要一次打开很多篇。文档里的函数参数仍以 get_api 为准。"]
    for l in libs:
        lines.append(f"- {l.name}（{len(l.docs)} 篇）：{l.description}")
    return "\n".join(lines) + "\n"


def browse(profile, library="", folder="", query="", tag=""):
    libs = {l.name: l for l in available(profile)}
    if not library:
        return "资料库：\n" + "\n".join(f"- {n}（{len(l.docs)} 篇）：{l.description}" for n, l in libs.items()) \
            + "\n用 browse_docs(library=库名) 看目录。"
    lib = libs.get(library)
    if not lib:
        return f"没有资料库 {library}。可选：" + "、".join(libs)
    if query or tag:
        rows = lib.docs
        if tag:
            rows = [d for d in rows if any(tag in t for t in d.tags)]
        if query:
            rows = sorted(rows, key=lambda d: -K.score(query, d.title + d.summary + " ".join(d.tags)))[:10]
        return "\n".join(f"- {library}/{d.path}：{d.title} —— {d.summary}" for d in rows[:15]) or "没有匹配的文档。"
    prefix = folder.strip("/") + "/" if folder.strip("/") else ""
    subs, here = {}, []
    for d in lib.docs:
        if not d.path.startswith(prefix):
            continue
        rest = d.path[len(prefix):]
        if "/" in rest:
            subs[rest.split("/")[0]] = subs.get(rest.split("/")[0], 0) + 1
        else:
            here.append(d)
    if not subs and not here:
        return f"{library} 里没有目录 {folder}。"
    out = [f"{library}/{prefix}"]
    out += [f"- [分类] {prefix}{s}/（{n} 篇）" for s, n in sorted(subs.items())]
    out += [f"- {library}/{d.path}：{d.title} —— {d.summary}" for d in here]
    return "\n".join(out)


def open_doc(profile, path, start=0, size=15000):
    lib_name, _, rel = path.replace("\\", "/").strip("/").partition("/")
    lib = {l.name: l for l in available(profile)}.get(lib_name)
    if not lib or rel not in {d.path for d in lib.docs}:
        return None
    text = lib.read(rel)
    part = text[start:start + size]
    if start + size < len(text):
        part += f"\n…（全文 {len(text)} 字，已显示 {start}～{start + size}；继续读用 open_doc(path, start={start + size})）"
    return part
