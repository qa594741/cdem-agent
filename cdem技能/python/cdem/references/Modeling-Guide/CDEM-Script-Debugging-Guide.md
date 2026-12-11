# CDEM 脚本调试指南

本文是脚本调试与运行问题诊断入口，负责根据现有脚本、报错信息或异常结果定位原因并给出最小修正。接口、变量和字段事实查 API，常见组织风险查 [CDEM-Runtime-Error-Handling.md](CDEM-Runtime-Error-Handling.md)。

调试任务以用户现有脚本为对象，优先给出最小修正，不把局部问题改写成无关完整案例。若诊断发现问题理解、主模块或耦合路径本身错误，再回到 [CDEM-Intent-Recognition.md](CDEM-Intent-Recognition.md)、[CDEM-Module-Select.md](CDEM-Module-Select.md) 或 [CDEM-Script-Workflow/CDEM-Workflow.md](CDEM-Script-Workflow/CDEM-Workflow.md) 重新判断。

## 1. 诊断方法

按由浅入深的顺序定位；报错已经明确时可停在对应环节，不需要逐项检查全部项目：

1. 语法与接口：核对模块、函数名、变量名、参数数量、顺序、单位和组号。
2. 对象与关系：核对接触面切割与更新、界面本构、爆源定义与绑定、耦合关系、网格交接是否完整。
3. 阶段与控制：核对全局开关、初始条件、边界载荷、阻尼、时间步、多阶段状态继承和输出设置。
4. 建模路径：接口均存在但脚本目标仍不成立时，重新判断问题理解、主模块、辅助模块和 工作步组织。

每次诊断都应落到“证据 → 原因 → 最小改动 → 验证点”。涉及异常结果但无直接报错时，同时使用 [CDEM-Numerical-Rationality-Check.md](CDEM-Numerical-Rationality-Check.md) 核对单位、时间步、网格、阻尼和结果量级。

## 2. 错误类型与文档索引

| 错误类型 | 权威核对入口 |
| --- | --- |
| 接口、参数、材料模型 | [API 总索引](../api/api-index.md) 和对应 `api-*` 模块目录 |
| 不确定报错的函数属于哪个模块、事实类型或 API 目录 | 先按相关工作步文件判断模块或对象，再进入 [API 总索引](../api/api-index.md) 和对应 `api-*` 源文查完整参数 |
| 全局参数、计算开关或全局状态 | [附表 1.1–1.11](../api/api-global-variables/api-global-variables-index.md) |
| 对象字段、属性、结果或监测量 | [附表 2–19](../api/api-appendix-full/api-appendix-table-index.md) |
| 运行、路径或编码问题 | [`../Operation-and-Verification/`](../Operation-and-Verification/)，尤其 [Python-Version-Operation-and-Log-Specifications.md](../Operation-and-Verification/Python-Version-Operation-and-Log-Specifications.md) |
| 模块、主模块或耦合路径 | [CDEM-Module-Select.md](CDEM-Module-Select.md) |
| 接触、爆源、耦合开关、多阶段组织 | [CDEM-Script-Workflow/CDEM-Workflow.md](CDEM-Script-Workflow/CDEM-Workflow.md) 与 [CDEM-Runtime-Error-Handling.md](CDEM-Runtime-Error-Handling.md) |
| 几何拓扑、网格导入、分组或模块交接 | [CDEM-Preprocessing-Guide.md](CDEM-Preprocessing-Guide.md)；复杂父子域看 [CDEM-Complex-Geometry-Preprocessing.md](CDEM-Complex-Geometry-Preprocessing.md) |
| 单位、时间步、网格、阻尼或结果量级 | [CDEM-Numerical-Rationality-Check.md](CDEM-Numerical-Rationality-Check.md) |
| 相似真实做法 | [问题分类入口](../Case-Library/Problem-Classification-Case-Library/Case-Library-Classification-Table/)，按跳转锚回 [模块分类正文](../Case-Library/Module-Classification-Case-Library/Case-Library-Script/) |

查找时优先按函数名、`HJS_*` 锚点、变量名、模型名或案例关键词精确搜索，命中后只读取相关片段，不整篇加载大型 API 或案例目录。

## 3. 调试回答结构

1. 核心问题：列出最可能导致失败或异常的 1–3 个原因。
2. 依据与原因：指出对应 API、案例或组织规则，并说明为什么原写法不成立。
3. 最小修正：只给必要代码片段或修改点，保留用户其余结构。
4. 验证方法：说明重跑后应检查的日志、监测量、字段或结果量级。
5. 待确认信息：上下文不足时，只列会影响判断的必要补充项。

关键接口尚未核对时，不写成确定代码；没有可靠示例值时，明确列为待确认参数，不用伪接口或空泛占位符补齐。

## 4. 完整重写的边界

只有用户明确要求完整修正版，或最小修正无法保留原脚本结构时，才转为完整重写。完整重写时按以下要求执行：

- 以 [CDEM-Script-Workflow/CDEM-Workflow.md](CDEM-Script-Workflow/CDEM-Workflow.md) 的工作步为唯一骨架；
- 按 [CDEM-Script-Generation-and-Delivery-Specification.md](CDEM-Script-Generation-and-Delivery-Specification.md) 完成交付检查；
- 脚本中的函数、变量和字段逐项核对 API；
- 案例库只用于参考相近工况的组织方式，不照搬参数；
- 通过 [CDEM-Numerical-Rationality-Check.md](CDEM-Numerical-Rationality-Check.md) 与 [CDEM-Runtime-Error-Handling.md](CDEM-Runtime-Error-Handling.md) 的检查。
