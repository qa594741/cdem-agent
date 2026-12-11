"""一次任务的工作目录和状态（程序记账，模型改不了）。"""
import hashlib
import json
import os
import shutil

from . import checks


def content_hash(text):
    return hashlib.md5(text.encode("utf-8")).hexdigest()


class Session:
    def __init__(self, workdir, profile):
        self.profile = profile
        self.dir = os.path.abspath(workdir)
        os.makedirs(self.dir, exist_ok=True)
        self.queried = set()       # 用 get_api 查过的 (类, 方法)
        self.plan = None
        self.passed = {}           # 文件名 -> 最近一次试跑通过时的内容 hash
        self.passed_content = {}   # 文件名 -> 试跑通过时的内容（通过后又改坏，自动交付时恢复这一版）
        self.runs = 0
        self.run_sec = 0.0         # 试跑累计用时，不计入模型工作时间
        self.ready = None          # 已试跑通过且关口全过、可以直接交付的脚本名
        self.gave_up_warned = False
        self.finished = None       # finish 通过后的结果
        self.dirty_scripts = set() # 写过但还没通过试跑的脚本
        self.docs_read = []        # 读过的技能文档（按顺序，含重复）
        self.user_files = set()    # 用户提供的文件（覆盖前要问）
        self.agent_files = set()   # Agent 自己写的文件
        self.always_allow = set()  # 用户选了"总是允许"的权限规则键
        self.extra_runs = 0        # 用户同意追加的试跑次数

    # ---------- 文件 ----------
    def path(self, name):
        return os.path.join(self.dir, os.path.basename(name))

    def read_text(self, name):
        return open(self.path(name), encoding="utf-8").read()

    # ---------- 交付相关 ----------
    def gate(self, content):
        return checks.gate(self, content)

    def check_ready(self):
        """有没有脚本当前内容已试跑通过、关口也全过（例如试跑后补查了 get_api）。"""
        if self.ready:
            return self.ready
        for name, h in self.passed.items():
            p = self.path(name)
            if os.path.isfile(p):
                content = open(p, encoding="utf-8").read()
                if content_hash(content) == h and not self.gate(content):
                    self.ready = name
                    return name
        return None

    def auto_finish(self):
        """脚本就绪后模型没有立即 finish：恢复通过的那一版并直接交付。"""
        name = self.ready
        p = self.path(name)
        if not os.path.isfile(p) or content_hash(open(p, encoding="utf-8").read()) != self.passed[name]:
            with open(p, "w", encoding="utf-8") as f:
                f.write(self.passed_content[name])
        self.finished = {"answer": "（程序自动交付：脚本试跑通过后模型没有立即调用 finish）",
                         "script": name, "kind": "script", "auto": True}

    def started_script_work(self):
        # 只看 Agent 自己写的脚本：用户带来的脚本（例如要分析结果、写报告）不算"开始写脚本"
        # 1.2：只算 CDEM 脚本，普通后处理脚本不算
        return self.plan is not None or any(f.endswith(".py") and self.is_cdem_file(f) for f in self.agent_files)

    def is_cdem_file(self, name):
        p = self.path(name)
        if not os.path.isfile(p):
            return False
        return checks.is_cdem_script(open(p, encoding="utf-8", errors="replace").read())

    # ---------- 脚本版本（每次写 .py 都留一份，可以回退） ----------
    def save_version(self, name, content):
        vdir = os.path.join(self.dir, "_versions")
        os.makedirs(vdir, exist_ok=True)
        stem, ext = os.path.splitext(os.path.basename(name))
        n = len([f for f in os.listdir(vdir) if f.startswith(stem + "_v")]) + 1
        p = os.path.join(vdir, f"{stem}_v{n:02d}{ext}")
        with open(p, "w", encoding="utf-8") as f:
            f.write(content)
        return os.path.basename(p)

    def versions(self, name):
        vdir = os.path.join(self.dir, "_versions")
        stem = os.path.splitext(os.path.basename(name))[0]
        return sorted(f for f in os.listdir(vdir) if f.startswith(stem + "_v")) if os.path.isdir(vdir) else []

    # ---------- 存档与恢复 ----------
    STATE_FILE = "session_state.json"

    def state(self):
        return {"profile": self.profile.name, "dir": self.dir, "queried": sorted(map(list, self.queried)),
                "plan": self.plan, "passed": self.passed, "passed_content": self.passed_content,
                "runs": self.runs, "run_sec": self.run_sec, "ready": self.ready,
                "gave_up_warned": self.gave_up_warned, "finished": self.finished,
                "dirty_scripts": sorted(self.dirty_scripts), "docs_read": self.docs_read,
                "user_files": sorted(self.user_files), "agent_files": sorted(self.agent_files),
                "always_allow": sorted(self.always_allow), "extra_runs": self.extra_runs}

    def save(self, items, ctx_state=None, name=STATE_FILE):
        """每轮存一次：先写临时文件再改名，中途断电也不会留下半个文件。"""
        p = os.path.join(self.dir, name)
        keep = {k: v for k, v in (ctx_state or {}).items() if isinstance(v, (int, float, str, bool, type(None)))}
        with open(p + ".tmp", "w", encoding="utf-8") as f:
            json.dump({"state": self.state(), "ctx_state": keep, "items": items}, f, ensure_ascii=False)
        os.replace(p + ".tmp", p)

    @classmethod
    def load(cls, workdir, profile, name=STATE_FILE):
        """恢复会话：返回 (Session, 对话 items, 中间件小状态)。"""
        data = json.load(open(os.path.join(workdir, name), encoding="utf-8"))
        st = data["state"]
        s = cls(workdir, profile)
        s.queried = {tuple(x) for x in st["queried"]}
        s.plan, s.passed, s.passed_content = st["plan"], st["passed"], st.get("passed_content", {})
        s.runs, s.run_sec, s.ready = st["runs"], st["run_sec"], st["ready"]
        s.gave_up_warned, s.finished = st["gave_up_warned"], st["finished"]
        s.dirty_scripts, s.docs_read = set(st.get("dirty_scripts", [])), st.get("docs_read", [])
        s.user_files, s.agent_files = set(st.get("user_files", [])), set(st.get("agent_files", []))
        s.always_allow, s.extra_runs = set(st.get("always_allow", [])), st.get("extra_runs", 0)
        return s, data["items"], data.get("ctx_state", {})

    # ---------- 试跑隔离 ----------
    _SKIP = ("session_state.json", "log.jsonl", "selfeval.md")

    def trial_dir(self, n):
        """建 _trial/run_NN/，把任务目录里的输入文件（不含 Agent 的内部记录）放进去。大文件用硬链接，不复制。"""
        d = os.path.join(self.dir, "_trial", f"run_{n:02d}")
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(self.dir):
            src = os.path.join(self.dir, f)
            if (not os.path.isfile(src) or f in self._SKIP or f.startswith(("ctx_", "history_"))
                    or f.endswith(".tmp")):
                continue
            dst = os.path.join(d, f)
            if os.path.exists(dst):
                os.remove(dst)
            try:
                os.link(src, dst) if not f.endswith(".py") else shutil.copyfile(src, dst)
            except OSError:
                shutil.copyfile(src, dst)
        return d
