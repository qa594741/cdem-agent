<!--HJS_bar_interfacefun-->

## 杆件单元接口函数

杆件对象（bar）为用户提供了杆件到创建及导入、杆件模型设置、杆件材料参数施加、杆件边界条件施加、杆件变量的获取及设置等多类接口函数，具体见表4.4。

<center>表4.4 杆件接口函数列表</center>

<table>
    <tr>
        <th>序号</th><th>方法</th></th><th>说明</th>
    </tr >
        <td>0</td><td>GetMesh</td><td>从Genvi平台获取网格并加载到杆件求解器。</td>
    </tr>
    </tr >
        <td>1</td><td>Import</td><td>从外部文件导入杆件网格。</td>
    </tr>
        <td>2</td><td>CreateByCoord</td><td>通过两点坐标创建单一的杆件。</td>
    </tr>
        <td>3</td><td>CreateByDir</td><td>通过原点、方向及长度创建单一的杆件。。</td>
    </tr>
        <td>4</td><td>SetGroupByID</td><td>	杆件的分组。</td>
    </tr>
        <td>5</td><td>SetTypeByGroup</td><td>	杆件类型（锚杆、锚索、桩等）设置。</td>
    </tr>
        <td>6</td><td>SetModelByID</td><td rowspan="2">	设定杆件的模型。</td>
    </tr>
        <td>7</td><td>SetModelByGroup</td>
    </tr>
        <td>8</td><td>SetPropByID</td><td rowspan="4">设置杆件的材料参数。</td>
    </tr>
        <td>9</td><td>SetPropByGroup</td>
    </tr>
        <td>10</td><td>SetPropByCoord</td>
    </tr>
        <td>11</td><td>SetLengthAndWidthByID</td>
    </tr>
        <td>12</td><td>FixVelByCoord</td><td rowspan="3">约束杆件某些节点的平动或转动速度。</td>
    </tr>
        <td>13</td><td>FixVelByID</td>
    </tr>
        <td>14</td><td>FixRotateVelByID</td>
    </tr>
        <td>15</td><td>ApplyForceByCoord</td><td rowspan="3">对杆件的某些节点施加全局坐标系下的力或力矩。</td>
    </tr>
        <td>16</td><td>ApplyForceByID</td>
    </tr>
        <td>17</td><td>ApplyMomentByID</td>
    </tr>
        <td>18</td><td>ApplyGravity</td><td>对所有杆件施加重力。</td>
    </tr>
        <td>19</td><td>ApplyPreTenForce</td><td>对杆件某些节点施加预应力。</td>
    </tr>
        <td>20</td><td>BindLandauSource</td><td>对某些杆件关联朗道爆源模型的材料号。</td>
    </tr>
        <td>21</td><td>GetBarInfo</td><td>获取每根杆件的信息。</td>
    </tr>
        <td>22</td><td>GetSegValue</td><td>获取杆件中某个单元的信息。</td>
    </tr>
        <td>23</td><td>GetNodeValue</td><td>获取杆件中某个节点的信息。</td>
    </tr>
        <td>24</td><td>SetBarInfo</td><td>设置整根杆件的信息。</td>
    </tr>
        <td>25</td><td>SetSegValue</td><td>设置杆件中某单元信息。</td>
    </tr>
        <td>26</td><td>SetNodeValue</td><td>设置杆件中某节点信息。</td>
    </tr>
        <td>27</td><td>Solver</td><td>杆件核心求解器，每一迭代步使用。</td>
    </tr>
</table>


若希望进行杆件计算，导入或创建杆件单元，设置相关参数及边界条件后，可通过dyna.Set(<>)设置"If_Cal_Bar"开启杆件计算，通过设置"BlastPAttenRatio"设定杆件爆源模型"BlastHole1"和"RadialUncoupling_BlastHole1"的压力衰减指数。

<!--HJS_bar_GetMesh-->

### GetMesh方法

#### 说明

从Genvi平台获取网格并加载到杆件求解器。

#### 格式定义

bar.GetMesh(mesh, strBarType)

#### 参数

*mesh*：网格对象（由平台 imesh 模块导入所得）。

*strBarType*（`str`，取值 `"blot"` / `"cable"` / `"pile"` / `"net"` / `"BlastHole1"` / `"BlastHole2"` 之一）：杆件单元类型，大小写均可。注意必须传此参数，不可省略。实测 `"bolt"` 会报 `BarType 错误`。

#### 备注

实测对某些纯数值字段（如 `"Model"`）传入 `(iBar, strValueName, fValue, iFlag)` 也可能返回 `0`，但这不表示顺序正确；对 `"FirstCoord"` 等分量字段，反转顺序会直接失败。因此仍应严格按真实签名使用 `(iBar, strValueName, iFlag, fValue)`。

#### 范例

```python
# 利用平台的imesh模块导入ansys网格
msh1 = imesh.importAnsys("bar.dat")
# 将平台的网格加载到bar核心求解器
bar.GetMesh(msh1, "blot")
# 带杆件单元类型的导入
bar.GetMesh(msh1, "pile")
```

<!--HJS_bar_Import-->

### Import方法

#### 说明

从外部文件导入杆件模型。

#### 格式定义

bar.Import(strFileType, strBarType, strFilename)

#### 参数

*strFileType*（`str`，取值 `"patran"` / `"ansys"` / `"GiD"` / `"Midas"` / `"Genvi"` 之一）：网格导入类型，大小写均可。

*strBarType*（`str`，取值 `"blot"` / `"cable"` / `"pile"` / `"net"` / `"BlastHole1"` / `"BlastHole2"` 之一）：杆件单元类型，大小写均可。实测 `"bolt"` / `"post"` / `"beam"` 会报 `BarType 错误`。

*strFilename*（`str`）：文件路径及文件名。

#### 备注

炮孔类型1（"BlastHole1"或"RadialUncoupling_BlastHole1"）时，杆件可任意插入实体单元内部，炮孔传递给实体单元应力，实体单元传递给炮孔体应变；炮孔类型2（"BlastHole2"）时，杆件单元与实体单元的边必需重合，杆件传递给实体单元的边界法向力，实体单元传递给杆件单元平均位移（用于计算半径的改变）。

从外部文件导入杆件单元时，每根杆件仅包含1个Segment（一个单元）。

#### 范例

```python
# 从GiD导入文件名为test.msh的杆件文件，并设定杆件类型为blot
bar.Import("GiD", "blot", "c:/test.dat")
```

<!--HJS_bar_CreateByCoord-->

### CreateByCoord方法

#### 说明

通过杆件起始点和终止点的坐标创建杆件。

#### 格式定义

包含2种输入模式。

bar.CreateByCoord(strBarType, fArrayCoord1, fArrayCoord2, iSeg)

bar.CreateByCoord(strBarType, x0, y0, z0, x1, y1, z1, iSeg)

#### 参数

*strBarType*（`str`，取值 `"bolt"` / `"blot"` / `"cable"` / `"pile"` / `"BlastHole1"` / `"BlastHole2"` 之一）：杆件单元类型。实测 `"post"` / `"beam"` / `"net"` 返回 `-1`，不建议使用。

*fArrayCoord1*、*fArrayCoord2*（均为 `list[float, float, float]`，长度固定为3）：起点及终点坐标（单位：m）。用第一种格式时这两个位置必须传 list；第二种格式是逐个传 6 个坐标标量，两种都是真实签名支持的写法，不要混用。

*x0*、*y0*、*z0*（`float`）：起点的x、y、z坐标（单位：m）。

*x1*、*y1*、*z1*（`float`）：终点的x、y、z坐标（单位：m）。

*iSeg*（`int`）：杆件的分段数（即单元数），大于等于1。

#### 备注

炮孔类型1（"BlastHole1"或"RadialUncoupling_BlastHole1"）时，杆件可任意插入实体单元内部，炮孔传递给实体单元应力，实体单元传递给炮孔体应变；炮孔类型2（"BlastHole2"）时，杆件单元与实体单元的边必需重合，杆件传递给实体单元的边界法向力，实体单元传递给杆件单元平均位移（用于计算半径的改变）。

#### 范例

```python
# 创建包含20个单元的杆件
coord1 = [0, 0, 0]
coord2 = [0, 1, 0]
bar.CreateByCoord("pile", coord1, coord2, 20)
bar.CreateByCoord("pile", 5,5,5, 10,10,1, 20)
```

<!--HJS_bar_CreateByDir-->

### CreateByDir方法

#### 说明

根据杆件的起始点、方位角及长度等几何信息创建杆件。

#### 格式定义

bar.CreateByDir(strBarType, fArrayOrigin, fArrayNormal, fLength, iSeg)

#### 参数

*strBarType*（`str`，取值 `"bolt"` / `"blot"` / `"cable"` / `"pile"` / `"BlastHole1"` / `"BlastHole2"` 之一）：杆件单元类型。实测 `"post"` / `"beam"` / `"net"` 返回 `-1`，不建议使用。

*fArrayOrigin*（`list[float, float, float]`，长度固定为3）：原点坐标（单位：m）。注意必须传 list，不可逐个传入。

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：单位法向向量。注意必须传 list，不可逐个传入。

*fLength*（`float`）：选择范围的z坐标上限（先前文档写的是：选择范围的z坐标上限）。

> 待确认：此说明疑似复制粘贴自其他函数（`fLength` 从参数名和函数语义上应表示"杆件长度"，与"z坐标上限"不符），但本轮任务只做格式整理、不改内容判断，原文物理含义保留待后续核实。

*iSeg*（`int`）：杆件的分段数（即单元数），大于等于1。

#### 备注

炮孔类型1（"BlastHole1"或"RadialUncoupling_BlastHole1"）时，杆件可任意插入实体单元内部，炮孔传递给实体单元应力，实体单元传递给炮孔体应变；炮孔类型2（"BlastHole2"）时，杆件单元与实体单元的边必需重合，杆件传递给实体单元的边界法向力，实体单元传递给杆件单元平均位移（用于计算半径的改变）。

#### 范例

```python
origin = [0, 0, 0]
normal = [0, 1, 0]
bar.CreateByDir("pile", origin, normal, 4, 50)
```

<!--HJS_bar_SetGroupByID-->

### SetGroupByID方法

#### 说明

根据杆件的ID号指定杆件单元的组号。

#### 格式定义

bar.SetGroupByID(iGrp, iIDL, iIDU)

#### 参数

*iGrp*（`int`）：整根杆件的组号。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限。

#### 备注

实测传入 `(iBar, strValueName, fValue, iFlag)` 也可能返回 `0`，但这是因为 `iFlag` 与 `fValue` 都是数值参数、在某些取值下会被同时接受；为避免语义混淆，仍应按真实签名使用 `(iBar, strValueName, iFlag, fValue)`。

#### 范例

```python
bar.SetGroupByID(5, 1, 10)
```

<!--HJS_bar_SetTypeByGroup-->

### SetTypeByGroup方法

#### 说明

根据组号设置杆件的类型。

#### 格式定义

bar.SetTypeByGroup(sType, iGroupL, iGroupU)

#### 参数

*sType*（`int`）：杆件类型编号。

*iGroupL*、*iGroupU*（`int`）：杆件组号的下限及上限。

#### 备注

#### 范例

```python
bar.SetTypeByGroup(1, 1, 1)
```

<!--HJS_bar_SetModelByID-->

### SetModelByID方法

#### 说明

根据杆件的ID号指定杆件单元的计算模型。

#### 格式定义

bar.SetModelByID(ModelType, iIDL, iIDU)

#### 参数

*ModelType*（`str`，取值 `"none"` / `"linear"` / `"failure"` 之一）：杆件的计算模型，分别表示空模型（开挖模型）、线弹性模型、破坏模型（杆件自身及杆件与围岩的接触面可发生破坏）。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限。

#### 备注

#### 范例

```python
bar.SetModelByID("none", 1, 10)
```

<!--HJS_bar_SetModelByGroup-->

### SetModelByGroup方法

#### 说明

根据杆件的组号指定杆件单元的计算模型。

#### 格式定义

bar.SetModelByGroup(ModelType, groupL, groupU)

#### 参数

*ModelType*（`str`，取值 `"none"` / `"linear"` / `"failure"` 之一）：杆件的计算模型，分别表示空模型（开挖模型）、线弹性模型、破坏模型（杆件自身及杆件与围岩的接触面可发生破坏）。

*groupL*、*groupU*（`int`）：杆件组号的下限及上限。

#### 备注

#### 范例

```python
# 对组号1到10的杆件设置为空模型
bar.SetModelByGroup("none", 1, 10)
```

<!--HJS_bar_SetPropByID-->

### SetPropByID方法

#### 说明

通过杆件ID号及杆件单元的ID号设置杆件单元的材料参数。

#### 格式定义

包含2种输入模式。

bar.SetPropByID(fArrayValue, iIDRange, iSegRange)

bar.SetPropByID(fDiameter, fDensity, fYoung, fPoisson, fTension, fCompression, fGroutCohesion, fGroutFriction, fStiffness, fLocalDamp, fStiffnessDamp, iIDL, iIDU, iSegL, iSegU)

#### 参数

*fArrayValue*（`list[float, ...]`，长度固定为11）：杆件的材料参数，共包含11个分量。分别为杆件直径（单位：m，用于计算截面积）、杆件密度（单位：kg/m<sup>3</sup>）、杆件弹性模量（单位：Pa）、杆件泊松比、杆件抗拉强度（单位：Pa）、杆件抗压强度（单位：Pa）、杆件与围岩间浆液的粘聚力（单位：Pa）、杆件与围岩将浆液的内摩擦角（单位：度）、浆锚之间的刚度（单位：Pa/m）、杆件的局部阻尼系数、杆件的刚度阻尼系数。注意必须传 list，不可逐个传入。

*iIDRange*（`list[int, int]`，长度固定为2，形式 `[下限, 上限]`）：杆件 ID 号范围，从1开始。注意必须传 list，不可拆成两个独立参数。

*iSegRange*（`list[int, int]`，长度固定为2，形式 `[下限, 上限]`）：杆件中单元号范围，从1开始。注意必须传 list，不可拆成两个独立参数。

*fDiameter*、*fDensity*、*fYoung*、*fPoisson*、*fTension*、*fCompression*、*fGroutCohesion*、*fGroutFriction*、*fStiffness*、*fLocalDamp*、*fStiffnessDamp*（均为`float`）：对应上述 11 个材料参数的逐项输入写法。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限，从1开始。

*iSegL*、*iSegU*（`int`）：杆件中单元号的下限及上限，从1开始。

#### 备注

当杆件类型为

#### 范例

```python
vars = [1e-2, 2000, 1.0e10, 0.3, 235e6, 235e6, 3e6, 35, 1e9, 0.8, 0]
bar.SetPropByID(vars, [1, 2], [1, 100])
bar.SetPropByID(1e-2, 2000, 1.0e10, 0.3, 235e6, 235e6, 3e6, 35, 1e9, 0.8, 0, 1, 2, 1, 100)
```

<!--HJS_bar_SetPropByGroup-->

### SetPropByGroup方法

#### 说明

通过杆件组号设置杆件单元的材料参数。

#### 格式定义

包含2种输入模式。

bar.SetPropByGroup(fArrayValue, groupL, groupU)

bar.SetPropByGroup(fDiameter, fDensity, fYoung, fPoisson, fTension, fCompression, fGroutCohesion, fGroutFriction, fStiffness, fLocalDamp, fStiffnessDamp, groupL, groupU)

#### 参数

*fArrayValue*（`list[float, ...]`，长度固定为11）：杆件的材料参数，共包含11个分量。分别为杆件直径（单位：m，用于计算截面积）、杆件密度（单位：kg/m<sup>3</sup>）、杆件弹性模量（单位：Pa）、杆件泊松比、杆件抗拉强度（单位：Pa）、杆件抗压强度（单位：Pa）、杆件与围岩间浆液的粘聚力（单位：Pa）、杆件与围岩将浆液的内摩擦角（单位：度）、浆锚之间的刚度（单位：Pa/m）、杆件的局部阻尼系数、杆件的刚度阻尼系数。注意必须传 list，不可逐个传入。

*fDiameter*、*fDensity*、*fYoung*、*fPoisson*、*fTension*、*fCompression*、*fGroutCohesion*、*fGroutFriction*、*fStiffness*、*fLocalDamp*、*fStiffnessDamp*（均为`float`）：对应上述 11 个材料参数的逐项输入写法。

*groupL*、*groupU*（`int`）：杆件组号的下限及上限。

#### 备注

当杆件类型为"BlastHole1"、"BlastHole2"时仅第一个参数起作用，即炮孔直径，当杆件类型为"RadialUncoupling_BlastHole1"、"RadialUncoupling_BlastHole2"时，第一、二个参数起作用，分别表示炮孔直径和不耦合系数。

#### 范例

```python
vars = [1e-2, 2000, 1.0e10, 0.3, 235e6, 235e6, 3e6, 35, 1e9, 0.8, 0]
bar.SetPropByGroup(vars, 1, 2)
bar.SetPropByGroup(1e-2, 2000, 1.0e10, 0.3, 235e6, 235e6, 3e6, 35, 1e9, 0.8, 0, 1, 2)
```

<!--HJS_bar_SetPropByCoord-->

### SetPropByCoord方法

#### 说明

通过坐标范围设置杆件单元的材料参数。

#### 格式定义

包含2种输入模式。

bar.SetPropByCoord(fArrayValue, xRange, yRange, zRange)

bar.SetPropByCoord(fDiameter, fDensity, fYoung, fPoisson, fTension, fCompression, fGroutCohesion, fGroutFriction, fStiffness, fLocalDamp, fStiffnessDamp, x0, x1, y0, y1, z0, z1)

#### 参数

*fArrayValue*（`list[float, ...]`，长度固定为11）：杆件的材料参数，共包含11个分量。分别为杆件直径（单位：m，用于计算截面积）、杆件密度（单位：kg/m<sup>3</sup>）、杆件弹性模量（单位：Pa）、杆件泊松比、杆件抗拉强度（单位：Pa）、杆件抗压强度（单位：Pa）、杆件与围岩间浆液的粘聚力（单位：Pa）、杆件与围岩将浆液的内摩擦角（单位：度）、浆锚之间的刚度（单位：Pa/m）、杆件的局部阻尼系数、杆件的刚度阻尼系数。注意必须传 list，不可逐个传入。

*fDiameter*、*fDensity*、*fYoung*、*fPoisson*、*fTension*、*fCompression*、*fGroutCohesion*、*fGroutFriction*、*fStiffness*、*fLocalDamp*、*fStiffnessDamp*（均为`float`）：对应上述 11 个材料参数的逐项输入写法。

*xRange*、*yRange*、*zRange*（均为`list[float, float]`，长度固定为2，形式 `[下限, 上限]`）：对应坐标轴方向的范围。注意必须传 list，不可拆成两个独立参数。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

当杆件类型为"BlastHole1"、"BlastHole2"时仅第一个参数起作用，即炮孔直径，当杆件类型为"RadialUncoupling_BlastHole1"、"RadialUncoupling_BlastHole2"时，第一、二个参数起作用，分别表示炮孔直径和不耦合系数。

#### 范例

```python
vars = [1.0, 2000, 1.0e10, 0.3, 235e1, 235e1, 3e6, 35, 1e9, 0.8, 0]
bar.SetPropByCoord(vars, [-10, 10], [-10, 10], [-10, 10])
bar.SetPropByCoord(1.0, 2000, 1.0e10, 0.3, 235e1, 235e1, 3e6, 35, 1e9, 0.8, 0, -10, 10, -10, 10, -10, 10)
```

<!--HJS_bar_SetLengthAndWidthByID-->

### SetLengthAndWidthByID方法

#### 说明

杆件类型为"pile"或"beam"时，通过杆件ID号及杆件单元ID号设置杆件截面的长度及宽度（若不设置，默认为圆形）。

#### 格式定义

bar.SetLengthAndWidthByID(fLength, fWidth, iIDL, iIDU, iSegL, iSegU)

#### 参数

*fLength*（`float`）：截面的长度（单位：m）。

*fWidth*（`float`）：截面的宽度（单位：m）。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限，从1开始。

*iSegL*、*iSegU*（`int`）：杆件中单元号的下限及上限，从1开始。

#### 备注

如果执行此函数，则认为杆件截面为矩形，截面上的长度方向为局部坐标系X轴方向，截面的宽度方向为局部坐标系Y轴方向，杆件法向为局部坐标系Z轴方向。局部坐标系在导入网格时会进行自动计算。

#### 范例

```python
bar.SetLengthAndWidthByID(1.5, 2.0, 1, 3 , 1, 100)
```

<!--HJS_bar_FixVelByCoord-->

### FixVelByCoord方法

#### 说明

通过坐标范围约束杆件节点的平动速度。

#### 格式定义

bar.FixVelByCoord(bArrayType, fArrayValue, x0, x1, y0, y1, z0, z1)

#### 参数

*bArrayType*（`list[bool, bool, bool]`，长度固定为3）：表示全局坐标系下三个方向是否约束，`True`为约束，`False`为不约束。注意必须传 list，不可逐个传入。

*fArrayValue*（`list[float, float, float]`，长度固定为3）：表示全局坐标系下三个方向平动速度的设定值（单位：m/s）。注意必须传 list，不可逐个传入。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

#### 范例

```python
types = [False, True, False]  # 三个方向是否约束
values = [0, 10.0, 0]  # 三个方向的平动速度分量值
bar.FixVelByCoord(types, values, -10, 10, -10, 10, -10, 10)
```

<!--HJS_bar_FixVelByID-->

### FixVelByID方法

#### 说明

通过杆件ID号及杆件节点ID号约束杆件节点的平动速度。

#### 格式定义

bar.FixVelByID(bArrayType, fArrayValue, iIDL, iIDU, iNodeL, iNodeU)

#### 参数

*bArrayType*（`list[bool, bool, bool]`，长度固定为3）：表示全局坐标系下三个方向是否约束，`True`为约束，`False`为不约束。注意必须传 list，不可逐个传入。

*fArrayValue*（`list[float, float, float]`，长度固定为3）：表示全局坐标系下三个方向平动速度的设定值（单位：m/s）。注意必须传 list，不可逐个传入。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限。

*iNodeL*、*iNodeU*（`int`）：杆件节点ID号的下限及上限。

#### 备注

#### 范例

```python
types = [False, True, False]  # 三个方向是否约束
values = [0, 10.0, 0]  # 三个方向的平动速度分量值
bar.FixVelByID(types, values, 1, 3,21, 21)
```

<!--HJS_bar_FixRotateVelByID-->

### FixRotateVelByID方法

#### 说明

通过杆件ID号及杆件节点号约束杆件节点的转动速度。

#### 格式定义

bar.FixRotateVelByID(bArrayType, fArrayValue, iIDL, iIDU, iNodeL, iNodeU)

#### 参数

*bArrayType*（`list[bool, bool, bool]`，长度固定为3）：表示全局坐标系下三个方向是否约束，`True`为约束，`False`为不约束。

*fArrayValue*（`list[float, float, float]`，长度固定为3）：表示全局坐标系下三个方向转动速度的设定值（单位：弧度/秒）。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限。

*iNodeL*、*iNodeU*（`int`）：杆件节点ID号的下限及上限。

#### 备注

#### 范例

```python
types = [False, True, False]  # 三个方向是否约束
values = [0.0, 0.0, 0.0]  # 三个方向的转动速度分量值
bar.FixRotateVelByID(types, values, 1, 3, 1, 1)
```

<!--HJS_bar_ApplyForceByCoord-->

### ApplyForceByCoord方法

#### 说明

通过坐标范围对杆件节点施加全局坐标系下的力。

#### 格式定义

bar.ApplyForceByCoord(fArrayValue, x0, x1, y0, y1, z0, z1)

#### 参数

*fArrayValue*（`list[float, float, float]`，长度固定为3）：表示全局坐标系下三个方向施加的力（单位：N）。注意必须传 list，不可逐个传入。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

杆件力的施加采用累加方式，即多次执行该接口函数，对应的杆件节点力将不断增加。

#### 范例

```python
values = [0.0, 1000.0, 0.0]  # 三个方向力分量的值
bar.ApplyForceByCoord(values, -10, 10, -10, 10, -10, 10)
```

<!--HJS_bar_ApplyForceByID-->

### ApplyForceByID方法

#### 说明

通过杆件ID号及杆件节点ID号对杆件节点施加全局坐标系下的力。

#### 格式定义

bar.ApplyForceByID(fArrayValue, iIDL, iIDU, iNodeL, iNodeU)

#### 参数

*fArrayValue*（`list[float, float, float]`，长度固定为3）：表示全局坐标系下三个方向施加的力（单位：N）。注意必须传 list，不可逐个传入。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限。

*iNodeL*、*iNodeU*（`int`）：杆件节点ID号的下限及上限。

#### 备注

杆件力的施加采用累加方式，即多次执行该接口函数，对应的杆件节点力将不断增加。

#### 范例

```python
values = [0.0, 1000.0, 0.0]  # 三个方向力分量的值
bar.ApplyForceByID(values, 1, 3, 1,5)
```

<!--HJS_bar_ApplyMomentByID-->

### ApplyMomentByID方法

#### 说明

通过杆件ID号及杆件节点ID号对杆件节点施加全局坐标系下的力矩。

#### 格式定义

bar.ApplyMomentByID(fArrayValue, iIDL, iIDU, iNodeL, iNodeU)

#### 参数

*fArrayValue*（`list[float, float, float]`，长度固定为3）：表示全局坐标系下三个方向施加的力矩（单位：N.m）。注意必须传 list，不可逐个传入。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限。

*iNodeL*、*iNodeU*（`int`）：杆件节点ID号的下限及上限。

#### 备注

杆件力矩的施加采用累加方式，即多次执行该接口函数，对应的杆件节点力矩将不断增加。

#### 范例

```python
values = [0.0, 1000.0,0.0]  # 三个方向力矩分量的值
bar.ApplyMomentByID(values, 1, 3, 1,5)
```

<!--HJS_bar_ApplyGravity-->

### ApplyGravity方法

#### 说明

施加杆件的重力。

#### 格式定义

bar.ApplyGravity(fgx, fgy, fgz)

#### 参数

*fgx*、*fgy*、*fgz*（`float`）：3个方向的重力加速度分量（单位：m/s²）。

#### 备注

执行该接口函数后，杆件节点上施加的所有节点外力将被清零，并根据杆件的节点质量，在杆件节点上设置节点重力。因此，当杆件上的力包含重力及其他外力时，需要先设置重力，后设置其他外力。

#### 范例

```python
bar.ApplyGravity(0.0, -9.8, 0.0)
```

<!--HJS_bar_ApplyPreTenForce-->

### ApplyPreTenForce方法

#### 说明

根据杆件ID号及杆件节点ID号对杆件节点施加预应力。

#### 格式定义

bar.ApplyPreTenForce(fValue, iIDL, iIDU, iNodeL, iNodeU)

#### 参数

*fValue*（`float`）：施加的预应力值（单位：N），应该大于0。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限。

*iNodeL*、*iNodeU*（`int`）：杆件节点ID号的下限及上限。

#### 备注

#### 范例

```python
bar.ApplyPreTenForce(1500, 1, 3, 1 ,5)
```

<!--HJS_bar_BindLandauSource-->

### BindLandauSource方法

#### 说明

根据杆件的ID号将全局的朗道爆源模型参数与杆件单元进行绑定。

#### 格式定义

bar.BindLandauSource(iIDNo, iIDL, iIDU)

#### 参数

*iIDNo*（`int`）：朗道模型的全局材料号，从1开始。

*iIDL*、*iIDU*（`int`）：杆件ID号的下限及上限。

#### 备注

该设置仅当杆件类型为"BlastHole1"、"BlastHole2"、"RadialUncoupling_BlastHole1"、"RadialUncoupling_BlastHole2"时起作用。

全局朗道爆源参数可通过blkdyn.SetLandauSource(<>)进行设置。

#### 范例

```python
# 将1到3号杆件的朗道爆源模型参数与全局朗道参数列表中的第2号参数进行关联。
bar.BindLandauSource(1, 1, 3)
```

<!--HJS_bar_GetBarInfo-->

### GetBarInfo方法

#### 说明

获取某根杆件的信息。

#### 格式定义

bar.GetBarInfo(iBar, strValueName, iFlag=0)

#### 参数

*iBar*（`int`）：杆件的ID号，从1开始。

*strValueName*（`str`，可取值见**附表9**）：杆件信息变量名称。

*iFlag*（`int`，可选，默认为`0`）：杆件变量对应的分量ID；若目标变量为标量，可不传此参数。

#### 备注

#### 范例

```python
value1 = bar.GetBarInfo(1, "Model")
value2 = bar.GetBarInfo(1, "FirstCoord",3)
```

<!--HJS_bar_GetSegValue-->

### GetSegValue方法

#### 说明

获取杆件中某个单元的信息。

#### 格式定义

bar.GetSegValue(iBar, iSeg, strValueName, iFlag=0)

#### 参数

*iBar*（`int`）：杆件ID号。

*iSeg*（`int`）：杆件单元（Seg）的ID号。

*strValueName*（`str`，可取值见**附表10**）：可供获取的杆件单元变量名。

*iFlag*（`int`，可选，默认为`0`）：杆件单元变量对应的分量ID；若目标变量为标量，可不传此参数。

#### 备注

#### 范例

```python
value1 = bar.GetSegValue(2, 2, "Length")
value2 = bar.GetSegValue(2, 2, "LocalDir",9)
```

<!--HJS_bar_GetNodeValue-->

### GetNodeValue方法

#### 说明

获取杆件中某个节点的信息。

#### 格式定义

bar.GetNodeValue(iBar, iNode, strValueName, iFlag=0)

#### 参数

*iBar*（`int`）：杆件ID号。

*iNode*（`int`）：杆件中节点ID号。

*strValueName*（`str`，可取值见**附表11**）：可供获取的杆件节点变量。

*iFlag*（`int`，可选，默认为`0`）：杆件节点变量对应的分量ID；若目标变量为标量，可不传此参数。

#### 备注

#### 范例

```python
value1 = bar.GetNodeValue(1,1,"Mass")
value2 = bar.GetNodeValue(1,1,"Coord",3)
```

<!--HJS_bar_SetBarInfo-->

### SetBarInfo方法

#### 说明

设置某根杆件的信息。

#### 格式定义

bar.SetBarInfo(iBar, strValueName, iFlag, fValue)

#### 参数

*iBar*（`int`）：杆件的ID号，从1开始。

*strValueName*（`str`，可取值见**附表9**）：杆件信息变量名称。

*iFlag*（`int`）：杆件变量对应的分量ID。

*fValue*（`float`）：具体的设置值。

#### 备注

实测传入 `(iBar, strValueName, fValue, iFlag)` 也可能返回 `0`，但这是因为 `iFlag` 与 `fValue` 都是数值参数、在某些取值下会被同时接受；为避免语义混淆，仍应按真实签名使用 `(iBar, strValueName, iFlag, fValue)`。

#### 范例

```python
bar.SetBarInfo(1, "Model", 1, 2)
```

<!--HJS_bar_SetSegValue-->

### SetSegValue方法

#### 说明

设置杆件某单元信息。

#### 格式定义

bar.SetSegValue(iBar, iSeg, strValueName, iFlag, fValue)

#### 参数

*iBar*（`int`）：杆件ID号。

*iSeg*（`int`）：杆件单元（Seg）的ID号。

*strValueName*（`str`，可取值见**附表10**）：可供获取的杆件单元变量名。

*iFlag*（`int`）：杆件单元变量对应的分量ID。

*fValue*（`float`）：具体的设置值。

#### 备注

#### 范例

```python
bar.SetSegValue(2, 2, "Stiffness", 1, 1e9)
bar.SetSegValue(2, 2, "Stiffness", 2, 2e9)
bar.SetSegValue(2, 2, "Stiffness", 3, 3e9)
bar.SetSegValue(2, 2, "Density", 1, 7800)
```

<!--HJS_bar_SetNodeValue-->

### SetNodeValue方法

#### 说明

设置杆件某节点信息。

#### 格式定义

bar.SetNodeValue(iBar, iNode, strValueName, iFlag, fValue)

#### 参数

*iBar*（`int`）：杆件ID号。

*iNode*（`int`）：杆件中节点ID号。

*strValueName*（`str`，可取值见**附表11**）：可供设置的杆件节点变量。

*iFlag*（`int`）：杆件节点变量对应的分量ID。

*fValue*（`float`）：设置的具体值。

#### 备注

#### 范例

```python
bar.SetNodeValue(1, 2, "Velocity", 2, 1e-6)
bar.SetNodeValue(1, 2, "GroutFailType", 1, 0)
```

<!--HJS_bar_Solver-->

### Solver方法

#### 说明

杆件核心求解器（每一迭代步使用）。

#### 格式定义

bar.Solver()

#### 参数

无。

#### 备注

#### 范例

```python
bar.Solver()
```
