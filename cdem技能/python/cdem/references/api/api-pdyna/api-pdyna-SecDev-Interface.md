<!--HJS_pdyna_SecDev_Interface-->

## 二次开发专用接口

本节主要介绍颗粒二次开发专用接口，具体见表3.7。

<div align = "center">表3.7 颗粒信息设置及获取类相关函数</div>

| 序号 | 函数名                | 说明                                                         |
| ---- | --------------------- | ------------------------------------------------------------ |
| 1    | GetParticleID         | 获取离某一坐标最近的颗粒ID。                                 |
| 2    | GetParticleValue      | 获取颗粒的信息                                               |
| 3    | GetPPContactValue     | 获取颗粒与颗粒间的接触信息                                   |
| 4    | GetPFaceContactValue  | 获取颗粒与刚性面间的接触信息                                 |
| 5    | GetPBlockContactValue | 获取颗粒与块体单元间的接触信息                               |
| 6    | SetParticleValue      | 设置颗粒的信息                                               |
| 7    | SetPPContactValue     | 设置颗粒与颗粒间的接触信息                                   |
| 8    | SetPFaceContactValue  | 设置颗粒与刚性面间的接触信息                                 |
| 9    | SetPBlockContactValue | 设置颗粒与块体单元间的接触信息                               |
| 10   | Solver                | 核心求解器，每一迭代步执行。                                 |
| 11   | CellMapping           | 将颗粒映射至背景网格                                         |
| 12   | DetectContactAll      | 对颗粒-颗粒、颗粒-块体、颗粒-刚性面进行接触检测              |
| 13   | DetectPPContact       | 仅对颗粒-颗粒进行接触检测                                    |
| 14   | DetectPBContact       | 仅对颗粒-块体进行接触检测                                    |
| 15   | DetectPFContact       | 仅对颗粒-刚性面进行接触检测                                  |
| 16   | CalPPContact          | 计算颗粒-颗粒接触力                                          |
| 17   | CalPBContact          | 计算颗粒-块体接触力                                          |
| 18   | CalPFContact          | 计算颗粒-刚性面接触力                                        |
| 19   | CalRotaSpring         | 计算转角弹簧                                                 |
| 20   | CalQuietBound         | 计算无反射边界                                               |
| 21   | CalDynaBound          | 计算动态力                                                   |
| 22   | CalMovement           | 计算颗粒运动                                                 |
| 23   | PostProcess           | 颗粒后处理                                                   |
| 24   | SearchParInCell       | 搜索某一cell内的颗粒，返回颗粒总数                           |
| 25   | GetParStatiStress     | 获取球形统计区域内颗粒的统计应力，返回值为具有6个应力分量的数组 |

<!--HJS_pdyna_GetParticleID-->

### GetParticleID方法

获取离某一坐标点最近的颗粒序号，返回值可赋给JavScript变量。

#### 格式定义

pdyna.GetParticleID(fx, fy, fz)

#### 参数

*fx*、*fy*、*fz*（均为`float`）：三个坐标分量（单位：m）。

#### 备注

返回值-1，表示系统中未包含节点。

#### 范例

```python
IDNo =pdyna.GetParticleID(5.0, 5.0, 5.0)
```

<!--HJS_pdyna_GetParticleValue-->

### GetParticleValue方法

#### 说明

获取某一ID号的颗粒信息。

#### 格式定义

pdyna.GetParticleValue(IDNo, msValueName, iflag)

#### 参数

*IDNo*（`int`）：颗粒的ID号，从1开始。

*msValueName*（`str`，可取值见**附表2**）：可供获取的颗粒信息。

*iflag*（`int`）：获取变量的分量ID号；若目标变量为标量，传`1`。

#### 备注

> 待确认：已在最小颗粒前置环境下实际调用 `pdyna.GetParticleValue(1, "Centroid", 1)` 与 `pdyna.GetParticleValue(1, "Cohesion", 1)`，进程均无正常返回。当前尚未确认该接口的最小可稳定读取前置条件，暂保留原说明文字。

#### 范例

```python
# 获取第100号颗粒的体心坐标
xc = pdyna.GetParticleValue(100, "Centroid", 1)
yc = pdyna.GetParticleValue(100, "Centroid", 2)
zc = pdyna.GetParticleValue(100, "Centroid", 3)
```

<!--HJS_pdyna_GetPPContactValue-->

### GetPPContactValue方法

#### 说明

获取颗粒与颗粒之间的接触信息。

#### 格式定义

pdyna.GetPPContactValue(ID, ICon, msValueName, iflag)

#### 参数

*ID*（`int`）：颗粒的ID号，从1开始。

*ICon*（`int`）：序号为ID的颗粒的PP接触列表中的接触对序号，从1开始。

*msValueName*（`str`，可取值见**附表3**）：可供获取的颗粒与颗粒的接触信息。

*iflag*（`int`）：获取变量的分量ID号；若目标变量为标量，传`1`。

#### 备注

> 待确认：已在最小颗粒 + `CellMapping()` + `DetectContactAll()` + `CalPPContact()` 前置环境下实际调用，进程在 `pdyna.GetPPContactValue(1, 1, "GlobalForce", 1)` 处无正常返回。当前尚未确认可稳定读取的有效 PP 接触对前置条件。

#### 范例

```python
# 获取第100号颗粒，第1个颗粒-颗粒接触的X方向的全局接触力
xforce = pdyna.GetPPContactValue(100, 1, "GlobalForce", 1)
```

<!--HJS_pdyna_GetPFaceContactValue-->

### GetPFaceContactValue方法

#### 说明

获取颗粒与刚性面之间的接触信息。

#### 格式定义

pdyna.GetPFaceContactValue(ID, ICon, msValueName, iflag)

#### 参数

*ID*（`int`）：颗粒的ID号，从1开始。

*ICon*（`int`）：序号为ID的颗粒的PFace接触列表中的接触对序号，从1开始。

*msValueName*（`str`，可取值见**附表4**）：可供获取的颗粒与刚性面的接触信息。

*iflag*（`int`）：获取变量的分量ID号；若目标变量为标量，传`1`。

#### 备注

> 待确认：已在最小颗粒前置环境下实际调用 `pdyna.GetPFaceContactValue(1, 1, "GlobalForce", 1)`，进程无正常返回。当前尚未确认可稳定读取的有效 PFace 接触对前置条件。

#### 范例

```python
# 获取第100号颗粒，第1个颗粒-刚性面接触的X方向的全局接触力
xforce = pdyna.GetPFaceContactValue(100, 1, "GlobalForce", 1)
```

<!--HJS_pdyna_GetPBlockContactValue-->

### GetPBlockContactValue方法

#### 说明

获取颗粒与块体单元之间的接触信息。

#### 格式定义

pdyna.GetPBlockContactValue(ID, ICon, msValueName, iflag)

#### 参数

*ID*（`int`）：颗粒的ID号，从1开始。

*ICon*（`int`）：序号为ID的颗粒的块体接触列表中的接触对序号，从1开始。

*msValueName*（`str`，可取值见**附表4**）：可供获取的颗粒与块体的接触信息。

*iflag*（`int`）：获取变量的分量ID号；若目标变量为标量，传`1`。

#### 备注

> 待确认：已在最小颗粒前置环境下实际调用 `pdyna.GetPBlockContactValue(1, 1, "GlobalForce", 1)`，进程无正常返回。当前尚未确认可稳定读取的有效 PBlock 接触对前置条件。

#### 范例

```python
# 获取第100号颗粒，第1个颗粒-块体接触的X方向的全局接触力
xforce = pdyna.GetPBlockContactValue(100, 1, "GlobalForce", 1)
```

<!--HJS_pdyna_SetParticleValue-->

### SetParticleValue方法

#### 说明

设置某一ID号的颗粒信息。

#### 格式定义

pdyna.SetParticleValue(IDNo, msValueName, iflag, fValue)

#### 参数

*IDNo*（`int`）：颗粒的ID号，从1开始。

*msValueName*（`str`，可取值见**附表2**）：可供设置的颗粒信息。

*iflag*（`int`）：设置变量的分量ID号；若目标变量为标量，传`1`。

*fValue*（`float`）：需要设置的数值。

#### 备注

#### 范例

```python
# 设置第100号颗粒的粘聚力
pdyna.SetParticleValue(100, "Cohesion", 1, 1e6)
```

<!--HJS_pdyna_SetPPContactValue-->

### SetPPContactValue方法

#### 说明

设置颗粒与颗粒之间的接触信息。

#### 格式定义

pdyna.SetPPContactValue(ID, ICon, msValueName, fValue, iflag)

#### 参数

*ID*（`int`）：颗粒的ID号，从1开始。

*ICon*（`int`）：序号为ID的颗粒的PP接触列表中的接触对序号，从1开始。

*msValueName*（`str`，可取值见**附表3**）：可供设置的颗粒与颗粒的接触信息。

*fValue*（`float`）：需要设置的数值。

*iflag*（`int`）：设置变量的分量ID号；若目标变量为标量，传`1`。

#### 备注

#### 范例

```python
# 设置第100号颗粒，第1个颗粒-颗粒接触的Y方向的全局接触力
pdyna.SetPPContactValue(100, 1, "GlobalForce",1e6, 2)
```

<!--HJS_pdyna_SetPFaceContactValue-->

### SetPFaceContactValue方法

#### 说明

设置颗粒与刚性面之间的接触信息。

#### 格式定义

pdyna.SetPFaceContactValue(ID, ICon, msValueName, fValue, iflag)

#### 参数

*ID*（`int`）：颗粒的ID号，从1开始。

*ICon*（`int`）：序号为ID的颗粒的PFace接触列表中的接触对序号，从1开始。

*msValueName*（`str`，可取值见**附表4**）：可供设置的颗粒与刚性面的接触信息。

*fValue*（`float`）：需要设置的数值。

*iflag*（`int`）：设置变量的分量ID号；若目标变量为标量，传`1`。

#### 备注

#### 范例

```python
# 设置第100号颗粒，第1个颗粒-刚性面接触的Z方向的全局接触力
pdyna.SetPFaceContactValue(100, 1, "GlobalForce", 1e5, 3)
```

<!--HJS_pdyna_SetPBlockContactValue-->

### SetPBlockContactValue方法

#### 说明

设置颗粒与块体单元之间的接触信息。

#### 格式定义

pdyna.SetPBlockContactValue(ID, ICon, msValueName, fValue, iflag)

#### 参数

*ID*（`int`）：颗粒的ID号，从1开始。

*ICon*（`int`）：序号为ID的颗粒的块体接触列表中的接触对序号，从1开始。

*msValueName*（`str`，可取值见**附表4**）：可供设置的颗粒与块体单元的接触信息。

*fValue*（`float`）：需要设置的数值。

*iflag*（`int`）：设置变量的分量ID号；若目标变量为标量，传`1`。

#### 备注

#### 范例

```python
# 设置第100号颗粒，第1个颗粒-块体接触的Z方向的全局接触力
pdyna.SetPBlockContactValue(100, 1, "GlobalForce", 1e5, 3)
```

<!--HJS_pdyna_Solver-->

### Solver方法

#### 说明

PDyna集成核心求解器（包含DEM、PCMM、PFLY、MPM等多个求解器）。

#### 格式定义

pdyna.Solver()

#### 参数

#### 备注

用户自定义求解过程时，调用该接口函数可实现PDyna的核心求解功能。

该函数的范围值为颗粒的不平衡率。

#### 范例

```python
unbalRatio = pdyna.Solver()
```

<!--HJS_pdyna_CellMapping-->

### CellMapping方法

#### 说明

将颗粒映射到背景格子上，便于接触检测。

#### 格式定义

pdyna.CellMapping()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，一般在每一迭代步的最开始执行。

#### 范例

```python
pdyna.CellMapping()
```

<!--HJS_pdyna_DetectContactAll-->

### DetectContactAll方法

#### 说明

进行接触检测，包括颗粒-颗粒、颗粒-块体、颗粒-刚性面三个部分。

#### 格式定义

pdyna.DetectContactAll()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，需在接触力求解前执行。

#### 范例

```python
pdyna.DetectContactAll()
```

<!--HJS_pdyna_DetectPPContact-->

### DetectPPContact方法

#### 说明

进行颗粒与颗粒的接触检测。

#### 格式定义

pdyna.DetectPPContact()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，需在接触力求解前执行。

#### 范例

```python
pdyna.DetectPPContact()
```

<!--HJS_pdyna_DetectPBContact-->

### DetectPBContact方法

#### 说明

进行颗粒与块体的接触检测。

#### 格式定义

pdyna.DetectPBContact()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，需在接触力求解前执行。

#### 范例

```python
pdyna.DetectPBContact()
```

<!--HJS_pdyna_DetectPFContact-->

### DetectPFContact方法

#### 说明

进行颗粒与刚性面的接触检测。

#### 格式定义

pdyna.DetectPFContact()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，需在接触力求解前执行。

#### 范例

```python
pdyna.DetectPFContact()
```

<!--HJS_pdyna_CalPPContact-->

### CalPPContact方法

#### 说明

计算颗粒与颗粒的接触力。

#### 格式定义

pdyna.CalPPContact()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，需在接触检测后执行。

#### 范例

```python
pdyna.CalPPContact()
```

<!--HJS_pdyna_CalPBContact-->

### CalPBContact方法

#### 说明

计算颗粒与块体的接触力。

#### 格式定义

pdyna.CalPBContact()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，需在接触检测后执行。

#### 范例

```python
pdyna.CalPBContact()
```

<!--HJS_pdyna_CalPFContact-->

### CalPFContact方法

#### 说明

计算颗粒与刚性面的接触力。

#### 格式定义

pdyna.CalPFContact()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，需在接触检测后执行。

#### 范例

```python
pdyna.CalPFContact()
```

<!--HJS_pdyna_CalRotaSpring-->

### CalRotaSpring方法

#### 说明

计算颗粒与颗粒之间的转角弹簧力。

#### 格式定义

pdyna.CalRotaSpring()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，需在接触检测后执行。

#### 范例

```python
pdyna.CalRotaSpring()
```

<!--HJS_pdyna_CalQuietBound-->

### CalQuietBound方法

#### 说明

计算无反射边界条件。

#### 格式定义

pdyna.CalQuietBound()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装。

#### 范例

```python
pdyna.CalQuietBound()
```

<!--HJS_pdyna_CalDynaBound-->

### CalDynaBound方法

#### 说明

计算动态力。

#### 格式定义

pdyna.CalDynaBound()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装。

#### 范例

```python
pdyna.CalDynaBound()
```

<!--HJS_pdyna_CalMovement-->

### CalMovement方法

#### 说明

计算颗粒的运动（包括平动及转动）。

#### 格式定义

pdyna.CalMovement()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装。

#### 范例

```python
pdyna.CalMovement()
```

<!--HJS_pdyna_PostProcess-->

### PostProcess方法

#### 说明

对颗粒计算信息进行后处理，包括计算每个颗粒的应变及应力，颗粒超出或进入设定区域删除颗粒等。

#### 格式定义

pdyna.PostProcess()

#### 参数

#### 备注

本脚本函数主要用于自定义DEM求解器的组装，一般在每一迭代步的最后执行。

#### 范例

```python
pdyna.PostProcess()
```

<!--HJS_pdyna_SearchParInCell-->

### SearchParInCell方法

#### 说明

搜索某一空间格子内的颗粒，返回颗粒的总数。

#### 格式定义

pdyna.SearchParInCell(fMinX, fMinY, fMinZ, fMaxX, fMaxY, fMaxZ)

#### 参数

*fMinX*、*fMinY*、*fMinZ*（均为`float`）：格子的最小坐标值（单位：m）。

*fMaxX*、*fMaxY*、*fMaxZ*（均为`float`）：格子的最大坐标值（单位：m）。

#### 备注

（1）  返回值为格子内的颗粒总数。

#### 范例

```python
# 搜索最小坐标[4,4,4]与最大坐标[6,6,6]控制下的格子内的颗粒
totalno = pdyna.SearchParInCell(4, 4, 4, 6, 6, 6)
print(totalno, " particles in cell.")
```

<!--HJS_pdyna_GetParStatiStress-->

### GetParStatiStress方法

#### 说明

统计球形区域边界的接触力，进而计算统计区域的应力，返回值为具有6个应力分量的数组。

#### 格式定义

pdyna.GetParStatiStress(fCx, fCy, fCz, fRad)

#### 参数

*fCx*、*fCy*、*fCz*（均为`float`）：统计球形区域的坐标（单位：m）。

*fRad*（`float`）：球形统计区域的半径（单位：m）。

#### 备注

（1）  返回值为具有6个应力分量的数组。

#### 范例

```python
# 球形的体心为(5,5,5),半径为2
afStress = pdyna.GetParStatiStress(5.0, 5.0, 5.0, 2.0)
print(afStress)
```
