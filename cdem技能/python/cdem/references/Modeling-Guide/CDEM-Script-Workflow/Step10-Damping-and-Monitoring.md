# 工作步 10：阻尼与监测

本步规定计算过程中的数值耗散、稳定性控制和运行监测布置。它回答“计算过程是否稳定、阻尼如何处理、关键响应是否需要实时记录”，不负责最终结果导出和后处理。

阻尼不是通用稳定按钮。静力平衡、准静态加载、真实动力、爆炸冲击、颗粒运动和耦合场长时程推进对阻尼的要求不同；监测也不是输出全部结果，而是在计算过程中跟踪少量关键量。

## 阻尼类型与使用边界

| 阻尼或稳定控制 | 适用判断 | 接口族方向 | 禁止误用 |
| --- | --- | --- | --- |
| 局部阻尼 | 静力平衡、准静态加载、开挖后求稳 | `blkdyn.SetLocalDamp...` 等 | 真实动力阶段不得默认沿用强局部阻尼 |
| 瑞利阻尼 | 地震、结构动力、需要频率相关耗散 | 瑞利阻尼参数与开关 | 参数需有频率依据，不能随意填值 |
| 沙漏阻尼 | 低阶单元或数值零能模式控制 | 沙漏阻尼全局变量 | 只能作为数值稳定检查项 |
| 颗粒阻尼 | 颗粒堆积、散体流动、碰撞耗散 | `pdyna` 局部/黏性阻尼 | 不等同于块体局部阻尼 |
| 杆件和刚体阻尼 | 支护、刚性面加载、结构响应 | `bar`、`rdface` 阻尼接口 | 需与结构对象一致 |
| 时间步修正 | 接触刚度高、动力冲击、耦合场稳定性问题 | 时间步修正、缩放和稳定控制变量 | 不应掩盖材料或网格错误 |

静力转动力时，阻尼策略必须由工作步 12 明确切换。典型情况是静力阶段用较大局部阻尼快速求稳，动力阶段降为小值或零，并按需要改用瑞利阻尼。

## 监测布置

监测用于计算过程中的关键响应跟踪，通常服务于收敛判断、终止条件、关键点时程和异常检查。

### 监测对象与能力

**块体节点（block）**：可监测运动学量（位移、速度、加速度）、力学量（内力、外力）、应力应变（应力应变6分量、主应力应变、平均应力、塑性应变）、渗流量（孔压、饱和度、孔隙率、流速）、热传导量（温度、热流速）。

**接触面/半弹簧（spring）**：可监测接触位移（法向/切向）、接触应力、**损伤因子**（拉伸损伤、剪切损伤）、**破坏标记**（是否破坏）、**断裂标记**（是否断裂/强度归零）、**破裂类型**（拉破裂/剪破裂/拉剪复合破裂，当前/初始状态）。

**颗粒（particle）**：可监测运动学量（位移、速度、加速度、转角、转速）、受力状态（接触力、力矩、外力）、应力应变（应力6分量、体积应变、剪切应变）。

**杆件（bar）**：可监测运动学量（位移、速度、加速度、转角）、内力（全局坐标系、局部坐标系法向力/切向力）、弯矩/扭矩。

**刚性面（rdface）**：可监测与块体/颗粒的接触力/力矩（全局/局部坐标系）、刚性面的位移/速度（全局/局部坐标系）、节点运动、Part运动/转动。

**裂隙渗流（fracsp）**：可监测裂隙节点流速、裂隙压力、饱和度、裂隙开度。

**冲击波（skwave）**：可监测流体压力、密度、流速、能量密度、温度、气体类型、绝热指数。

**全局统计量（gvalue）**：可监测**计算不平衡率**（固体/流体/杆件/颗粒各自不平衡率）、**接触面破坏统计**（弹簧破坏度、弹簧破裂度、强/弱损伤区占比、等效破裂率）、**块体破坏统计**（块体破坏度、块体破裂度、强/弱损伤区体积占比、等效破裂率、等效破裂体积）、流体/裂隙流统计量（总质量、饱和体积、等效半径）。

### 监测接口

`dyna.Monitor(strType, strName, x, y, z)`：监测指定坐标或ID处的测点信息。

`dyna.MonitorBySel(strType, strName)`：根据 Genvi 平台选择的节点进行监测。

`dyna.RegionMonitor(strType, strName, nCoordType, nValueType, nRegionType, afRegionValue[])`：监测某一区域（box/sphere/group）内的统计信息（平均值/累加值/各点值）。

`dyna.DrawMonitorPos()`：绘制监测点空间位置，用红色圆点表示，用于检查监测点布置是否正确。

具体的 `strType`、`strName` 字段名称、坐标/ID 语义必须查 `references/api/api-dyna-common/api-dyna-common-Result-Set.md`。`MonitorBySel` 的标题与示例可能存在不一致，应按当前接口说明核对后使用。

## 运行稳定性规则

阻尼、时间步、接触刚度和网格尺寸相互耦合。接触面刚度过大、材料波速高、网格过小或动力载荷过陡，都会使稳定时间步下降。此时不能只靠增大阻尼解决，应回查工作步 03、工作步 05、工作步 06 和工作步 09。

监测频率应与问题时间尺度匹配。爆炸、冲击和波传播需要更密集的关键时程监测，但不能把所有节点都作为监测点；长时程渗流或热传导可降低监测频率，同时保留关键区域和边界通量。

## 跨工作步关系

| 关联工作步 | 约束关系 |
| --- | --- |
| 工作步 02 | 阻尼开关、时间步修正和监测间隔常通过全局变量控制。 |
| 工作步 05 / 工作步 06 | 材料波速、接触刚度和界面强度影响稳定时间步。 |
| 工作步 07 | 耦合场长时程推进需要专门的稳定性和监测策略。 |
| 工作步 09 | 动态边界、冲击载荷和自由场输入会改变阻尼要求。 |
| 工作步 11 | `SuperCal` 等按监测量停止的求解方式依赖本步监测设置。 |
| 工作步 12 | 多阶段中阻尼、时间步和监测对象可能需要重新设置。 |
| 工作步 13 | 监测数据是否写入文件、如何导出和后处理由工作步 13 决定。 |

## 常用接口

下表只给函数名和用途，帮助快速定位；参数个数、顺序、类型一律以对应 API 文档和真实签名为准。

| 接口 | 用途 | API 文档 |
| --- | --- | --- |
| `blkdyn.SetLocalDamp / SetRayleighDamp` | 局部阻尼、瑞利阻尼系数；瑞利阻尼还要在工作步 02 打开 If_Cal_Rayleigh | [api-blkdyn-Damp-Set.md](../../api/api-blkdyn/api-blkdyn-Damp-Set.md) |
| `dyna.Monitor` | 布置时程监测点 | [api-dyna-common-Result-Set.md](../../api/api-dyna-common/api-dyna-common-Result-Set.md) |

## 查证入口与输出要求

### API 模块查证

工作步10涉及的接口函数按功能分类：

| 功能 | API 目录 | 典型函数族 |
|------|---------|----------|
| 阻尼设置 | `references/api/api-blkdyn/` | 局部阻尼、瑞利阻尼、沙漏阻尼 |
| 全局阻尼开关 | `references/api/api-global-variables/` | 附表1.1/1.3（阻尼相关全局变量） |
| 监测设置 | `references/api/api-dyna-common/` | `Monitor`、`MonitorBySel`、`RegionMonitor` |
| 颗粒阻尼 | `references/api/api-pdyna/` | 颗粒局部/黏性阻尼 |
| 杆件阻尼 | `references/api/api-structural/` | 杆件阻尼参数 |

### 对象字段查证（附表2-19）

本步设置监测点时，需要指定监测对象的哪些字段（位移、速度、应力、接触力等），这些字段名必须从对应附表查证，通过各模块的`Get*Value()`函数查询：

#### 块体单元（附表2）

**接口函数**：

`blkdyn.GetElemValue()`：获取单元信息（监测函数内部调用）

接口文档：`..\references\api\api-blkdyn\api-blkdyn-ExportData-GetData.md`

**可用于监测的信息如下**：

- **单元几何状态**：体积、质心（3分量）、组号
- **单元力学状态**：应力（6分量）、应变（6分量）、压力
- **单元损伤与破坏**：损伤、塑性应变（6分量）、等效塑性应变
- **单元材料参数**：弹性模量、泊松比、密度

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-blkdyn.md` 附表2（单元字段表）

#### 块体节点（附表3）

**接口函数**：

`blkdyn.GetNodeValue()`：获取节点信息（监测函数内部调用）

接口文档：`..\references\api\api-blkdyn\api-blkdyn-ExportData-GetData.md`

**可用于监测的信息如下**：

- **节点位置**：初始坐标（`Coord0`，3分量）、当前坐标（`Coord`，3分量）
- **节点运动状态**：位移（`Displace`，3分量）、速度（`Velocity`，3分量）、加速度（`Acceleration`，3分量）
- **节点受力状态**：受力（`Force`，3分量）、质量（`Mass`）
- **节点应力应变**：应力（`Stress`，6分量）、应变（`Strain`，6分量）

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-blkdyn.md` 附表3（节点字段表）

#### 半弹簧（附表4）

**接口函数**：

`blkdyn.GetSpringValue()`：获取半弹簧信息（监测函数内部调用）

接口文档：`..\references\api\api-blkdyn\api-blkdyn-ExportData-GetData.md`

**可用于监测的信息如下**：

- **接触面受力**：法向力（`Fn`）、切向力（`Ft`，2分量）、合力（`TotalForce`）
- **接触面位移**：法向位移（`Un`）、切向位移（`Ut`，2分量）
- **接触面破坏状态**：裂纹状态（`IsCrack`，0-未开裂/1-拉裂/2-剪裂）、损伤（`Damage`）
- **接触面刚度与强度**：法向刚度（`Kn`）、切向刚度（`Kt`）、内聚力（`Cohesion`）、抗拉强度（`Tension`）、摩擦角（`FrictionAngle`）

#### 杆件单元（附表10）

**接口函数**：

`bar.GetSegValue()`：获取杆件单元信息

接口文档：`..\references\api\api-structural\api-structural-Bar-Interfacefun.md`

**可用于监测的信息如下**：

- **杆件几何**：长度（`Length`）、截面积（`SectionArea`）、局部坐标系（`LocalDir`，9分量）
- **杆件材料**：弹性模量（`Young`）、泊松比（`Poisson`）、密度（`Density`）、抗拉强度（`Tension`）、抗压强度（`Compression`）
- **杆件受力状态**：全局坐标系下力（`GlobalForce`，3分量）、局部坐标系下力（`LocalForce`，3分量）、全局坐标系下力矩（`GlobalMoment`，3分量）、局部坐标系下力矩（`LocalMoment`，3分量）
- **杆件破坏状态**：破坏类型（`FailType`，0-接触/1-拉/2-压/3-剪）、塑性应变（`PlasticStrain`，3分量）

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-support.md` 附表10（杆件单元字段表）

#### 杆件节点（附表11）

**接口函数**：

`bar.GetNodeValue()`：获取杆件节点信息

接口文档：`..\references\api\api-structural\api-structural-Bar-Interfacefun.md`

**可用于监测的信息如下**：

- **杆件节点位置**：初始坐标（`Coord0`，3分量）、当前坐标（`Coord`，3分量）
- **杆件节点平动**：位移（`Displace`，3分量）、速度（`Velocity`，3分量）、加速度（`Acceleration`，3分量）、位移增量（`DeltDisp`，3分量）
- **杆件节点转动**：转动位移（`RotaDisp`，3分量）、转动速度（`RotaVel`，3分量）、转动加速度（`RotaAcc`，3分量）、转动位移增量（`DeltRotaDisp`，3分量）
- **杆件节点受力**：内力（`InternalForce`，3分量）、内力矩（`InternalMoment`，3分量）、施加外力（`AppliedForce`，3分量）、施加力矩（`AppliedMoment`，3分量）
- **杆件节点边界**：是否施加外力（`IfApplyForce`，3分量）、是否固定速度（`IfFixVel`，3分量）、固定速度值（`FixedVel`，3分量）

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-support.md` 附表11（杆件节点字段表）

#### 颗粒（附表15）

**接口函数**：

`pdyna.GetParticleValue()`：获取颗粒信息

接口文档：`..\references\api\api-pdyna\api-pdyna-ExportData-GetData.md`

**可用于监测的信息如下**：

- **颗粒位置**：初始坐标（`Centroid0`，3分量）、当前坐标（`Centroid`，3分量）
- **颗粒平动**：位移（`Displace`，3分量）、速度（`Velocity`，3分量）、加速度（`Acceleration`，3分量）
- **颗粒转动**：转角（`RotaDisp`，3分量）、角速度（`RotaVel`，3分量）、角加速度（`RotaAcc`，3分量）
- **颗粒几何属性**：半径（`Rad`）、形状因子（`ShapeFactor`）、类型（`Type`）
- **颗粒接触状态**：接触力（`ContactForce`，3分量）、接触数量（`ContactNum`）

**查证位置**：`references/api/api-appendix-full/api-appendix-tables-particle.md` 附表15（颗粒字段表）

### 输出要求

本步输出阻尼配置卡和监测点配置卡，包含阻尼类型选择依据、监测对象选择、监测字段清单、输出文件命名和监测频率。对时间步稳定性问题应给出诊断方向，对全局能量监测应说明合理性判据。

案例库只用于参考相近工况的阻尼量级、监测点布置和稳定性检查习惯，不作为参数标准。
