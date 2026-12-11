"""在 CDEM473 环境里运行：把 cdem 包里每个类的方法签名导出成 api_signatures.json（Agent 查 API 的事实来源）。"""
import json, inspect, os, cdem
out = {}
for cname in dir(cdem):
    cls = getattr(cdem, cname)
    if not inspect.isclass(cls) or cname.startswith("_"):
        continue
    methods = {}
    for m in dir(cls):
        if m.startswith("_"):
            continue
        doc = getattr(getattr(cls, m), "__doc__", None) or ""
        methods[m] = doc.strip()
    if methods:
        out[cname] = methods
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "api_signatures.json")
json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("classes:", {k: len(v) for k, v in out.items()})
