<!--HJS_poresp_interfacefun-->

## 孔隙渗流接口函数

孔隙渗流对象（poresp）中包含了渗流材料性质设置、渗流条件施加等多种接口函数，具体见表4.1。单独计算孔隙渗流问题时，导入网格可采用接口函数blkdyn.ImportGrid(<>)。

<center>表4.1 孔隙渗流接口函数列表</center>

| **序号** | **方法**                      | **说明**                                                  |
| -------- | ----------------------------- | --------------------------------------------------------- |
| 1        | SetPropByCoord                | 通过坐标对某一范围内的单元施加渗流参数。                  |
| 2        | SetPropByGroup                | 通过组对某一范围内的单元施加渗流参数。                    |
| 3        | SetPropByCoordAndGroup        | 通过坐标和组对某一范围内的单元施加渗流参数。              |
| 4        | SetLangmuirPropByCoord        | 通过坐标施加具有吸附-解吸附特性的气体参数（Langmuir参数） |
| 5        | SetLangmuirPropByGroup        | 通过组施加具有吸附-解吸附特性的气体参数（Langmuir参数）   |
| 6        | SetSinglePropByCoord          | 通过坐标对某一范围内的单元单独施加某一个流体参数。        |
| 7        | SetSinglePropByGroup          | 通过组对某一范围内的单元单独施加某一个流体参数。          |
| 8        | SetSinglePropByCoordAndGroup  | 通过坐标和组对某一范围内的单元单独施加某一个流体参数。    |
| 9        | ApplyConditionByCoord         | 通过坐标对某一范围内的单元施加压力或流量边界条件          |
| 10       | ApplyConditionByCoordAndGroup | 通过坐标和组对某一范围内的单元施加压力或流量边界条件      |
| 11       | ApplyConditionByPlane         | 通过平面对某一范围内的单元施加压力或流量边界条件          |
| 12       | ApplyConditionByCylinder      | 通过空心圆柱体对某一范围内的单元施加压力或流量边界条件    |
| 13       | ApplyConditionBySphere        | 通过空心球对某一范围内的单元施加压力或流量边界条件        |
| 14       | ApplyBoundCondition           | 根据输入单位法矢量确定施加条件的自由边界面。              |
| 15       | ApplyDynaConditionByCoord     | 根据坐标施加动态压力及流量边界。                          |
| 16       | ApplyDynaConditionBySphere    | 根据球体施加动态压力及流量边界。                          |
| 17       | ApplyDynaConditionByCylinder  | 根据圆柱施加动态压力及流量边界。                          |
| 18       | ApplyDynaBoundCondition       | 根据输入单位法矢量确定施加动态边界条件的自由边界面。      |
| 19       | InitConditionByCoord          | 通过坐标对某一范围内的单元初始化压力及饱和度              |
| 20       | InitConditionByCoordAndGroup  | 通过坐标和组对某一范围内的单元初始化压力及饱和度          |
| 21       | InitConditionByPlane          | 通过平面对某范围内的单元初始化压力及饱和度                |
| 22       | InitConditionByCylinder       | 通过空心圆柱体对某范围内的单元初始化压力及饱和度          |
| 23       | InitConditionBySphere         | 通过空心球对某范围内的单元初始化压力及饱和度              |
| 24       | GetNodeValue                  | 获得孔隙渗流节点信息                                      |
| 25       | SetNodeValue                  | 设置孔隙渗流节点信息                                      |
| 26       | Solver                        | 孔隙渗流核心求解器，每一迭代步使用。                      |
| 27       | CalNodeSatAndPresLiquid       | 根据节点液体体积改变计算节点压力                          |
| 28       | CalNodeSatAndPresLiquidBiot   | 考虑biot效应，根据节点液体体积改变计算节点压力            |
| 29       | CalNodePressGas               | 根据节点质量改变计算节点气体压力                          |
| 30       | CalElemFlowDarcy              | 基于达西定律，根据节点压力计算单元流速                    |
| 31       | CalContactFlowTransfer        | 计算接触面上的流量传递                                    |
| 32       | AddBoundPresToSolid           | 将流体边界的压力施加于固体表面                            |
| 33       | CalAbsorbanceAndErosion       | 计算单元吸水弱化及溶蚀过程                                |
| 34       | CalDynaBound                  | 计算渗流动态边界                                          |

注：孔隙渗流单元与固体单元共用网格；孔隙渗流的材料参数及场量，除了渗透系数外，其余参数均存储于节点上。

如希望进行孔隙渗流的计算，则应该网格创建或导入前，通过dyna.Set(<>)设置"Config_PoreSeepage"包含孔隙渗流计算功能。在计算的任何阶段，通过设置" PoreSeepage_Cal"确定是否进行孔隙渗流计算，设置"If_Biot_Cal"确定是否进行比奥固结过程的计算，设置"Seepage_Mode"确定孔隙渗流的计算模式（液体渗流或气体渗流），设置"If_Langmuir_Cal"确定气体渗流时是否考虑气体吸附解吸效应，设置"If_Renew_Porosity"确定计算时是否更新孔隙率，设置"If_Flow_Bound_Sat"确定是否流量边界保持饱和度为1，设置"Flow_Bound_Height_Limit"确定流量边界时是否限制最大水位高度，设置"If_Contact_Transf_PP"确定接触面是否可以透传流体，设置"If_Cal_AbsorbErosion"确定是否考虑吸水溶蚀效应，设置"PoreSP_Bound_To_Solid"确定孔隙渗流边界条件（压力或流量）处的孔隙压力是否作为固体边界施加于固体表面。



<!--HJS_poresp_SetPropByCoord-->

### SetPropByCoord方法

#### 说明

当单元的某一节点坐标位于坐标控制范围之内，对该节点施加对应的渗流材料参数。

#### 格式定义

poresp.SetPropByCoord(fDensity, fBulk, fSatruation, fPorosity, fArrayK, fBiotCoeff, x0, x1, y0, y1, z0, z1)

#### 参数

*fDensity*（`float`）：流体密度(单位：kg/m<sup>3</sup>)。

*fBulk*（`float`）：流体体积模量（单位：Pa）。

*fSatruation*（`float`）：饱和度。

*fPorosity*（`float`）：孔隙率。

*fArrayK*（`list[float, float, float]`，长度固定为3）：全局坐标系下三个方向的渗透系数（单位：m<sup>2</sup>/Pa/s）。

*fBiotCoeff*（`float`）：比奥系数。软件中比奥系数$\alpha$的范围为$\frac{{3n}}{{2 + n}} \le \alpha  \le 1$  ，*n*为孔隙率。软件中比奥模量*M*将根据比奥系数、排水模量*K*、水模量*K<sub>f</sub>*，及比奥系数$\alpha$计算，为$M = \frac{{{K_f}}}{{n + (\alpha  - n)(1 - \alpha ){K_f}/K}}$ 。

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

#### 备注

#### 范例

```python
# 设置渗透系数
k = [1e-10, 1e-10, 1e-10]
# 设置孔隙渗流材料参数
poresp.SetPropByCoord(1000, 2.1e9, 1.0, 0.1, k, 0.6, -10, 10, -10, 10, -10, 10)
```

<!--HJS_poresp_SetPropByGroup-->

### SetPropByGroup方法

#### 说明

当单元组号与设定组号一致时，对该单元所有节点施加对应的渗流材料参数。

#### 格式定义

poresp.SetPropByGroup(fDensity, fBulk, fSatruation, fPorosity, fArrayK, fBiotCoeff, iGroup)

#### 参数

*fDensity*（`float`）：流体密度(单位：kg/m3)。

*fBulk*（`float`）：流体体积模量（单位：Pa）。

*fSatruation*（`float`）：饱和度。

*fPorosity*（`float`）：孔隙率。

*fArrayK*（`list[float, float, float]`，长度固定为3）：全局坐标系下三个方向的渗透系数（单位：m2/Pa/s）。

*fBiotCoeff*（`float`）：比奥系数。软件中比奥系数$\alpha$的范围为$\frac{{3n}}{{2 + n}} \le \alpha  \le 1$  ，*n*为孔隙率。软件中比奥模量*M*将根据比奥系数、排水模量*K*、水模量*K<sub>f</sub>*，及比奥系数$\alpha$计算，为$M = \frac{{{K_f}}}{{n + (\alpha  - n)(1 - \alpha ){K_f}/K}}$ 。

*iGroup*（`int`）：选择要设置的组号。

#### 备注

#### 范例

```python
# 对组号为7的单元节点进行渗流参数的施加。
k = [2e-10, 2e-10, 2e-10]
poresp.SetPropByGroup(1000, 2e9, 0.0, 0.04, k, 0.6, 7)
```

<!--HJS_poresp_SetPropByCoordAndGroup-->

### SetPropByCoordAndGroup方法

#### 说明

当单元组号与设定组号一致且单元体心位于坐标控制范围之内时，对单元所有节点施加对应的渗流材料参数。

#### 格式定义

poresp.SetPropByCoordAndGroup(fDensity, fBulk, fSatruation, fPorosity, fArrayK, fBiotCoeff, x, y, z, iGroupLow, iGroupUp)

#### 参数

*fDensity*（`float`）：流体密度(单位：kg/m<sup>3</sup>)。

*fBulk*（`float`）：流体体积模量（单位：Pa）。

*fSatruation*（`float`）：饱和度。

*fPorosity*（`float`）：孔隙率。

*fArrayK*（`list[float, float, float]`，长度固定为3）：全局坐标系下三个方向的渗透系数（单位：m<sup>2</suP>/Pa/s）。

*fBiotCoeff*（`float`）：比奥系数。软件中比奥系数$\alpha$的范围为$\frac{{3n}}{{2 + n}} \le \alpha  \le 1$  ，*n*为孔隙率。软件中比奥模量*M*将根据比奥系数、排水模量*K*、水模量*K<sub>f</sub>*，及比奥系数$\alpha$计算，为$M = \frac{{{K_f}}}{{n + (\alpha  - n)(1 - \alpha ){K_f}/K}}$ 。

*x*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的x坐标区间（单位：m）。

*y*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的y坐标区间（单位：m）。

*z*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的z坐标区间（单位：m）。

*iGroupLow*（`int`）：组号范围选择的下限。

*iGroupUp*（`int`）：组号范围选择的上限。

#### 备注

#### 范例

```python
# 对组号1-8且在单元体心在坐标范围内的单元节点施加渗流参数
k = [1e-10, 1e-10, 1e-10]
poresp.SetPropByCoordAndGroup(1000, 5e9, 0.6, 0.04, k, 0.6, [-10, 10], [-10, 10], [-10, 10], 1, 8)
```

<!--HJS_poresp_SetLangmuirPropByCoord-->

### SetLangmuirPropByCoord方法

#### 说明

当某节点的坐标位于坐标控制范围之内，对该节点施加对应的具有吸附-解吸附特性的气体参数（Langmuir参数）。

#### 格式定义

poresp.SetLangmuirPropByCoord(fLGaa, fLGbb, fLGSolidDens, fLGKlinFactor, x, y, z)

#### 参数

*fLGaa*（`float`）：多孔介质的最大吸附瓦斯量(单位：m<sup>3</sup>/kg)。

*fLGbb*（`float`）：吸附常数（单位：Pa<sup>-1</sup>）。

*fLGSolidDens*（`float`）：多孔介质的密度（单位：kg/m<sup>3</sup>）。

*fLGKlinFactor*（`float`）：瓦斯滑脱效应克林博格系数（单位：Pa）。

*x*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的x坐标区间（单位：m）。

*y*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的y坐标区间（单位：m）。

*z*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的z坐标区间（单位：m）。

#### 备注

#### 范例

```python
poresp.SetLangmuirPropByCoord(37.255e-3, 0.432e-6, 1500, 5e5, [-10, 10], [-10, 10], [-10, 10])
```

<!--HJS_poresp_SetLangmuirPropByGroup-->

### SetLangmuirPropByGroup方法

#### 说明

当单元组号与设定组号一致时，对该单元所有节点施加对应的具有吸附-解吸附特性的气体参数（Langmuir参数）。

####  格式定义

poresp.SetLangmuirPropByGroup(fLGaa, fLGbb, fLGSolidDens, fLGKlinFactor, iGroupLow, iGroupUp)

#### 参数

*fLGaa*（`float`）：多孔介质的最大吸附瓦斯量(单位：m<sup>3</sup>/kg)。

*fLGbb*（`float`）：吸附常数（单位：Pa<sup>-1</sup>）。

*fLGSolidDens*（`float`）：多孔介质的密度（单位：kg/m<sup>3</sup>）。

*fLGKlinFactor*（`float`）：瓦斯滑脱效应克林博格系数（单位：Pa）。

*iGroupLow*（`int`）：组号范围选择的下限。

*iGroupUp*（`int`）：组号范围选择的上限。

#### 备注

#### 范例

```python
poresp.SetLangmuirPropByGroup(37.255e-3, 0.432e-6, 1500, 5e5, 1, 8)
```

<!--HJS_poresp_SetSinglePropByCoord-->

### SetSinglePropByCoord方法

#### 说明

当单元某一节点坐标位于坐标范围内，对该节点单独施加某一渗流材料参数。

#### 格式定义

poresp.SetSinglePropByCoord(strArrayVName, fValue, x0, x1, y0, y1, z0, z1)

#### 参数

*strArrayVName*（`str`，取值 `"FDensity"` / `"FBulk"` / `"Sat"` / `"Porosity"` / `"Strength"` / `"KCoeff1"` / `"KCoeff2"` / `"KCoeff3"` / `"BiotCoeff"` / `"LGaa"` / `"LGbb"` / `"LGSolidDens"` / `"LGKlinFactor"` 之一）：渗流参数名称。其中，FDensity为流体密度，FBulk为体积模量，Sat为饱和度，Porosity为孔隙率，Strength 为剪切强度。KCoeff1，KCoeff2，KCoeff3 为三个方向的渗透系数。LGaa，LGbb，LGSolidDens，LGKlinFactor分别为气体为瓦斯等吸附气体时的Langmuir参数。

*fValue*（`float`）：材料参数的设定值。

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

#### 备注

软件中比奥系数$\alpha$的范围为$\frac{{3n}}{{2 + n}} \le \alpha  \le 1$  ，*n*为孔隙率。软件中比奥模量*M*将根据比奥系数、排水模量*K*、水模量*K<sub>f</sub>*，及比奥系数$\alpha$计算，为$M = \frac{{{K_f}}}{{n + (\alpha  - n)(1 - \alpha ){K_f}/K}}$ 。

#### 范例

```python
# 将坐标范围内的节点的流体密度设定为1500kg/m3
poresp.SetSinglePropByCoord("FDensity", 1500, -10, 10, -10, 10, -10, 10)
```

<!--HJS_poresp_SetSinglePropByGroup-->

### SetSinglePropByGroup方法

#### 说明

当单元组号与设定组号一致时，对单元内所有节点单独施加某一渗流材料参数。

#### 格式定义

poresp.SetSinglePropByGroup(strArrayVName, fValue, iGroup)

#### 参数

*strArrayVName*（`str`，取值 `"FDensity"` / `"FBulk"` / `"Sat"` / `"Porosity"` / `"Strength"` / `"KCoeff1"` / `"KCoeff2"` / `"KCoeff3"` / `"BiotCoeff"` / `"LGaa"` / `"LGbb"` / `"LGSolidDens"` / `"LGKlinFactor"` 之一）：渗流参数名称。其中，FDensity为流体密度，FBulk为体积模量，Sat为饱和度，Porosity为孔隙率，Strength 为剪切强度。KCoeff1，KCoeff2，KCoeff3 为三个方向的渗透系数。LGaa，LGbb，LGSolidDens，LGKlinFactor分别为气体为瓦斯等吸附气体时的Langmuir参数。

*fValue*（`float`）：材料参数的设定值。

*iGroup*（`int`）：选择要设置的组号。

#### 备注

软件中比奥系数$\alpha$的范围为$\frac{{3n}}{{2 + n}} \le \alpha  \le 1$  ，*n*为孔隙率。软件中比奥模量*M*将根据比奥系数、排水模量*K*、水模量*K<sub>f</sub>*，及比奥系数$\alpha$计算，为$M = \frac{{{K_f}}}{{n + (\alpha  - n)(1 - \alpha ){K_f}/K}}$ 。

#### 范例

```python
# 将组3的单元对应的节点的体积模量设定为1GPa
poresp.SetSinglePropByGroup("FBulk",1e9, 3)
```

<!--HJS_poresp_SetSinglePropByCoordAndGroup-->

### SetSinglePropByCoordAndGroup方法

#### 说明

当单元组号与设定组号一致且单元体心位于坐标控制范围之内时，对单元单独施加某一个渗流材料参数。

#### 格式定义

poresp.SetSinglePropByCoordAndGroup(strArrayVName, fValue, x, y, z, iGroupLow, iGroupUp)

#### 参数

*strArrayVName*（`str`，取值 `"FDensity"` / `"FBulk"` / `"Sat"` / `"Porosity"` / `"Strength"` / `"KCoeff1"` / `"KCoeff2"` / `"KCoeff3"` / `"BiotCoeff"` / `"LGaa"` / `"LGbb"` / `"LGSolidDens"` / `"LGKlinFactor"` 之一）：渗流参数名称。其中，FDensity为流体密度，FBulk为体积模量，Sat为饱和度，Porosity为孔隙率，Strength 为剪切强度。KCoeff1，KCoeff2，KCoeff3 为三个方向的渗透系数。LGaa，LGbb，LGSolidDens，LGKlinFactor分别为气体为瓦斯等吸附气体时的Langmuir参数。

*fValue*（`float`）：材料参数的设定值。

*x*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的x坐标区间（单位：m）。

*y*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的y坐标区间（单位：m）。

*z*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的z坐标区间（单位：m）。

*iGroupLow*（`int`）：组号范围选择的下限。

*iGroupUp*（`int`）：组号范围选择的上限。

#### 备注

软件中比奥系数$\alpha$的范围为$\frac{{3n}}{{2 + n}} \le \alpha  \le 1$  ，*n*为孔隙率。软件中比奥模量*M*将根据比奥系数、排水模量*K*、水模量*K<sub>f</sub>*，及比奥系数$\alpha$计算，为$M = \frac{{{K_f}}}{{n + (\alpha  - n)(1 - \alpha ){K_f}/K}}$ 。

#### 范例

```python
# 设定组号1-8且体心位于控制范围内的单元节点的饱和度为1.0
poresp.SetSinglePropByCoordAndGroup("Sat", 1.0, [-10, 10], [-10, 10], [-10, 10], 1, 8)
```

<!--HJS_poresp_ApplyConditionByCoord-->

### ApplyConditionByCoord方法

#### 说明

当单元节点坐标或面心坐标位于坐标控制范围之内，对节点施加对应的压力或流量边界条件。

#### 格式定义

poresp.ApplyConditionByCoord(strVar, fValue, x, y, z, fArrayGrad, bBoundary)

#### 参数

*strVar*（`str`，取值 `"pp"` / `"flux"` / `"source"` 之一）：载荷施加类型。其中pp为流体压力（单位：Pa）、flux为单位面积流量边界（单位：m/s），source为点源流量边界（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。

*fValue*（`float`）：施加的基础值。

*x*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的x坐标区间（单位：m）。

*y*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的y坐标区间（单位：m）。

*z*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的z坐标区间（单位：m）。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：施加载荷的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
# 设置变化梯度
grad = [0, 1e4, 0]
poresp.ApplyConditionByCoord("pp", 1e6, [-10, 10], [-10, 10], [-10, 10], grad, False)
```

<!--HJS_poresp_ApplyConditionByCoordAndGroup-->

### ApplyConditionByCoordAndGroup方法

#### 说明

当单元组号与设定组号一致且单元节点或面心坐标位于坐标控制范围之内时，对单元的节点施加对应的压力或流量边界条件。

#### 格式定义

poresp.ApplyConditionByCoordAndGroup(strVar, fValue, x, y, z, iGroupLow, iGroupUp, fArrayGrad, bBoundary)

#### 参数

*strVar*（`str`，取值 `"pp"` / `"flux"` / `"source"` 之一）：载荷施加类型。其中pp为流体压力（单位：Pa）、flux为单位面积流量边界（单位：m/s），source为点源流量边界（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。

*fValue*（`float`）：施加的基础值。

*x*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的x坐标区间（单位：m）。

*y*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的y坐标区间（单位：m）。

*z*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的z坐标区间（单位：m）。

*iGroupLow*（`int`）：组号范围选择的下限。

*iGroupUp*（`int`）：组号范围选择的上限。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：施加载荷的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
# 压力变化梯度
grad = [0, 1e4, 0]
poresp.ApplyConditionByCoordAndGroup("pp", 1e6, [-10, 10], [-10, 10], [-10, 10], 1, 8, grad, False)
```

<!--HJS_poresp_ApplyConditionByPlane-->

### ApplyConditionByPlane方法

#### 说明

当单元节点坐标或面心到设定面的距离小于容差限定值（1mm）时，对节点施加对应的压力或流量边界条件。

#### 格式定义

poresp.ApplyConditionByPlane(strVar, fValue, fArrayN, fArrayOrigin, fArrayGrad, bBoundary)

#### 参数

*strVar*（`str`，取值 `"pp"` / `"flux"` / `"source"` 之一）：载荷施加类型。其中pp为流体压力（单位：Pa）、flux为单位面积流量边界（单位：m/s），source为点源流量边界（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。

*fValue*（`float`）：施加的基础值。

*fArrayN*（`list[float, float, float]`，长度固定为3）：面的单位法向量。

*fArrayOrigin*（`list[float, float, float]`，长度固定为3）：面内一点。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：施加载荷的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
ns = [0, 0, 0]  # 法向分量
orgins = [0, 0, 0]  # 平面内一点坐标
grad = [0, 1e4, 0]  # 变化梯度
poresp.ApplyConditionByPlane("pp", 1e6, ns, origins, grad, False)
```

<!--HJS_poresp_ApplyConditionByCylinder-->

### ApplyConditionByCylinder方法

#### 说明

当单元节点坐标或面心位于某一空心圆柱内时，对单元的节点施加对应的压力或流量边界条件。

#### 格式定义

poresp.ApplyConditionByCylinder(strVar, fValue, x0, y0, z0, x1, y1, z1, fRad1, fRad2, fArrayGrad, bBoundary)

#### 参数

*strVar*（`str`，取值 `"pp"` / `"flux"` / `"source"` 之一）：载荷施加类型。其中pp为流体压力（单位：Pa）、flux为单位面积流量边界（单位：m/s），source为点源流量边界（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。

*fValue*（`float`）：施加的基础值。

*x0*（`float`）：圆柱轴线某一端的x坐标（单位：m）。

*y0*（`float`）：圆柱轴线某一端的y坐标（单位：m）。

*z0*（`float`）：圆柱轴线某一端的z坐标（单位：m）。

*x1*（`float`）：圆柱轴线另一端的x坐标（单位：m）。

*y1*（`float`）：圆柱轴线另一端的y坐标（单位：m）。

*z1*（`float`）：圆柱轴线另一端的z坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：施加载荷的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
grad = [0, 0, 0]  # 变化梯度
poresp.ApplyConditionByCylinder("pp", 1e6, 0, 0, -1, 0, 0, 1, 0.1, 0.5, grad, False)
```

<!--HJS_poresp_ApplyConditionBySphere-->

### ApplyConditionBySphere方法

#### 说明

当单元节点坐标或面心位于某一空心球内时，对单元的节点施加对应的压力或流量边界条件。

#### 格式定义

poresp.ApplyConditionBySphere(strVar, fValue, fArrayGrad, fcx, fcy, fcz, frad1, frad2, bBoundary)

#### 参数

*strVar*（`str`，取值 `"pp"` / `"flux"` / `"source"` 之一）：载荷施加类型。其中pp为流体压力（单位：Pa）、flux为单位面积流量边界（单位：m/s），source为点源流量边界（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。

*fValue*（`float`）：施加的基础值。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：施加载荷的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*fcx*（`float`）：球中心x坐标（单位：m）。

*fcy*（`float`）：球中心y坐标（单位：m）。

*fcz*（`float`）：球中心z坐标（单位：m）。

*frad1*（`float`）：球的内半径（单位：m）。

*frad2*（`float`）：球的外半径（单位：m）。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
grad = [0, 0, 0]  # 变化梯度
poresp.ApplyConditionBySphere("pp",1e6, grad,0.0, 0.0, 0.0, 0.1, 0.5, False)
```

<!--HJS_poresp_ApplyBoundCondition-->

### ApplyBoundCondition方法

#### 说明

根据输入的法向设置自由边界面上的孔隙渗流条件。

#### 格式定义

poresp.ApplyBoundCondition(strVar, fValue, afGrad, afNormal, fTol)

#### 参数

*strVar*（`str`，取值 `"pp"` / `"flux"` / `"source"` 之一）：载荷施加类型。其中pp为流体压力（单位：Pa）、flux为单位面积流量边界（单位：m/s），source为点源流量边界（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。

*fValue*（`float`）：施加的基础值。

*afGrad*（`list[float, float, float]`，长度固定为3）：施加载荷的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*afGrad*），*x*、*y*、*z*为空间坐标。

*afNormal*（`list[float, float, float]`，长度固定为3）：自由面单位法向量。

*fTol*（`float`）：法向量容差。

#### 备注

#### 范例

```python
grad = [0, 0, 0]  # 变化梯度
norm = [1.0, 0.0, 0.0]  # 单位法向
poresp.ApplyBoundCondition("pp",1e6, grad, norm, 1e-3)
```

<!--HJS_poresp_ApplyDynaConditionByCoord-->

### ApplyDynaConditionByCoord方法

#### 说明

当单元节点坐标或面心位于坐标控制范围内时，施加动态压力或流量边界。

#### 格式定义

poresp.ApplyDynaConditionByCoord(strVar, afvalues, fArrayGrad, x0, x1, y0, y1, z0, z1, bBoundary)

#### 参数

*strVar*（`str`，取值 `"pp"` / `"flux"` / `"source"` 之一）：施加类型。分别表示节点流体压力（单位：Pa）、单位面积流量（单位：m/s）及点源流量（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。进行动态压力施加时，将对压力值进行动态固定；当计算时间大于载荷时间后，将维持最后一个时刻的加载值。进行动态流量施加时，将动态施加的流量累加至节点当前总流量；当计算时间大于载荷时间后，所施加的流量值将变为0。

*afvalues*（`list[[float, float], ...]`，二维列表，每行为 `[时间, 值]`）：包含n行（n≥2），第一列为时间，第二列为值。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：三个方向的梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
fArrayGrad = [0.0, 0.0, 0.0]
aValue = [0] * 6
aValue[0] = [0,0]
aValue[1] = [50,1e4]
aValue[2] = [100,3e4]
aValue[3] = [150,5e4]
aValue[4] = [200,4e4]
aValue[5] = [300,3e4]
poresp.ApplyDynaConditionByCoord("pp",aValue, fArrayGrad, 4.99, 5.01, 4.99, 5.01, -1,1, False)
```

<!--HJS_poresp_ApplyDynaConditionBySphere-->

### ApplyDynaConditionBySphere方法

#### 说明

当单元节点坐标或面心位于某一空心球内时，施加动态压力或流量边界。

#### 格式定义

poresp.ApplyDynaConditionBySphere(iType, afTimeValue, afValue, fArrayGrad, bBoundary, fRad1, fRad2, fCenter)

#### 参数

*iType*（`int`）：施加类型。分别表示节点流体压力（单位：Pa）、单位面积流量（单位：m/s）及点源流量（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。进行动态压力施加时，将对压力值进行动态固定；当计算时间大于载荷时间后，将维持最后一个时刻的加载值。进行动态流量施加时，将动态施加的流量累加至节点当前总流量；当计算时间大于载荷时间后，所施加的流量值将变为0。

*afTimeValue*（`list[float, ...]`）：时间序列。

*afValue*（`list[float, ...]`）：与时间序列对应的值序列。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：三个方向的梯度。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

*fRad1*（`float`）：球内半径（单位：m）。

*fRad2*（`float`）：球外半径（单位：m）。

*fCenter*（`list[float, float, float]`，长度固定为3）：球心坐标（单位：m）。

#### 备注

#### 范例

```python
fArrayGrad = [0.0, 0.0, 0.0]
afTimeValue = [0, 50, 100, 150, 200, 300]
afValue = [0, 1e4, 3e4, 5e4, 4e4, 3e4]
fCenter = [0, 0, 0]
poresp.ApplyDynaConditionBySphere(1, afTimeValue, afValue, fArrayGrad, False, 0.99, 1.01, fCenter)
```

<!--HJS_poresp_ApplyDynaConditionByCylinder-->

### ApplyDynaConditionByCylinder方法

#### 说明

当单元节点坐标或面心位于某一空心圆柱内时，施加动态压力或流量边界。

#### 格式定义

poresp.ApplyDynaConditionByCylinder(strVar, afvalues, fArrayGrad, fX0, fY0, fZ0, fX1, fY1, fZ1, fRad1, fRad2, bBoundary)

#### 参数

*strVar*（`str`，取值 `"pp"` / `"flux"` / `"source"` 之一）：施加类型。分别表示节点流体压力（单位：Pa）、单位面积流量（单位：m/s）及点源流量（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。进行动态压力施加时，将对压力值进行动态固定；当计算时间大于载荷时间后，将维持最后一个时刻的加载值。进行动态流量施加时，将动态施加的流量累加至节点当前总流量；当计算时间大于载荷时间后，所施加的流量值将变为0。

*afvalues*（`list[[float, float], ...]`，二维列表，每行为 `[时间, 值]`）：包含n行（n≥2），第一列为时间，第二列为值。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：三个方向的梯度。

*fX0*（`float`）：圆柱轴线第一个端点x坐标（单位：m）。

*fY0*（`float`）：圆柱轴线第一个端点y坐标（单位：m）。

*fZ0*（`float`）：圆柱轴线第一个端点z坐标（单位：m）。

*fX1*（`float`）：圆柱轴线第二个端点x坐标（单位：m）。

*fY1*（`float`）：圆柱轴线第二个端点y坐标（单位：m）。

*fZ1*（`float`）：圆柱轴线第二个端点z坐标（单位：m）。

*fRad1*（`float`）：圆柱内半径（单位：m）。

*fRad2*（`float`）：圆柱外半径（单位：m）。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
fArrayGrad = [0.0, 0.0, 0.0]
aValue = [0] * 6
aValue[0] = [0,0]
aValue[1] = [50,1e4]
aValue[2] = [100,3e4]
aValue[3] = [150,5e4]
aValue[4] = [200,4e4]
aValue[5] = [300,3e4]
poresp.ApplyDynaConditionByCylinder("pp",aValue, fArrayGrad, 0, 0, 0, 1, 0, 0, 0.99, 1.01, False)
```

<!--HJS_poresp_ApplyDynaBoundCondition-->

### ApplyDynaBoundCondition方法

#### 说明

当单元某面的外法向与设定法向的点积值大于等于设定值，对区域内的自由面施加动态压力或流量边界。

#### 格式定义

poresp.ApplyDynaBoundCondition(iType, afTimeValue, afValue, fArrayGrad, fArrayNormal, fTol)

#### 参数

*iType*（`int`）：施加类型。分别表示节点流体压力（单位：Pa）、单位面积流量（单位：m/s）及点源流量（单位：m3/s）；对于flux及source，正值表示源，负值表示汇。进行动态压力施加时，将对压力值进行动态固定；当计算时间大于载荷时间后，将维持最后一个时刻的加载值。进行动态流量施加时，将动态施加的流量累加至节点当前总流量；当计算时间大于载荷时间后，所施加的流量值将变为0。

*afTimeValue*（`list[float, ...]`）：时间序列。

*afValue*（`list[float, ...]`）：与时间序列对应的值序列。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：三个方向的梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：设定的单位法向量。

*fTol*（`float`）：设定容差（无单位）。

#### 备注

当选定的面为自由面时，才进行对应条件的施加；主要用于对复杂山体的表面添加压力或流量条件。

#### 范例

```python
fArrayGrad = [0.0, 0.0, 0.0]
afTimeValue = [0, 50, 100, 150, 200, 300]
afValue = [0, 1e4, 3e4, 5e4, 4e4, 3e4]
fArrayNormal = [0, 0, 1.0]
poresp.ApplyDynaBoundCondition(1, afTimeValue, afValue, fArrayGrad, fArrayNormal, 0.5)
```

<!--HJS_poresp_InitConditionByCoord-->

### InitConditionByCoord方法

#### 说明

当单元体心位于坐标控制范围之内时，对单元施加初始化压力及饱和度。

#### 格式定义

poresp.InitConditionByCoord(strVar, fValue, x, y, z, fArrayGrad, bBoundary)

#### 参数

*strVar*（`str`，取值 `"sat"` / `"pp"` 之一）：初始化条件的类型。sat为饱和度，pp为初始孔隙压力。

*fValue*（`float`）：初始化条件的基础值。

*x*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的x坐标区间（单位：m）。

*y*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的y坐标区间（单位：m）。

*z*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的z坐标区间（单位：m）。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：初始化条件的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
grad = [0, 0, 0]  # 变化梯度
poresp.InitConditionByCoord("sat", 1.0, [-10, 10], [-10, 10], [-10, 10], grad, False)
```

<!--HJS_poresp_InitConditionByCoordAndGroup-->

### InitConditionByCoordAndGroup方法

#### 说明

当单元组号与设定组号一致且单元节点坐标或单元某面面心位于坐标控制范围之内时，对单元对应的节点施加对应的初始化压力及饱和度。

#### 格式定义

poresp.InitConditionByCoordAndGroup(strVar, fValue, x, y, z, iGroupLow, iGroupUp, fArrayGrad, bBoundary)

#### 参数

*strVar*（`str`，取值 `"sat"` / `"pp"` 之一）：初始化条件的类型。sat为饱和度，pp为初始孔隙压力。

*fValue*（`float`）：初始化条件的基础值。

*x*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的x坐标区间（单位：m）。

*y*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的y坐标区间（单位：m）。

*z*（`list[float, float]`，形式`[下限, 上限]`）：选择范围的z坐标区间（单位：m）。

*iGroupLow*（`int`）：组号范围选择的下限。

*iGroupUp*（`int`）：组号范围选择的上限。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：初始化条件的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
grad = [0, 1e4, 0]  # 变化梯度
poresp.InitConditionByCoordAndGroup("pp", 1e6, [-10, 10], [-10, 10], [-10, 10], 1, 5, grad, False)
```

<!--HJS_poresp_InitConditionByPlane-->

### InitConditionByPlane方法

#### 说明

当单元节点坐标或面心坐标到设定面的距离小于容差限定值（1mm）时，对单元相应的节点施加对应的初始化压力及饱和度。

#### 格式定义

poresp.InitConditionByPlane(strVar, fValue, fArrayN, fArrayOrigin, fArrayGrad, bBoundary)

#### 参数

*strVar*（`str`，取值 `"sat"` / `"pp"` 之一）：初始化条件的类型。sat为饱和度，pp为初始孔隙压力。

*fValue*（`float`）：初始化条件的基础值。

*fArrayN*（`list[float, float, float]`，长度固定为3）：面的单位法向量。

*fArrayOrigin*（`list[float, float, float]`，长度固定为3）：面内一点。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：初始化条件的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
ns = [0, 1, 0]  # 法向分量
origins = [0, 0, 0]  # 平面内一点坐标
grad = [0, 1e4, 0]  # 变化梯度
poresp.InitConditionByPlane("pp", 1e6, ns, origins, grad, False)
```

<!--HJS_poresp_InitConditionByCylinder-->

### InitConditionByCylinder方法

#### 说明

当单元节点坐标或面心坐标位于某一空心圆柱内时，对单元对应的节点施加对应的初始化压力及饱和度。

#### 格式定义

poresp.InitConditionByCylinder(strVar, fValue, x0, y0, z0, x1, y1, z1, fRad1, fRad2, fArrayGrad, bBoundary)

#### 参数

*strVar*（`str`，取值 `"sat"` / `"pp"` 之一）：初始化条件的类型。sat为饱和度，pp为初始孔隙压力。

*fValue*（`float`）：初始化条件的基础值。

*x0*（`float`）：圆柱轴线某一端的x坐标（单位：m）。

*y0*（`float`）：圆柱轴线某一端的y坐标（单位：m）。

*z0*（`float`）：圆柱轴线某一端的z坐标（单位：m）。

*x1*（`float`）：圆柱轴线另一端的x坐标（单位：m）。

*y1*（`float`）：圆柱轴线另一端的y坐标（单位：m）。

*z1*（`float`）：圆柱轴线另一端的z坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：初始化条件的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
grad = [0, 0, 0]
poresp.InitConditionByCylinder("pp", 1e6, 0.0, 0.0, -1.0, 0.0, 0.0, 1.0, 0.1, 0.5, grad, False)
```

<!--HJS_poresp_InitConditionBySphere-->

### InitConditionBySphere方法

#### 说明

当单元节点坐标或面心坐标位于某一空心球内时，对单元对应的节点施加对应的初始化压力及饱和度。

#### 格式定义

poresp.InitConditionBySphere(strVar, fValue, fArrayGrad, fcx, fcy, fcz, frad1, frad2, bBoundary)

#### 参数

*strVar*（`str`，取值 `"sat"` / `"pp"` 之一）：初始化条件的类型。sat为饱和度，pp为初始孔隙压力。

*fValue*（`float`）：初始化条件的基础值。

*fArrayGrad*（`list[float, float, float]`，长度固定为3）：初始化条件的变化梯度，分别表示沿着三个坐标的变化梯度。某一节点最终的载荷值可表示为$F = {f_0} + {g_x}x + {g_y}y + {g_z}z$，*F*为最终的载荷值，*f<sub>0</sub>*为基础值（*fValue*），*g<sub>x</sub>*、g*<sub>y</sub>*、*g<sub>z</sub>*为三个方向的梯度（*fArrayGrad*），*x*、*y*、*z*为空间坐标。

*fcx*（`float`）：球中心x坐标（单位：m）。

*fcy*（`float`）：球中心y坐标（单位：m）。

*fcz*（`float`）：球中心z坐标（单位：m）。

*frad1*（`float`）：球的内半径（单位：m）。

*frad2*（`float`）：球的外半径（单位：m）。

*bBoundary*（`bool`）：是否只选取边界面，如果为true，则只选取边界面（对应的坐标为面心坐标）；如果为false，则边界面及单元内部面全部选取（对应的坐标为节点坐标）。

#### 备注

#### 范例

```python
grad = [0, 0, 0]
poresp.InitConditionBySphere("pp", 1e6, grad, 0,0,0, 0.1, 0.5, False)
```

<!--HJS_poresp_GetNodeValue-->

### GetNodeValue方法

#### 说明

获取孔隙渗流节点信息的值。

####  格式定义

poresp.GetNodeValue(iNode, strValueName)

#### 参数

*iNode*（`int`）：全局节点序号，大于1。

*strValueName*（`str`）：可供获取的节点变量**，具体见附表**6。

#### 备注

#### 范例

```python
# 将第10号节点的孔隙压力赋给变量value
value = poresp.GetNodeValue(1, "PoreP")
```

<!--HJS_poresp_SetNodeValue-->

### SetNodeValue方法

#### 说明

设置孔隙渗流节点信息。

#### 格式定义

poresp.SetNodeValue(iNode, strValueName, fValue)

#### 参数

*iNode*（`int`）：节点序号，大于1。

*strValueName*（`str`）：可供设置的节点变量**，具体见附表**6。

*fValue*（`float`）：设置的值。

#### 备注

#### 范例

```python
# 将第10号节点的孔隙压力位1MPa
poresp.SetNodeValue(10, "PoreP", 1e6)
```

<!--HJS_poresp_Solver-->

### Solver方法

#### 说明

孔隙渗流核心求解器（每一迭代步使用）。该脚本是4.1.26-4.1.33脚本的集成。

#### 格式定义

poresp.Solver(fUnbalRatio)

#### 参数

*fUnbalRatio*（`float`）：不平衡率收敛判据。

#### 备注

返回值为不平衡率，压力变化量/当前平均压力。

#### 范例

```python
unbal = poresp.Solver(1e-4)
```

<!--HJS_poresp_CalNodeSatAndPresLiquid-->

### CalNodeSatAndPresLiquid方法

#### 说明

根据节点液体体积增量计算饱和度及压力，不考虑biot固结效应。

#### 格式定义

poresp.CalNodeSatAndPresLiquid(fUnbalRatio)

#### 参数

*fUnbalRatio*（`float`）：不平衡率收敛判据。

#### 备注

返回值为不平衡率，压力变化量/当前平均压力。

#### 范例

```python
unbal = poresp.CalNodeSatAndPresLiquid(1e-4)
```

<!--HJS_poresp_CalNodeSatAndPresLiquidBiot-->

### CalNodeSatAndPresLiquidBiot方法

#### 说明

根据节点液体体积增量计算饱和度及压力，考虑biot固结效应。

#### 格式定义

poresp.CalNodeSatAndPresLiquidBiot(fUnbalRatio)

#### 参数

*fUnbalRatio*（`float`）：不平衡率收敛判据。

#### 备注

返回值为不平衡率，压力变化量/当前平均压力。

#### 范例

```python
unbal = poresp.CalNodeSatAndPresLiquidBiot(1e-4)
```

<!--HJS_poresp_CalNodePressGas-->

### CalNodePressGas方法

#### 说明

根据节点气体质量增量计算气体压力。

#### 格式定义

poresp.CalNodePressGas(fUnbalRatio)

#### 参数

*fUnbalRatio*（`float`）：不平衡率收敛判据。

#### 备注

返回值为不平衡率，压力变化量/当前平均压力。

#### 范例

```python
unbal = poresp.CalNodePressGas(1e-4)
```

<!--HJS_poresp_CalElemFlowDarcy-->

### CalElemFlowDarcy方法

#### 说明

基于达西定律，根据节点压力计算单元流速。

#### 格式定义

poresp.CalElemFlowDarcy()

#### 参数

无。

#### 备注

#### 范例

```python
poresp.CalElemFlowDarcy()
```

<!--HJS_poresp_CalContactFlowTransfer-->

### CalContactFlowTransfer方法

#### 说明

计算接触面上的流量传递。

#### 格式定义

poresp.CalContactFlowTransfer()

#### 参数

无。

#### 备注

#### 范例

```python
poresp.CalContactFlowTransfer()
```

<!--HJS_poresp_AddBoundPresToSolid-->

### AddBoundPresToSolid方法

#### 说明

将渗流边界的压力施加给固体边界。

#### 格式定义

poresp.AddBoundPresToSolid()

#### 参数

无。

#### 备注

#### 范例

```python
poresp.AddBoundPresToSolid()
```

<!--HJS_poresp_CalAbsorbanceAndErosion-->

### CalAbsorbanceAndErosion方法

#### 说明

计算单元吸水弱化及侵蚀效应。

#### 格式定义

poresp.CalAbsorbanceAndErosion()

#### 参数

无。

#### 备注

#### 范例

```python
poresp.CalAbsorbanceAndErosion()
```

<!--HJS_poresp_CalDynaBound-->

### CalDynaBound方法

#### 说明

计算单元或节点动态边界条件。

#### 格式定义

poresp.CalDynaBound()

#### 参数

无。

#### 备注

#### 范例

```python
poresp.CalDynaBound()
```
