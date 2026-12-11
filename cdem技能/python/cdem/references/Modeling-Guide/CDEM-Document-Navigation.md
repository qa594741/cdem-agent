# CDEM 文档导航

---

## 文档说明

本文是对本技能的各个文档职责进行的一个说明和文档地图，只说明每篇资料负责什么，不规定执行顺序。需要知道某篇资料是否该读、负责哪一段工作时，先看这里。

## 快速决策：我该读哪篇

不确定该读哪篇时，按"你现在要做什么"直接定位：

| 你要做什么 | 读哪篇 |
| --- | --- |
| 不确定该进入哪种工作模式、该读哪些资料 | [`CDEM-Working-Mode.md`](CDEM-Working-Mode.md)（默认先读这篇） |
| 判断主模块、辅助模块 | [`CDEM-Module-Select.md`](CDEM-Module-Select.md) |
| 组织完整脚本的工作步顺序 | [`CDEM-Script-Workflow/CDEM-Workflow.md`](CDEM-Script-Workflow/CDEM-Workflow.md) |
| 几何、网格、前处理怎么组织 | [`CDEM-Preprocessing-Guide.md`](CDEM-Preprocessing-Guide.md)（复杂拓扑见 [`CDEM-Complex-Geometry-Preprocessing.md`](CDEM-Complex-Geometry-Preprocessing.md)） |
| 脚本的中文注释、参数单位、交付格式 | [`CDEM-Script-Generation-and-Delivery-Specification.md`](CDEM-Script-Generation-and-Delivery-Specification.md) |
| 接触面/爆源/多阶段/耦合等建模组织有没有埋坑 | [`CDEM-Runtime-Error-Handling.md`](CDEM-Runtime-Error-Handling.md) |
| 时间步、网格尺寸、阻尼、接触刚度数值是否合理 | [`CDEM-Numerical-Rationality-Check.md`](CDEM-Numerical-Rationality-Check.md) |
| 脚本报错、结果异常，怎么定位 | [`CDEM-Script-Debugging-Guide.md`](CDEM-Script-Debugging-Guide.md) |
| 接口函数签名、参数顺序、字段名、Python 调用约定（Array 传列表等） | [`../api/api-index.md`](../api/api-index.md) |
| 要求实际运行脚本；运行环境、cdem 版本、命令模板、编码、日志规范、跑通判据 | [`../Operation-and-Verification/Python-Version-Operation-and-Log-Specifications.md`](../Operation-and-Verification/Python-Version-Operation-and-Log-Specifications.md) |
| 脚本头部写法、模块导入名与实例别名 | [`CDEM-Script-Workflow/Step01-Working-Path.md`](CDEM-Script-Workflow/Step01-Working-Path.md)；别名表见 [`../api/api-index.md`](../api/api-index.md) §2 |
| 有没有相近案例可参考 | [`../Case-Library/Problem-Classification-Case-Library/Case-Library-Classification-Table/`](../Case-Library/Problem-Classification-Case-Library/Case-Library-Classification-Table/) |
| CDEM 方法/软件体系/模块背景是什么 | [`../Knowledge-Documentation/CDEM-Basic-Introduction.md`](../Knowledge-Documentation/CDEM-Basic-Introduction.md) |

## 文档分组

| 分组 | 职责 | 代表文档 |
| --- | --- | --- |
| 入口资料 | 技能触发范围、基本定位和默认边界 | `SKILL.md` |
| 路由资料 | 判断当前请求应读取哪些资料 | `CDEM-Working-Mode.md` |
| 建模资料 | 理解问题、裁决模块、组织工作步脚本结构 | `CDEM-Intent-Recognition.md`、`CDEM-Module-Select.md`、`CDEM-Script-Workflow/`、`CDEM-Preprocessing-Guide.md`、`CDEM-Complex-Geometry-Preprocessing.md` |
| 事实资料 | 核对接口事实，参考案例组织方式 | `../api/`、`../Case-Library/` |
| 交付检查资料 | 检查脚本交付形式、数值合理性和 CDEM 特有风险 | `CDEM-Script-Generation-and-Delivery-Specification.md`、`CDEM-Numerical-Rationality-Check.md`、`CDEM-Runtime-Error-Handling.md` |
| 知识资料 | 提供 CDEM 方法、软件体系、理论、能力纵深和应用背景 | `../Knowledge-Documentation/CDEM-Basic-Introduction.md`、`../Knowledge-Documentation/CDEM-Theory-and-Background.md`、`../Knowledge-Documentation/CDEM-Capabilities-and-Technical-Principles.md` |
| 运行与验证资料 | 说明 Python 运行环境、执行规范和版本差异 | `../Operation-and-Verification/` |

## 建模资料

| 文档 | 职责 |
| --- | --- |
| [`CDEM-Working-Mode.md`](CDEM-Working-Mode.md) | 判断知识问答、Python 脚本生成、脚本调试、运行与验证所需资料（五种工作模式） |
| [`CDEM-Intent-Recognition.md`](CDEM-Intent-Recognition.md) | 拆解对象、载荷、机制、结果和缺失信息 |
| [`CDEM-Module-Select.md`](CDEM-Module-Select.md) | 判断主模块、辅助模块，并标注是否含破裂/接触面、是否多阶段 |
| [`CDEM-Script-Workflow/CDEM-Workflow.md`](CDEM-Script-Workflow/CDEM-Workflow.md) | 通用的工作步入口：按主模块和两个判断项排步，并索引 13 个工作步 |
| [`CDEM-Script-Workflow/CDEM-Shallow-Buried-Blast-Workflow.md`](CDEM-Script-Workflow/CDEM-Shallow-Buried-Blast-Workflow.md) | 本技能已经组织好的浅埋爆炸，爆炸毁伤的脚本组织方案，该走哪几步、要注意什么 |
| [`CDEM-Preprocessing-Guide.md`](CDEM-Preprocessing-Guide.md) | 几何、网格、导入、分组和目标模块交接 |
| [`CDEM-Complex-Geometry-Preprocessing.md`](CDEM-Complex-Geometry-Preprocessing.md) | 父域、孔洞、保留子域、硬特征、复杂二维/三维拓扑 |
| [`CDEM-Script-Debugging-Guide.md`](CDEM-Script-Debugging-Guide.md) | 报错、异常结果、最小修正路径 |

## 交付检查资料

| 文档 | 职责 |
| --- | --- |
| [`CDEM-Script-Generation-and-Delivery-Specification.md`](CDEM-Script-Generation-and-Delivery-Specification.md) | 检查脚本语言、注释、参数、交付格式和 API 核对契约 |
| [`CDEM-Numerical-Rationality-Check.md`](CDEM-Numerical-Rationality-Check.md) | 检查单位、时间步、网格、阻尼、边界、输出和结果可信度 |
| [`CDEM-Runtime-Error-Handling.md`](CDEM-Runtime-Error-Handling.md) | 检查接触面更新、爆源接入、多阶段状态重置、耦合开关等 CDEM 特有风险 |

## 知识资料

| 文档 | 职责 |
| --- | --- |
| [`../Knowledge-Documentation/CDEM-Basic-Introduction.md`](../Knowledge-Documentation/CDEM-Basic-Introduction.md) | CDEM 方法定位、软件体系、模块层级、应用领域和当前技能覆盖边界 |
| [`../Knowledge-Documentation/CDEM-Theory-and-Background.md`](../Knowledge-Documentation/CDEM-Theory-and-Background.md) | 理论基础、数学模型、数值方法和历史沿革 |
| [`../Knowledge-Documentation/CDEM-Capabilities-and-Technical-Principles.md`](../Knowledge-Documentation/CDEM-Capabilities-and-Technical-Principles.md) | 能力纵深：从「擅长什么问题」讲到「靠什么技法、什么接口实现」，含 8 组必配组合和按做法整理的能力地图 |

知识资料用于建立背景理解，不直接给 API 签名，也不把未经核对的能力写成当前脚本可调用能力。

## API 事实资料

| 入口 | 职责 |
| --- | --- |
| [`../api/api-index.md`](../api/api-index.md) | API 模块总索引，定位函数、全局变量、对象字段和平台接口所在文档 |
| [`../api/api-dyna-common/api-dyna-common-index.md`](../api/api-dyna-common/api-dyna-common-index.md) | `dyna` 公共控制、求解、结果和扩展接口 |
| [`../api/api-global-variables/api-global-variables-index.md`](../api/api-global-variables/api-global-variables-index.md) | 全局变量、计算开关和全局状态 |
| [`../api/api-appendix-full/api-appendix-table-index.md`](../api/api-appendix-full/api-appendix-table-index.md) | 单元、节点、接触、颗粒及多场对象级字段 |
| `../api/api-*/api-*-index.md` | 各模块 API 入口 |

工作步文件负责给出步骤内 API 查表方向；`api/` 源文负责核对接口事实，不裁决物理问题。脚本中的函数、变量、字段、材料模型和参数顺序都必须以 API 源文为准。

## 案例库

| 文档 | 职责 |
| --- | --- |
| [`../Case-Library/Case-Library-Index.md`](../Case-Library/Case-Library-Index.md) | 案例库两库分工、编号规则与跳转锚格式 |
| [`../Case-Library/Problem-Classification-Case-Library/Case-Library-Classification-Table/`](../Case-Library/Problem-Classification-Case-Library/Case-Library-Classification-Table/) | 轻量的检索入口：按问题大类/子类找候选案例，带回指向模块库的跳转锚 |
| [`../Case-Library/Module-Classification-Case-Library/Case-Library-Script/`](../Case-Library/Module-Classification-Case-Library/Case-Library-Script/) | 存放正文的主库：按真实模块结构组织的案例正文（元数据 + 源脚本） |
| [`../Case-Library/Module-Classification-Case-Library/Case-Library-Classification-Table/`](../Case-Library/Module-Classification-Case-Library/Case-Library-Classification-Table/) | 模块库浏览总表：与正文一一对应的定位 + 一句简介，供按模块浏览全貌 |

案例库只用于参考真实脚本的组织方式、对象组合、阶段顺序和参数放置位置。案例不能替代 API，也不能作为新工况的一比一标准。

## 运行与验证资料

| 文档 | 职责 |
| --- | --- |
| [`../Operation-and-Verification/Python-Version-Operation-and-Log-Specifications.md`](../Operation-and-Verification/Python-Version-Operation-and-Log-Specifications.md) | **运行脚本的唯一规范**：运行环境、远程求解工具与本机两条通道、命令模板、日志约定（GB18030）、四条跑通判据、汇报要求、报错分流 |
| [`../Operation-and-Verification/Shallow-Buried-Blast-Simulation-Report-Specification.md`](../Operation-and-Verification/Shallow-Buried-Blast-Simulation-Report-Specification.md) | 浅埋爆炸 / 爆破漏斗算例跑完后的仿真报告：固定后处理脚本（二维 `shallow_blast_report.py`、三维 `shallow_blast_report_3d.py`，出图、算漏斗与抛出量指标）、章节框架、每章写法；附二维、三维各一份完整样例报告 |

**本技能是 Python 版**：默认脚本生成面向 Python（`cdem` 包），本文件夹是 Python 运行环境与执行规范的核心依据，属于默认链路。
