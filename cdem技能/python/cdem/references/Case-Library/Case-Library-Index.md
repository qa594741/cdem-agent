# CDEM 案例库

本库收录 **54 个命名案例**（含多工况整案），从原始模块库逐案重新研判、按本技能覆盖的 7 类爆炸毁伤工况裁剪而来，按两个角度组织，供案例检索与脚本组织方式参考。案例只说明真实脚本的组织方式与开关组合，**不作为接口事实来源**——函数名、参数、全局变量一律以 [`../api/api-*`](../api/) 为唯一真源。**案例也不是 CDEM 能力的边界**：新问题在库里找不到相近案例，只说明还没人做过这一例，不说明 CDEM 做不了——按工作流从头组织即可，别因为”案例库里没有”就缩手或改答别的。

## 两个库的分工

| 库 | 目录 | 角色 | 内容 |
| --- | --- | --- | --- |
| **模块分类库** | [`Module-Classification-Case-Library/`](Module-Classification-Case-Library/) | 存放正文的主库 | 按原始模块库结构组织，内分两个文件夹：`Case-Library-Script/`（4 个文件，**案例正文** = 元数据 + 源脚本 inline JS，案例正文只存这里）与 `Case-Library-Classification-Table/`（4 个同名 + 「分类表」文件，即**浏览总表** = 定位 + 一句简介，与正文一一对应）。 |
| **问题分类库** | [`Problem-Classification-Case-Library/`](Problem-Classification-Case-Library/) | 轻量的检索入口 | `Case-Library-Classification-Table/` 下 3 个文件按问题大类/子类组织；只列定位行 + 一句简介 + **跳转锚**，不复制正文。 |

按用户问题找案例走问题分类库，拿到跳转锚后回模块分类库正文读正文与脚本；只想浏览某模块全貌则看模块分类库的分类表。

## 模块分类库（存放正文的主库）

`Case-Library-Script/` 下 4 个文件，按原始模块库同名组织，每文件内案例序号从 **001** 起；`Case-Library-Classification-Table/` 下有 4 个同名 + 「分类表」文件，为对应正文的浏览总表：

| 文件（正文 / +「分类表」为其浏览总表） | 案例数 | 覆盖 |
| --- | --- | --- |
| `Block-Module-Basic-Case-Library.md` | 3 | 冲击致裂与层裂、浅埋爆炸/爆破毁伤 |
| `Block-Module-Extended-Case-Library.md` | 34 | 钻孔装药爆破、弹体侵彻、冲击致裂与层裂、侵爆复合、结构受爆流固加载 |
| `Particle-Module-Extended-Case-Library.md` | 7 | 爆生破片飞散、冲击致裂与层裂 |
| `Shock-Wave-Module-Case-Library.md` | 10 | 气体冲击波：传播、反射、气云燃爆、边界、流固加载 |

每案正文头挂研判得到的元数据：主/辅模块、问题大类/子类、工程对象/场景、载荷源/触发源/边界、做法要点、关注结果、一句话定性；其下为源脚本，多工况整案按「工况」小节并列贴码，不拆案。

## 问题分类库（轻量的检索入口）

3 个文件，按问题大类组织；每个大类内按子类小节列案，子类内序号从 **1** 起：

| 文件 | 案例数 | 大类 |
| --- | --- | --- |
| `01-Impact-Dynamics-Damage.md` | 38 | 爆破致损、侵彻打靶、冲击致裂、侵爆复合 |
| `03-Particle-and-Granular-Mechanics.md` | 5 | 爆生破片飞散 |
| `05-Gas-Shock-Wave-and-Fluid-Structure-Loading.md` | 11 | 冲击波流场传播、结构受爆流固加载 |

## 编号与跳转锚

- **模块分类库序号**：每文件内从 001 起的三位序号，正文小节即 `### NNN. 案例名`。
- **问题分类库序号**：子类小节内从 1 起，仅用于该小节内定位，不跨文件。
- **跳转锚**（问题库第二列）：格式 `所属案例库·模块库序号`，如 `Block-Module-Basic-Case-Library·002`。解析方式：打开 `Module-Classification-Case-Library/Case-Library-Script/<所属案例库>.md`，找 `### 002.` 小节读正文与脚本。

## 模块命名（判主/辅模块的铁律）

- **真实主模块**：`blkdyn`（固体块体动力学）、`pdyna`（颗粒散体）、`skwave`（气体冲击波）；`tools` = 前后处理/二次开发的话题聚合前缀，非物理模块。
- **真实辅助模块**：`poresp`/`fracsp`（渗流）、`heatcd`（热）、`bar`/`link`/`rdface`（结构单元）、`trff`（耦合面）等。
- **CDEM 无 `coupled` / `structure` 命名空间**：多场耦合案例真实主模块是 `blkdyn`/`pdyna`（渗流/热/结构件作辅助），不可写成 `coupled.XXX()`；结构单元跑在 blkdyn 框架下，无独立结构求解器。

## 用法

1. 不确定 CDEM 能不能做某问题、或想按问题找相近案例 → 进 [`Problem-Classification-Case-Library/Case-Library-Classification-Table/`](Problem-Classification-Case-Library/Case-Library-Classification-Table/) 对应大类文件。
2. 拿到跳转锚 → 到 [`Module-Classification-Case-Library/Case-Library-Script/`](Module-Classification-Case-Library/Case-Library-Script/) 对应文件按序号读正文与源脚本。
3. 想按真实模块结构浏览、或看某模块能力全貌 → 直接读 [`Module-Classification-Case-Library/Case-Library-Classification-Table/`](Module-Classification-Case-Library/Case-Library-Classification-Table/) 对应文件的浏览总表。
4. 要组织脚本结构 → 案例只作组织方式参考，脚本骨架由 [`../Modeling-Guide/CDEM-Script-Workflow/CDEM-Workflow.md`](../Modeling-Guide/CDEM-Script-Workflow/CDEM-Workflow.md) 与工作步文件决定，接口事实以 [`../api/`](../api/) 为准。

## 相关资料

- **模块判定**：[`../Modeling-Guide/CDEM-Module-Select.md`](../Modeling-Guide/CDEM-Module-Select.md)——判断主模块与辅助模块。
- **脚本组织**：[`../Modeling-Guide/CDEM-Script-Workflow/CDEM-Workflow.md`](../Modeling-Guide/CDEM-Script-Workflow/CDEM-Workflow.md)（通用 13 工作步）与 [`../Modeling-Guide/CDEM-Script-Workflow/CDEM-Shallow-Buried-Blast-Workflow.md`](../Modeling-Guide/CDEM-Script-Workflow/CDEM-Shallow-Buried-Blast-Workflow.md)（本技能覆盖的 7 类工况）。

> 面向终端用户输出时，默认不暴露案例编号/名（见 `SKILL.md` 核心规则）；编号仅供技能内部检索与跳转。
