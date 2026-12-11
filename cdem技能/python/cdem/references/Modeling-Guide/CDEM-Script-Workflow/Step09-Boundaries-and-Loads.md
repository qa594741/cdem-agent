# 工作步 09：边界与载荷

本步规定机械边界、动力输入、静态载荷、冲击波边界、颗粒边界、杆件/刚体边界和流场边界的组织方式。它回答“外部如何作用于模型”，不负责材料内部响应、初始状态、阻尼或求解推进。

边界与载荷是 工作步中变体最多的工作步之一。模型不能只根据“固定”“压力”“速度”“冲击波”等词直接套函数，而应先判断作用对象、持续方式、加载形式和物理模块。

## 边界与载荷判定

本步假定主模块与辅助模块已由 [`../CDEM-Module-Select.md`](../CDEM-Module-Select.md) 选定。下表按已选模块把边界/载荷子任务指到对应接口族；“作用对象”一维只做接口族分流，不重新判断该用哪个模块。

| 判定维度 | 需要明确的问题 | 影响 |
| --- | --- | --- |
| 作用对象 | 块体、节点、单元面、颗粒、杆件、刚体面、流场边界、耦合场边界 | 指向已选模块的对应接口：`blkdyn`、`pdyna`、`bar`、`rdface`、`skwave` 或耦合场接口 |
| 作用方式 | 约束、释放、力、面力、速度、位移、压力、流量、温度、入流 | 决定接口族和参数形式 |
| 时间属性 | 初始一次性、持续边界、静态载荷、时程曲线、分阶段替换 | 决定是否与工作步 08、工作步 11、工作步 12 关联 |
| 空间范围 | 坐标、组号、选择集、面、边界编号、区域 | 决定脚本中的定位方式 |
| 物理语义 | 准静态、动力冲击、爆炸等效、真实冲击波、地震输入、支护加载 | 决定选用自由场、无反射、波场或结构接口族，模块已在上游选定 |

若用户只说“施加压力”或“给速度”，必须先判断这是边界条件、初始条件还是加载曲线。不能由模型自行把模糊需求固定成一种接口。

## 主要变体与接口族

| 工况变体 | 判断条件 | 接口族方向 | 禁止误用 |
| --- | --- | --- | --- |
| 固定约束与释放 | 边界固定、位移约束、阶段释放 | `blkdyn.FixV...`、`FreeV...` 等约束接口 | 释放约束不是删除边界区域 |
| 静态速度、力、面力 | 准静态加载、压缩、拉伸、剪切、重力 | `ApplyCondition...`、重力或静态载荷接口 | 初速度不应写成持续速度边界 |
| 动态时程载荷 | 地震波、脉冲力、速度时程、压力时程 | `ApplyDyna...` 与外部曲线文件 | 曲线路径和采样单位必须明确 |
| 无反射边界 | 波传播、爆炸、冲击、地震动力 | `SetQuietBound...` 等吸波边界 | 不适合普通静力边界替代 |
| 自由场边界 | 地震输入、场地响应、边坡动力 | `SetFreeFieldBound...` 等接口 | 需要与初始平衡和动力阶段切换配合 |
| 弹簧边界与转动 | 弹性支承、结构约束、旋转加载 | 弹簧边界、转动条件接口 | 刚度、转轴和作用点不能省略 |
| 爆炸等效边界 | 用经验冲击波压力加载固体边界 | `ApplyShockWave...` 等边界压力方向 | 不等于建立 `skwave` 流场 |
| 颗粒边界 | 颗粒固定、释放、力、面力、重力、无反射 | `pdyna` 边界与载荷接口 | 不得套用块体节点边界 |
| 杆件和刚柔性面 | 锚杆预应力、支护力、刚体压板运动 | `bar`、`rdface` 边界接口 | 支护材料、边界和监测需分工作步组织 |
| 流场边界 | 冲击波入流、固壁、透射、反射 | `skwave` 边界接口 | 不应与固体面力混写 |

此表负责把自然语言需求路由到接口族。具体函数名、参数、方向约定和单位必须由 API 核对。

## 脚本组织规则

边界脚本应先定位作用域，再给出物理量，再设置时间属性，最后说明是否随阶段改变。对于动力边界，时程文件路径、采样间隔、幅值单位和方向必须由用户输入、资料或可调整参数提供。

同一边界区域在不同阶段可能有不同含义。例如静力阶段固定侧边，动力阶段释放并改为自由场边界；开挖前岩体连续，开挖后新自由面可能需要无反射、支护或接触边界。此类变化不应分散处理，应交给工作步 12 写成阶段边界替换。

爆炸工况需要区分几类写法，分属不同工作步：

- 实体爆源材料 → 工作步 05；
- 装药与介质界面 → 工作步 06；
- 等效冲击波压力边界 → 工作步 09，也就是本步；
- 真实冲击波流场 → `skwave` 相关工作步。

不能因用户说“爆炸”就固定一种方式。

## 跨工作步关系

| 关联工作步 | 约束关系 |
| --- | --- |
| 工作步 01 | 动态曲线文件和边界输入文件依赖路径管理。 |
| 工作步 02 | 动态边界、自由场、吸波和流场边界需要对应计算控制。 |
| 工作步 03 | 边界区域来自组号、坐标、选择集、边界面或流场网格。 |
| 工作步 08 | 初速度、初始压力、初温与持续边界必须区分。 |
| 工作步 10 | 动力载荷常需要重新审查阻尼和时间步稳定性。 |
| 工作步 11 | 边界时程需要与求解时间、步数和终止条件一致。 |
| 工作步 12 | 分阶段释放、替换、支护施作和加载路径变化由工作步 12 管理。 |
| 工作步 13 | 边界是否生效应通过反力、位移、速度、波压或流量输出验证。 |

## 常用接口

下表只给函数名和用途，帮助快速定位；参数个数、顺序、类型一律以对应 API 文档和真实签名为准。

| 接口 | 用途 | API 文档 |
| --- | --- | --- |
| `blkdyn.FixV / FixVByCoord / FreeV` | 固定或释放节点速度（位移约束、准静态速度加载） | [api-blkdyn-Boundary-Set.md](../../api/api-blkdyn/api-blkdyn-Boundary-Set.md) |
| `blkdyn.ApplyConditionByCoord` | 按坐标范围施加面力、应力等静载 | [api-blkdyn-Boundary-Set.md](../../api/api-blkdyn/api-blkdyn-Boundary-Set.md) |
| `blkdyn.ApplyDynaSinVarByCoord / ApplyDynaLineVarByCoord` | 正弦、分段线性动载 | [api-blkdyn-Boundary-Set.md](../../api/api-blkdyn/api-blkdyn-Boundary-Set.md) |
| `blkdyn.SetQuietBoundByCoord / SetQuietBoundByCylinder` | 无反射（粘性）边界，爆炸、冲击类动力计算常用 | [api-blkdyn-Boundary-Set.md](../../api/api-blkdyn/api-blkdyn-Boundary-Set.md) |

## 查证入口与输出要求

### API 模块查证

工作步09涉及的接口函数按作用对象分类：

| 作用对象 | API 目录 | 典型函数族 |
|---------|---------|----------|
| 块体节点边界 | `references/api/api-blkdyn/` | 约束、释放、力、速度、位移边界（`Boundary-Set.md`） |
| 颗粒边界 | `references/api/api-pdyna/` | 颗粒约束、力、边界条件 |
| 杆件/刚性面 | `references/api/api-structural/`、`references/api/api-rdface/` | 杆件预应力、刚性面运动 |
| 冲击波/流场边界 | `references/api/api-skwave/` | 入流、出流、固壁、透射边界 |
| 耦合场边界 | `references/api/api-coupled/` | 渗流、热传导边界条件 |

### 对象字段查证（附表2-19）

本步设置边界约束、施加载荷后，需要查询边界节点的约束状态、受力、位移、速度来验证边界是否生效，通过各模块的`Get*Value()`/`Set*Value()`函数操作，字段名和可设置性从以下附表查：

#### 块体节点（附表3）

**接口函数**：

`blkdyn.GetNodeValue()`：获取节点信息

接口文档：`..\references\api\api-blkdyn\api-blkdyn-ExportData-GetData.md`

~~`blkdyn.SetNodeValue()`~~（**不存在**）

替代函数：`blkdyn.SetNodeValueFast()`或`blkdyn.SetNodeValueJS()`

接口文档：`..\references\api\api-blkdyn\api-blkdyn-ExportData-GetData.md`

**可用于设置与查询的信息如下**：

- **节点几何**：初始坐标（3分量，只读）、当前坐标（3分量，只读）
- **边界约束**：是否固定（3分量）、固定值（3分量）
- **运动状态（只读）**：位移（3分量）、速度（3分量）、加速度（3分量）
- **受力状态（只读）**：节点受力（3分量）
- **验证边界状态（只读）**：应力（6分量）、应变（6分量）

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-blkdyn.md` 附表3（块体节点字段表）

#### 孔隙渗流节点（附表6）

**接口函数**：

`poresp.GetNodeValue()`：获取渗流节点信息

接口文档：`..\references\api\api-coupled\api-coupled-poresp.md`

`poresp.SetNodeValue()`：设置渗流节点信息

接口文档：`..\references\api\api-coupled\api-coupled-poresp.md`

**可用于设置与查询的信息如下**：

- **渗流边界条件**：边界类型（0-自由/1-恒压/2-恒流/3-不透水）、边界孔压、边界流量
- **验证边界状态（只读）**：孔压、流量、饱和度

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-seepage.md` 附表6（孔隙渗流节点字段表）

#### 裂隙渗流半弹簧（附表7）

**接口函数**：

`fracsp.GetSpringValue()`：获取裂隙渗流信息

接口文档：`..\references\api\api-coupled\api-coupled-fracsp.md`

`fracsp.SetSpringValue()`：设置裂隙渗流信息

接口文档：`..\references\api\api-coupled\api-coupled-fracsp.md`

**可用于设置与查询的信息如下**：

- **裂隙边界条件**：边界类型、边界压力、边界流量
- **验证边界状态（只读）**：压力、流量、开度

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-seepage.md` 附表7（裂隙渗流半弹簧字段表）

#### 热传导节点（附表8）

**接口函数**：

`heatcd.GetNodeValue()`：获取热传导节点信息

接口文档：`..\references\api\api-coupled\api-coupled-heatcd.md`

`heatcd.SetNodeValue()`：设置热传导节点信息

接口文档：`..\references\api\api-coupled\api-coupled-heatcd.md`

**可用于设置与查询的信息如下**：

- **热边界条件**：边界类型（0-自由/1-恒温/2-恒热流/3-对流）、边界温度、边界热流
- **验证边界状态（只读）**：温度、热流

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-heat.md` 附表8（热传导节点字段表）

#### 刚性面（附表13）

**接口函数**：

`rdface.GetElemValue()`：获取刚性面信息

接口文档：`..\references\api\api-rdface\api-rdface-Function.md`

`rdface.SetElemValue()`：设置刚性面信息

接口文档：`..\references\api\api-rdface\api-rdface-Function.md`

**可用于设置与查询的信息如下**：

- **刚性面几何与类型**：类型（1-线段/2-平面，只读）、组号、体心（3分量，只读）、总顶点数（只读）、长度或面积（只读）
- **刚性面模型**：计算模型（0-空模型/1-实模型）
- **刚性面运动**：运动速度（3分量）、传送带速度（3分量）
- **接触参数**：法向接触刚度、切向接触刚度、内聚力、抗拉强度、内摩擦角
- **局部坐标系（只读）**：局部坐标系（9分量）
- **其他**：Part的ID号（只读）、自定义单元变量（6分量）

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-rdface.md` 附表13（刚性面字段表）

- **刚性面运动边界**：运动速度、加速度、位移、约束条件（用于施加边界载荷或约束）
- **验证刚性面状态（只读）**：位移、速度、受力、接触力

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-rdface.md` 附表13（刚性面字段表）

### 输出要求

本步输出边界载荷卡，包含作用对象、作用范围、物理量类型、方向、大小、时程、文件路径、阶段变化、所需控制开关、验证输出和待确认信息。若边界含义不明确，应保留候选解释，不应直接落成单一接口。

案例库只用于参考相近工况如何布置边界和加载路径，不作为参数标准。
