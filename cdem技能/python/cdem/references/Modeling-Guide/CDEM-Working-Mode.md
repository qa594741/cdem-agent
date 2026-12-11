# CDEM工作模式

上一步：`SKILL.md` 与 [`CDEM-Basic-Introduction.md`](../Knowledge-Documentation/CDEM-Basic-Introduction.md) 已建立对 CDEM 方法、CDyna 软件体系和默认边界的基本认识。
本文：把用户请求归入合适的工作模式，说明每种模式先读哪些资料、按什么顺序读、输出到什么深度。
下一步：进入对应的工作模式按需读取对应的文档资料，由对应工作模式展开。

---

## 1. 本文职责

本文只做两件事：

1. 判断用户真正要解决的问题，归入对应工作模式；
2. 给出该模式（及其子类任务）应读取的资料、读取顺序、信息输出规范。

四种工作模式：

| 模式 | 章节 | 典型请求 |
| --- | --- | --- |
| 一：知识与接口问答 | §2 | "CDEM 是什么""这个函数怎么用" |
| 二：脚本生成 | §3 | "写一个浅埋爆炸脚本""补一段网格代码" |
| 三：脚本调试与运行问题诊断 | §4 | "这个报错怎么改""结果不对" |
| 四：运行与验证 | §5 | "运行求解这个计算脚本""跑完出报告" |

一个请求可以涉及多个模式，例如"写个脚本并跑通"是模式二接模式四。

---

## 2. 工作模式一：CDEM 知识与接口问答

回答 CDEM 方法、CDyna 软件体系、模块、接口函数、变量字段、材料模型、工作流程、案例用途等问题。目标是把问题解释清楚、服务于后续建模，而不是自动扩展成完整脚本。若用户在同一句里又要"写脚本""补代码""改报错"，本模式只作前置解释，随后转入 §3 或 §4。

### 2.1 适用场景

| 用户表达 | 应理解为 |
| --- | --- |
| "CDEM 是什么""CDyna 是什么""CDEM 的方法原理是什么" | 方法或软件体系解释 |
| "块体动力学、颗粒动力学、冲击波有什么区别" | 模块介绍与适用范围说明 |
| "HJC、JWL、Mohr-Coulomb 分别干什么" | 材料/界面本构含义解释 |
| "这个函数怎么用""这个字段/全局变量是什么意思" | API 问答 |
| "CDEM 的计算步骤/工作流程是怎样的" | 工作步/工作流说明 |
| "这个案例能不能参考" | 案例适用性说明 |
| "这个问题大概该用哪个模块" | 初步建模判断，必要时进入模块判定 |

### 2.2 应读取的资料

按问题落点选择资料，用链接跳转，不整篇加载大文件：

- **问 "是什么 / 有哪些模块 / 各模块干什么/各模块由哪些组件组成"** → [CDEM-Basic-Introduction.md](../Knowledge-Documentation/CDEM-Basic-Introduction.md)。它讲 CDEM 方法定位、CDyna 软件体系、CDEM 模块层级、单元本构与界面本构体系、扩展与耦合能力、应用领域，是 CDEM/CDyna 整体认知的主资料。
- **问 "为什么这样算 / 原理怎么成立 / 和 FEM、DEM 有什么区别"** → [`CDEM-Theory-and-Background.md`](../Knowledge-Documentation/CDEM-Theory-and-Background.md)。它讲广义拉格朗日方程、连续—非连续统一框架、"块体+界面"结构、与 FEM/DEM/XFEM/DDA/MPM 的判定边界、断裂准则与接触力学、显式动力学的特征与限制、软件生态、典型建模流程、结果解释与常见误区。
- **问 "用哪个模块 / 哪个模块主导 / 要不要辅助模块配合"** → [`CDEM-Module-Select.md`](CDEM-Module-Select.md)。它按主导对象、主导机制判定主模块与辅助模块，交给下游组织工作流。
- **问 "CDEM 的工作步骤 / 工作流程怎么走 / 某一步管什么"** → [`CDEM-Workflow.md`](CDEM-Script-Workflow/CDEM-Workflow.md)。从工作步层面讲每步作用、触发条件和前后依赖，不要凭记忆解释工作流。
- **问 "某个接口叫什么 / 在哪个文件 / 参数是什么 / 本构字符串是什么"** → [`api-index.md`](../api/api-index.md) 再进入对应 `api-*` 源文。
- **问 "有没有相近案例 / 这个案例怎么用"** → 先看 [`Case-Library/Problem-Classification-Case-Library/Case-Library-Classification-Table/`](../Case-Library/Problem-Classification-Case-Library/Case-Library-Classification-Table/) 找相近问题域，再按跳转锚回 [`Case-Library/Module-Classification-Case-Library/Case-Library-Script/`](../Case-Library/Module-Classification-Case-Library/Case-Library-Script/) 读正文；案例只说明相近做法，不替代 API。

本节给出的是每类问题的**主入口**，不是排他清单。当一个回答牵连多类内容（如解释某接口时又涉及它属哪个模块、在哪个工作步使用），应把相关文档一并读取，不局限于单一入口。

### 2.3 输出要求

知识问答要给出能直接服务后续建模的解释，不停留在"某模块可以处理某类问题"这一级。每个回答尽量覆盖四层：**抽象定义（这是什么）→ 处理对象与物理含义 → 适用与不适用边界 → 与脚本/工作步/接口的关系。** 不同问题类型侧重不同：

- **方法/原理类**：写清方法定位、基本思想、能量或力学基础、适用与不适用边界。
- **模块类**：写清模块负责的对象、主导机制、典型任务，以及与相邻模块的分工。例如块体动力学以"单元+接触面"表达连续响应与破坏转换——单元承担应力应变与本构，接触面承担传力、损伤、断裂、摩擦和破坏后接触；颗粒动力学关注破碎后散体的运动、碰撞、堆积与统计，不再以连续应力场为主；冲击波模块提供爆源、波场传播和流固耦合压力输入，不直接替代块体对固体破坏的描述。
- **接口类**：写清接口用途、前置条件、所属文档位置、参数含义、最小调用示例和易误用处。API 源文与案例不一致时以 API 为准，并标出不确定项。
- **CDEM 工作步类**：写清该步解决什么、前后依赖是什么、为什么不能跳过。
- **案例类**：写清能借鉴的结构（对象组合、阶段顺序、参数位置），以及不能照搬的结论与参数。

---

## 3. 工作模式二：CDEM 脚本生成模式

### 概述

把工程问题、建模要求、局部代码需求或可验证方案，转成 CDEM **Python 脚本**。

脚本生成不狭义等于"用户明确说请写脚本"。只要目标已落到可执行的建模组织上，都属于本模式，包括：用户先问方案、再要脚本；用户描述一套方案、问"这样能不能跑通"；用户只要求补一段代码；以及任何需要用脚本验证可行性或可能性的场合。

适用场景

用户要求：

- 生成 CDEM 脚本；
- 把某个工程/物理场景转成脚本；
- 单独创建几何、划分网格、导入网格、设置分组或准备前处理脚本；
- 补全已有脚本；
- 基于用户指定案例生成可运行的 CDEM Python 脚本。

用户要求生成并验证脚本时，生成后接 §5 工作模式四。

### 3.1 完整物理脚本文档读取顺序

**步骤 1，物理信息完整性判断**：读取 [`CDEM-Intent-Recognition.md`](CDEM-Intent-Recognition.md)，提取用户所述问题的四类物理信息，整理成结构化工况。

**步骤 2，CDEM 模块判定**：根据结构化工况读取 [`CDEM-Module-Select.md`](CDEM-Module-Select.md)，把物理问题匹配到 CDEM 模块，确定主模块和辅助模块。

**步骤 3，CDEM 脚本组织工作流**：读取 [`CDEM-Workflow.md`](CDEM-Script-Workflow/CDEM-Workflow.md)，了解 CDEM 组织任意物理问题的十三个工作步。

**步骤 4，浅埋爆炸工作流**：本技能的脚本生成只面向爆炸毁伤问题，接下来读取 [`CDEM-Shallow-Buried-Blast-Workflow.md`](CDEM-Script-Workflow/CDEM-Shallow-Buried-Blast-Workflow.md)，它说明确定物理问题和模块后如何组织脚本。

**步骤 5，API 核对**：按各工作步文件（[`CDEM-Script-Workflow/`](CDEM-Script-Workflow/) 下的 `Step01` ~ `Step13`）给出的 API 查询方向，经 [`api-index.md`](../api/api-index.md) 进入对应模块的 API 文档核对函数名和参数。

**步骤 6，案例参考**：按浅埋爆炸工作流推荐的案例，并查阅 [`Case-Library-Index.md`](../Case-Library/Case-Library-Index.md) 总览案例库。

**步骤 7，脚本样式与交付规范**：读取 [`CDEM-Script-Style-Template.md`](../Operation-and-Verification/CDEM-Script-Style-Template.md) 与 [`CDEM-Script-Generation-and-Delivery-Specification.md`](CDEM-Script-Generation-and-Delivery-Specification.md)，确定脚本的输出样式和回复用户的规则。

**步骤 8，运行验证**：用户要求运行时，进入 §5 工作模式四。

### 3.2 几何网格前处理

**步骤 1，几何前处理指南**：读取 [`CDEM-Preprocessing-Guide.md`](CDEM-Preprocessing-Guide.md)。

**步骤 2，复杂拓扑**：几何有孔洞、保留子域或硬特征时，读取 [`CDEM-Complex-Geometry-Preprocessing.md`](CDEM-Complex-Geometry-Preprocessing.md)。

**步骤 3，前处理 API**：进入 [`api-preprocessing/`](../api/api-preprocessing/) 核对几何与网格接口。

**步骤 4，运行验证**：用户要求运行时，进入 §5 工作模式四。

### 3.3 输出要求

- 先给用户问题的重述与解决思路（见 §3.1），再给脚本或脚本草案；
- 交付核心是一份带中文注释、可读的脚本，加一段对问题的简要重述与方案说明；大部分信息应体现在代码注释里，不另起冗长文字复述已在代码中的内容；
- 用户只给一句模糊需求（如"写个边坡爆破脚本"）时，可先给一版带示例参数的模板，但必须标明哪些是示例值、哪些会改变物理结果；
- 脚本的中文注释规范、参数单位、分隔块、可读性细则等交付标准，以 [`CDEM-Script-Generation-and-Delivery-Specification.md`](CDEM-Script-Generation-and-Delivery-Specification.md) 为准，本文不重复展开；

---

## 4. 工作模式三：CDEM 脚本调试与运行问题诊断

处理已有脚本的报错、异常运行或结果不合理问题。原则是先依据证据定位，再给最小修改，不在无必要时重写完整脚本。本节给出模式入口与按问题类型的读取分流，具体诊断步骤依该指南执行。

### 4.1 适用场景

- 脚本报错、函数不存在、对象未定义；
- 参数数量/顺序不对，对象名、字段名或本构字符串错误；
- 脚本能跑但结果明显不合理、发散、闪退、无结果；
- "这个脚本为什么不工作""帮我改一下"。

一般涉及到的为接口语法、数值结果、运行环境等

详细操作手册：[`CDEM-Script-Debugging-Guide.md`](CDEM-Script-Debugging-Guide.md) 

### 4.2 输出要求

- 输出出错位置、出错原因、正确接口或处理方式、需改的最小片段、仍缺的上下文；
- 把"可能原因"和"确定原因"分开：只贴一行报错、无脚本上下文时，说明还需哪几行前后代码，只给排查顺序，不推翻整套模型；有明确脚本或日志证据时再给确定修改；
- 发现是整体建模路径错误时，不能只改单行，须回到上游文档重组工况。

---

## 5. 工作模式四：CDEM 运行与验证

用户要求**实际执行** Python 脚本并交回真实运行结果。运行通道、日志、跑通判据和汇报格式全部以 [`Python-Version-Operation-and-Log-Specifications.md`](../Operation-and-Verification/Python-Version-Operation-and-Log-Specifications.md) 为准，本文不重复。

### 5.1 适用场景

- "帮我跑一下""实测一遍""验证能不能跑通""跑完把结果给我看"；
- 刚生成或刚修改完脚本，用户要求确认它真的能跑；
- 案例库脚本抽检，以能否实际运行为验收标准；
- 用户给出一次真实运行的报错，要求诊断。只需解读报错、给出修改时属于 §4；需要改完再跑一遍确认时，§4 之后接本模式。

### 5.2 读取顺序

1. [`Python-Version-Operation-and-Log-Specifications.md`](../Operation-and-Verification/Python-Version-Operation-and-Log-Specifications.md)：选运行通道、运行、按四条判据判定、汇报。
2. 用户要求出分析报告且工况是浅埋爆炸或爆破漏斗时，再读 [`Shallow-Buried-Blast-Simulation-Report-Specification.md`](../Operation-and-Verification/Shallow-Buried-Blast-Simulation-Report-Specification.md)。它 §3 列出的监测项要在生成脚本时就加进去。

