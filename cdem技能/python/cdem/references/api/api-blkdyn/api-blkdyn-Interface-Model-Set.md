<!--HJS_blkdyn_Interface_Model_Set-->

## 接触面模型设置

接触面模型设置中提供了接触面本构模型设定、接触面材料参数设定、接触面材料参数关联、接触面材料随机等多个功能函数，函数列表见表3.9。

<center>表3.9接触面模型设置的相关函数</center>

<table>
      <tr>
        <th> 序号 </th><th>方法</th><th>说明</th>
    </tr>
         <td>1</td><td>SetIModel</td><td rowspan=5>设置接触面的本构模型，具体的本构模型见表3.10。</td>
    </tr>
        <td>2</td><td>SetIModelByCoord</td>
    </tr>
        <td>3</td><td>SetIModelByGroup</td>
    </tr>
        <td>4</td><td>SetIModelByLine</td>
    </tr>
        <td>5</td><td>SetIModelByGroupInterface</td>
    </tr>
        <td>6</td><td>SetIMat</td><td rowspan=12>设置接触面的基本材料参数，包括单位面积法向刚度、单位面积切向刚度、内摩擦角、粘聚力及抗拉强度等5个。均为国际单位值。</td>
    </tr>
        <td>7</td><td>SetIMatByCoord</td>
    </tr>
        <td>8</td><td>SetIMatByPlane</td>
    </tr>
        <td>9</td><td>SetIMatByGroupInterface</td>
    </tr>
        <td>10</td><td>SetIMatByDirection</td>
    </tr>
        <td>11</td><td>SetIMatByCylinder</td>
    </tr>
        <td>12</td><td>SetIMatByCoordAndDirection</td>
    </tr>
        <td>13</td><td>SetIMatByCoordAndPlane</td>
    </tr>
        <td>14</td><td>SetIMatByGroupAndPlane</td>
    </tr>
        <td>15</td><td>SetIMatByLine</td>
    </tr>
        <td>16</td><td>SetIMatByLineFit1</td>
    </tr>
        <td>17</td><td>SetIMatByLineFit2</td>
    </tr>
        <td>18</td><td>SetBoundIMat</td><td>设置自由接触面的接触参数。</td>
    </tr>
        <td>19</td><td>SetIFracEnergyByGroupInterface</td><td rowspan=3>单独设置接触面的断裂能参数，包括拉伸断裂能及剪切断裂能。</td>
    </tr>
        <td>20</td><td>SetIFracEnergyByCoord</td>
    </tr>
        <td>21</td><td>SetIFracEnergyByLine</td>
    </tr>
        <td>22</td><td>SetIMatReductionByCoord</td><td rowspan=2>接触面的强度进行一定比例的折减</td>
    </tr>
        <td>23</td><td>SetIMatReductionByGroupInterface</td>
    </tr>
        <td>24</td><td>RandomizeIMat</td><td rowspan=2>接触面强度的随机</td>
    </tr>
        <td>25</td><td>RandomizeIMatByCoord</td>
    </tr>
        <td>26</td><td>AdvRandomizeIMatByGroupInterface</td><td rowspan=2>接触面强度的高级随机</td>
    </tr>
        <td>27</td><td>AdvRandomizeIMatByCoord</td>
    </tr>
        <td>28</td><td>SetIStiffByElem</td><td rowspan=2>从单元中获得刚度、强度</td>
    </tr>
        <td>29</td><td>SetIStrengthByElem</td>
    </tr>
        <td>30</td><td>SetISsdmMatByGroupInterface</td><td rowspan=2>设置应变强度分布模型的参数</td>
    </tr>
        <td>31</td><td>SetISsdmMatByCoord</td>
    </tr>
        <td>32</td><td>SetIHydroSupportMat</td><td>设置液压支架模型的全局材料参数。</td>
    </tr>
        <td>33</td><td>BindIHydroSupportMatByGroupInterface</td><td rowspan=2>将液压支架模型全局材料参数与接触面进行关联</td>
    </tr>
        <td>34</td><td>BindIHydroSupportMatByLine</td>
    </tr>
        <td>35</td><td>BindUbiJointMatByCircle</td><td rowspan=2>将全局遍布节理参数与单元进行关联。</td>
    </tr>
        <td>36</td><td>BindUbiJointMatByLine</td>
    </tr>
    </table>



接触面的材料参数中，单位面积法向刚度、单位面积切向刚度、内摩擦角、粘聚力、抗拉强度、拉伸断裂能、剪切断裂能、应变强度分布模型材料参数等均位于每根接触弹簧上，液压支架的模型参数为全局参数，故需要和接触面进行关联。

在块体模块中，接触面上可设置线弹性、脆性断裂Mohr-Coulomb模型、理想弹塑性Mohr-Coulomb模型、应变软化的Mohr-Coulomb模型等多种本构模型，各模型的描述具体见表3.10。

<center>表3.10接触面对应的本构模型</center>

<table>
      <tr>
        <th>模型名称</th><th>对应字符串</th><th>对应编号</th><th>关联命令及释义</th>
    </tr>
         <td>线弹性模型</td><td>"linear"</td><td>1</td><td>通过blkdyn.SetIMat…系列函数设置材料参数。</td>
    </tr>
         <td>Mohr-Coulomb脆性断裂模型</td><td>"brittleMC"</td><td>2</td><td>通过blkdyn.SetIMat…系列函数设置材料参数。</td>
    </tr>
         <td>Mohr-Coulomb理想弹塑性模型</td><td>"idealMC"</td><td>3</td><td>通过blkdyn.SetIMat…系列函数设置材料参数。通过dyna.Set函数设置" Interface_Soften_Value"，可以设置拉伸极限应变及剪切极限应变；达到拉伸极限应变，抗拉强度为0；达到剪切极限应变，粘聚力为0。通过dyna.Set命令设置"Indep_CharL"作为计算特征应变的特征长度，默认为1.0。</td>
    </tr>
         <td>Mohr-Coulomb应变软化模型</td><td>"SSMC"</td><td>4</td><td>通过blkdyn.SetIMat…系列函数设置材料参数。通过dyna.Set函数设置" Interface_Soften_Value"，可以设置拉伸极限应变及剪切极限应变；达到拉伸极限应变，抗拉强度为0；达到剪切极限应变，粘聚力为0。通过dyna.Set函数设置" If_InterF_Soften_Kn_Kt"，当界面处于软化阶段时，同时软化界面的法向刚度及切向刚度。通过dyna.Set命令设置"Indep_CharL"作为计算特征应变的特征长度，默认为1.0。</td>
    </tr>
         <td>应变强度分布模型</td><td>"SSDM"</td><td>5</td><td>通导入网格前，必须通过dyna.Set函数设置" Config_JSSDM"为1，包含应变强度分布模型的计算功能，开辟相应的内存；通过blkdyn.SeItMat…系列函数设置基础材料参数。通过blkdyn.SetISsdmMatByGroupInterface、blkdyn.SetISsdmMatByCoord设置接触面应变强度分布参数。</td>
    </tr>
         <td>考虑应变率效应的Mohr-Coulomb脆性断裂模型</td><td>"SRBMC"</td><td>6</td><td>通通过blkdyn.SetIMat…系列函数设置材料参数。通过dyna.Set命令设置"Strain_Ratio_Pram"，确定拉伸强度应变率增强系数，及粘聚力应变率增强系数。通过dyna.Set命令设置"Indep_CharL"作为计算特征应变的特征长度，默认为1.0。</td>
    </tr>
         <td>基于单元平均塑性应变的交界面断裂模型</td><td>"EPSFM"</td><td>7</td><td>接触面两侧单元的平均塑性体应变或平均等效塑性剪应变超过设定值，接触面破裂；通过blkdyn.SetIMat…系列函数设置基础材料参数（强度参数不起作用，破裂有单元塑性应变决定）。通过dyna.Set函数设置" Block_Soften_Value"，确定平均塑性体应变极限值及平均剪应变极限值。</td>
    </tr>
         <td>断裂能模型</td><td>"FracE"</td><td>8</td><td>通过blkdyn.SetIMat…系列函数设置基础材料参数。通过blkdyn.SetIFracEnergyByGroupInterface、blkdyn.SetIFracEnergyByCoord、blkdyn.SetIFracEnergyByLine设置拉伸断裂能及剪切断裂能。</td>
    </tr>
         <td>基于单元平均总应变的交界面断裂模型</td><td>"ETSFM"</td><td>9</td><td>接触面两侧单元的平均总应变在接触面上进行投影，获得平均法向应变及平均切向应变，当应变超过设定值，接触面破裂；通过blkdyn.SetIMat…系列函数设置基础材料参数（强度参数不起作用，破裂有单元塑性应变决定）。通过dyna.Set函数设置" Block_Soften_Value"，确定平均法向总应变极限值及平均剪切总应变极限值。</td>
    </tr>
         <td>独立断裂摩擦模型</td><td>"IndiFS"</td><td>10</td><td>当接触面没有破断时，只有抗拉强度及粘聚力起作用，当接触面破断时，只有摩擦角起作用。通过blkdyn.SetIMat…系列函数设置材料参数。</td>
    </tr>
         <td>速率状态摩擦模型</td><td>"RSFM"</td><td>11</td><td>当接触面没有破断时，采用脆性断裂本构；当接触面破断后，采用速度状态摩擦型本构；通过blkdyn.SetIMat…系列函数设置没有破断时的材料参数，通过dyna.Set("IntF_RSFP")设置速度状态摩擦模型特有的参数。</td>
    </tr>
         <td>液压千斤顶模型</td><td>"HydroSupport"</td><td>20</td><td>通过blkdyn.SetIMat…系列函数设置基础材料参数。通过blkdyn.SetIHydroSupportMat设置全局材料参数。通过blkdyn.BindIHydroSupportMatByGroupInterface、blkdyn.BindIHydroSupportMatByLine将全局材料与接触面进行关联。</td>
    </tr>
         <td>自定义接触模型</td><td>"Custom"</td><td>1024</td><td>通过dyna.LoadUDF调入动态链接库。通过dyna.SetUDFValue函数设置用户自定义的全局参数，供自定义本构模型使用。</td>
    </tr>
</table>


（1）可通过设置"If_Kn_Nolinear"考虑接触面法向刚度的非线性，适用于模型编号1-11。

（2）通过设置" Contact_Cal_Quantity"开启接触面法向弹簧的全量法计算模式，适用于模型号1-4，6-11；应变强度分布模型只能用全量法计算，故该设置不起作用。

（3）通过设置"If_ContFrac_Reduced_Mat"确定接触面破裂后是否折减接触面的刚度及摩擦系数，适用于模型编号2-9。

（4）当接触面模型为"RSFM"时，弹簧当前状态下的综合摩擦系数可通过弹簧自定义参量（UserDefSpringValue）的1号分量获取，当前时刻状态量相比于初始时刻的改变量可通过弹簧自定义参量（UserDefSpringValue）的2号分量获取，当前时刻状态量可通过弹簧自定义参量（UserDefSpringValue）的3号分量获取。

（5）当接触模型号大于3时，棱棱接触模型、半弹簧与刚性面接触模型，采用脆性断裂接触模式。

<!--HJS_blkdyn_SetIModel-->

### SetIModel方法

#### 说明

将接触面界面设置为指定模型。

#### 格式定义

包含三种类型的函数表达。

blkdyn.SetIModel(strModelName)

将所有接触面设定为统一的接触模型。

blkdyn.SetIModel(strModelName, iGroup)

将组号为iGroup的单元对应的接触面设定为指定的接触面模型。

blkdyn.SetIModel(strModelName, iGroup, jGroup)

若交界面一侧的单元组号为*iGroup*，另一侧为*jGroup*，则将此类接触面设定为指定的接触面模型。

#### 参数

*strModelName*（`str`）：接触面模型类型名，包含"linear"、"brittleMC"、"idealMC"、"SSMC"、"SSDM"、"SRBMC"、"EPSFM"、"FracE"、"ETSFM"、"IndiFS"、"RSFM"、"HydroSupport"、"Custom"等，或对应的整型序号，具体见表3.10。

*iGroup*（`int`）：交界面一侧单元的组号。

*jGroup*（`int`）：交界面另一侧单元的组号。

#### 备注

工程人员常用接口函数

当输入两个组号（*iGroup*, *jGroup*）时，如果两个组号均大于0（有效组号），则当接触面两侧的组号分别为iGroup及jGroup时施加接触本构。如果*iGroup*及*jGroup*均为0，表示接触对两侧块体相同组号时施加接触本构，如果*iGroup*及*jGroup*均为-1，表示接触对两侧块体不同组号时施加接触本构。如果一侧组号大于0（有效组号），另一侧为0，表示对该组号对应单元自由面部分施加接触本构；如果一侧组号大于0（有效组号），另一侧为-1，表示对相应单元的非自由面施加接触本构。

#### 范例

```python
# 将全部接触面设定为线弹性模型
blkdyn.SetIModel("linear")
# 将组1与组2的交界面设定为断裂能模型
blkdyn.SetIModel("FracE",1,2)
# 将不同组号间的交界面设定为脆性断裂的Mohr-Coulomb模型
blkdyn.SetIModel("brittleMC",-1, -1)
```

<!--HJS_blkdyn_SetIModelByCoord-->

### SetIModelByCoord方法

#### 说明

根据坐标设置接触面本构模型。如果界面的面心坐标位于控制范围之内，将该弹簧设定为指定模型。

#### 格式定义

blkdyn.SetIModelByCoord(strModelName, x0, x1, y0, y1, z0, z1)

#### 参数

*strModelName*（`str`）：接触面模型类型名，包含"linear"、"brittleMC"、"idealMC"、"SSMC"、"SSDM"、"SRBMC"、"EPSFM"、"FracE"、"ETSFM"、"IndiFS"、"RSFM"、"HydroSupport"、"Custom"等，或对应的整型序号，具体见表3.10。

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

#### 备注

#### 范例

```python
# 设置模型类型
blkdyn.SetIModelByCoord("linear", -10, 10, -10, 10, -10, 10)
```

<!--HJS_blkdyn_SetIModelByGroup-->

### SetIModelByGroup方法

#### 说明

设置接触面本构模型，通过弹簧所在母块体的组号下限及上限控制。

#### 格式定义

blkdyn.SetIModelByGroup(strModelName, iGroupLow, iGroupUp)

#### 参数

*strModelName*（`str`）：接触面模型类型名，包含"linear"、"brittleMC"、"idealMC"、"SSMC"、"SSDM"、"SRBMC"、"EPSFM"、"FracE"、"ETSFM"、"IndiFS"、"RSFM"、"HydroSupport"、"Custom"等，或对应的整型序号，具体见表3.10。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

工程人员常用接口函数

#### 范例

```python
# 将接触面所在母块体的组号为3-5的接触面设定为线弹性模型
blkdyn.SetIModelByGroup("linear", 3, 5)
```

<!--HJS_blkdyn_SetIModelByLine-->

### SetIModelByLine方法

#### 说明

如果接触面的面心落在某一线段上，则将该接触面设定为指定的接触本构。

#### 格式定义

blkdyn.SetIModelByLine(strModelName, fArrayCoord1, fArrayCoord2, fTolerance)

#### 参数

*strModelName*（`str`）：接触面模型类型名，包含"linear"、"brittleMC"、"idealMC"、"SSMC"、"SSDM"、"SRBMC"、"EPSFM"、"FracE"、"ETSFM"、"IndiFS"、"RSFM"、"HydroSupport"、"Custom"等，或对应的整型序号，具体见表3.10。

*fArrayCoord1*（`list[float, float, float]`，长度固定为3）：直线上一点坐标（单位：m）。

*fArrayCoord2*（`list[float, float, float]`，长度固定为3）：直线上另一点坐标（单位：m）。

*fTolerance*（`float`）：容差（单位：m）。

#### 备注

#### 范例

```python
# 定义线段上的第一个点
coord1 = [0, 0, 0]
# 定义线段上的第二个点
coord2 = [0, 1, 0]
blkdyn.SetIModelByLine("linear", coord1, coord2, 0.001)
```

<!--HJS_blkdyn_SetIModelByGroupInterface-->

### SetIModelByGroupInterface方法

#### 说明

在两个组的交界面上设置接触面本构模型，如果此弹簧存在目标面，且如果此弹簧所在母块体的组号与目标面所在目标块体的组号满足设定值，将该弹簧的模型设定为指定值。

#### 格式定义

blkdyn.SetIModelByGroupInterface(strModelName, iGroup1, iGroup2)

#### 参数

*strModelName*（`str`）：接触面模型类型名，包含"linear"、"brittleMC"、"idealMC"、"SSMC"、"SSDM"、"SRBMC"、"EPSFM"、"FracE"、"ETSFM"、"IndiFS"、"RSFM"、"HydroSupport"、"Custom"等，或对应的整型序号，具体见表3.10。

*iGroup1*（`int`）：其中一个块体的组号。

*iGroup2*（`int`）：其中另一个块体的组号。

#### 备注

当输入两个组号（*iGroup1*, *iGroup2*）时，如果两个组号均大于0（有效组号），则当接触面两侧的组号分别为iGroup及jGroup时施加接触本构。如果*iGroup1*及*iGroup2*均为0，表示接触对两侧块体相同组号时施加接触本构，如果*iGroup1*及*iGroup2*均为-1，表示接触对两侧块体不同组号时施加接触本构。如果一侧组号大于0（有效组号），另一侧为0，表示对该组号对应单元自由面部分施加接触本构；如果一侧组号大于0（有效组号），另一侧为-1，表示对相应单元的非自由面施加接触本构。

#### 范例

```python
# 将组号为2与3的交界面设置为线弹性接触本构模型
blkdyn.SetIModelByGroupInterface("linear", 2,3)
# 将不同组号间的交界面设定为线弹性本构模型
blkdyn.SetIModelByGroupInterface("linear", -1,-1)
```

<!--HJS_blkdyn_SetIMat-->

### SetIMat方法

#### 说明

指定接触面上的材料参数。

#### 格式定义

共包含三种函数格式。

blkdyn.SetIMat(normalstiff, shearstiff, friction, cohesion, tension)

将所有的接触面赋予指定的材料参数。

blkdyn.SetIMat(normalstiff, shearstiff, friction, cohesion, tension, iGroup)

将单元的组号为*iGroup*的单元的面赋予指定的材料参数。

blkdyn.SetIMat(normalstiff, shearstiff, friction, cohesion, tension, iGroup, jGroup)

若接触面一侧单元的组号为*iGroup*，另一侧单元的组号为*jGroup*，则将该接触面赋予指定的材料参数。

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*iGroup*（`int`）：接触面一侧的单元组号。

*jGroup*（`int`）：接触面另一侧的单元组号。

#### 备注

工程人员常用接口函数

当输入两个组号（*iGroup*, *jGroup*）时，如果两个组号均大于0（有效组号），则当接触面两侧的组号分别为iGroup及jGroup时施加接触材料。如果*iGroup*及*jGroup*均为0，表示接触对两侧块体相同组号时施加接触材料，如果*iGroup*及*jGroup*均为-1，表示接触对两侧块体不同组号时施加接触材料。如果一侧组号大于0（有效组号），另一侧为0，表示对该组号对应单元自由面部分的接触施加接触材料；如果一侧组号大于0（有效组号），另一侧为-1，表示对相应单元的非自由面接触施加接触材料。

#### 范例

```python
blkdyn.SetIMat(1e9, 1e9, 30, 1e6, 1e5)
blkdyn.SetIMat(1e9, 1e9, 30, 1e6, 1e5, 1)
# 对组号1与2的单元交界面设置接触面参数
blkdyn.SetIMat(1e9, 1e9, 30, 1e6, 1e5, 1,2)
```

<!--HJS_blkdyn_SetIMatByCoord-->

### SetIMatByCoord方法

#### 说明

如果接触面面心位于坐标控制范围内，将该接触面设定为指定材料参数。

#### 格式定义

blkdyn.SetIMatByCoord(normalstiff, shearstiff, friction, cohesion, tension, x0, x1, y0, y1, z0, z1)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

#### 备注

#### 范例

```python
blkdyn.SetIMatByCoord(1e9, 1e9, 30, 1e6, 1e5, -10, 10, -10, 10, -10, 10)
```

<!--HJS_blkdyn_SetIMatByPlane-->

### SetIMatByPlane方法

#### 说明

如果接触面面心位于某平面内，则将该接触面设定为指定材料参数。

#### 格式定义

blkdyn.SetIMatByPlane(normalstiff, shearstiff, friction, cohesion, tension, fArrayOrigin, fArrayNormal, fTolerance)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*fArrayOrigin*（`list[float, float, float]`，长度固定为3）：平面一点的坐标（单位：m）。

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：平面法向3个分量。

*fTolerance*（`float`）：容差（m）。

#### 备注

#### 范例

```python
# 平面上的一点
origin = [1, 1, 1]
# 平面法向
normal = [0, 1, 0]
blkdyn.SetIMatByPlane(1e9, 1e9, 30, 1e6, 1e5, origin, normal, 0.001)
```

<!--HJS_blkdyn_SetIMatByGroupInterface-->

### SetIMatByGroupInterface方法

#### 说明

如果某界面弹簧存在目标面，且如果此弹簧所在目块体的组号与目标面所在块体的组号满足设定值，将该弹簧的材料参数设定为指定值。

#### 格式定义

blkdyn.SetIMatByGroupInterface(normalstiff, shearstiff, friction, cohesion, tension, iGroup1, iGroup2)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*iGroup1*（`int`）：其中一个块体的组号。

*iGroup2*（`int`）：其中另一个块体的组号。

#### 备注

当输入两个组号（*iGroup1*, *iGroup2*）时，如果两个组号均大于0（有效组号），则当接触面两侧的组号分别为*iGroup1*及*iGroup2*时施加接触材料。如果*iGroup1*及*iGroup2*均为0，表示接触对两侧块体相同组号时施加接触材料，如果*iGroup1*及*iGroup2*均为-1，表示接触对两侧块体不同组号时施加接触材料。如果一侧组号大于0（有效组号），另一侧为0，表示对该组号对应单元自由面部分的接触施加接触材料；如果一侧组号大于0（有效组号），另一侧为-1，表示对相应单元的非自由面接触施加接触材料。

#### 范例

```python
blkdyn.SetIMatByGroupInterface(1e9, 1e9, 30, 1e6, 1e5, 6, 7)
```

<!--HJS_blkdyn_SetIMatByDirection-->

### SetIMatByDirection方法

#### 说明

若某接触面的法向满足设定的法向，则将该接触面设定为指定的材料参数。

#### 格式定义

blkdyn.SetIMatByDirection(normalstiff, shearstiff, friction, cohesion, tension, fArrayNormal, fTol)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：单位法向。

*fTol*（`float`）：单位法向的容差。

#### 备注

如果单位法向容差为0，意味着接触面的法向与*fArrayNormal*完全一致。

#### 范例

```python
normal = [0, 1, 0]
blkdyn.SetIMatByDirection(1e9, 1e9, 30, 1e6, 1e5, normal, 1e-3)
```

<!--HJS_blkdyn_SetIMatByCylinder-->

### SetIMatByCylinder方法

#### 说明

如果接触面的面心落在两个同心圆柱面之内，则将该接触面设定为指定的材料参数。

#### 格式定义

blkdyn.SetIMatByCylinder(normalstiff, shearstiff, friction, cohesion, tension, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*x0*（`float`）：圆柱轴线某一端的x坐标（单位：m）。

*y0*（`float`）：圆柱轴线某一端的y坐标（单位：m）。

*z0*（`float`）：圆柱轴线某一端的z坐标（单位：m）。

*x1*（`float`）：圆柱轴线另一端的x坐标（单位：m）。

*y1*（`float`）：圆柱轴线另一端的y坐标（单位：m）。

*z1*（`float`）：圆柱轴线另一端的z坐标（单位：m）。

*fRad1*（`float`）：空心圆柱的内径（单位：m）

*fRad2*（`float`）：空心圆柱的外径（单位：m）

#### 备注

#### 范例

```python
blkdyn.SetIMatByCylinder(1e9, 1e9, 30, 1e6, 1e5, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0,0.1, 0.5)
```

<!--HJS_blkdyn_SetIMatByCoordAndDirection-->

### SetIMatByCoordAndDirection方法

#### 说明

若某接触面的面心位于坐标控制范围内，且该面的法向满足设定的法向，则将该接触面设定为指定的材料参数。

#### 格式定义

blkdyn.SetIMatByCoordAndDirection(normalstiff, shearstiff, friction, cohesion, tension, x0, x1, y0, y1, z0, z1, fArrayNormal)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：单位法向。

#### 备注

当接触面的法向与输入的法向之点积的绝对值大于0.999时，默认接触面法向与输入法向一致。

#### 范例

```python
normal = [0, 1, 0]
blkdyn.SetIMatByCoordAndDirection(1e9, 1e9, 30, 1e6, 1e5, -10, 10, -10, 10, -10, 10, normal)
```

<!--HJS_blkdyn_SetIMatByCoordAndPlane-->

### SetIMatByCoordAndPlane方法

#### 说明

当某接触面的面心位于坐标范围内，且该面心位于某平面内时，则将该接触面赋予指定的材料参数。

#### 格式定义

blkdyn.SetIMatByCoordAndPlane(normalstiff, shearstiff, friction, cohesion, tension, x0, x1, y0, y1, z0, z1, fArrayOrigin, fArrayNormal, fTolerance)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

*fArrayOrigin*（`list[float, float, float]`，长度固定为3）：平面一点的坐标（单位：m）。

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：平面法向3个分量。

*fTolerance*（`float`）：容差（m）。

#### 备注

#### 范例

```python
origin = [1, 1, 1]
normal = [0, 1, 0]
blkdyn.SetIMatByCoordAndPlane(1e9, 1e9, 30, 1e6, 1e5, -10, 10, -10, 10, -10, 10, origin, normal,14)
```

<!--HJS_blkdyn_SetIMatByGroupAndPlane-->

### SetIMatByGroupAndPlane方法

#### 说明

当某接触面的面心位于某平面内，且该接触面的母块体属于设定组号时，将该接触面赋予指定的材料参数。

#### 格式定义

blkdyn.SetIMatByGroupAndPlane(normalstiff, shearstiff, friction, cohesion, tension, fArrayOrigin, fArrayNormal, fTolerance, iGroup)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*fArrayOrigin*（`list[float, float, float]`，长度固定为3）：平面一点的坐标（单位：m）。

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：平面法向3个分量。

*fTolerance*（`float`）：容差（m）。

*iGroup*（`int`）：组号。

#### 备注

#### 范例

```python
origin = [1, 1, 1]
normal = [2, 2, 2]
blkdyn.SetIMatByGroupAndPlane(1e9, 1e9, 30, 1e6, 1e5, origin, normal, 0.001, 9)
```

<!--HJS_blkdyn_SetIMatByLine-->

### SetIMatByLine方法

#### 说明

当某接触面的面心位于指定的线段内时，将该接触面赋予指定的材料参数（该函数仅适用于二维）。

#### 格式定义

blkdyn.SetIMatByLine(normalstiff, shearstiff, friction, cohesion, tension, x1, y1, z1, x2, y2, z2, fTolerance)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*x1*、*y1*、*z1*（`float`）：线段上一点的坐标（单位：m），逐个传入。

*x2*、*y2*、*z2*（`float`）：线段上另一点的坐标（单位：m），逐个传入。

*fTolerance*（`float`）：容差（单位：m）。

#### 备注

**Python 版（CDEM473）必须逐个传 6 个坐标标量，共 12 个参数**，真实签名为 `SetIMatByLine(normallstiff, shearstiff, friction, cohesion, tension, x1, y1, z1, x2, y2, z2, tol)`。按旧文档传两个三元列表会报 `TypeError`（2026-12-06 实验中 qwen 照旧文档写出过这个错）。同组的 `SetIMatByLineFit1/2` 参数形式以 `get_api` 返回的签名为准。

#### 范例

```python
blkdyn.SetIMatByLine(1e9, 1e9, 30, 1e6, 1e5, 0, 0, 0, 0, 1, 0, 1e-3)
```

<!--HJS_blkdyn_SetIMatByLineFit1-->

### SetIMatByLineFit1方法

#### 说明

如果输入的线段与某单元相交，则将该单元中与该线段的方向最接近的棱所在的接触面赋予指定的材料参数。（仅适用于二维）

#### 格式定义

blkdyn.SetIMatByLineFit1(normalstiff, shearstiff, friction, cohesion, tension, x1, y1, z1, x2, y2, z2)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*x1*、*y1*、*z1*（`float`）：直线上一点的坐标（单位：m），逐个传入。

*x2*、*y2*、*z2*（`float`）：直线上另一点的坐标（单位：m），逐个传入。

#### 备注

**Python 版（CDEM473）逐个传 6 个坐标标量，共 11 个参数**，不能传两个三元列表。

该函数可用于天然裂隙的形成，不必几何建模时画出裂隙，根据单元的边界寻找较为接近的边作为裂隙。执行该函数所选择的裂隙为一条完整的裂隙，但裂隙的走向与输入的线段存在一定的差异。

#### 范例

```python
blkdyn.SetIMatByLineFit1(1e9, 1e9, 30, 1e6, 1e5, 0, 0, 0, 0, 1, 0)
```

<!--HJS_blkdyn_SetIMatByLineFit2-->

### SetIMatByLineFit2方法

#### 说明

当某单元与输入的线段相交时，将该单元所有的接触面赋予指定的材料参数。（仅适用于二维）

#### 格式定义

blkdyn.SetIMatByLineFit2(normalstiff, shearstiff, friction, cohesion, tension, x1, y1, z1, x2, y2, z2)

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*x1*、*y1*、*z1*（`float`）：线段上一点的坐标（单位：m），逐个传入。

*x2*、*y2*、*z2*（`float`）：线段上另一点的坐标（单位：m），逐个传入。

#### 备注

**Python 版（CDEM473）逐个传 6 个坐标标量，共 11 个参数**，不能传两个三元列表（题库参考脚本 T09 按逐个标量写法实测跑通）。

该函数与blkdyn.SetIMatByLineFit1的用法一致，只是产生的裂缝不太连续，存在多条现象，但适应范围较blkdyn.SetIMatByLineFit1广，且赋予材料参数的弹簧位置与线段位置基本一致。

#### 范例

```python
# 线段两端点 (0,0,0)、(0,1,0)，坐标逐个传入
blkdyn.SetIMatByLineFit2(1e9, 1e9, 30, 1e6, 1e5, 0, 0, 0, 0, 1, 0)
```

<!--HJS_blkdyn_SetBoundIMat-->

### SetBoundIMat方法

#### 说明

当接触面为自由面（无目标接触）时，设置接触参数。

#### 格式定义

包含3种使用形式。

blkdyn.SetBoundIMat(normalstiff, shearstiff, friction)

所有自由接触面设置参数。

blkdyn.SetBoundIMat(normalstiff, shearstiff, friction, iGroup)

组号为iGroup的自由接触面设置参数。

blkdyn.SetBoundIMat(normalstiff, shearstiff, friction, iGroup, jGroup)

组号位于iGroup及jGroup之间的自由接触面设置参数。

#### 参数

*normalstiff*（`float`）：单位面积上的法向刚度（单位：Pa/m）

*shearstiff*（`float`）：单位面积上的切向刚度（单位：Pa/m）

*friction*（`float`）：材料的摩擦角（单位：度）

*iGroup*（`int`）：组号i的值。

*jGroup*（`int`）：组号j的值。

#### 备注

（1）包含3种使用形式。不包含组号参数，所有自由接触面设置参数；包含一个组号iGroup，若自由接触面的母块体组号为iGroup时，设置接触参数；包含两个组号参数iGroup、jGroup，如自由接触面的组号值位于下限及上限之间，设置接触参数。

（2）自由接触面的抗拉强度及粘聚力自动设置为0。

#### 范例

```python
# 所有自由接触面设置参数
blkdyn.SetBoundIMat(1e11, 1e11, 15)
# 组号为1的自由接触面设置参数
blkdyn.SetBoundIMat(1e11, 1e11, 15, 1)
# 组号在3-6之间的自由接触面设置参数
blkdyn.SetBoundIMat(1e11, 1e11, 15, 3, 6)
```

<!--HJS_blkdyn_SetIFracEnergyByGroupInterface-->

### SetIFracEnergyByGroupInterface方法

#### 说明

根据接触面两侧的单元组号设置接触面的断裂能参数。

#### 格式定义

blkdyn.SetIFracEnergyByGroupInterface(fTenF, fSheF, iGroup1, iGroup2)

#### 参数

*fTenF*（`float`）：拉伸断裂能（Pa.m）

*fSheF*（`float`）：剪切断裂能（Pa.m）

*iGroup1*（`int`）：其中一个块体的组号。

*iGroup2*（`int`）：其中另一个块体的组号。

#### 备注

对有接触对的弹簧才起作用。如果*iGroup1*及*iGroup2*均为0，表示接触对两侧块体相同组号时赋值，如果*iGroup1*及*iGroup2*均为-1，表示接触对两侧块体不同组号时赋值。

#### 范例

```python
# 将组3与组4的交界面的拉伸断裂能设定为100Pa.m，剪切断裂能设为1000Pa.m
blkdyn.SetIFracEnergyByGroupInterface(100,1000, 3, 4)
```

<!--HJS_blkdyn_SetIFracEnergyByCoord-->

### SetIFracEnergyByCoord方法

#### 说明

若某接触面的面心位于坐标范围内，则对该接触面赋予指定的断裂能参数。

#### 格式定义

blkdyn.SetIFracEnergyByCoord(fTenF, fSheF, x0, x1, y0, y1, z0, z1)

#### 参数

*fTenF*（`float`）：拉伸断裂能（Pa.m）

*fSheF*（`float`）：剪切断裂能（Pa.m）

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

#### 备注

#### 范例

```python
blkdyn.SetIFracEnergyByCoord(100, 2000, -10, 10, -10, 10, -10, 10)
```

<!--HJS_blkdyn_SetIFracEnergyByLine-->

### SetIFracEnergyByLine方法

#### 说明

如果接触面的面心位于某线段的范围内，则将该接触面的断裂能赋予指定的值。

#### 格式定义

blkdyn.SetIFracEnergyByLine(fTenF, fSheF, fArrayCoord1, fArrayCoord2, fTolerance)

#### 参数

*fTenF*（`float`）：拉伸断裂能（Pa.m）

*fSheF*（`float`）：剪切断裂能（Pa.m）

*fArrayCoord1*（`list[float, float, float]`，长度固定为3）：直线上一点坐标（单位：m）。

*fArrayCoord2*（`list[float, float, float]`，长度固定为3）：直线上另一点坐标（单位：m）。

*fTolerance*（`float`）：容差（单位：m）。

#### 备注

#### 范例

```python
coord1 = [0, 0, 0]
coord2 = [0, 1, 0]
blkdyn.SetIFracEnergyByLine(100, 2000, coord1, coord2, 1e-3)
```

<!--HJS_blkdyn_SetIMatReductionByCoord-->

### SetIMatReductionByCoord方法

#### 说明

如果接触面弹簧的坐标位于指定范围内，则对该弹簧已有的参数进行折减。

#### 格式定义

blkdyn.SetIMatReductionByCoord(strProperty, fReduceValue, x0, x1, y0, y1, z0, z1)

#### 参数

*strProperty*（`str`，取值 `"kn"` / `"kt"` / `"friction"` / `"cohesion"` / `"tension"`）：可修改的节理性质包括*"kn"*，*"kt"*，*"friction"*，*"cohesion"*，*"tension"*等。

*fReduceValue*（`float`）：折减系数

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

#### 备注

（1）该函数必须在已经赋予接触面初始强度时方可进行，可模拟水及其他因素导致的接触面性质的改变。

（2）折减后的值=原始值×折减系数。

（3）内摩擦角按照正切值进行折减。

#### 范例

```python
# 对坐标控制范围内的接触面的抗拉强度进行折减
blkdyn.SetIMatReductionByCoord(‘tension’, 0.2, -10, 10, -10, 10, -10, 10)
```

<!--HJS_blkdyn_SetIMatReductionByGroupInterface-->

### SetIMatReductionByGroupInterface方法

#### 说明

如果接触面弹簧两侧的组号满足要求，则对该弹簧已有的参数进行折减。

#### 格式定义

blkdyn.SetIMatReductionByGroupInterface(strProperty, fReduceValue, iGroup, jGroup)

#### 参数

*strProperty*（`str`，取值 `"kn"` / `"kt"` / `"friction"` / `"cohesion"` / `"tension"`）：可修改的节理性质包括*"kn"*，*"kt"*，*"friction"*，*"cohesion"*，*"tension"*等。

*fReduceValue*（`float`）：折减系数。

*iGroup*（`int`）：两个组号中的第一个组号。

*jGroup*（`int`）：两个组号中的第二个组号。

#### 备注

（1）该函数必须在已经赋予接触面初始强度时方可进行，可模拟水及其他因素导致的接触面性质的改变。

（2）折减后的值=原始值×折减系数。

（3）内摩擦角按照正切值进行折减。

（4）如果两个组号均大于0（有效组号），则当接触面两侧的组号分别为*iGroup*及*jGroup*时执行参数折减。如果*iGroup*及*jGroup*均为0，表示接触对两侧块体相同组号时执行参数折减，如果*iGroup*及*jGroup*均为-1，表示接触对两侧块体不同组号时执行参数折减。如果一侧组号大于0（有效组号），另一侧为0，表示对该组号对应单元自由面部分的接触执行参数折减；如果一侧组号大于0（有效组号），另一侧为-1，表示对相应单元的非自由面接触执行参数折减。

#### 范例

```python
# 对组1与组2交界面的接触面的抗拉强度进行折减
blkdyn.SetIMatReductionByGroupInterface(‘tension’, 0.2, 1, 2)
```

<!--HJS_blkdyn_RandomizeIMat-->

### RandomizeIMat方法

#### 说明

根据随机比例下限及上限，将所有的接触面进行材料参数的随机（该函数执行前，必须设定基础材料参数）。

#### 格式定义

blkdyn.RandomizeIMat(strProperty, fValueLow, fValueUp)

#### 参数

*strProperty*（`str`，取值 `"kn"` / `"kt"` / `"friction"` / `"cohesion"` / `"tension"`）：可用于随机的接触面材料参数名称。可以是以下值：法向刚度"kn"、切向刚度"kt"、摩擦系数"friction"、粘聚力"cohesion"、抗拉强度"tension"。

*fValueLow*（`float`）：随机比例下限（无单位）。

*fValueUp*（`float`）：随机比例上限（无单位）。

#### 备注

（1）比例下限、上限的随机模式为均匀分布模式。

（2）最终随机值的取值范围为：基础值×比例下限~基础值×比例上限。

#### 范例

```python
# 对接触面的粘聚力进行随机，随机比例下限为0.1，上限为10
blkdyn.RandomizeIMat("cohesion", 0.1, 10)
```

<!--HJS_blkdyn_RandomizeIMatByCoord-->

### RandomizeIMatByCoord方法

#### 说明

根据随机比例下限及上限，将坐标范围内的接触面进行材料参数的随机（该函数执行前，必须设定基础材料参数）。

#### 格式定义

blkdyn.RandomizeIMatByCoord(strProperty, fValueLow, fValueUp, x0, x1, y0, y1, z0, z1)

#### 参数

*strProperty*（`str`，取值 `"kn"` / `"kt"` / `"friction"` / `"cohesion"` / `"tension"` / `"gft"` / `"gfs"`）：可用于随机的接触面材料参数名称。可以是以下值：法向刚度"kn"、切向刚度"kt"、摩擦系数"friction"、粘聚力"cohesion"、抗拉强度"tension"、拉伸断裂能"gft"、剪切断裂能"gfs"。

*fValueLow*（`float`）：随机比例下限（无单位）。

*fValueUp*（`float`）：随机比例上限（无单位）。

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

#### 备注

（1）比例下限、上限的随机模式为均匀分布模式。

（2）最终随机值的取值范围为：基础值×比例下限~基础值×比例上限。

#### 范例

```python
blkdyn.RandomizeIMatByCoord("cohesion", 0.1,10, -10, 10, -10, 10, -10, 10)
```

<!--HJS_blkdyn_AdvRandomizeIMatByGroupInterface-->

### AdvRandomizeIMatByGroupInterface方法

#### 说明

对组号交界面上的接触面材料参数进行高级随机设置。

#### 格式定义

blkdyn.AdvRandomizeIMatByGroupInterface(strProperty, strDistribution, fParam1, fParam2, iGroup1, iGroup2)

#### 参数

*strProperty*（`str`，取值 `"kn"` / `"kt"` / `"friction"` / `"cohesion"` / `"tension"` / `"gft"` / `"gfs"`）：可用于随机的接触面材料参数名称。可以是以下值：法向刚度"kn"、切向刚度"kt"、摩擦系数"friction"、粘聚力"cohesion"、抗拉强度"tension"、拉伸断裂能"gft"、剪切断裂能"gfs"。

*strDistribution*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"`）：随机分布的模式，可以是以下值：均匀分布"uniform"、正态分布"normal"、韦伯分布"weibull"。

*fParam1*（`float`）：随机函数的参数1。

*fParam2*（`float`）：随机函数的参数2。

*iGroup1*（`int`）：其中一个块体的组号。

*iGroup2*（`int`）：其中另一个块体的组号。

#### 备注

（1）随机分布模式为"uniform"时，*fParam1*及*fParam2*为随机值的下限及上限；

（2）随机分布模式为"normal"时，*fParam1*及*fParam2*为期望与标准差；正态分布时，如果产生的随机数小于0，强制等于0。

（3）如果分布模式为"weibull"，*fParam1*及*fParam2*分别表示威布尔分布的*k*及*λ*值。

（4）对有接触对的弹簧才起作用。如果*iGroup1*及*iGroup2*均为0，表示接触对两侧块体相同组号时赋值，如果*iGroup1*及*iGroup2*均为-1，表示接触对两侧块体不同组号时赋值。

#### 范例

```python
# 对组号1与组号2的交界面的粘聚力进行随机，随机模式为均匀分布，下限值为1MPa，上限值为2MPa
blkdyn.AdvRandomizeIMatByGroupInterface("cohesion", "uniform",1e6, 2e6, 1,2)
```

<!--HJS_blkdyn_AdvRandomizeIMatByCoord-->

### AdvRandomizeIMatByCoord方法

#### 说明

对坐标范围内的接触面的材料参数进行高级随机。

#### 格式定义

blkdyn.AdvRandomizeIMatByCoord(strProperty, strDistribution, fParam1, fParam2, x0, x1, y0, y1, z0, z1)

#### 参数

*strProperty*（`str`，取值 `"kn"` / `"kt"` / `"friction"` / `"cohesion"` / `"tension"` / `"gft"` / `"gfs"`）：可用于随机的接触面材料参数名称。可以是以下值：法向刚度"kn"、切向刚度"kt"、摩擦系数"friction"、粘聚力"cohesion"、抗拉强度"tension"、拉伸断裂能"gft"、剪切断裂能"gfs"。

*strDistribution*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"`）：随机分布的模式，可以是以下值：均匀分布"uniform"、正态分布"normal"、韦伯分布"weibull"。

*fParam1*（`float`）：随机函数的参数1。

*fParam2*（`float`）：随机函数的参数2。

*x0*（`float`）：选择范围的x坐标下限（单位：m）。

*x1*（`float`）：选择范围的x坐标上限（单位：m）。

*y0*（`float`）：选择范围的y坐标下限（单位：m）。

*y1*（`float`）：选择范围的y坐标上限（单位：m）。

*z0*（`float`）：选择范围的z坐标下限（单位：m）。

*z1*（`float`）：选择范围的z坐标上限（单位：m）。

#### 备注

（1）随机分布模式为"uniform"时，*fParam1*及*fParam2*为随机值的下限及上限；

（2）随机分布模式为"normal"时，*fParam1*及*fParam2*为期望与标准差；正态分布时，如果产生的随机数小于0，强制等于0。

（3）如果分布模式为"weibull"，*fParam1*及*fParam2*分别表示威布尔分布的*k*及*λ*值。

#### 范例

```python
blkdyn.AdvRandomizeIMatByCoord("cohesion", "uniform", 2e6, 4e6,-10, 10, -10, 10, -10, 10)
```

<!--HJS_blkdyn_SetIStiffByElem-->

### SetIStiffByElem方法

#### 说明

接触面的法向及切向刚度从单元刚度中继承。

#### 格式定义

包含2种输入方式（Python 版 CDEM473 没有无参写法，`blkdyn.SetIStiffByElem()` 会报 `TypeError`；要 1 倍单元刚度就写 `SetIStiffByElem(1.0)`）

（1）所有接触弹簧都设定，刚度为单元刚度乘系数 fCoeff；

blkdyn.SetIStiffByElem(fCoeff)

（2）只在指定组号之间设定；

blkdyn.SetIStiffByElem(fCoeff, iGroup, jGroup)

#### 参数

*fCoeff*（`float`）：接触面刚度的系数（一般可取1-100）。

*iGroup*（`int`）：接触面两侧组号中的一个组号。

*jGroup*（`int`）：接触面两侧组号中的另一个组号。

#### 备注

工程人员常用接口函数

当输入两个组号（*iGroup*, *jGroup*）时，如果两个组号均大于0（有效组号），则当接触面两侧的组号分别为iGroup及jGroup时执行继承操作。如果*iGroup*及*jGroup*均为0，表示接触对两侧块体相同组号时执行继承操作，如果*iGroup*及*jGroup*均为-1，表示接触对两侧块体不同组号时执行继承操作。如果一侧组号大于0（有效组号），另一侧为0，表示对该组号对应单元自由面部分的接触执行继承操作；如果一侧组号大于0（有效组号），另一侧为-1，表示对相应单元的非自由面执行继承操作。

#### 范例

```python
blkdyn.SetIStiffByElem(1.0)
blkdyn.SetIStiffByElem(10.0)
blkdyn.SetIStiffByElem(100.0, 1,2)
```

<!--HJS_blkdyn_SetIStrengthByElem-->

### SetIStrengthByElem方法

#### 说明

接触面的粘聚力、内摩擦角及抗拉强度从对应的单元中继承。

#### 格式定义

包含3种输入方式

（1）接触面强度是单元的1倍，所有接触弹簧都设定；

blkdyn.SetIStrengthByElem()

（2）接触面强度可以动态调整，所有接触弹簧都设定；

blkdyn.SetIStrengthByElem(fCoeff)

（3）接触面强度可以动态调整，指定组号之间进行设定；

blkdyn.SetIStrengthByElem(fCoeff, iGroup, jGroup)

#### 参数

*fCoeff*（`float`）：接触面强度的系数。

*iGroup*（`int`）：接触面两侧组号中的一个组号。

*jGroup*（`int`）：接触面两侧组号中的另一个组号。

#### 备注

工程人员常用接口函数

（1）当输入两个组号（*iGroup*, *jGroup*）时，如果两个组号均大于0（有效组号），则当接触面两侧的组号分别为iGroup及jGroup时执行继承操作。如果*iGroup*及*jGroup*均为0，表示接触对两侧块体相同组号时执行继承操作，如果*iGroup*及*jGroup*均为-1，表示接触对两侧块体不同组号时执行继承操作。如果一侧组号大于0（有效组号），另一侧为0，表示对该组号对应单元自由面部分的接触执行继承操作；如果一侧组号大于0（有效组号），另一侧为-1，表示对相应单元的非自由面执行继承操作。

（2）当界面弹簧存在目标面时，本界面弹簧的参数取弹簧母块体及弹簧接触块体参数中的小值；当界面弹簧不存在目标面时，取界面弹簧母块体参数。

#### 范例

```python
blkdyn.SetIStrengthByElem()
blkdyn.SetIStrengthByElem(0.5)
blkdyn.SetIStrengthByElem(0.1, 1, 2)
```

<!--HJS_blkdyn_SetISsdmMatByGroupInterface-->

### SetISsdmMatByGroupInterface方法

#### 说明

对组号交界面上的接触面进行应变强度分布模型材料参数的设置。

#### 格式定义

blkdyn.SetISsdmMatByGroupInterface(DistriModel, SpLength, MaxTenStrain, MinTenStrain, MaxSheStrain, MinSheStrain, Weibull_m, Weibull_n, iGroup1, iGroup2)

#### 参数

*DistriModel*（`int`）：分布模型编号。**必须传整数，不能传字符串**。`1` 表示均匀分布（uniform），`2` 表示韦伯分布（weibull）。传字符串（如 `"uniform"`）会抛出 `TypeError`。

*SpLength*（`float`）：半弹簧长度（单位：m）。

*MaxTenStrain*（`float`）：最大拉应变。

*MinTenStrain*（`float`）：最小拉应变。

*MaxSheStrain*（`float`）：最大剪应变。

*MinSheStrain*（`float`）：最小剪应变。

*Weibull_m*（`float`）：韦伯分布m值（形状参数）。当 *DistriModel* 为 `1`（均匀分布）时，该参数不起作用，可以是任何值。

*Weibull_n*（`float`）：韦伯分布n值（比例系数）。当 *DistriModel* 为 `1`（均匀分布）时，该参数不起作用，可以是任何值。

*iGroup1*（`int`）：其中一个块体的组号。

*iGroup2*（`int`）：其中另一个块体的组号。

#### 备注

（1）设置应变强度分布模型的参数时，在导入网格前，必须通过dyna.Set函数设置"Config_JSSDM"为1，包含应变强度分布模型的计算功能，开辟相应的内存；该参数在接触面模型为"SSDM"（模型序号为5）时起作用。

（2）该函数对有接触对的弹簧才起作用。如果*iGroup1*及*iGroup2*均为0，表示接触对两侧块体相同组号时赋值，如果*iGroup1*及*iGroup2*均为-1，表示接触对两侧块体不同组号时赋值。

2026-08-28 实测：传 `DistriModel="uniform"` 会抛出 `TypeError`，必须传 `DistriModel=1`。

#### 范例

```python
# 对组2与组3的交界面设置应变强度分布模型的材料参数（均匀分布）
blkdyn.SetISsdmMatByGroupInterface(1, 1e-3, 1e-2, 0.0, 5e-2, 0.0, 0.1, 10, 2, 3)
```

<!--HJS_blkdyn_SetISsdmMatByCoord-->

### SetISsdmMatByCoord方法

#### 说明

对坐标范围内的接触面进行应变强度分布模型材料参数设置。

#### 格式定义

blkdyn.SetISsdmMatByCoord(DistriModel, SpLength, MaxTenStrain, MinTenStrain, MaxSheStrain, MinSheStrain, Weibull_m, Weibull_n, x, y, z)

#### 参数

*DistriModel*（`int`）：分布模型编号。**必须传整数，不能传字符串**。`1` 表示均匀分布（uniform），`2` 表示韦伯分布（weibull）。传字符串（如 `"uniform"`）会抛出 `TypeError`。

*SpLength*（`float`）：半弹簧长度（单位：m）。

*MaxTenStrain*（`float`）：最大拉应变。

*MinTenStrain*（`float`）：最小拉应变。

*MaxSheStrain*（`float`）：最大剪应变。

*MinSheStrain*（`float`）：最小剪应变。

*Weibull_m*（`float`）：韦伯分布m值（形状参数）。当 *DistriModel* 为 `1`（均匀分布）时，该参数不起作用，可以是任何值。

*Weibull_n*（`float`）：韦伯分布n值（比例系数）。当 *DistriModel* 为 `1`（均匀分布）时，该参数不起作用，可以是任何值。

*x*（`list[float, float]`，长度固定为2）：X方向坐标范围 `[下限, 上限]`（单位：m）。**必须传包含2个浮点数的列表，不能拆成2个独立参数**。

*y*（`list[float, float]`，长度固定为2）：Y方向坐标范围 `[下限, 上限]`（单位：m）。**必须传包含2个浮点数的列表，不能拆成2个独立参数**。

*z*（`list[float, float]`，长度固定为2）：Z方向坐标范围 `[下限, 上限]`（单位：m）。**必须传包含2个浮点数的列表，不能拆成2个独立参数**。

#### 备注

（1）设置应变强度分布模型的参数时，在导入网格前，必须通过dyna.Set函数设置"Config_JSSDM"为1，包含应变强度分布模型的计算功能，开辟相应的内存；该参数在接触面模型为"SSDM"（模型序号为5）时起作用。

2026-08-28 实测：传 `DistriModel="uniform"` 会抛出 `TypeError`，必须传 `DistriModel=1`；`x, y, z` 必须传列表形式如 `[-1, 1]`，不能传6个独立浮点数。

#### 范例

```python
blkdyn.SetISsdmMatByCoord(1, 1e-3, 1e-2, 0.0, 5e-2, 0.0, 0.1, 10, [-10, 10], [-10, 10], [-10, 10])
```

<!--HJS_blkdyn_SetIHydroSupportMat-->

### SetIHydroSupportMat方法

#### 说明

设置液压支柱的全局材料参数。

#### 格式定义

blkdyn.SetIHydroSupportMat(iNumber, mfK0, mfG0, mfK1, mfK2, mfP1, mfP2, mfP3, mfPreP)

#### 参数

*iNumber*（`int`）：全局材料序号（从1开始）

*mfK0*（`float`）：初撑力以前的单位面积法向刚度（单位：Pa/m）

*mfG0*（`float`）：全局切向刚度（单位：Pa/m）

*mfK1*（`float`）：初撑力到额定力间的单位面积法向刚度（单位：Pa/m）

*mfK2*（`float`）：额定力到极限力间的单位面积法向刚度（单位：Pa/m）

*mfP1*（`float`）：支架初撑力（单位：Pa）

*mfP2*（`float`）：支架额定工作阻力（单位：Pa）

*mfP3*（`float`）：安全阀开启阻力（单位：Pa）

*mfPreP*（`float`）：初始预应力，可用于支架初始抬升（单位：Pa）

#### 备注

液压支柱材料参数必须在接触面本构模型为"HydroSupport"时（模型序号20）才起作用。

#### 范例

```python
blkdyn.SetIHydroSupportMat(1, 2e11, 2e11, 2.8e8, 5.0e8, 3.3e7, 5.0e7, 6.0e7, 0.0)
```

<!--HJS_blkdyn_BindIHydroSupportMatByGroupInterface-->

### BindIHydroSupportMatByGroupInterface方法

#### 说明

将两个组号交界面对应的接触面与全局液压支柱的材料进行关联。

#### 格式定义

blkdyn.BindIHydroSupportMatByGroupInterface(iPropNumber, iGroup1, iGroup2)

#### 参数

*iPropNumber*（`int`）：液压支柱模型材料序号（从1开始）。

*iGroup1*（`int`）：选择一组的组号。

*iGroup2*（`int`）：选择另一组的组号。

#### 备注

该函数对有接触对的弹簧才起作用。如果*iGroup1*及*iGroup2*均为0，表示接触对两侧块体相同组号时赋值，如果*iGroup1*及*iGroup2*均为-1，表示接触对两侧块体不同组号时赋值。

#### 范例

```python
# 将组2与组3的交接面的液压支柱参数关联到全局材料库中的1号材料参数。
blkdyn.BindIHydroSupportMatByGroupInterface(1, 2, 3)
```

<!--HJS_blkdyn_BindIHydroSupportMatByLine-->

### BindIHydroSupportMatByLine方法

#### 说明

对线段范围内的接触弹簧设置液压支柱材料号（该函数仅适用于二维）。

#### 格式定义

blkdyn.BindIHydroSupportMatByLine(iPropNumber, fArrayCoord1, fArrayCoord2, fTolerance)

#### 参数

*iPropNumber*（`int`）：液压支柱模型材料序号（从1开始）。

*fArrayCoord1*（`list[float, float, float]`，长度固定为3）：线段上一点坐标（单位：m）。

*fArrayCoord2*（`list[float, float, float]`，长度固定为3）：线段上另一点坐标（单位：m）。

*fTolerance*（`float`）：容差（单位：m）。

#### 备注

#### 范例

```python
# 指定线段上的第一个端点
coord1 = [0, 0, 0]
# 指定线段上的第二个端点
coord2 = [0, 0, 0]
# 将线段上的接触面的液压支架材料号设定为全局材料库中的第5号材料。
blkdyn.BindIHydroSupportMatByLine(5, coord1, coord2, 1e-5)
```

<!--HJS_blkdyn_BindUbiJointMatByCircle-->

### BindUbiJointMatByCircle方法

#### 说明

按圆形区域绑定Ubiquitous节理材料。

#### 格式定义

blkdyn.BindUbiJointMatByCircle(no, fCenter, fRad, fTol)

#### 参数

*no*（`int`）：Ubiquitous节理材料序号，从1开始。

*fCenter*（`list[float, float, float]`，长度固定为3）：圆心坐标（单位：m）。**必须传包含3个浮点数的列表，不能拆成3个独立参数**。

*fRad*（`float`）：圆形区域半径（单位：m）。

*fTol*（`float`）：容差（单位：m）。

#### 备注

2026-08-28 实测：调用 `blkdyn.BindUbiJointMatByCircle(1, [0.5,0.5,0.5], 0.2, 0.01)` 返回 `0`，调用成功。

#### 范例

```python
blkdyn.BindUbiJointMatByCircle(1, [0.5, 0.5, 0.5], 0.2, 0.01)
```

<!--HJS_blkdyn_BindUbiJointMatByLine-->

### BindUbiJointMatByLine方法

#### 说明

按线段绑定Ubiquitous节理材料。

#### 格式定义

blkdyn.BindUbiJointMatByLine(no, fCoord1, fCoord2, fTol)

#### 参数

*no*（`int`）：Ubiquitous节理材料序号，从1开始。

*fCoord1*（`list[float, float, float]`，长度固定为3）：线段起点坐标（单位：m）。**必须传包含3个浮点数的列表，不能拆成3个独立参数**。

*fCoord2*（`list[float, float, float]`，长度固定为3）：线段终点坐标（单位：m）。**必须传包含3个浮点数的列表，不能拆成3个独立参数**。

*fTol*（`float`）：容差（单位：m）。

#### 备注

2026-08-28 实测：调用 `blkdyn.BindUbiJointMatByLine(1, [0,0,0], [1,1,1], 0.01)` 返回 `0`，调用成功。

#### 范例

```python
blkdyn.BindUbiJointMatByLine(1, [0, 0, 0], [1, 1, 1], 0.01)
```

