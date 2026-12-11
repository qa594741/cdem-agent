# API 总索引

本索引用于定位接口、变量、字段和平台函数所在文档；

本文件只用于 API 路由：当已经知道或大致判断出模块时，用它找到对应 API 目录、模块内索引或附表入口。

API 文档是接口名、参数顺序、变量名、监测字段和示例格式的最终核对依据；

---

## 1. 使用方式

- 需要找 API 文件或目录时，使用文件搜索工具。
- 需要找函数名、锚点、变量名、模型名或字段名时，使用文本搜索工具。
- 命中后只读取相关片段，不整篇加载大 API 文件。
- 已知函数名时，优先直接在对应 API 目录中检索函数名或 `HJS_` 锚点，不必先读模块 index。
- 不知道函数名但知道功能分类时，先读对应模块 index，再进入具体章节。
- 若只知道建模动作、不确定 API 目录，先回到 [CDEM-Script-Workflow/CDEM-Workflow.md](../Modeling-Guide/CDEM-Script-Workflow/CDEM-Workflow.md) 确定工作步、作用对象和接口方向；确定模块或事实类型后，再回到本索引进入对应 `api-*` 源文。

## 2 完整模块列表与推荐实例化默认使用别名

| cdem 类名（导入名） | 默认使用的实例化别名    | 说明             |
| ------------------- | ----------------------- | ---------------- |
| `Dyna`              | `dyna = Dyna()`         | 公共控制与求解   |
| `BlkDyn`            | `blkdyn = BlkDyn()`     | 块体动力学       |
| `PDyna`             | `pdyna = PDyna()`       | 颗粒动力学       |
| `Fracsp`            | `fracsp = Fracsp()`     | 裂隙渗流         |
| `GFlow`             | `gflow = GFlow()`       | 整体渗流         |
| `DFlow`             | `dflow = DFlow()`       | 动态渗流         |
| `Poresp`            | `poresp = Poresp()`     | 孔隙渗流         |
| `HeatCond`          | `heatcond = HeatCond()` | 热传导           |
| `Skwave`            | `skwave = Skwave()`     | 冲击波           |
| `RdFace`            | `rdface = RdFace()`     | 辐射面           |
| `RadFlu`            | `radflu = RadFlu()`     | 辐射流体         |
| `Bar`               | `bar = Bar()`           | 杆件/锚索        |
| `Link`              | `link = Link()`         | 连接件           |
| `MPM`               | `mpm = MPM()`           | MPM 模块         |
| `PCMM`              | `pcmm = PCMM()`         | PCMM 颗粒        |
| `PFly`              | `pfly = PFly()`         | 颗粒飞散         |
| `GFun`              | `gfun = GFun()`         | 通用函数         |
| `Matrix`            | `matrix = Matrix()`     | 矩阵工具         |
| `TRFF`              | `trff = TRFF()`         | 热辐射流体场     |
| `igeo`              | `igeo = igeo()`         | 前处理：几何建模 |
| `imeshing`          | `imeshing = imeshing()` | 前处理：网格生成 |
| `Pargen`            | `pargen = Pargen()`     | 颗粒生成工具     |
| `AI`                | `ai = AI()`             | 无任何功能，勿用 |
| `Path`              | `path = Path()`         | 无任何功能，勿用 |

---

## 3. 模块对应的 API 目录

| 模块或内容 | API 目录 | 入口文件 | 说明 |
| --- | --- | --- | --- |
| `dyna` | [api-dyna-common/](api-dyna-common/) | [api-dyna-common-index.md](api-dyna-common/api-dyna-common-index.md) | 通用全局控制、求解、信息输出等公共接口 |
| `blkdyn` | [api-blkdyn/](api-blkdyn/) | [api-blkdyn-index.md](api-blkdyn/api-blkdyn-index.md) | 块体动力学接口 |
| `pdyna` | [api-pdyna/](api-pdyna/) | [api-pdyna-index.md](api-pdyna/api-pdyna-index.md) | 颗粒动力学接口 |
| `skwave` | [api-skwave/](api-skwave/) | [api-skwave-index.md](api-skwave/api-skwave-index.md) | 冲击波接口 |
| `rdface` | [api-rdface/](api-rdface/) | [api-rdface-index.md](api-rdface/api-rdface-index.md) | 刚性面、刚体边界和接触接口 |
| `bar` / `link` / `trff` | [api-structural/](api-structural/) | [api-structural-index.md](api-structural/api-structural-index.md) | 支护结构和连接单元接口 |
| `poresp` / `fracsp` / `heatcd` | [api-coupled/](api-coupled/) | [api-coupled-index.md](api-coupled/api-coupled-index.md) | 孔隙渗流、裂隙渗流、热传导等耦合接口 |
| `igeo` / `imeshing` / `pargen` | [api-preprocessing/](api-preprocessing/) | [api-preprocessing-index.md](api-preprocessing/api-preprocessing-index.md) | 前处理接口；按几何、网格剖分、颗粒填充、网格导入导出四类进入。 |
| `pcmm` / `mpm` / `pfly` | [api-advanced/](api-advanced/) | [api-advanced-index.md](api-advanced/api-advanced-index.md) | `pdyna` 相关扩展接口资料；`api-advanced` 为目录名，脚本查证按真实接口对象进入 |
| 全局变量、计算开关、全局状态 | [api-global-variables/](api-global-variables/) | [api-global-variables-index.md](api-global-variables/api-global-variables-index.md) | 附表 1.1–1.11；通过 `dyna.Set()` / `dyna.GetValue()` 查全局控制项、开关、输出控制和全局获取量 |
| 对象级字段与属性 | [api-appendix-full/](api-appendix-full/) | [api-appendix-table-index.md](api-appendix-full/api-appendix-table-index.md) | 附表 2–19；查具体单元、节点、半弹簧、颗粒、接触或冲击波节点的字段和属性，部分字段可设置 |

## 4. 全局变量与对象级字段

先按作用域判断要查哪一组附表，不要只根据“单元”“结果”或中文名称判断。

| 用户要查的内容 | 入口 | 识别方式 |
| --- | --- | --- |
| 求解过程、计算时步、计算开关、输出控制、全局状态或模型规模 | [api-global-variables/](api-global-variables/) | `dyna.Set()` / `dyna.GetValue()`，通常不带对象 ID |
| 某个单元、节点、半弹簧、单元面、颗粒、接触或冲击波节点的值 | [api-appendix-full/](api-appendix-full/) | 对象模块的 `Get...Value()` / `Set...Value()`，通常带对象 ID、字段名和分量 ID |

### 附表 1.1–1.11：全局变量

附表 1.1–1.11 描述整个 CDyna 求解环境、模型或计算过程中的全局参数、计算开关、输出控制和全局状态。

- 附表 1.1–1.10 通常通过 `dyna.Set()` 设置，并通过 `dyna.GetValue()` 获取；
- 附表 1.11 只能通过 `dyna.GetValue()` 获取；
- 这些变量不属于某一个单元、节点或颗粒。

### 附表 2–19：对象级字段与属性

附表 2–19 描述具体对象或对象关系上的字段和属性，包括单元、节点、半弹簧、单元面、渗流对象、热对象、杆件、颗粒、接触和冲击波节点。

- 字段通常需要对象 ID；
- 有些字段只能获取，有些字段允许设置；
- 具体读写权限以各附表中的“是否可设置”为准；
- 字段名和分量含义以附表及对应对象 API 为准。
- 部分字段在py版本不可用，在各变量表已经标注

两组附表可以在同一个任务中同时使用，但不能混用调用方式。全局变量负责控制整体计算环境；对象级字段负责描述或修改某个具体对象。

判断规则：不带对象 ID、通过 `dyna.Set()` 或 `dyna.GetValue()` 使用的，先查附表 1.1–1.11；带对象 ID、通过对象模块的 `Get...Value()` 或 `Set...Value()` 使用的，先查附表 2–19。

---

## 5. 常用检索示例

```powershell
以下写法适用于支持 Glob/Grep 的环境；其他环境使用等价的文件搜索和文本搜索能力。

# 查函数或锚点
Grep pattern="HJS_blkdyn_SetMat|blkdyn.SetMat" path="references/api/api-blkdyn"
Grep pattern="HJS_pdyna_CreateByCoord|pdyna.CreateByCoord" path="references/api/api-pdyna"
Grep pattern="HJS_skwave_DefMesh|skwave.DefMesh" path="references/api/api-skwave"
Grep pattern="HJS_pfly_SetFlyPara|pfly.SetFlyPara" path="references/api/api-advanced"

# 查某模块所有函数锚点
Grep pattern="HJS_blkdyn_" path="references/api/api-blkdyn"
Grep pattern="HJS_pdyna_" path="references/api/api-pdyna"

# 查全局变量或附表字段
Grep pattern="Particle_Out_Kill" path="references/api/api-global-variables"
Grep pattern="HJS_append_table_2_blkdyn_Elem" path="references/api/api-appendix-full/api-appendix-table-index.md"
```



