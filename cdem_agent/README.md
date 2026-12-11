# cdem_agent：CDEM Agent 核心包（阶段 A，2026-12-06）

产品代码只放这里。测试、批量跑题、实验分组在 `agent\evals\`。**本包不能引用 evals**（离线测试会检查）。
旧原型 `agent\proto\` 保留不动，作对照；重构前备份在 `备份\20261206_阶段A前_proto\`。

## 运行
在 `agent` 目录下：
```
E:\Program\Anaconda3\envs\CDEM473\python.exe -X utf8 -m cdem_agent --profile qwen --task 题面.md --workdir 目录 [--files 网格...]
```
批量跑题：`python -X utf8 -m evals.batch --profile qwen --tag r7`；技能对比：`python -X utf8 -m evals.batch --group B --model qwen2 --selfeval --tag s2`。
多轮对话（阶段 D）：`python -X utf8 -m cdem_agent.chat --profile qwen_chat --workdir 目录 [--files 网格...]`。Agent 提问或要你确认时列编号选项，输入编号或直接打字；`/exit` 退出；同一目录再启动就接着上次的对话。
离线测试：`python -X utf8 -m evals.tests.test_offline`（改了系统提示或工具列表，确认无误后加 `--update` 更新快照）。

## 结构
| 文件 | 作用 |
| --- | --- |
| `agent.py` | 核心循环：调模型 → 执行工具 → 回传。不放业务规则。留了 `emit`（过程事件）、`ask_user`（问用户）、`session.save`（每轮存档）三个接口 |
| `middleware.py` | 挂在循环上的检查和处理，每个可单独开关：先计划后写、上下文瘦身（临时版）、跑通即停、时间上限、只查不写提醒 |
| `profiles.py` | 配置档：模型、提示片段、技能文档、限额、中间件。现有 qwen、gpt 两份 |
| `prompts/` | 系统提示片段：role、python_rules、steps13、workflow、doc_hint |
| `tools/` | 工具。`registry.py` 注册表；`query.py` 查询类；`workfile.py` 文件、计划、试跑、交付；`docs.py` 技能文档 |
| `checks.py` | 脚本静态检查：用到哪些函数、硬规则、交付关口要查的项 |
| `runner.py` | 本机试跑和判定；模型密钥等环境变量不传给脚本进程 |
| `session.py` | 一次任务的状态；每轮存到 `session_state.json` |
| `knowledge.py`、`skilldocs.py` | 知识来源：真实签名、API 手册、全局变量、字段表、监测量、案例库、技能文档 |
| `catalog.py` | API 手册目录（模块 → 功能分类 → 函数），给 browse_api 用 |
| `libraries.py` | 资料库（库 → 分类 → 文档标题和摘要 → 正文），给 browse_docs / open_doc 用 |
| `precheck.py` | 写入脚本时的检查：语法、函数是否存在、参数个数 |
| `context.py` | 上下文管理：大结果存文件、旧结果截短、85% 时按模板压缩、固定状态重新注入 |
| `llm.py` | Responses 接口；`MODELS` 里加模型 |
| `run_wrapper.py` | 试跑时压缩求解步数 |
| `permissions.json`、`permissions.py` | 权限规则（允许 / 询问 / 拒绝）；询问时弹选项"允许 / 总是允许 / 拒绝"，没人在线就拒绝并让模型换做法 |
| `tools/interact.py` | ask_user：缺参数时列选项问用户（只在 interactive 配置档开放，每个任务最多 5 次） |
| `chat.py` | 命令行多轮对话 |

| `results.py` | 读求解结果（监测文件、不平衡率、vtk）、画曲线和二维云图、确定性合理性检查 |
| `tools/result_tools.py` | list_results、read_monitor、read_field、plot_result、report_template、check_results（配置档 extra_tools 写 `results` 时开放） |
| `templates/report.md` | 计算报告模板 |

阶段 D 加的中间件：`permissions`（工具调用前按规则判定）、`untrusted_wrap`（用户文件、资料、案例的内容加"只当数据"标记）、`runs_handback`（试跑次数用完问用户是否再给 3 次）；`time_limit` 在对话版里改为问用户"继续 / 停下"。配置档 `qwen_chat`、`gpt_chat` 打开 interactive；产品配置档都打开 `trial_isolation`，试跑在 `_trial/run_NN/` 里进行。

## 怎么扩展（只加文件，不改核心）
- **加工具**：在 `tools/` 的某个模块里写一个函数，加 `@tool(名字, 说明, 参数, 必填, risk=风险等级)`。新模块在 `tools/__init__.py` 导入一行。风险等级：read / state / write_local / run_local（阶段 D 的权限按它判断）。
- **加检查规则**：硬规则加在 `checks.rule_check`；新的交付前检查写成 `check(session, content)` 放进 `checks.GATE_CHECKS`。
- **加中间件**：在 `middleware.py` 写一个 `Middleware` 子类（四个挂点任选），登记进 `MIDDLEWARES`，再在配置档的 `middlewares` 里写上名字。
- **加模型**：`llm.MODELS` 加接入信息，`profiles.PROFILES` 加一份配置档。
- **加资料库**（论文、规范等）：在 `agent\资料库\` 下建文件夹，放 `_library.json`（`{"description": "一句话说明"}`）和 md 文档；子文件夹就是分类，文档开头写 `---\ntags: [标签]\n---` 加标签。系统提示里只出现库名和说明，正文由模型按需打开。
- **接着上次的会话**：`python -m cdem_agent --profile qwen --resume --workdir 原目录 --task "新要求"`。
- **加权限规则**：在 `permissions.json` 的 `rules` 里加一条（工具名、条件名、allow/ask/deny），条件函数写在 `permissions.py` 的 `CONDITIONS` 里。多条命中取最严（deny > ask > allow）；没有规则的工具按 risk 等级的默认值。
- **改系统提示**：改 `prompts/` 下的片段，或在配置档里换片段组合；改完离线测试的快照会失败，确认后 `--update`。
