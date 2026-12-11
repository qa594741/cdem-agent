<!--HJS_pdyna_par_generation-->

## 颗粒的生成及调整

本节主要介绍颗粒导入、生成及调整相关的接口函数，接口函数列表见表3.1 。

<div align = "center">表3.1 颗粒生成及调整的相关函数</div>

<table>
    <tr>
        <th>序号</th>
        <th>函数名</th>
        <th>说明</th>
    </tr>
    <tr>
        <td>0</td>
        <td>GetMesh</td>
        <td>从Genvi平台获取网格并加载到颗粒求解器求解器。</td>
    </tr>
    <tr>
        <td>1</td>
        <td>Import</td>
        <td>从外部文件导入颗粒（包含二维圆和三维球）</td>
    </tr>
    <tr>
        <td>2</td>
        <td>CreateFromBlock</td>
        <td>基于实体单元（节点或体心）创建颗粒</td>
    </tr>
    <tr>
        <td>3</td>
        <td>CreateByCoord</td>
        <td rowspan="2">在指定范围内按照设定参数随机生成颗粒</td>
    </tr>
    <tr>
        <td>4</td>
        <td>CreateByCylinder</td>
    </tr>
    <tr>
        <td>5</td>
        <td>AdvCreateByCoord</td>
        <td>颗粒高级随机生成，可指定随机模式</td>
    </tr>
    <tr>
        <td>6</td>
        <td>RegularCreateByCoord</td>
        <td rowspan="2">创建规则排布的颗粒</td>
    </tr>
    <tr>
        <td>7</td>
        <td>RegularCreateByCylinder</td>
    </tr>
    <tr>
        <td>8</td>
        <td>CrossCreateByCoord</td>
        <td rowspan="2">创建交错排布的颗粒</td>
    </tr>
    <tr>
        <td>9</td>
        <td>CrossCreateByCylinder</td>
    </tr>
    <tr>
        <td>10</td>
        <td>SingleCreate</td>
        <td>创建单个颗粒</td>
    </tr>
    <tr>
        <td>11</td>
        <td>LineCreate</td>
        <td>在一条线上创建颗粒</td>
    </tr>
    <tr>
        <td>12</td>
        <td>CircleCreate</td>
        <td>在圆周上创建颗粒</td>
    </tr>
    <tr>
        <td>13</td>
        <td>SetGroupByCoord</td>
        <td rowspan="8">对颗粒进行重新分组</td>
    </tr>
    <tr>
        <td>14</td>
        <td>SetGroupByCylinder</td>
    </tr>
    <tr>
        <td>15</td>
        <td>SetGroupByTable</td>
    </tr>
    <tr>
        <td>16</td>
        <td>SetGroupByID</td>
    </tr>
    <tr>
        <td>17</td>
        <td>SetGroupByLine</td>
    </tr>
    <tr>
        <td>18</td>
        <td>SetGroupByPlane</td>
    </tr>
    <tr>
        <td>19</td>
        <td>SetGroupByCircle</td>
    </tr>
     <tr>
        <td>20</td>
        <td>SetGroupBySphere</td>
    </tr>
    <tr>
        <td>21</td>
        <td>RandomizeGroup</td>
        <td>对颗粒进行随机分组</td>
    </tr>
    <tr>
        <td>22</td>
        <td>GenElemFromParticle</td>
        <td>基于颗粒创建多边形（多面体）单元</td>
    </tr>
    <tr>
        <td>23</td>
        <td>Export</td>
        <td>导出pdyna格式的颗粒</td>
    </tr>
    <tr>
        <td>24</td>
        <td>MoveByCoord</td>
        <td rowspan="2">对颗粒进行平移</td>
    </tr>
    <tr>
        <td>25</td>
        <td>MoveByGroup</td>
    </tr>
    <tr>
        <td>26</td>
        <td>RotaByCoord</td>
        <td rowspan="2">对颗粒进行选择</td>
    </tr>
    <tr>
        <td>27</td>
        <td>RotaByGroup</td>
    </tr>
    <tr>
        <td>28</td>
        <td>ZoomByCoord</td>
        <td rowspan="2">对颗粒进行缩放</td>
    </tr>
    <tr>
        <td>29</td>
        <td>ZoomByGroup</td>
    </tr>
    <tr>
        <td>30</td>
        <td>ExportGradationCurveByGroup</td>
        <td>按组导出颗粒级配曲线</td>
    </tr>
</table>
<!--HJS_pdyna_GetMesh-->

### GetMesh方法

#### 说明

从Genvi平台获取网格并加载到颗粒求解器。

#### 格式定义

pdyna.GetMesh(mesh)

#### 参数

*mesh*：网格对象。

#### 备注

> 待确认：实测 `pdyna.GetMesh(cdem.iMeshing())` 时进程无正常返回，最小可复现的有效 Genvi/imeshing 前置对象仍未确认，暂不修改原说明文字。

#### 范例

```python
# 利用平台的imesh模块导入gid网格
msh1 = imesh.importGid("particle.msh")
# 将平台的网格加载到颗粒核心求解器
pdyna.GetMesh(msh1)
```



<!--HJS_pdyna_Import-->

### Import方法

#### 说明

从外部文件中导入颗粒。

#### 格式定义

pdyna.Import(FileType, FilePath)

#### 参数

*FileType*（`int`或`str`）：输入文件类型，可以为ID号，也可以为字符串。

（1）ID号输入为：1-读入PDyna格式的颗粒，2-读入GiD格式的颗粒，3-读入Genvi格式的颗粒。

（2）字符串输入为：`"PDyna"`、`"GiD"`、`"Genvi"`，大小写均可。

*FilePath*（`str`）：网格文件的导出路径及文件名。可以是完整路径，也可以是相对路径，或当前目录下的文件名。

#### 备注

（1）导入PDyna格式的颗粒（文件扩展名为.dat），其本文文件的格式为

​    

第一行为颗粒总数；第二行为表头，分别为颗粒序号，类型（1表示二维、2表示3维），颗粒组号，颗粒本构模型号，颗粒半径，颗粒体心X坐标，颗粒体心Y坐标，颗粒体心Z坐标；后续若干行（行数为颗粒总数）为具体颗粒的数值。

（2）导入GiD格式的颗粒，首先利用GiD软件建立几何模型，而后选择circle（二维）、sphere（三维）网格类型对几何模型进行颗粒剖分。选择菜单FILE—>Export—>ASCII project，将在指定目录下创建*.gid文件夹，该文件夹中的文本文件*.msh即为导入时的网格。

（3）导入Genvi格式的颗粒，首先用Genvi建立颗粒，然后菜单栏导出为Genvi通用格式gvx文本文件。

#### 范例

```python
pdyna.Import("pdyna", "feng.dat")
pdyna.Import("gid", "particle.msh")
pdyna.Import("genvi", "par.gvx")
```

<!--HJS_pdyna_CreateFromBlock-->

### CreateFromBlock方法

#### 说明

基于设定组号范围内的实体单元创建颗粒。

#### 格式定义

pdyna.CreateFromBlock(itype, GroupL, GroupU)

#### 参数

*itype*（`int`）：从实体单元中创建颗粒的方式，只能为1或者2。1表示基于单元体心创建颗粒（颗粒质心为单元体心，颗粒半径根据体积相等原则进行计算），2表示基于节点创建颗粒（颗粒质心为节点，颗粒半径为与该节点相连的所有棱长平均值的一半）。

*GroupL*、*GroupU*（均为`int`）：分别表示颗粒组号的下限及上限。

#### 备注

执行上述接口函数后，颗粒将会自动创建，并将在当前文件夹下产生PDyna格式的颗粒文件，文件名为ParticleFromBlock.dat。此时，用户可以重启PDyna软件，导入生成的颗粒网格并进行重新计算；也可直接进行计算，所生成颗粒的材料信息将从块体中继承，用户也可以通过pdyna.SetModel(...)、pdyna.SetMat(...)重新设定颗粒本构模型及颗粒材料信息。

此外，执行此接口函数后将跳出如下警告框，以提示用户已经成功创建了颗粒。

​    

####  范例

```python
# 当单元的组号位于1-3之间时，基于这些单元的体心创建颗粒
pdyna.CreateFromBlock(1, 1,3)
```

<!--HJS_pdyna_CreateByCoord-->

### CreateByCoord方法

#### 说明

基于坐标上下限创建随机排布的颗粒。

#### 格式定义

pdyna.CreateByCoord(TotalNo, GroupNo, type, radmin, radmax, embed, x, y, z)

#### 参数

*TotalNo*（`int`）：此处创建的最大颗粒数量（颗粒上限值）。

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*radmin*（`float`）：颗粒最小半径（单位：m）。

*radmax*（`float`）：颗粒最大半径（单位：m）。

*embed*（`float`）：所创建的颗粒之间的叠合量，0表示不嵌入也不分离，正值表示允许嵌入的具体量，负值表示颗粒之间的分离量。（单位：m）

*x*、*y*、*z*（均为`list[float, float]`，长度固定为2，形式`[下限, 上限]`）：对应坐标轴方向的范围下限及上限（单位：m）。注意必须传 list，不可逐个传入两个浮点数。

#### 备注

（1）执行此命令后，将通过类均匀分布的随机模式产生不同半径的颗粒；每次产生颗粒时，将根据随机的半径及颗粒间的叠合量创建符合条件的颗粒，当迭代2万步仍然无有效颗粒产生，则自动退出颗粒的生成，此时的实际颗粒数量将小于TotalNo。

（2）当颗粒在产生过程中，点击工具栏的将强制退出颗粒的生成而执行后续的接口函数；点击工具栏的将强制退出颗粒的生成并退出整个命令流。

#### 范例

```python
# 产生半径下限为1m，半径上限为5m，组号为1的300个随机分布的颗粒
x = [0.0, 100.0]
y = [0.0, 100.0]
z = [0.0, 100.0]
pdyna.CreateByCoord(300, 1, 2, 1.0, 5.0, 0,x,y,z)
```

<!--HJS_pdyna_CreateByCylinder-->

### CreateByCylinder方法

#### 说明

基于内外圆柱面创建随机排布的颗粒。

#### 格式定义

pdyna.CreateByCylinder(TotalNo, GroupNo, type, radmin, radmax, embed, end1, end2, fRad1, fRad2)

#### 参数

*TotalNo*（`int`）：此处创建的最大颗粒数量（颗粒上限值）。

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*radmin*（`float`）：颗粒最小半径（单位：m）。

*radmax*（`float`）：颗粒最大半径（单位：m）。

*embed*（`float`）：所创建的颗粒之间的叠合量，0表示不嵌入也不分离，正值表示允许嵌入的具体量，负值表示颗粒之间的分离量。（单位：m）

*end1*（`list[float, float, float]`，长度固定为3）：圆柱轴线端点1的坐标（单位：m）。注意必须传 list，不可逐个传入三个浮点数。

*end2*（`list[float, float, float]`，长度固定为3）：圆柱轴线端点2的坐标（单位：m）。注意必须传 list，不可逐个传入三个浮点数。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

（1）执行此命令后，将通过类均匀分布的随机模式产生不同半径的颗粒；每次产生颗粒时，将根据随机的半径及颗粒间的叠合量创建符合条件的颗粒，当迭代2万步仍然无有效颗粒产生，则自动退出颗粒的生成，此时的实际颗粒数量将小于TotalNo。

（2）当颗粒在产生过程中，点击工具栏的将强制退出颗粒的生成而执行后续的接口函数；点击工具栏的将强制退出颗粒的生成并退出整个命令流。

#### 范例

```python
# 按圆柱方式产生随机颗粒
end1 = [0.0, 0.0, 0.0]
end2 = [50.0, 0.0, 0.0]
pdyna.CreateByCylinder(300, 1, 2, 1.0, 5.0, 0,end1, end2, 0.0, 50.0)
```



<!--HJS_pdyna_AdvCreateByCoord-->

### AdvCreateByCoord方法

#### 说明

基于坐标下限及上限创建高级随机排布的颗粒。

#### 格式定义

pdyna.AdvCreateByCoord(TotalNo, GroupNo, type, RandomName, pra1, pra2, embed, x, y, z)

#### 参数

*TotalNo*（`int`）：此处创建的最大颗粒数量（颗粒上限值）。

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*RandomName*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：随机参数的名称。

*pra1*、*pra2*（均为`float`）：随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*embed*（`float`）：所创建的颗粒之间的叠合量，0表示不嵌入也不分离，正值表示允许嵌入的具体量，负值表示颗粒之间的分离量。（单位：m）

*x*、*y*、*z*（均为`list[float, float]`，长度固定为2，形式`[下限, 上限]`）：对应坐标轴方向的范围下限及上限（单位：m）。注意必须传 list，不可逐个传入两个浮点数。

#### 备注

（1）执行此命令后，将通过类均匀分布的随机模式产生不同半径的颗粒；每次产生颗粒时，将根据随机的半径及颗粒间的叠合量创建符合条件的颗粒，当迭代2万步仍然无有效颗粒产生，则自动退出颗粒的生成，此时的实际颗粒数量将小于TotalNo。

（2）当颗粒在产生过程中，点击工具栏的将强制退出颗粒的生成而执行后续的接口函数；点击工具栏的将强制退出颗粒的生成并退出整个命令流。

#### 范例

```python
# 产生正态分布的颗粒
x = [0.0, 100.0]
y = [0.0, 100.0]
z = [0.0, 100.0]
pdyna.AdvCreateByCoord(300, 1, 2, "normal",5.0, 0.5, 0.0, x, y, z)
```



<!--HJS_pdyna_RegularCreateByCoord-->

### RegularCreateByCoord方法

#### 说明

根据坐标下限及上限创建规则排布的颗粒体系。

#### 格式定义

pdyna.RegularCreateByCoord(GroupNo, type, rad, x0, x1, y0, y1, z0, z1)

#### 参数

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*rad*（`float`）：颗粒半径（单位：m）。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

无。

#### 范例

```python
# 产生组号为2，规则排布的二维颗粒（圆）
pdyna.RegularCreateByCoord(2, 1, 0.5, -10, 10, -10, 10, 0,0)
```

<!--HJS_pdyna_RegularCreateByCylinder-->

### RegularCreateByCylinder方法

#### 说明

根据内外圆柱面创建规则排布的颗粒体系。

####  格式定义

pdyna.RegularCreateByCylinder(GroupNo, type, rad, end1, end2, fRad1, fRad2)

#### 参数

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*rad*（`float`）：颗粒半径（单位：m）。

*end1*（`list[float, float, float]`，长度固定为3）：圆柱轴线端点1的坐标（单位：m）。注意必须传 list，不可逐个传入三个浮点数。

*end2*（`list[float, float, float]`，长度固定为3）：圆柱轴线端点2的坐标（单位：m）。注意必须传 list，不可逐个传入三个浮点数。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

无。

#### 范例

```python
# 在内外圆柱面之间，产生组号为2，规则排布的二维颗粒（圆）
end1 = [0.0, 0.0, 0.0]
end2 = [50.0, 0.0, 0.0]
pdyna.RegularCreateByCylinder(2, 1, 0.5, end1, end2, 0.0, 20.0)
```

<!--HJS_pdyna_CrossCreateByCoord-->

### CrossCreateByCoord方法

#### 说明

根据坐标下限及上限创建交错排布的颗粒体系。

#### 格式定义

pdyna.CrossCreateByCoord(GroupNo, type, rad, x0, x1, y0, y1, z0, z1)

#### 参数

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*rad*（`float`）：颗粒半径（单位：m）。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

无。

#### 范例

```python
# 产生组号为2，交错排布的二维颗粒（圆）
pdyna.CrossCreateByCoord(2, 1, 0.5, -10, 10, -10, 10, 0,0)
```

<!--HJS_pdyna_CrossCreateByCylinder-->

### CrossCreateByCylinder方法

#### 说明

根据内外圆柱面创建交错排布的颗粒体系。

#### 格式定义

pdyna.CrossCreateByCylinder(GroupNo, type, rad, end1, end2, fRad1, fRad2)

#### 参数

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*rad*（`float`）：颗粒半径（单位：m）。

*end1*（`list[float, float, float]`，长度固定为3）：圆柱轴线端点1的坐标（单位：m）。注意必须传 list，不可逐个传入三个浮点数。

*end2*（`list[float, float, float]`，长度固定为3）：圆柱轴线端点2的坐标（单位：m）。注意必须传 list，不可逐个传入三个浮点数。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

无。

#### 范例

```python
# 在内外圆柱面之间，产生组号为2，交错排布的二维颗粒（圆）
end1 = [0.0, 0.0, 0.0]
end2 = [50.0, 0.0, 0.0]
pdyna.CrossCreateByCylinder(2, 1, 0.5, end1, end2, 0.0, 20.0)
```

<!--HJS_pdyna_SingleCreate-->

### SingleCreate方法

#### 说明

单独创建一个颗粒。

#### 格式定义

pdyna.SingleCreate(GroupNo, type, rad, cx, cy, cz)

#### 参数

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*rad*（`float`）：颗粒半径（单位：m）。

*cx*、*cy*、*cz*（均为`float`）：颗粒中心点的坐标分量（单位：m）。

#### 备注

无。

#### 范例

```python
pdyna.SingleCreate(2, 1, 0.5, 0.0, 1.0, 0.0)
```

<!--HJS_pdyna_LineCreate-->

### LineCreate方法

#### 说明

在一条线段上创建颗粒。

#### 格式定义

pdyna.LineCreate(GroupNo, type, TotalP, x1, y1, z1, x2, y2, z2)

#### 参数

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*TotalP*（`int`）：线段上的颗粒数量。

*x1*、*y1*、*z1*（均为`float`）：线段第一个点的坐标分量（单位：m）。

*x2*、*y2*、*z2*（均为`float`）：线段第二个点的坐标分量（单位：m）。

#### 备注

无。

#### 范例

```python
pdyna.LineCreate(2, 1, 10, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0)
```

<!--HJS_pdyna_CircleCreate-->

### CircleCreate方法

#### 说明

在圆周线上创建颗粒。

#### 格式定义

pdyna.CircleCreate(GroupNo, type, rad, TotalNo, origin, Normal, CircleRad)

#### 参数

*GroupNo*（`int`）：颗粒组号。

*type*（`int`）：颗粒类型，1表示二维颗粒，2表示三维颗粒。

*rad*（`float`）：颗粒半径（单位：m）。

*TotalNo*（`int`）：圆周上的总颗粒数量。

*origin*（`list[float, float, float]`，长度固定为3）：圆周的中心点坐标（单位：m）。注意必须传 list，不可逐个传入。

*Normal*（`list[float, float, float]`，长度固定为3）：圆周的单位法向分量。注意必须传 list，不可逐个传入。

*CircleRad*（`float`）：圆周的半径（单位：m）。

#### 备注

无。

#### 范例

```python
origin = [0.0, 0.0, 0.0]
Normal = [0.0, 0.0, 1.0]
pdyna.CircleCreate(2, 1, 0.2, 100, origin, Normal, 10.0)
```

<!--HJS_pdyna_SetGroupByCoord-->

### SetGroupByCoord方法

#### 说明

根据坐标范围重新分组。

#### 格式定义

pdyna.SetGroupByCoord(GroupNo, x0, x1, y0, y1, z0, z1)

#### 参数

*GroupNo*（`int`）：重新分组的颗粒组号。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

无。

#### 范例

```python
# 将坐标范围内的颗粒重新设定为组5
pdyna.SetGroupByCoord(5, -2, 2, -2, 2, -2, 2)
```

<!--HJS_pdyna_SetGroupByCylinder-->

### SetGroupByCylinder方法

#### 说明

根据内外圆柱面圈定的范围重新分组。

#### 格式定义

pdyna.SetGroupByCylinder(GroupNo, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*GroupNo*（`int`）：重新分组的颗粒组号。

*x0*、*y0*、*z0*（均为`float`）：圆柱轴线某一端的坐标（单位：m）。

*x1*、*y1*、*z1*（均为`float`）：圆柱轴线另一端的坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

无。

#### 范例

```python
# 将内外圆柱面范围内的颗粒设定为组号5
pdyna.SetGroupByCylinder(5, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 5.0)
```

<!--HJS_pdyna_SetGroupByTable-->

### SetGroupByTable方法

#### 说明

将特定Table对应范围内的颗粒设定成特定的组。

#### 格式定义

pdyna.SetGroupByTable(GroupNo, strTableName)

#### 参数

*GroupNo*（`int`）：重新分组的颗粒组号。

*strTableName*（`str`）：Table表格的名字。

#### 备注

（1）使用Table进行范围选择时，首先需借助dyna.CreateTable(<>)函数建立table 表格（见2.1.3节中的dyna.CreateTable函数）。Table中的坐标数据应安装顺时针或逆时针书写。

（2）对于二维颗粒（Type 为1），当颗粒中心坐标位于Table设定的多边形内部时，则进行分组；对于三维颗粒（Type为2），则当相互接触的两个颗粒分别位于Table设定的多变形的两侧，且当颗粒连接键与多边形的交点位于多边形内部时，则进行分组。

#### 范例

```python
# 将名字为table1对应的范围内的颗粒设定为组号2
pdyna.SetGroupByTable(2, "table1")
```

<!--HJS_pdyna_SetGroupByID-->

### SetGroupByID方法

#### 说明

根据颗粒的ID号进行重新分组。

#### 格式定义

pdyna.SetGroupByID(GroupNo, id1, id2)

#### 参数

*GroupNo*（`int`）：重新分组的颗粒组号。

*id1*、*id2*（均为`int`）：颗粒ID号的下限及上限。

#### 备注

无。

#### 范例

```python
# 将第1到100号颗粒设定为组2
pdyna.SetGroupByID(2,1, 100)
```

<!--HJS_pdyna_SetGroupByLine-->

### SetGroupByLine方法

#### 说明

当颗粒与线段满足设定的关系时，对相应的颗粒进行重新分组。

#### 格式定义

该接口函数为重载函数，包含两种重载方式。

pdyna.SetGroupByLine(GroupNo, x0, y0, z0, x1, y1, z1)

此种模式下，当相互接触的两个颗粒所构建的接触键与输入线段相交，且交点位于线段内部时，将与连接键相连的两个颗粒进行分组。

pdyna.SetGroupByLine(GroupNo, x0, y0, z0, x1, y1, z1, ftol)

此种模式下，当颗粒中心到线段的距离小于容差时，对相应的颗粒进行分组。

#### 参数

*GroupNo*（`int`）：重新分组的颗粒组号。

*x0*、*y0*、*z0*（均为`float`）：线段起点坐标分量（单位：m）。

*x1*、*y1*、*z1*（均为`float`）：线段终点坐标分量（单位：m）。

*ftol*（`float`）：容差（单位：m）。

#### 备注

无。

#### 范例

```python
# 线段起点坐标(0,0,0)，终点坐标(10,10,0)，将颗粒连接键与该线段相交且交点位于线段内的连接键两端的颗粒设定为组2
pdyna.SetGroupByLine(2,0,0,0,10,10,0)
# 线段起点坐标(0,0,0)，终点坐标(10,10,0)，将到该线段的距离小于容差的颗粒设定为组2
pdyna.SetGroupByLine(2,0,0,0,10,10,0, 1e-3)
```

<!--HJS_pdyna_SetGroupByPlane-->

### SetGroupByPlane方法

#### 说明

当颗粒与平面满足设定的关系时，对相应的颗粒进行重新分组。

#### 格式定义

该接口函数为重载函数，包含两种重载方式。

pdyna.SetGroupByPlane(GroupNo, nx, ny, nz, cx, cy, cz)

此种模式下，当相互接触的两个颗粒所构建的接触键与输入平面相交，将与连接键相连的两个颗粒进行分组。

pdyna.SetGroupByPlane(GroupNo, nx, ny, nz, cx, cy, cz, ftol)

此种模式下，当颗粒中心到平面的距离小于容差时，对相应的颗粒进行分组。

#### 参数

*GroupNo*（`int`）：重新分组的颗粒组号。

*nx*、*ny*、*nz*（均为`float`）：平面单位法向量的分量。

*cx*、*cy*、*cz*（均为`float`）：平面上一点的坐标（单位：m）。

*ftol*（`float`）：容差（单位：m）。

#### 备注

无。

#### 范例

```python
# 平面法向(0,0,1)，平面内一点(10,10,0)，将与该平面相交的连接键两端的颗粒设定为组2
pdyna.SetGroupByPlane(2,0,0,1,10,10,0)
# 平面法向(0,0,1)，平面内一点(10,10,0)，将到该平面的距离小于容差的颗粒设定为组2
pdyna.SetGroupByPlane(2,0,0,1,10,10,0, 1e-3)
```

<!--HJS_pdyna_SetGroupByCircle-->

### SetGroupByCircle方法

#### 说明

当颗粒与圆满足设定的关系时，对相应的颗粒进行重新分组。

#### 格式定义

pdyna.SetGroupByCircle(GroupNo, nx, ny, nz, cx, cy, cz, frad)

#### 参数

*GroupNo*（`int`）：重新分组的颗粒组号。

*nx*、*ny*、*nz*（均为`float`）：圆单位法向量的分量。

*cx*、*cy*、*cz*（均为`float`）：圆心坐标（单位：m）。

*frad*（`float`）：圆的半径（单位：m）。

#### 备注

如果为二维颗粒（Type为1）时，当颗粒中心位于圆之内，则进行重新分组；对于三维颗粒（Type为2）时，当连接键与圆相交，且交点在圆内时，将连接键两侧的颗粒进行重新分组。

#### 范例

```python
# 圆的法向(0,0,1)，圆的中心坐标(10,10,0)，将与该圆相交的颗粒设定为组2
pdyna.SetGroupByCircle(2,0,0,1,10,10,0)
```

<!--HJS_pdyna_SetGroupBySphere-->

### SetGroupBySphere方法

#### 说明

当颗粒体心位于内外同心球之间时，对相应的颗粒进行重新分组。

#### 格式定义

pdyna.SetGroupBySphere(GroupNo, fCx, fCy, fCz, fRad1, fRad2)

#### 参数

*GroupNo*（`int`）：重新分组的颗粒组号。

*fCx*、*fCy*、*fCz*（均为`float`）：球心坐标（单位：m）。

*fRad1*、*fRad2*（均为`float`）：球的内半径及外半径（单位：m）。

#### 备注

无。

#### 范例

```python
# 新组号为2，球心[0,0,0]，内半径1m，外半径2m
pdyna.SetGroupBySphere(2,0,0,0,1,2)
```

<!--HJS_pdyna_RandomizeGroup-->

### RandomizeGroup方法

#### 说明

随机颗粒的分组。

#### 格式定义

pdyna.RandomizeGroup(iTotal, fArrayValue, iMainGroup)

#### 参数

*iTotal*（`int`）：随机分组的组数。

*fArrayValue*（`list[float, ...]`，长度与*iTotal*一致，各元素之和应为1.0）：每组的随机比例由此数组决定。注意必须传 list，不可逐个传入。

*iMainGroup*（`int`）：需要进行随机的组号。

#### 备注

随机时，根据*fArrayValue*指定的比例，将*iMainGroup*对应的单元随机分成*iTotal*组。*fArrayValue*的数组个数应与*iTotal*一致，且*fArrayValue*数组中各元素的和应该为1.0（即所有随机比例的之和为100%）。

#### 范例

```python
# 设置随机分组的组数为3
total = 3
# 设置3组的占比分别为0.3、0.5、0.2
value = [0.3,0.5,0.2]
# 对组号为1的单元进行随机分组操作
pdyna.RandomizeGroup(total, value, 1)
```

<!--HJS_pdyna_GenElemFromParticle-->

### GenElemFromParticle方法

#### 说明

根据颗粒创建单元。

#### 格式定义

pdyna.GenElemFromParticle(edgelow, edgeup, randomCoeff, filename)

#### 参数

*edgelow*（`int`）：最小的边数（大于等于3）。

*edgeup*（`int`）：最大的边数（大于等于3）。

*randomCoeff*（`float`）：随机系数，介于0-1之间（如为0，则产生规则多边形）。

*filename*（`str`）：AnsysBlockDyna格式网格文件名（含路径）。

#### 备注

接口函数执行完毕后，在指定路径下产生AnsysBlockDyna格式的网格文件，目前只支持二维颗粒转化为三角形单元。具体转化时，以每个颗粒的体心为基准，构建多边形，并离散为一系列三角形。

#### 范例

```python
# 产生边数在4-6之间的多边形，边长随机度为0.2，并将产生的网格存储于当前文件夹下，文件名为"feng.dat"。
pdyna.GenElemFromParticle(4, 6, 0.2, "feng.dat")
```

<!--HJS_pdyna_Export-->

### Export方法

#### 说明

导出PDyna格式的颗粒。

#### 格式定义

该接口函数为重载函数，包含3种形式。

将所有颗粒的信息全部导出，其函数形式为

pdyna.Export(FileName)

将指定组号下限及上限的颗粒进行导出，其函数形式为

pdyna.Export(groupL, groupU, FileName)

将指定坐标范围内的颗粒进行导出，其函数形式为

pdyna.Export(x0, x1, y0, y1, z0, z1, FileName)

#### 参数

*FileName*（`str`）：PDyna格式的颗粒文件的存储路径及文件名，如仅包含文件名，则在当前路径下存储文件。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

无。

#### 范例

```python
pdyna.Export("feng.dat")
pdyna.Export(1, 10, "particle1.dat")
pdyna.Export(-10,10, -1, 1, -0.5, 0.5, "particle2.dat")
```

<!--HJS_pdyna_MoveByCoord-->

### MoveByCoord方法

#### 说明

根据坐标范围对颗粒进行平移。

#### 格式定义

pdyna.MoveByCoord(ICx, ICy, ICz, x0, x1, y0, y1, z0, z1)

#### 参数

*ICx*、*ICy*、*ICz*（均为`float`）：颗粒向三个方向平移的分量值（单位：m）。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

各颗粒平移后的体心坐标可表示为：

颗粒最终的坐标 = 初始颗粒坐标 + 平移坐标。

#### 范例

```python
# 对坐标范围内的颗粒向X正方向平移4m
pdyna.MoveByCoord(4, 0, 0, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
```

<!--HJS_pdyna_MoveByGroup-->

### MoveByGroup方法

#### 说明

根据颗粒组号范围对颗粒进行平移。

#### 格式定义

pdyna.MoveByGroup(ICx, ICy, ICz, groupL, groupU)

#### 参数

*ICx*、*ICy*、*ICz*（均为`float`）：颗粒向三个方向平移的分量值（单位：m）。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

各颗粒平移后的体心坐标可表示为：

颗粒最终的坐标 = 初始颗粒坐标 + 平移坐标。

#### 范例

```python
# 对组号1-4的颗粒向X正方向平移4m
pdyna.MoveByGroup(4, 0, 0, 1,4)
```

<!--HJS_pdyna_RotaByCoord-->

### RotaByCoord方法

#### 说明

根据坐标范围对颗粒进行旋转。

#### 格式定义

pdyna.RotaByCoord(RotaAngle, origin, Normal, x0, x1, y0, y1, z0, z1)

#### 参数

*RotaAngle*（`float`）：旋转角度。

*origin*（`list[float, float, float]`，长度固定为3）：旋转的原点（单位：m）。注意必须传 list，不可逐个传入。

*Normal*（`list[float, float, float]`，长度固定为3）：旋转轴的方向矢量。注意必须传 list，不可逐个传入。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

根据旋转的原点，旋转轴及旋转的角度，可计算出坐标范围内各颗粒经过旋转后的具体位置。

#### 范例

```python
# 对坐标范围内的颗粒旋转15度
origin = [0.0,0.0,0.0]
Normal = [0.0,1.0,0.0]
pdyna.RotaByCoord(15, origin, Normal, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
```

<!--HJS_pdyna_RotaByGroup-->

### RotaByGroup方法

#### 说明

根据坐标范围对颗粒进行旋转。

#### 格式定义

pdyna.RotaByGroup(RotaAngle, origin, Normal, groupL, groupU)

#### 参数

*RotaAngle*（`float`）：旋转角度。

*origin*（`list[float, float, float]`，长度固定为3）：旋转的原点（单位：m）。注意必须传 list，不可逐个传入。

*Normal*（`list[float, float, float]`，长度固定为3）：旋转轴的方向矢量。注意必须传 list，不可逐个传入。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

根据旋转的原点，旋转轴及旋转的角度，可计算出组号范围内各颗粒经过旋转后的具体位置。

#### 范例

```python
# 对组号2-4之间的颗粒旋转15度
origin = [0.0,0.0,0.0]
Normal = [0.0,1.0,0.0]
pdyna.RotaByGroup(15, origin, Normal, 2,4)
```

<!--HJS_pdyna_ZoomByCoord-->

### ZoomByCoord方法

#### 说明

对坐标范围的颗粒半径进行缩放。

#### 格式定义

pdyna.ZoomByCoord(ZoomRatio, x0, x1, y0, y1, z0, z1)

#### 参数

*ZoomRatio*（`float`）：缩放比例，大于0小于1表示缩小，大于1表示放大。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

各颗粒缩放后的半径可表示为：

最终的颗粒半径 = 初始颗粒坐标 * *ZoomRatio*。

#### 范例

```python
# 对坐标范围内的颗粒向X正方向平移4m
pdyna.ZoomByCoord(4, 0, 0, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
```

<!--HJS_pdyna_ZoomByGroup-->

### ZoomByGroup方法

#### 说明

对组号范围内的颗粒半径进行缩放。

#### 格式定义

pdyna.ZoomByGroup(ZoomRatio, groupL, groupU)

#### 参数

*ZoomRatio*（`float`）：缩放比例，大于0小于1表示缩小，大于1表示放大。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

各颗粒缩放后的半径可表示为：

最终的颗粒半径 = 初始颗粒坐标 * *ZoomRatio*。

#### 范例

```python
# 对组号1-4的颗粒向X正方向平移4m
pdyna.ZoomByGroup(4, 0, 0, 1,4)
```

<!--HJS_pdyna_ExportGradationCurveByGroup-->

### ExportGradationCurveByGroup方法

#### 说明

按组导出颗粒级配曲线。

#### 格式定义

pdyna.ExportGradationCurveByGroup(grouplow, groupUp)

#### 参数

*grouplow*（`int`）：颗粒组号范围的下限。

*groupUp*（`int`）：颗粒组号范围的上限。

#### 备注

> 待确认：具体导出路径、文件格式及使用场景尚未通过案例核实。
