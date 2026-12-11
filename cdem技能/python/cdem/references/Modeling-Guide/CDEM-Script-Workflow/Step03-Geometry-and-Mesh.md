# 工作步 03：几何与网格

本步规定几何、网格、组号、选择域和求解模块对象的建立方式。它决定计算对象是什么、离散结构如何进入 CDyna，以及后续材料、接触面、边界、初始条件和输出对象如何绑定。

工作步 03 的核心不是“用哪个建网格函数”，而是先确定网格来源和拓扑组织。外部网格导入、内置几何剖分、中间 `mesh` 对象转换、颗粒生成、冲击波流场网格和结构单元不能混成同一条脚本路径。

## 建模路径

本步假定主模块与辅助模块已由 [`../CDEM-Module-Select.md`](../CDEM-Module-Select.md) 选定。

| 网格来源 | 适用情形 | 接口族方向 | 后续约束 |
| --- | --- | --- | --- |
| 内置几何与网格剖分 | 用户给出规则几何、孔洞、分区或可由脚本生成的拓扑 | `igeo`/`imeshing` 建几何与剖分网格，再传递至计算模块接入求解。**推荐稳妥路径**：`imeshing.GenMeshByGmsh(...)` 导出 `.msh` 后 `blkdyn.ImportGrid("gmsh", ...)` 导入。 | 组号和几何域必须提前规划 |
| 外部网格导入 | 用户已有 `.k`、`.gid`、.inp`、`.msh`、平台网格或案例网格 | `ImportGrid` 或对应导入接口，用于传递至计算模块 | 导入后必须检查维度、组号、单元类型和坐标单位 ||
| 直接求解模块建模 | 简单规则模型、材料试验、演示脚本；**用户说"内置规则网格"、只要矩形/长方体/圆盘时优先走这条** | `blkdyn.GenBrick2D`（二维矩形）、`GenBrick3D`（长方体）、`GenCircle`（圆盘）直接生成，不经过 igeo/imeshing、也不用导出导入；生成后可用 `blkdyn.MoveGrid` 平移，多块拼接时分别生成再平移 | 基点在原点，组号在生成时指定；仅适合简单模型；复杂孔洞、裂隙或多部件装配走内置几何剖分或外部导入 |
| 颗粒主干 | 已选 `pdyna`，需生成或继承颗粒 | `pdyna` 颗粒生成、导入或继承接口 | 颗粒材料和接触规则不走块体单元本构 |
| 冲击波主干 | 已选 `skwave`，需建立流场网格 | `skwave` 流场网格和介质设置接口 | 波固耦合时需与固体网格接口关系配套 |
| 结构与刚柔性面 | 已启用结构单元或刚柔面 | `bar`、`rdface`、耦合面相关接口 | 几何对象要与边界、接触和输出对象一致 |

若内部生成网格并形成 `imeshing` 活对象，常用推荐口径是由求解模块读取该网格对象；外部已成型网格则优先按导入路径处理。具体函数签名必须到 API 中核对。

## 拓扑、组号与选择域

几何与网格阶段必须形成可供后续工作步引用的分区体系。组号是材料赋值、接触面切割、边界施加、监测导出和多阶段切换的共同坐标。

复杂拓扑应先区分下列几类：

- 孔洞；
- 保留子域；
- 嵌入结构；
- 贯通裂隙；
- 非贯通裂隙；
- 材料界面；
- 外边界。

只有拓扑分类明确后，工作步 04 才能决定切割哪些接触面，工作步 06 才能赋予界面本构。

## 与工作步 04 的边界

工作步 03 负责生成或导入单元网格，工作步 04 负责在已有网格上创建接触面并更新拓扑。凡需要表达破裂、节理、层理、爆炸裂纹、侵彻接触或自由面接触的工况，不能只停在工作步 03；必须继续进入工作步 04。

反过来，工作步 04 不应替代工作步 03 生成几何。若网格来源、组号、单元类型或坐标范围尚未明确，不能直接编写接触面切割函数。

## 跨工作步关系

| 关联工作步 | 约束关系 |
| --- | --- |
| 工作步 02 | 某些耦合场、接触搜索或内存开关需要在建模前设置。 |
| 工作步 04 | 裂纹、节理、层理、自由边界和自动接触依赖网格拓扑。 |
| 工作步 05 / 工作步 06 | 单元组与接触面对材料和本构绑定具有决定作用。 |

## 常用接口

下表只给函数名和用途，帮助快速定位；参数个数、顺序、类型一律以对应 API 文档和真实签名为准。

| 接口 | 用途 | API 文档 |
| --- | --- | --- |
| `blkdyn.ImportGrid` | 导入外部网格（gmsh、gid、ansys 等格式） | [api-blkdyn-Mesh-Set.md](../../api/api-blkdyn/api-blkdyn-Mesh-Set.md) |
| `blkdyn.GenBrick2D / GenBrick3D / GenCircle` | 块体模块内置的规则网格（矩形、长方体、圆盘） | [api-blkdyn-Mesh-Set.md](../../api/api-blkdyn/api-blkdyn-Mesh-Set.md) |
| `blkdyn.MoveGrid` | 按组平移网格，用于拼接多段内置网格 | [api-blkdyn-Mesh-Set.md](../../api/api-blkdyn/api-blkdyn-Mesh-Set.md) |
| `igeo.GenRect / GenCircle / GenLine / GenLineLoop / GenSurface` | 几何建模：先生成线框，再由线框生成面（可扣洞） | [api-preprocessing-igeo.md](../../api/api-preprocessing/api-preprocessing-igeo.md) |
| `imeshing.GenMeshByGmsh` | 由 igeo 几何生成 gmsh 网格文件，之后用 blkdyn.ImportGrid 导入 | [api-preprocessing-imeshing.md](../../api/api-preprocessing/api-preprocessing-imeshing.md) |

## 查证入口与输出要求

工作步 03 应核对 `references/api/api-preprocessing/`、`references/api/api-blkdyn/`、`references/api/api-pdyna/`、`references/api/api-skwave/`，并参考 `references/Modeling-Guide/CDEM-Preprocessing-Guide.md` 与 `references/Modeling-Guide/CDEM-Complex-Geometry-Preprocessing.md`。案例库只能参考相近工况的几何组织方式和分组习惯。

本步输出几何网格卡，包含网格来源、维度、单位、单元类型、组号设计、接触候选面、边界区域、耦合区域、监测区域和待确认拓扑。若用户只给出物理描述而未给出几何尺寸，应先形成可调整参数，不得虚构确定尺寸。
