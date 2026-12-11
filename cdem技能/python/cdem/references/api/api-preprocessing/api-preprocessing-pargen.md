<!--HJS_preprocessing_pargen_index-->

# preprocessing API：pargen 颗粒填充接口

本文件由原始 `Mesh模块接口参考手册.md` 按 `pargen` 章节整理而来，用于定位 颗粒填充、边界导入、填充参数设置和颗粒生成控制接口。
参数顺序、格式定义、备注和范例以本文件中的具体函数条目为准。

---


该类主要用于对几何边界进行颗粒填充,形成紧密排列且贴体的颗粒,用于供粒子类算法(如DEM、 SPH、MPM)等算法使用。具体接口如下

### 颗粒填充类接口

> **命名约定（务必先看，本类有例外）**：下表函数名是**真实 Python 绑定名**。`pargen`（`Pargen()` 的实例）大部分方法是 **PascalCase**，但 **`setFill` 是唯一的小写例外**——真实绑定里就叫 `setFill`，写成 `SetFill` 会抛 `AttributeError`。这不是笔误，照写即可。真实绑定共 7 个方法（`cdem` 1.0.473 实测）：`ImportBoundSTL`、`ClearBound`、`Gen`、`setFill`、`GetValue`、`SetValue`、`Export`。

| 序号 | 函数名         | 说明                                           |
| ---- | -------------- | ---------------------------------------------- |
| 1    | ImportBoundSTL | 导入STL格式的几何边界文件                      |
| 2    | ClearBound     | 清除模型边界数据。                             |
| 3    | Gen            | 根据模型边界数据填充粒子。                     |
| 4    | setFill        | 设置空腔内液体填充条件。**注意此方法名为小写开头**，是本类唯一例外。 |
| 5    | GetValue       | 获取相关变量信息。                             |
| 6    | SetValue       | 设置相关变量信息。                             |
| 7    | Export         | 导出填充生成的颗粒数据。**原手册表格未收录**（1.0.473 实测存在），本文暂无详情段落，参数需用 `help(pargen.Export)` 或实测确认。 |

<!--HJS_pargen_importBoundSTL-->

### ImportBoundSTL方法

**说明**

导入1个或多个stl文件,作为粒子填充的几何边界。

**格式定义**

pargen.ImportBoundSTL(astrFileName)

**参数**

*astrFileName*（`list[str, ...]`）：STL网格文件名列表。至少传入1个STL网格文件。实测必须传字符串列表，不能按多个独立字符串参数传入。

```python
#导入2个stl格式的模型边界文件,作为粒子填充的边界
pargen.ImportBoundSTL(["1.stl", "2.stl"])
```

<!--HJS_pargen_clearBound-->

### ClearBound方法

**说明**

清除几何边界数据。

**格式定义**

pargen.ClearBound()

**参数**

无。

**备注**

该命令执行后,所有边界面的三角面片网格将被清除,边界面网格置零。

```python
#清除边界面数据
pargen.ClearBound()
```

<!--HJS_pargen_gen-->

### Gen方法

**说明**

根据设定的粒子半径等指标,对几何边界区域填充粒子。

**格式定义**

pargen.Gen(fParRad)

pargen.Gen(fParRad, afBox)

pargen.Gen(fParRad, afBox, iGapFillFlag)

**参数**

*fParRad*（`float`）：粒子半径（单位：m）。

*afBox*（`list[float, float, float, float, float, float]`，长度固定为6）：产生粒子的边界坐标范围（单位：m），依次为 X 下限、X 上限、Y 下限、Y 上限、Z 下限、Z 上限。实测必须整体作为一个一维列表传入，不能拆成 6 个标量参数。

*iGapFillFlag*（`int`，可选，默认为`0`）：空腔部分是否填充上粒子，只能为`0`或`1`，`0`表示不填充，`1`表示填充。

**备注**

该命令为粒子填充的核心命令,执行该命令后,如果填充粒子半径过小,可能需要等待较长的时间,方 可完成粒子的填充。

**范例**

```python
#对几何边界区域填充粒子,颗粒半径为2m
parmsh = pargen.Gen(2.0)

#指定边界框并填充空腔
parmsh = pargen.Gen(2.0, [0, 10, 0, 10, 0, 10], 1)
```

<!--HJS_pargen_setFill-->

### setFill方法（注意：真实绑定名为小写开头，本类唯一例外）

**说明**

设置液体填充参数。

**格式定义**

pargen.setFill(nMeshId, afNormal, nType, fValue)

**参数**

*nMeshId*（`int`）：输入几何体的ID号，按照输入的几何体顺序从1开始计数；`0`号表示外侧空腔填充流体粒子。

*afNormal*（`list[float, float, float]`，长度固定为3）：填充的重力方向（法向量）的三个分量，如`[0, -1, 0]`表示向Y轴负方向填充。实测必须作为一个三元列表传入，不能拆成 3 个标量。

*nType*（`int`，取值 `1` / `2`）：填充类别，`1`表示按照体积填充，`2`表示按照高度填充。

*fValue*（`float`）：大于0，表示填充值。*nType*为`1`时，表示填充体积（单位：m³）；*nType*为`2`时表示填充高度（单位：m）。

**备注**

执行pargen.Gen()命令前可被多次执行该命令,设置多个填充条件。

```python
#对1号mesh进行液体填充,填充体积为20立方米。
pargen.setFill(1, [0, -1, 0], 1, 20.0)
```

<!--HJS_pargen_getValue-->

### GetValue方法

**说明**

获取粒子填充的相关参数信息。

**格式定义**

pargen.GetValue(strName, iID, iflag)

**参数**

*strName*（`str`，可取值见**附表1**）：参数名称。

*iID*（`int`）：对象编号。实测真实绑定要求该参数必填。

*iflag*（`int`）：分量id，从1开始。实测真实绑定要求该参数必填。

**备注**

该函数存在返回值,返回值为浮点型。

**范例**

```python
#获取并行线程数
nParaNum = pargen.GetValue("ParaNum", 1, 1)
```

<!--HJS_pargen_setValue-->

### SetValue方法

**说明**

设置粒子填充的相关参数信息。

**格式定义**

pargen.SetValue(strName, fValue, iflag=1)

**参数**

*strName*（`str`，可取值见**附表1**）：参数名称。

*fValue*（`float`）：需要设置的参数的值。

*iflag*（`int`，可选，默认为`1`）：分量id，从1开始。

**备注**

该函数可对一些全局量进行设置,用于控制粒子的填充。

**范例**

```python
#设置贴体优化开关为打开状态
pargen.SetValue("OptiPosOption", 1)
```

<!--HJS_pargen_export-->

### Export方法

**说明**

导出填充生成的颗粒数据。

**格式定义**

pargen.Export(strFileName)

pargen.Export(strType, strFileName)

**参数**

*strFileName*（`str`）：导出文件名。

*strType*（`str`）：导出类型。实测该重载存在且可调用，但具体可取值范围尚未完全核实。

**备注**

实测 `pargen.Export("par.dat")` 与 `pargen.Export("pdyna", "par.dat")` 两种写法都可调用成功。

> 待确认：`strType` 的完整可取值范围与各格式输出差异尚未完全核实。

**范例**

```python
pargen.Export("par.dat")
pargen.Export("pdyna", "par.dat")
```

### 附表1 粒子填充控制参数列表

| 序号 | 关键词名称      | 含义                                                         |
| ---- | --------------- | ------------------------------------------------------------ |
| 1    | "ParaNum"       | l 并行线程数,整数,必须大于0,默认值为系统最大核心数。         |
| 2    | "OptiPosOption" | l 贴体优化开关,整数,只能为0或1,0表示不打开优化开关,1表示打开优化开关,默认为0。 |

| 序号 | 关键词名称           | 含义                                                         |
| ---- | -------------------- | ------------------------------------------------------------ |
| 3    | "MemorySafetyFactor" | l 内存占用度,浮点型,大于0小于1,默认0.7(即占用70%内存)。      |
| 4    | "InsideOption"       | l 边界粒子删除开关,整数,只能为0或1,0表示不打开,1表示打开;为了保证贴体操作后粒子不嵌入,可以打开该开关,打开后自动删除正交粒子中与边界最近的那一层粒子,然后进行贴体优化;默认为0 |
| 5    | "AdjustScaleFactor"  | l 粒子贴体优化调整因子,浮点型数组,包含3个分量,分别表示X、Y、Z三个方向的调整优化因子,在0-1之间,默认为1。 |
| 6    | "CorrectMode"        | l 颗粒贴体过程中的颗粒修正模式,整数,只能为1、2及3。1表示允许满足条件的所有颗粒在所有方向调整;2表示每个颗粒仅允许调整一次;3表示实体两端的颗粒仅允许调整1次。默认为1。 |
| 7    | "BoundParMode"       | l 边界颗粒模式,整数,只能为1或2。1表示根据颗粒体心判定颗粒与实体面之间的拓扑关系;2表示根据颗粒的外切立方体判定颗粒与实体面之间的拓扑关系;默认为1。 |
| 8    | "Tol"                | l 颗粒位于实体面内的判定容差,浮点型,大于0.0,默认值为1e-12。  |
| 9    | "DirSucceedSum"      | l 颗粒判定成功次数,整型,只能为1、2或3(默认为3)。大于等于该设定次数,则判定颗粒为实体颗粒(有效颗粒)。 |
| 10   | "IsUseExternalBound" | l 启用外部设置的边界开关,整型,只能为0或1。0,表示不启用,1表示启用;默认不启用(如果不启用,则三个方向边界各扩充5倍半径)。 |
| 11   | "BoundCoord"         | l 边界坐标范围,浮点型数组,含6个分量;iflag分量号,从1到6,分别为X方向下限值、X方向上限值、Y方向下限值、Y方向上限值、Z方向下限值、Z方向上限值。 |
| 12   | "OverlapTol"         | 两个独立体的面重合容差。                                     |
| 13   | "SameCoordTol"       | 两个坐标点属于一个点的容差。                                 |
