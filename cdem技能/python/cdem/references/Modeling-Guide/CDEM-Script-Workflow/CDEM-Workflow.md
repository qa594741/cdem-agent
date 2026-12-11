# CDEM 工作流

本文是脚本生成流程中“工作步组织”这一环，承接 [`../CDEM-Module-Select.md`](../CDEM-Module-Select.md) 的判定结果：`主导模块`、`辅助模块`、`工程对象`、`载荷源`、`主导机制`、`关注结果`、`是否含破裂/接触面`

并在此基础上判定该物理问题是否需要多阶段处理、多阶段对工作步排列有何影响：先读下面的 13 步总表建立基本认识，再进 [Step12-Multi-stage-Coupling.md](Step12-Multi-stage-Coupling.md) 细判是否多阶段、按阶段排骨架，最后排定其余具体工作步。

据此上述的关键信息：说明每个工作步的作用、适用时机、常见变体、前后依赖、API 查证方向、可参考案例与易错点。

完整的脚本建模流程共 13 个工作步，按几何、网格、材料、边界、源、求解、输出的顺序推进。这 13 步是 CDEM 组织脚本的通用底座：任何工况都能以这 13 步为基础从头排出脚本。[`CDEM-Shallow-Buried-Blast-Workflow.md`](CDEM-Shallow-Buried-Blast-Workflow.md) 是已经定义好的浅埋爆炸，爆照毁伤的脚本组织文档，案例库是已有做法的样本——两者都是这套底座上的实例。生成脚本时无须一次读完全部工作步文件，按需读取对应文件即可。

## 承接判定结果后的路线：

- 将工况规格对照 [`CDEM-Shallow-Buried-Blast-Workflow.md`](CDEM-Shallow-Buried-Blast-Workflow.md) ，落在其中的，优先读取该篇对应节——那里已为每类问题组织好执行步骤，各步的具体写法仍以 13 个工作步文件为准。
- 范围内混合/变体工况不完全落在某一节时，回到本文下面的“脚本组织方案速查”，按主模块逐步排定。

本文只负责三件事：当前工况需要哪些工作步、工作步之间的排列顺序、哪些工作步需下钻到对应工作步文件与 API 文档。

| 工作步 | 详解文档 | 主要问题 |
| --- | --- | --- |
| 工作步 01 | [Step01-Working-Path.md](Step01-Working-Path.md) | 工作目录、结果清理、续算和多工况目录隔离 |
| 工作步 02 | [Step02-Global-Switches-and-Calculation-Control.md](Step02-Global-Switches-and-Calculation-Control.md) | 全局变量、时间步、输出频率、模块开关和耦合配置 |
| 工作步 03 | [Step03-Geometry-and-Mesh.md](Step03-Geometry-and-Mesh.md) | 几何、网格、导入、分组和目标模块交接 |
| 工作步 04 | [Step04-Contact-Surface-Cutting-and-Topology-Update.md](Step04-Contact-Surface-Cutting-and-Topology-Update.md) | 接触面切割、自由面接触、预定义界面和拓扑更新 |
| 工作步 05 | [Step05-Element-Constitutive-Model-and-Material.md](Step05-Element-Constitutive-Model-and-Material.md) | 单元、颗粒、结构件、爆源和介质材料 |
| 工作步 06 | [Step06-Contact-Constitutive-Model-and-Material.md](Step06-Contact-Constitutive-Model-and-Material.md) | 接触面模型、界面材料、断裂能、摩擦和弱面参数 |
| 工作步 07 | [Step07-Coupled-Field-Properties-and-Sources.md](Step07-Coupled-Field-Properties-and-Sources.md) | 孔隙渗流、裂隙渗流、热传导、源项和注入条件 |
| 工作步 08 | [Step08-Initial-Conditions.md](Step08-Initial-Conditions.md) | 初始应力、初速度、初始孔压、初始温度和阶段重置 |
| 工作步 09 | [Step09-Boundaries-and-Loads.md](Step09-Boundaries-and-Loads.md) | 约束、重力、静载、动载、波输入、无反射和自由场边界 |
| 工作步 10 | [Step10-Damping-and-Monitoring.md](Step10-Damping-and-Monitoring.md) | 阻尼、时间步稳定性、运行监测点和停止观察量 |
| 工作步 11 | [Step11-Run-and-Solve.md](Step11-Run-and-Solve.md) | 求解入口、物理时间推进、固定步数推进、安全系数和自定义循环 |
| 工作步 12 | [Step12-Multi-stage-Coupling.md](Step12-Multi-stage-Coupling.md) | 保存恢复、清零继承、静力转动力、开挖、耦合和连续—离散转换 |
| 工作步 13 | [Step13-Result-Output-and-Post-processing.md](Step13-Result-Output-and-Post-processing.md) | 输出控制、监测时程、云图、导出、截图、视频和统计后处理 |

## 使用原则

1. 先确定所需工作步，即对照上面的 13 步总表，再读取对应文件；不必为求形式完整而一次读完全部工作步文件。
2. 工作步文件负责具体写法和 API 查表方向；接口归属不清时，先按工作步文件的“查证入口与输出要求”确定模块或对象，再进入 `references/api/api-index.md` 和对应 API 源文核对。
3. 案例库只作为组织方式参考，不作为接口、参数或工况标准。

## API 查证

**查证规则**：排定工作步后、写脚本前，**先按下表一次性把这轮会用到的 api 目录取齐**。每写一句接口再回头翻一次目录，查证次数会随接口数量成倍放大，是脚本生成最主要的耗时来源；而一个工况需要哪几个目录，在排完工作步的这一刻就已经确定了。

| 判定结论 | 这轮需要取的 api 目录 |
| --- | --- |
| 任何工况（必取） | [`api-global-variables/`](../../api/api-global-variables/)（工作步 02 的开关）、[`api-dyna-common/`](../../api/api-dyna-common/)（求解、保存、监测） |
| 主模块 `blkdyn` | [`api-blkdyn/`](../../api/api-blkdyn/) |
| 主模块 `pdyna` | [`api-pdyna/`](../../api/api-pdyna/) |
| 主模块 `skwave` | [`api-skwave/`](../../api/api-skwave/) |
| 含工作步 03（CDEM 自建几何或剖网格） | [`api-preprocessing/`](../../api/api-preprocessing/) |
| 含刚性面、压板、边界体、锚杆、桩、连接件 | [`api-rdface/`](../../api/api-rdface/)、[`api-structural/`](../../api/api-structural/) |
| 要取具体对象的字段名（监测量、结果字段） | [`api-appendix-full/`](../../api/api-appendix-full/) |

`api-rdface/` 与 `api-structural/` 不是冷门目录：刚性面常用于施加边界与加载，杆件常用于炮孔或配筋，判定里出现这类对象就要取。

真正只在特定问题类型下才取的是 [`api-advanced/`](../../api/api-advanced/)（`pdyna` 扩展，如破片飞散），判定结论没点到就不取。

取齐之后仍要遵守一条：**接口名、参数个数与顺序、本构字符串一律以 api 源文为准**，批量取齐是为了少翻几次目录，不是为了凭记忆写。查不到就记为待确认，不猜。

## 脚本组织方案速查

当工况不完全对应 [`CDEM-Shallow-Buried-Blast-Workflow.md`](CDEM-Shallow-Buried-Blast-Workflow.md) 某一节时，用这张表兜底排定工作步。主模块、辅助模块，以及是否含破裂/接触面、是否多阶段这两项标注，都以 [`../CDEM-Module-Select.md`](../CDEM-Module-Select.md) 的判定为准。先按主模块取核心工作步，再按两项标注增补，辅助模块只增补对应步、不改变主干顺序。

| 主模块 | 核心工作步 | 按标注增补 |
| --- | --- | --- |
| `blkdyn` | 01、02、03、05、08、09、10、11、13 | 含破裂或接触面，加 04、06；含耦合场，加 07；多阶段，加 12 |
| `pdyna` | 01、02、03、05、06、08、09、10、11、13 | 块体转颗粒或爆后飞散，加 12 |
| `skwave` | 01、02、03、08、09、11、13 | 波致固体破坏，加 04、05、06、10；多阶段，加 12 |

辅助模块按下面增补对应步：结构单元或刚柔面，加 05、09；渗流或热，加 07；颗粒飞散，加 05。

**是否多阶段先判定、再排步，不要先按单阶段排完再回头拆。** 上表的"多阶段，加 12"只是结论；是否多阶段怎么判、判完之后哪些工作步要按阶段各写一遍、骨架怎么排，一律见 [Step12-Multi-stage-Coupling.md](Step12-Multi-stage-Coupling.md)，本文不重复展开。

纯几何、纯网格的前处理，和纯后处理这类没有物理主模块的任务，不走上面的主模块排步，由 [`../CDEM-Working-Mode.md`](../CDEM-Working-Mode.md) 分流到 [`../CDEM-Preprocessing-Guide.md`](../CDEM-Preprocessing-Guide.md) 或 [Step13-Result-Output-and-Post-processing.md](Step13-Result-Output-and-Post-processing.md)。

## 现有工况的工作流

将工况规格对照下面这 7 类，落在其中的，先去 [`CDEM-Shallow-Buried-Blast-Workflow.md`](CDEM-Shallow-Buried-Blast-Workflow.md) 找对应条目参照执行。不在其中的，回上面的速查表按主模块排定。

- 钻孔装药爆破致损、弹体侵彻打靶、冲击致裂与层裂、侵爆复合毁伤、爆生破片飞散、冲击波流场传播、结构受爆流固加载，均有工作流。

