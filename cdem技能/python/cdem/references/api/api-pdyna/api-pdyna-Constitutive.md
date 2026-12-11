<!--HJS_pdyna_Constitutive-->

## 颗粒本构及参数设置

本节主要介绍颗粒本构及参数的设置，具体见表3.2。

<div align = "center">表3.2颗粒本构及参数设置的相关函数</div>

<table>
    <tr>
        <th>序号</th><th>函数名</th><th>说明</th>
    </tr>
        <td>1</td><td>SetModel</td><td rowspan="2">设置颗粒的本构模型</td>
    </tr>
        <td>2</td><td>SetModelByCoord</td>
    </tr>
        <td>3</td><td>SetMat</td><td rowspan="2">设置颗粒的材料参数</td>
    </tr>
        <td>4</td><td>SetMatByCoord</td>
    </tr>
        <td>5</td><td>SetSingleMat</td><td>单独设置一个参数</td>
    </tr>
        <td>6</td><td>RandomizeMat</td><td>随机颗粒的材料参数</td>
    </tr>
        <td>7</td><td>SetICMat</td><td rowspan="5">单独设置颗粒与颗粒初始接触键上的材料参数</td>
    </tr>
        <td>8</td><td>SetICMatByCoord</td>
    </tr>
        <td>9</td><td>SetICMatByLine</td>
    </tr>
        <td>10</td><td>SetICMatByPlane</td>
    </tr>
        <td>11</td><td>SetICMatByTable</td>
    </tr>
</table>

说明：

（1）颗粒上的材料参数主要包括：密度、弹性模量、泊松比、抗拉强度、粘聚力、内摩擦角、局部阻尼及粘性阻尼等8个；颗粒与颗粒间初始连接键上的材料参数包括：法向刚度、切向刚度、粘聚力、内摩擦角及抗拉强度。

（2）当不单独施加颗粒与颗粒间初始连接键上的材料参数（包括刚度参数、强度参数）时（即不执行SetICMat相关接口函数时），颗粒与颗粒初始接触键之间的接触参数从颗粒参数中获取；如果单独施加，则初始接触上的参数取单独设定的值。

（3）如果两个颗粒的接触为非初始接触，则其参数（主要为接触刚度及摩擦系数）将从颗粒中获取。

颗粒的本构包含开挖本构、线弹性本构、脆性断裂本构、理想弹塑性本构、应变软化本构、指数衰减型损伤本构、Hertz接触本构及自定义本构等多种类型，本构的具体描述如表3.3所示。

<div align = "center">表3.3颗粒的本构模型及描述</div>

| **模型名称**               | **对应字符串** | **对应编号** | **关联命令及释义**                                           |
| -------------------------- | -------------- | ------------ | :----------------------------------------------------------- |
| 空模型（开挖模型）         | "none"         | 0            | 当某颗粒为空模型时，该颗粒将不执行接触搜索及接触力计算，并在界面展示时不显示该颗粒。 |
| 线弹性模型                 | "linear"       | 1            | 通过pdyna.SetMat或pdyna.SetICMat系列函数设置材料参数。      |
| Mohr-Coulomb脆性断裂模型   | "brittleMC"    | 2            | 通过pdyna.SetMat或pdyna.SetICMat系列函数设置材料参数。      |
| Mohr-Coulomb理想弹塑性模型 | "idealMC"      | 3            | 通过pdyna.SetMat或pdyna.SetICMat系列函数设置材料参数。      |
| Mohr-Coulomb应变软化模型   | "SSMC"         | 4            | 通过pdyna.SetMat或pdyna.SetICMat系列函数设置材料参数。  通过dyna.Set函数设置"  Interface_Soften_Value"，设置拉伸断裂应变及剪切断裂应变；当接触键的拉伸应变达到拉伸断裂应变，抗拉强度为0；当接触键的剪切应变达到剪切断裂应变，粘聚力为0。 |
| 指数衰减型损伤模型         | "Damage"       | 5            | 通过pdyna.SetMat或pdyna.SetICMat系列函数设置材料参数。  通过dyna.Set函数设置"  PP_FracEnergy"，设置拉伸断裂能及剪切断裂能。 |
| Hertz接触模型              | "Hertz"        | 6            | 通过pdyna.SetMat或pdyna.SetICMat系列函数设置材料参数。      |
| 自定义模型                 | "Custom"       | 1024         | 通过dyna.LoadUDF调入动态链接库。  通过dyna.SetUDFValue函数设置用户自定义的全局参数，供自定义本构模型使用。 |

<!--HJS_pdyna_SetModel-->

### SetModel方法

#### 说明

设置颗粒的接触本构模型。

#### 格式定义

该接口函数为重载函数，包含3种输入类型。

pdyna.SetModel(sModelName)

所有颗粒的本构模型均为*sModelName*。

pdyna.SetModel(sModelName, igroup)

组号为*igroup*的颗粒本构指定为*sModelName*。

pdyna.SetModel(sModelName, groupL, groupU)

组号大于等于*groupL*且小于等于*groupU*的颗粒的本构模型指定为*sModelName*。

#### 参数

*sModelName*（`str`，取值 `"none"` / `"linear"` / `"brittleMC"` / `"idealMC"` / `"SSMC"` / `"Damage"` / `"Hertz"` / `"Custom"` 八者之一）：颗粒的本构模型。

*igroup*（`int`）：颗粒组号。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

#### 范例

```python
pdyna.SetModel("linear")
pdyna.SetModel("linear", 1,11)
```

<!--HJS_pdyna_SetModelByCoord-->

### SetModelByCoord方法

#### 说明

当颗粒体心坐标位于指定范围内时设置颗粒的接触本构模型。

#### 格式定义

pdyna.SetModelByCoord(sModelName, x0, x1, y0, y1, z0, z1)

#### 参数

*sModelName*（`str`，取值 `"none"` / `"linear"` / `"brittleMC"` / `"idealMC"` / `"SSMC"` / `"Damage"` / `"Hertz"` / `"Custom"` 八者之一）：颗粒的本构模型。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

#### 范例

```python
pdyna.SetModelByCoord("linear", -1e5, 1e5, -1e5, 1e5, -10, 10)
```

<!--HJS_pdyna_SetMat-->

### SetMat方法

#### 说明

设定颗粒的材料参数。

#### 格式定义

该接口函数为重载函数，包含3种形式。

pdyna.SetMat(density, young, poisson, tension, cohesion, friction, localdamp, viscdamp)

所有颗粒均设定指定的材料参数。

pdyna.SetMat(density, young, poisson, tension, cohesion, friction, localdamp, viscdamp, igroup)

组号为*igroup*的颗粒设定指定的材料参数。

pdyna.SetMat(density, young, poisson, tension, cohesion, friction, localdamp, viscdamp, groupL, groupU)

组号大于等于*groupL*且小于等于*groupU*的颗粒设定指定的材料参数。

#### 参数

*density*（`float`）：密度（单位：kg/m<sup>3</sup>）。

*young*（`float`）：弹性模量（单位：Pa）。

*poisson*（`float`）：泊松比。

*tension*（`float`）：抗拉强度（单位：Pa）。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：度）。

*localdamp*（`float`）：局部阻尼。

*viscdamp*（`float`）：粘性阻尼（临界阻尼比）。

*igroup*（`int`）：颗粒组号。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

#### 范例

```python
pdyna.SetMat(2500, 3e10, 0.25, 1e6, 3e6, 35, 0.8, 0.0)
pdyna.SetMat(2500, 3e10, 0.25, 1e6, 3e6, 35, 0.8, 0.0, 2)
```

<!--HJS_pdyna_SetMatByCoord-->

### SetMatByCoord方法

#### 说明

当颗粒体心坐标位于设定范围内时设定该颗粒的材料参数。

#### 格式定义

pdyna.SetMatByCoord(density, young, poisson, tension, cohesion, friction, localdamp, viscdamp, x0, x1, y0, y1, z0, z1)

#### 参数

*density*（`float`）：密度（单位：kg/m<sup>3</sup>）。

*young*（`float`）：弹性模量（单位：Pa）。

*poisson*（`float`）：泊松比。

*tension*（`float`）：抗拉强度（单位：Pa）。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：度）。

*localdamp*（`float`）：局部阻尼。

*viscdamp*（`float`）：粘性阻尼（临界阻尼比）。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。注意需逐个传入，不可传 list。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

#### 范例

```python
pdyna.SetMatByCoord(2500, 3e10, 0.25, 1e6, 3e6, 35, 0.8, 0.0, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
```

<!--HJS_pdyna_SetSingleMat-->

### SetSingleMat方法

#### 说明

单独设定颗粒的某一个材料参数。

#### 格式定义

该接口函数为重载函数，包含3种形式。

pdyna.SetSingleMat(sMatName, fValue)

所有颗粒均设定指定的材料参数。

pdyna.SetSingleMat(sMatName, fValue, igroup)

组号为*igroup*的颗粒设定指定的材料参数。

pdyna.SetSingleMat(sMatName, fValue, groupL, groupU)

组号大于等于*groupL*且小于等于*groupU*的颗粒设定指定的材料参数。

#### 参数

*sMatName*（`str`，取值 `"Density"` / `"Young"` / `"Poisson"` / `"Kn"` / `"Kt"` / `"Cohesion"` / `"Tension"` / `"FrictionAngle"` / `"LocalDamp"` / `"ViscDamp"` 十者之一）：材料参数的名称。

*fValue*（`float`）：材料参数的取值。

*igroup*（`int`）：颗粒组号。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

#### 范例

```python
pdyna.SetSingleMat("Cohesion", 1e6, 1,11)
```

<!--HJS_pdyna_RandomizeMat-->

### RandomizeMat方法

#### 说明

对颗粒的材料参数进行随机。

#### 格式定义

pdyna.RandomizeMat(MatName, RandomType, pra1, pra2, groupL, groupU)

#### 参数

*MatName*（`str`，取值 `"density"` / `"young"` / `"poisson"` / `"cohesion"` / `"tension"` / `"friction"` 六者之一）：需要随机的材料参数的名字。

*RandomType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：随机类型。

*pra1*、*pra2*（均为`float`）：随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

（1）  当随机量为density时，程序内部自动更新了重力。

（2）  当随机量为弹性模量或者泊松比时，程序内部自动更新了虚质量。

（3）  正态分布时，如果产生的随机数小于0.0，强制等于0.0。

（4）  该函数产生的随机参数为绝对值，不需要提前设定基础材料参数。

（5）  对于内摩擦角，是对其角度进行随机。

#### 范例

```python
# 对组号1至11的颗粒的粘聚力进行均匀分布模式的随机，粘聚力下限为1MPa，上限为10MPa
pdyna.RandomizeMat("cohesion", "uniform", 1e6, 1e7, 1,11)
```

<!--HJS_pdyna_SetICMat-->

### SetICMat方法

#### 说明

设定颗粒间初始接触键的材料参数。

#### 格式定义

该接口函数为重载函数，包含3种形式。

pdyna.SetICMat(kn, kt, tension, cohesion, friction)

所有颗粒间初始接触键均设定指定的材料参数。

pdyna.SetICMat(kn, kt, tension, cohesion, friction, igroup)

若初始接触键两侧的颗粒组号均为jgroup，则设定接触键材料参数。

pdyna.SetICMat(kn, kt, tension, cohesion, friction, igroup, jgroup)

若初始接触键两侧颗粒组号分别为igroup及jgroup，则设定接触键材料参数。

#### 参数

*kn*（`float`）：初始接触键单位面积法向刚度（单位：Pa/m）。

*kt*（`float`）：初始接触键单位面积切向刚度（单位：Pa/m）。

*tension*（`float`）：抗拉强度（单位：Pa）。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：度）。

#### 备注

当输入两个组号（*igroup*, *jgroup*）时,如果*igroup*及*jgroup*均为0，表示接触键两侧颗粒具有相同组号时赋值，如果*igroup*及*jgroup*均为-1，表示接触键两侧颗粒不同组号时赋值。

#### 范例

```python
pdyna.SetICMat(1e9, 5e8, 1e6, 3e6, 30)
pdyna.SetICMat(1e9, 5e8, 1e6, 3e6, 30, -1, -1)
```

<!--HJS_pdyna_SetICMatByCoord-->

### SetICMatByCoord方法

#### 说明

当初始接触键两侧任意一个颗粒的体心坐标位于设定坐标范围内，设定该初始接触键的材料参数。

#### 格式定义

pdyna.SetICMatByCoord(kn, kt, tension, cohesion, friction, x0, x1, y0, y1, z0, z1)

#### 参数

*kn*（`float`）：初始接触键单位面积法向刚度（单位：Pa/m）。

*kt*（`float`）：初始接触键单位面积切向刚度（单位：Pa/m）。

*tension*（`float`）：抗拉强度（单位：Pa）。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：度）。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

#### 范例

```python
pdyna.SetICMatByCoord(1e9, 5e8, 1e6, 3e6, 30, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
```

<!--HJS_pdyna_SetICMatByLine-->

### SetICMatByLine方法

#### 说明

当颗粒初始接触键与对应的线段相交时，设定该初始接触键的材料参数。

#### 格式定义

pdyna.SetICMatByLine(kn, kt, tension, cohesion, friction, fArrayCoord1, fArrayCoord2)

#### 参数

*kn*（`float`）：初始接触键单位面积法向刚度（单位：Pa/m）。

*kt*（`float`）：初始接触键单位面积切向刚度（单位：Pa/m）。

*tension*（`float`）：抗拉强度（单位：Pa）。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：度）。

*fArrayCoord1*（`list[float, float, float]`，长度固定为3）：线段上一点坐标（单位：m）。注意必须传 list，不可逐个传入。

*fArrayCoord2*（`list[float, float, float]`，长度固定为3）：线段上另一点坐标（单位：m）。注意必须传 list，不可逐个传入。

#### 备注

#### 范例

```python
coord1 = [0, 0, 0]
coord2 = [0, 1, 0]
pdyna.SetICMatByLine(1e9, 5e8, 1e6, 3e6, 30, coord1, coord2)
```

<!--HJS_pdyna_SetICMatByPlane-->

### SetICMatByPlane方法

#### 说明

当颗粒初始接触键与对应的平面相交时，设定该初始接触键的材料参数。

#### 格式定义

pdyna.SetICMatByPlane(kn, kt, tension, cohesion, friction, fArrayNormal, fArrayOrigin)

#### 参数

*kn*（`float`）：初始接触键单位面积法向刚度（单位：Pa/m）。

*kt*（`float`）：初始接触键单位面积切向刚度（单位：Pa/m）。

*tension*（`float`）：抗拉强度（单位：Pa）。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：度）。

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：平面法向3个分量。注意必须传 list，不可逐个传入。

*fArrayOrigin*（`list[float, float, float]`，长度固定为3）：平面一点的坐标（单位：m）。注意必须传 list，不可逐个传入。

#### 备注

#### 范例

```python
# 平面上的一点
origin = [1, 1, 1]
# 平面法向
normal = [0, 1, 0]
pdyna.SetICMatByPlane(1e9, 5e8, 1e6, 3e6, 30, normal, origin)
```

<!--HJS_pdyna_SetICMatByTable-->

### SetICMatByTable方法

#### 说明

对于二维颗粒，当初始接触键两侧的任意一个颗粒位于Table中数据围成的多边形内部时，则设定材料参数；对于三维颗粒，当颗粒初始接触键与对应的Table中数据围成的多边形相交时，设定该初始接触键的材料参数。

#### 格式定义

pdyna.SetICMatByTable(kn, kt, tension, cohesion, friction, sTableName)

#### 参数

*kn*（`float`）：初始接触键单位面积法向刚度（单位：Pa/m）。

*kt*（`float`）：初始接触键单位面积切向刚度（单位：Pa/m）。

*tension*（`float`）：抗拉强度（单位：Pa）。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：度）。

*sTableName*（`str`）：Table表格的名字。

#### 备注

#### 范例

```python
pdyna.SetICMatByTable(1e9, 5e8, 1e6, 3e6, 30, "jointTable")
```
