<!--HJS_blkdyn_Mesh_Set-->

## 计算网格设置

计算网格设置中提供了网格导入、网格调整等多个功能函数，函数列表见表3.1。

<center>表3.1计算网格设置的相关函数</center>

<table>
      <tr>
        <th>序号</th><th>函数名</th><th>说明</th>
    </tr>
        <td>1</td><td>GetMesh</td><td>从Genvi平台获取网格并加载到块体模块求解器。</td>
    </tr>
    </tr>
        <td>1</td><td>ImportGrid</td><td>从外部文件导入实体单元网格（支持二维及三维）。</td>
    </tr>
        <td>2</td><td>GenBrick2D</td><td>创建参数化的二维砖块网格。</td>
    </tr>
        <td>3</td><td>GenBrick3D</td><td>创建参数化的三维砖块网格。</td>
    </tr>
        <td>4</td><td>GenCircle</td><td>创建参数化的二维圆域。</td>
    </tr>
        <td>5</td><td>GenCylinder</td><td>创建参数化的三维圆柱。</td>
    </tr>
        <td>6</td><td>MoveGrid</td><td>网格坐标移动。</td>
    </tr>
        <td>7</td><td>RotateGrid</td><td>网格坐标旋转。</td>
    </tr>
        <td>8</td><td>ZoomGrid</td><td>网格坐标缩放。</td>
    </tr>
        <td>9</td><td>ShrinkGrid</td><td>网格按照各自的体心缩进。</td>
    </tr>
        <td>10</td><td>SetGroupByID</td><td rowspan=11>网格重新分组，便于进行后续的材料参数赋值、分步开挖等操作。</td>
    </tr>
        <td>11</td><td>SetGroupByCoord</td>
    </tr>
        <td>12</td><td>SetGroupByPlane</td>
    </tr>
        <td>13</td><td>SetGroupByCylinder</td>
    </tr>
        <td>14</td><td>SetGroupByTable</td>
    </tr>
        <td>15</td><td>SetGroupByGroup</td>
    </tr>
        <td>16</td><td>SetGroupByPlaneAndGroup</td>
    </tr>
        <td>17</td><td>SetGroupByLength</td>
    </tr>
        <td>18</td><td>SetGroupByLine</td>
    </tr>
        <td>19</td><td>SetGroupByCircle</td>
    </tr>
        <td>20</td><td>SetGroupBySphere</td>
    </tr>
        <td>21</td><td>RandomizeGridByCoord</td><td rowspan=2>网格节点坐标的空间随机（用于产生不规则网格）。</td>
    </tr>
        <td>22</td><td>RandomizeGridByGroup</td>
    </tr>
        <td>23</td><td>RandomizeGroupByElem</td><td rowspan=3>网格组号的空间随机（用于产生空间随机分布的若干组材料，便于开展若干种材料随机混合后的力学特性分析）。</td>
    </tr>
        <td>24</td><td>RandomizeGroupByBall</td>
    </tr>
        <td>25</td><td>RandomizeGroupByNode</td>
    </tr>
        <td>26</td><td>CreateLocalCoordSys</td><td>创建局部坐标系。</td>
    </tr>
        <td>27</td><td>CreateTable</td><td>创建表格。</td>
    </tr>
        <td>28</td><td>ResetElemCell</td><td>重置单元胞。</td>
    </tr>
        <td>29</td><td>SetBlockErosionValueByGroup</td><td>按组设置块体侵蚀值。</td>
    </tr>
        <td>30</td><td>SetErosionPara</td><td>设置侵蚀参数。</td>
    </tr>
        <td>31</td><td>SetMatBySat</td><td>按饱和度设置材料。</td>
    </tr>
        <td>32</td><td>SetModelByGroupAndCoord</td><td>按组和坐标设置模型。</td>
    </tr>
        <td>33</td><td>SearchElemInCell</td><td>在单元胞内搜索单元。</td>
    </tr>
        <td>34</td><td>UpdateJointMesh</td><td>更新节理网格。</td>
    </tr>
        <td>35</td><td>UpdateIFaceMesh</td><td>更新界面网格。</td>
    </tr>
    </table>


<!--HJS_blkdyn_GetMesh-->

### GetMesh方法

> **版本相关接口**：1.0.473 及之后暴露，较早版本（如 1.0.1）调用报 `AttributeError`。
>
> **2026-08-28 实测**：先用 `imeshing.Import("gmsh", "C:/Temp/cdem_tmp_two_tets.msh")` 导入一个最小 `.msh` 网格，再调用 `blkdyn.GetMesh(imeshing)`，Python 进程会在进入该调用后异常结束：未抛出 Python 异常、未返回结果，进程退出码为 `1`。因此当前只能确认 Python 绑定暴露了 `blkdyn.GetMesh(mesh)` 这一签名，但在本机 CDEM473 环境下，`iMeshing` 实例直传到 `GetMesh` 的路径尚不稳定。实际工作中仍建议优先使用 `blkdyn.ImportGrid(...)`。

#### 说明

从 Genvi/网格平台对象获取网格并加载到块体模块求解器。

#### 格式定义

blkdyn.GetMesh(mesh)

#### 参数

*mesh*（`object`）：网格对象。实测传入 `imeshing = cdem.iMeshing()` 实例时，Python 绑定层可以接受该对象类型，但运行到内核阶段仍可能异常退出。

#### 备注

工程人员常用接口函数。

> 待确认：`GetMesh` 在 Python 端稳定可用的网格对象来源及最小可行示例，仍需结合 Genvi / `imeshing` 的更完整前置环境继续核实。

#### 范例

> 待确认：本机 2026-08-28 的实测未拿到一个稳定返回的最小示例，暂不写调用示例。

<!--HJS_blkdyn_ImportGrid-->

### ImportGrid方法

#### 说明

导入 Patran、Ansys、Flac3D、GiD、ABAQUS、Gmsh、Midas、Genvi 等软件生成的计算网格。

#### 格式定义

blkdyn.ImportGrid(format, filename)

#### 参数

*format*（`int` 或 `str`）：网格文件类型。Python 绑定层实测接受整数或字符串；常用字符串取值包括 `"patran"`、`"ansys"`、`"flac3d"`、`"gid"`、`"abaqus"`、`"gmsh"`、`"midas"`、`"genvi"`。

*filename*（`str`，必填）：网格文件路径及文件名。Python 绑定中该参数不是可选参数，少传会直接报 `TypeError`。

#### 备注

工程人员常用接口函数。

（1）从 Gmsh 导入时，应先在 Gmsh 中分好 Physical Surface / Volume，否则可能把点、线、面、体单元一起导出。

（2）**2026-08-28 实测**：
- `blkdyn.ImportGrid("gmsh", "C:/Temp/cdem_tmp_two_tets.msh")` 可正常导入一个 2 单元的最小 Gmsh 网格；
- 把同一个文件放在含中文目录的绝对路径下调用时，stdout 会打印 `Couldn't open file ...`，但函数仍返回 `0`，模型保持为空，这是典型的**静默失败**；
- 因此实际使用时，不能只看返回值，导入后还应立即用 `blkdyn.GetCellInfo()`、`blkdyn.GetElemValue(...)` 等方式确认网格确实进入了求解器。

#### 范例

```python
# 从 Gmsh 导入文件（Python 绑定中 filename 必填）
blkdyn.ImportGrid("gmsh", "C:/Temp/cdem_tmp_two_tets.msh")

# 也可用整数格式号
blkdyn.ImportGrid(2, "ansys.dat")
```

<!--HJS_blkdyn_GenBrick2D-->

### GenBrick2D方法

#### 说明

创建参数化的二维方块模型。

#### 格式定义

blkdyn.GenBrick2D(fLengthX, fLengthY, iNoX, iNoY, iGroup)

#### 参数

*fLengthX*（`float`）：X正方向的长度（单位：m）。

*fLengthY*（`float`）：Y正方向的长度（单位：m）。

*iNoX*（`int`）：X正方向的单元个数，大于等于1。

*iNoY*（`int`）：Y正方向的单元个数，大于等于1。

*iGroup*（`int`）：单元的组号，大于等于1。

#### 备注

所创建二维网格的基点坐标为(0,0,0)。

**2026-08-28 实测**：`blkdyn.GenBrick2D(2, 2, 2, 2, 1)` 返回 `0`；读回 `GetCellInfo()` 为 `([0,0,0], [2,2,0], [2,2,1])`，1-4 号单元组号均为 `1`。

#### 范例

```python
blkdyn.GenBrick2D(10.0, 10.0, 100, 100,1)
```

<!--HJS_blkdyn_GenBrick3D-->

### GenBrick3D方法

#### 说明

创建参数化的三维方块模型。

#### 格式定义

blkdyn.GenBrick3D(fLengthX, fLengthY, fLengthZ, iNoX, iNoY, iNoZ, iGroup)

#### 参数

*fLengthX*、*fLengthY*、*fLengthZ*（`float`）：分别表示X、Y、Z正方向的长度（单位：m）。

*iNoX*、*iNoY*、*iNoZ*（`int`）：分别表示X、Y、Z正方向的单元个数，大于等于1。

*iGroup*（`int`）：单元的组号，大于等于1。

#### 备注

工程人员常用接口函数

所创建三维网格的基点坐标为(0,0,0)。

**2026-08-28 实测**：`blkdyn.GenBrick3D(2, 2, 2, 2, 2, 2, 1)` 返回 `0`；读回 `GetCellInfo()` 为 `([0,0,0], [2,2,2], [2,2,2])`，1-8 号单元组号均为 `1`。

#### 范例

```python
blkdyn.GenBrick3D(10.0, 10.0, 10.0, 10, 10, 10, 1)
```

<!--HJS_blkdyn_GenCircle-->

### GenCircle方法

#### 说明

创建参数化的二维圆域模型。

#### 格式定义

blkdyn.GenCircle(fRadIn, fRadOut, iNoRad, iNoCir, iGroup)

#### 参数

*fRadIn*、*fRadOut*（`float`）：分别表示圆的内、外半径（单位：m）；内半径小于等于0，为实心圆；内半径大于0且小于外半径，圆环。

*iNoRad*、*iNoCir*（`int`）：分别表示径向及环向的单元分割数；其中径向分割数应该大于等于1，环向分割数应该大于等于3。

*iGroup*（`int`）：单元的组号，大于等于1。

#### 备注

所创圆域的圆心坐标为(0,0,0)。

**2026-08-28 实测**：`blkdyn.GenCircle(0, 1, 2, 8, 1)` 返回 `0`；读回 `GetCellInfo()` 边界为 `[-1,-1,0]` 到 `[1,1,0]`，前 16 个单元组号均为 `1`。

#### 范例

```python
blkdyn.GenCircle(0.1,0.5,10,30,2)
```

<!--HJS_blkdyn_GenCylinder-->

### GenCylinder方法

#### 说明

创建参数化的三维圆柱模型。

#### 格式定义

blkdyn.GenCylinder(fRadIn, fRadOut, fHeight, iNoRad, iNoCir, iNoH, iGroup)

#### 参数

*fRadIn*、*fRadOut*（`float`）：分别表示圆柱的内、外半径（单位：m）；内半径小于等于0，为实心圆柱；内半径大于0且小于外半径，为空心圆柱。

*fHeight*（`float`）：圆柱的高度（单位：m）。

*iNoRad*、*iNoCir*、*iNoH*（`int`）：分别表示径向、环向及高度方向的单元分割数；其中径向分割数及高度方向分割数应该大于等于1，环向分割数应该大于等于3。

*iGroup*（`int`）：单元的组号，大于等于1。

#### 备注

所创圆柱的圆心坐标为(0,0,0)，轴向方向为 Y 轴正方向。

**2026-08-28 实测**：`blkdyn.GenCylinder(0, 1, 2, 2, 8, 2, 1)` 返回 `0`；读回 `GetCellInfo()` 边界为 `[-1,0,-1]` 到 `[1,2,1]`，前 20 个单元组号均为 `1`。

#### 范例

```python
blkdyn.GenCylinder(0.0, 0.05, 0.2, 10, 40, 40, 1)
```

<!--HJS_blkdyn_MoveGrid-->

### MoveGrid方法

#### 说明

当某单元的组号位于组号下限及组号上限之间（包含下限及上限）时，对该单元向X、Y、Z移动一定的距离。

#### 格式定义

blkdyn.MoveGrid(fArrayCoord, iGroupLow, iGroupUp)

#### 参数

*fArrayCoord*（`list[float, float, float]`，长度固定为3）：在全局坐标系下三个方向的移动分量（单位：m）。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

**2026-08-28 实测**：在最小砖块网格上调用 `blkdyn.MoveGrid([1, 2, 3], 1, 1)`，函数返回 `None`；第 1 号单元体心由 `[0.5,0.5,0.5]` 变为 `[1.5,2.5,3.5]`，确认平移生效。

#### 范例

```python
# 将组号大于等于2小于等于4的单元向X轴正方向整体平移1m。
coord = [1.0, 0.0, 0.0]
blkdyn.MoveGrid(coord, 2, 4)
```

<!--HJS_blkdyn_RotateGrid-->

### RotateGrid方法

#### 说明

当某单元的组号位于组号下限及组号上限之间（包含下限及上限）时，对该单元沿着设定的原点及设定的转轴旋转设定的角度。

#### 格式定义

blkdyn.RotateGrid(fRotateAngle, fArrayOrigin, fArrayNormal, iGroupLow, iGroupUp)

#### 参数

*fRotateAngle*（`float`）：旋转角度（单位：度）。

*fArrayOrigin*（`list[float, float, float]`，长度固定为3）：原点坐标（单位：m）。

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：转轴方向。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

按照右手螺旋坐标系方向旋转，旋转角度为正，反之旋转角度为负。

**2026-08-28 实测**：在最小砖块网格上调用 `blkdyn.RotateGrid(90, [0,0,0], [0,0,1], 1, 1)`，函数返回 `None`；第 1 号单元体心由 `[0.5,0.5,0.5]` 变为 `[-0.5,0.5,0.5]`，确认按 Z 轴旋转生效。

#### 范例

```python
# 定义原点
origin = [0.0, 0.0, 0.0]
# 定义转轴方向
normal = [1.0, 0.0, 0.0]
# 对组号位于3和5之间的单元，沿着设定的原点及转轴旋转30度
blkdyn.RotateGrid(30.0, origin, normal, 3, 5)
```

<!--HJS_blkdyn_ZoomGrid-->

### ZoomGrid方法

#### 说明

将指定组号范围内的网格坐标按给定原点进行缩放。

#### 格式定义

blkdyn.ZoomGrid(fArrayOrigin, fZoomValue, iGroupLow, iGroupUp)

#### 参数

*fArrayOrigin*（`list[float, float, float]`，长度固定为 3）：缩放中心坐标（单位：m）。

*fZoomValue*（`float`）：缩放倍数。

*iGroupLow*、*iGroupUp*（`int`）：施加缩放的组号下限及上限。

#### 备注

**2026-08-28 实测**：对 `2×2×2` 的最小砖块网格调用 `blkdyn.ZoomGrid([0, 0, 0], 2, 1, 1)` 后，第 1 号单元体心从 `[0.5, 0.5, 0.5]` 变为 `[1.0, 1.0, 1.0]`，说明参数顺序确为“原点在前、缩放倍数在后”。旧写法 `blkdyn.ZoomGrid(fZoomValue, fArrayCoord, ...)` 会在 Python 绑定层直接报 `TypeError`。

#### 范例

```python
# 以原点为中心，对组号 1 的网格整体放大 2 倍
blkdyn.ZoomGrid([0.0, 0.0, 0.0], 2.0, 1, 1)
```

<!--HJS_blkdyn_ShrinkGrid-->

### ShrinkGrid方法

#### 说明

当某单元的组号位于组号下限及组号上限之间（包含下限及上限）时，对该单元沿着自身的体心进行缩进。

#### 格式定义

blkdyn.ShrinkGrid(fCoeff, iGroupLow, iGroupUp)

#### 参数

*fCoeff*（`float`）：缩进比例因子（0-1之间），当取0.0表示不缩进，当取1时表示100%缩进（全部凝结至体心）。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

**2026-08-28 实测**：在最小砖块网格上调用 `blkdyn.ShrinkGrid(0.5, 1, 1)`，函数返回 `None`；第 1 号节点由 `[0,0,0]` 变为 `[0.25,0.25,0.25]`，第 27 号节点由 `[2,2,2]` 变为 `[1.75,1.75,1.75]`，确认网格收缩生效。

#### 范例

```python
# 将组号为2及3的单元向各自的体心缩进0.1倍
blkdyn.ShrinkGrid(0.1, 2, 3)
```

<!--HJS_blkdyn_SetGroupByID-->

### SetGroupByID方法

#### 说明

将单元序号在小标号与大标号之间的单元设定为对应的组。

#### 格式定义

blkdyn.SetGroupByID(iGroup, iIDLow, iIDUp)

#### 参数

*iGroup*（`int`）：要设置的组号。

*iIDLow*（`int`）：单元序号的小标号。

*iIDUp*（`int`）：单元序号的大标号。

#### 备注

单元的ID号从1开始。

**2026-08-28 实测**：在 `2×2×2` 最小砖块网格上调用 `blkdyn.SetGroupByID(3, 2, 4)`，函数返回 `None`；读回组号为 `[1,3,3,3,1,1,1,1]`，确认按单元 ID 范围分组生效。

#### 范例

```python
# 将单元ID号为5-1500之间的单元设置为组3
blkdyn.SetGroupByID(3, 5, 1500)
```

<!--HJS_blkdyn_SetGroupByCoord-->

### SetGroupByCoord方法

#### 说明

当单元体心坐标位于给定坐标范围内时，将该单元设置为指定组号。

#### 格式定义

blkdyn.SetGroupByCoord(iGroup, x, y, z)

#### 参数

*iGroup*（`int`）：选择要设置的组号。

*x*（`list[float, float]`，长度固定为 2）：x 坐标下限与上限（单位：m）。

*y*（`list[float, float]`，长度固定为 2）：y 坐标下限与上限（单位：m）。

*z*（`list[float, float]`，长度固定为 2）：z 坐标下限与上限（单位：m）。

#### 备注

**2026-08-28 实测**：
- 正确写法为 `blkdyn.SetGroupByCoord(3, [0, 1], [0, 2], [0, 2])`；
- 在 `2×2×2` 最小砖块网格上，上式会把体心 `x≤1` 的前 4 个单元重分组为 `3`；
- 旧文档中的 6 个标量写法 `blkdyn.SetGroupByCoord(3, x0, x1, y0, y1, z0, z1)` 会直接报 `TypeError`。

#### 范例

```python
# 将坐标范围内的单元设置为组 3
blkdyn.SetGroupByCoord(3, [0.0, 1.0], [0.0, 2.0], [0.0, 2.0])
```

<!--HJS_blkdyn_SetGroupByPlane-->

### SetGroupByPlane方法

#### 说明

当某单元的体心位于某面的上方或下方时，将该单元设置为对应的组。

#### 格式定义

blkdyn.SetGroupByPlane(iGroup, fArrayNormal, fArrayOrigin, ifAbove)

#### 参数

*iGroup*（`int`）：选择要设置的组号。

*fArrayNormal*（`list[float, float, float]`，长度固定为 3）：面的单位法向。

*fArrayOrigin*（`list[float, float, float]`，长度固定为 3）：面的原点坐标（单位：m）。

*ifAbove*（`bool`）：上下标识符；为 `True` 时选择位于面法向一侧的单元，为 `False` 时选择另一侧的单元。

#### 备注

**2026-08-28 实测**：在 `2×2×2` 最小砖块网格上，`blkdyn.SetGroupByPlane(3, [1, 0, 0], [1, 0, 0], True)` 会把体心 `x≥1` 的后 4 个单元重分组为 `3`。

#### 范例

```python
# 将体心位于 x=1 平面法向正侧的单元设定为组 3
normal = [1.0, 0.0, 0.0]
origin = [1.0, 0.0, 0.0]
blkdyn.SetGroupByPlane(3, normal, origin, True)
```

<!--HJS_blkdyn_SetGroupByCylinder-->

### SetGroupByCylinder方法

#### 说明

将体心位于某一空心圆柱内的单元设置为特定组。

#### 格式定义

blkdyn.SetGroupByCylinder(iGroup, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*iGroup*（`int`）：选择要设置的组号。

*x0*、*y0*、*z0*（`float`）：圆柱轴线某一端的坐标（单位：m）。

*x1*、*y1*、*z1*（`float`）：圆柱轴线另一端的坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

**2026-08-28 实测**：在 `2×2×2` 最小砖块网格上调用 `blkdyn.SetGroupByCylinder(3, 0,0,0, 0,0,2, 0,0.8)`，函数返回 `None`；读回组号为 `[3,3,1,1,1,1,1,1]`，确认按圆柱范围分组生效。

#### 范例

```python
blkdyn.SetGroupByCylinder(3, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.2, 0.8)
```

<!--HJS_blkdyn_SetGroupByTable-->

### SetGroupByTable方法

#### 说明

以Table 中的坐标数据作为非规则封闭多边形，如果单元体心位于封闭多边形内部，则设定该单元为设定的组号。

#### 格式定义

blkdyn.SetGroupByTable(iGroup, strTableName)

#### 参数

*iGroup*（`int`）：选择要设置的组号。

*strTableName*（`str`）：Table 表格的名字。使用 Table 进行范围选择时，应先借助 `blkdyn.CreateTable()` 建立 table 表格。Table 中的坐标数据应按照顺时针或逆时针书写。

#### 备注

**2026-08-28 实测**：先调用 `blkdyn.CreateTable(1, "t_rect", 4, [[0,0,0],[1.1,0,0],[1.1,2.1,0],[0,2.1,0]])`，再调用 `blkdyn.SetGroupByTable(6, "t_rect")`，函数返回 `0`；读回组号为 `[6,6,6,6,1,1,1,1]`。注意 `CreateTable` 的坐标必须是二维三坐标列表，传一维坐标数组会报 `ValueError: 坐标点个数与TotalCoordNo不匹配`。

#### 范例

```python
# 将名字为"table1"的表格中的数据框选的单元设定为组号1。
blkdyn.SetGroupByTable(1,"table1")
```

<!--HJS_blkdyn_SetGroupByGroup-->

### SetGroupByGroup方法

#### 说明

将位于组号下限及上限（含下限及上限）之间的单元重新设定为新的组。

#### 格式定义

blkdyn.SetGroupByGroup(iGroup, iGroupLow, iGroupUp)

#### 参数

*iGroup*（`int`）：要设置的组号。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

**2026-08-28 实测**：先调用 `blkdyn.SetGroupByID(2, 1, 2)`，再调用 `blkdyn.SetGroupByGroup(5, 2, 2)`，函数返回 `None`；读回组号由 `[2,2,1,1,1,1,1,1]` 变为 `[5,5,1,1,1,1,1,1]`，确认按旧组号范围重分组生效。

#### 范例

```python
blkdyn.SetGroupByGroup(5, 1, 4)
```

<!--HJS_blkdyn_SetGroupByPlaneAndGroup-->

### SetGroupByPlaneAndGroup方法

#### 说明

当某面穿过某单元且该单元组号位于给定范围内时，将该单元设置为新的组号。

#### 格式定义

blkdyn.SetGroupByPlaneAndGroup(iGroup, fArrayNormal, fArrayOrigin, iGroupLow, iGroupUp)

#### 参数

*iGroup*（`int`）：要设置的新组号。

*fArrayNormal*（`list[float, float, float]`，长度固定为 3）：面的单位法向。

*fArrayOrigin*（`list[float, float, float]`，长度固定为 3）：面的原点坐标（单位：m）。

*iGroupLow*、*iGroupUp*（`int`）：选择组号范围的下限与上限。

#### 备注

**2026-08-28 实测**：先把 1-4 号单元改成组 2，再调用 `blkdyn.SetGroupByPlaneAndGroup(5, [1, 0, 0], [1, 0, 0], 2, 2)`，会把其中被 `x=1` 平面穿过的这 4 个单元重分组为 `5`。

#### 范例

```python
normal = [1.0, 0.0, 0.0]
origin = [1.0, 0.0, 0.0]
blkdyn.SetGroupByPlaneAndGroup(5, normal, origin, 2, 2)
```

<!--HJS_blkdyn_SetGroupByLength-->

### SetGroupByLength方法

#### 说明

将单元的最小尺寸位于下限及上限之间的单元设定为特定的组号。

#### 格式定义

blkdyn.SetGroupByLength(iGroup, fLengthLow, fLengthUp)

#### 参数

*iGroup*（`int`）：选择要设置的组号。

*fLengthLow*（`float`）：边长或某一点到对面距离的下限值。（单位：m）。

*fLengthUp*（`float`）：边长或某一点到对面距离的上限值。（单位：m）。

#### 备注

该接口函数主要用于对一些特殊尺寸的单元做处理，如可用该函数找到过于畸形的单元，并通过其他接口函数进行删除处理等。

**2026-08-28 实测**：在 `2×2×2` 最小砖块网格上调用 `blkdyn.SetGroupByLength(5, 0.0, 2.0)`，函数返回 `None`；读回 1-8 号单元组号均变为 `5`，确认可按尺寸范围分组。

#### 范例

```python
# 将单元尺寸为0-1e-4m之间的单元设定为组5
blkdyn.SetGroupByLength(5,0.0,1e-4)
```

<!--HJS_blkdyn_SetGroupByLine-->

### SetGroupByLine方法

#### 说明

当单元被指定线段穿过，且距离容差满足要求时，将该单元设置为新的组号。

#### 格式定义

blkdyn.SetGroupByLine(iGroup, fcoord1, fcoord2, ftol)

#### 参数

*iGroup*（`int`）：要设置的新组号。

*fcoord1*（`list[float, float, float]`，长度固定为 3）：线段起点坐标（单位：m）。

*fcoord2*（`list[float, float, float]`，长度固定为 3）：线段终点坐标（单位：m）。

*ftol*（`float`）：线段搜索容差。

#### 备注

**2026-08-28 实测**：
- 正确写法为 `blkdyn.SetGroupByLine(5, [0.5, 0.5, 0.5], [0.5, 0.5, 1.5], 0.1)`；
- 在 `2×2×2` 最小砖块网格上，上式会把前两个单元重分组为 `5`；
- 旧文档中的“7 个标量 + `ftol=None` 可省略”写法不成立：少传 `ftol` 或把两端点拆成 6 个标量，都会直接报 `TypeError`。

#### 范例

```python
blkdyn.SetGroupByLine(5, [0.5, 0.5, 0.5], [0.5, 0.5, 1.5], 0.1)
```

<!--HJS_blkdyn_SetGroupByCircle-->

### SetGroupByCircle方法

#### 说明

当单元被指定圆面控制到时，对相应单元重新分组。

#### 格式定义

blkdyn.SetGroupByCircle(iGroup, frad, fcenter, fnormal)

#### 参数

*iGroup*（`int`）：要设置的新组号。

*frad*（`float`）：圆面半径（单位：m）。

*fcenter*（`list[float, float, float]`，长度固定为 3）：圆心坐标（单位：m）。

*fnormal*（`list[float, float, float]`，长度固定为 3）：圆面法向。

#### 备注

**2026-08-28 实测**：`blkdyn.SetGroupByCircle(6, 0.6, [0.5, 0.5, 0.5], [0, 0, 1])` 可正常执行，并在最小砖块网格上把第 1 号单元重分组为 `6`。旧文档中的“圆心与法向拆成 6 个标量”写法不适用于 Python 绑定。

#### 范例

```python
blkdyn.SetGroupByCircle(6, 0.6, [0.5, 0.5, 0.5], [0.0, 0.0, 1.0])
```

<!--HJS_blkdyn_SetGroupBySphere-->

### SetGroupBySphere方法

#### 说明

当单元体心位于内外同心球之间时，对相应单元进行重新分组。

#### 格式定义

blkdyn.SetGroupBySphere(iGroup, fCenter, fRad1, fRad2)

#### 参数

*iGroup*（`int`）：新的组号。

*fCenter*（`list[float, float, float]`，长度固定为 3）：球心坐标（单位：m）。

*fRad1*（`float`）：球的内半径（单位：m）。

*fRad2*（`float`）：球的外半径（单位：m）。

#### 备注

**2026-08-28 实测**：`blkdyn.SetGroupBySphere(7, [0.5, 0.5, 0.5], 0, 0.2)` 可正常执行，并在最小砖块网格上把第 1 号单元重分组为 `7`。旧文档中的球心三坐标拆成 3 个标量的写法不适用于 Python 绑定。

#### 范例

```python
# 新组号为 7，球心 [0.5, 0.5, 0.5]，内半径 0 m，外半径 0.2 m
blkdyn.SetGroupBySphere(7, [0.5, 0.5, 0.5], 0.0, 0.2)
```

<!--HJS_blkdyn_RandomizeGridByCoord-->

### RandomizeGridByCoord方法

#### 说明

对相应坐标范围内的网格节点的坐标进行随机，以产生随机网格。

#### 格式定义

blkdyn.RandomizeGridByCoord(strDirectName, fCoeff, x0, x1, y0, y1, z0, z1)

#### 参数

*strDirectName*（`str`）：表示节点坐标的随机方向，共包含x、y、z、xy、yz、zx、xyz等7种表述，字符串中最多三个字母。

*fCoeff*（`float`）：随机幅度，即节点离开原始位置的最大距离（单位：m）。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

如为离散型网格的节点随机，随机可能会出现网格彼此重叠的现象。

**2026-08-28 实测**：在最小砖块网格上调用 `blkdyn.RandomizeGridByCoord("xyz", 0.2, -1, 3, -1, 3, -1, 3)`，函数返回 `None`；读回第 14 号节点由 `[1,1,1]` 变为约 `[0.989,1.050,1.015]`，确认节点随机扰动生效。

#### 范例

```python
# 将设定范围内的节点在xy两个方向进行随机，随机的最大尺度为0.2m
blkdyn.RandomizeGridByCoord("xy", 0.2, -1e5,1e5,0.1,0.5,-1e5,1e5)
```

<!--HJS_blkdyn_RandomizeGridByGroup-->

### RandomizeGridByGroup方法

#### 说明

对某一特定组号的单元节点进行随机，以便产生随机网格。

#### 格式定义

blkdyn.RandomizeGridByGroup(strDirectName, fCoeff, iGroup)

#### 参数

*strDirectName*（`str`）：表示节点坐标的随机方向，共包含x、y、z、xy、yz、zx、xyz等7种表述，字符串中最多三个字母。

*fCoeff*（`float`）：随机幅度，即节点离开原始位置的最大距离（单位：m）。

*iGroup*（`int`）：单元的组号。

#### 备注

如为离散型网格的节点随机，随机可能会出现网格彼此重叠的现象。

**2026-08-28 实测**：在最小砖块网格上调用 `blkdyn.RandomizeGridByGroup("xyz", 0.2, 1)`，函数返回 `None`；读回第 14 号节点由 `[1,1,1]` 变为约 `[1.296,0.883,0.830]`，确认按组号扰动节点生效。

#### 范例

```python
# 对组号为3的单元节点在xy两个方向进行随机，随机的最大尺度为0.01m
blkdyn.RandomizeGridByGroup("xy", 0.01, 3)
```

<!--HJS_blkdyn_RandomizeGroupByElem-->

### RandomizeGroupByElem方法

#### 说明

对某一特定组号的单元进行随机分组。

#### 格式定义

blkdyn.RandomizeGroupByElem(iTotal, fArrayValue, iMainGroup)

#### 参数

*iTotal*（`int`）：随机分组的组数。

*fArrayValue*（`list[float, ...]`）：每组的随机比例由此数组决定。数组个数应与*iTotal*一致，且各元素的和应该为1.0（即所有随机比例的之和为100%）。

*iMainGroup*（`int`）：需要进行随机的组号。

#### 备注

**2026-08-28 实测**：在 `2×2×2` 最小砖块网格上调用 `blkdyn.RandomizeGroupByElem(3, [0.3, 0.5, 0.2], 1)`，函数返回 `None`；读回 1-8 号单元组号在 `2/3/4` 之间随机分布。若 `fArrayValue` 之和不为 `1.0`，stdout 会打印比例和错误提示，但函数仍不抛异常。

#### 范例

```python
# 设置随机分组的组数为3
total = 3
# 设置3组的占比分别为0.3、0.5、0.2
value = [0.3,0.5,0.2]
# 对组号为1的单元进行随机分组操作
blkdyn.RandomizeGroupByElem(total, value, 1)
```

<!--HJS_blkdyn_RandomizeGroupByBall-->

### RandomizeGroupByBall方法

#### 说明

基于随机产生的圆或球，将特定组号的单元分成若干组，每个圆或球所包含的单元为一个新的组。

#### 格式定义

blkdyn.RandomizeGroupByBall(fRadMin, fRadMax, fEmbed, iTotalNo, iMainGroup)

#### 参数

*fRadMin*（`float`）：球的最小半径。

*fRadMax*（`float`）：球的最大半径。

*fEmbed*（`float`）：允许嵌入的量，正值表示允许嵌入的量，负值表示不允许嵌入的量（两球之间的Gap 量）。

*iTotalNo*（`int`）：产生的球总数（如果产生球时迭代10000 步还没有产生新的球，自动退出，由此球的总数小于*iTotalNo*）。

*iMainGroup*（`int`）：需要开展随机的单元组号。

#### 备注

当组号为*iMainGroup*的某单元的任意节点坐标位于随机生成的某圆或球的内部（含边界）时，即将该单元设定为对应的组号。每一个球体所包含的单元为一个新的组号。

**2026-08-28 实测**：在 `2×2×2` 最小砖块网格上调用 `blkdyn.RandomizeGroupByBall(0.8, 1.0, 0.1, 3, 1)`，函数返回 `None`；读回组号出现 `2/3/4`，确认可按随机球体重分组。若球半径过小，可能返回 `None` 但所有单元仍保持原组号，需要读回组号判断是否实际分到球内。

#### 范例

```python
# 产生100个半径为0.2m到0.5m随机分布且彼此间距均大于0.01m的球体，并将组1对应的单元按照100个球体的空间位置进行随机分组。
blkdyn.RandomizeGroupByBall(0.2, 0.5, -0.01, 100, 1)
```

<!--HJS_blkdyn_RandomizeGroupByNode-->

### RandomizeGroupByNode方法

#### 说明

以某一节点为中心，将包含该节点的所有单元设定为一个组。

#### 格式定义

blkdyn.RandomizeGroupByNode(iMainGroup)

#### 参数

*iMainGroup*（`int`）：对指定组的单元进行组号随机。

#### 备注

只有当与某节点相关的所有单元均未被分组时才对该节点所关联的单元进行分组。

**2026-08-28 实测**：在 `2×2×2` 最小砖块网格上调用 `blkdyn.RandomizeGroupByNode(1)`，函数返回 `None`；读回 1-8 号单元组号变为 `[2,3,4,5,6,7,8,9]`，确认按节点关联关系重分组生效。

#### 范例

```python
blkdyn.RandomizeGroupByNode(1)
```

<!--HJS_blkdyn_CreateLocalCoordSys-->

### CreateLocalCoordSys方法

#### 说明

创建局部坐标系。

#### 格式定义

blkdyn.CreateLocalCoordSys(IdNo, OriginCoord, NormDir, TanDir1)

#### 参数

*IdNo*（`int`）：局部坐标系的 ID 序号，从 1 开始。

*OriginCoord*（`list[float, float, float]`，长度固定为 3）：局部坐标系原点坐标。

*NormDir*（`list[float, float, float]`，长度固定为 3）：局部坐标系法向单位向量。

*TanDir1*（`list[float, float, float]`，长度固定为 3）：局部坐标系的第一个切向单位向量。

#### 备注

**2026-08-28 实测**：`blkdyn.CreateLocalCoordSys(1, [0, 0, 0], [0, 0, 1], [1, 0, 0])` 返回 `0`。

#### 范例

```python
blkdyn.CreateLocalCoordSys(1, [0.0, 0.0, 0.0], [0.0, 0.0, 1.0], [1.0, 0.0, 0.0])
```

<!--HJS_blkdyn_CreateTable-->

### CreateTable方法

#### 说明

创建表格。

#### 格式定义

blkdyn.CreateTable(IdNo, sTname, TotalCoordNo, mafCoord)

#### 参数

*IdNo*（`int`）：Table 的序号，从 1 开始。

*sTname*（`str`）：Table 的名字。

*TotalCoordNo*（`int`）：Table 中坐标点个数。

*mafCoord*（`list[[float, float, float], ...]`，二维列表）：Table 中的坐标点列表；每个坐标点为一个三元组 `[x, y, z]`。

#### 备注

（1）圈闭多边形时，`mafCoord` 中的坐标应按顺时针或逆时针排列。

（2）**2026-08-28 实测**：`blkdyn.CreateTable(1, "t1", 4, [[0,0,0],[1,0,0],[1,2,0],[0,2,0]])` 返回 `0`，随后可被 `blkdyn.SetGroupByTable(...)` 正常使用。

#### 范例

```python
coord = [
    [0.0, 0.0, 0.0],
    [1.0, 0.0, 0.0],
    [1.0, 2.0, 0.0],
    [0.0, 2.0, 0.0],
]
blkdyn.CreateTable(1, "t1", 4, coord)
```

<!--HJS_blkdyn_ResetElemCell-->

### ResetElemCell方法

#### 说明

重置单元胞。

#### 格式定义

blkdyn.ResetElemCell()

#### 参数

无。

#### 备注

**2026-08-28 实测**：在最小砖块网格上调用 `blkdyn.ResetElemCell()` 返回 `0`。后续调用 `blkdyn.SearchElemInCell(fMinX, ..., fMaxZ)` 前，建议先执行一次该函数，避免基于旧单元胞信息搜索。

#### 范例

```python
blkdyn.ResetElemCell()
```

<!--HJS_blkdyn_SetBlockErosionValueByGroup-->

### SetBlockErosionValueByGroup方法

#### 说明

按组设置块体侵蚀值。

#### 格式定义

blkdyn.SetBlockErosionValueByGroup(fPara1, fPara2, iGrpL, iGrpU)

#### 参数

*fPara1*（`float`）：侵蚀相关参数 1。

*fPara2*（`float`）：侵蚀相关参数 2。

*iGrpL*（`int`）：施加范围的组号下限。

*iGrpU*（`int`）：施加范围的组号上限。

#### 备注

**2026-08-28 实测**：`blkdyn.SetBlockErosionValueByGroup(0.1, 0.2, 1, 1)` 返回 `0`，Python 绑定层和内核均未报错。

> 待确认：`fPara1`、`fPara2` 的具体物理含义与单位，当前文档来源中未找到更明确说明，暂保留真实签名参数名，不自行扩写。

#### 范例

```python
blkdyn.SetBlockErosionValueByGroup(0.1, 0.2, 1, 1)
```

<!--HJS_blkdyn_SetErosionPara-->

### SetErosionPara方法

#### 说明

设置单元溶蚀/侵蚀相关参数。

#### 格式定义

blkdyn.SetErosionPara(fPara1, fPara2)
blkdyn.SetErosionPara(fPara1, fPara2, iGroup)
blkdyn.SetErosionPara(fPara1, fPara2, iGroupLow, iGroupUp)

#### 参数

*fPara1*（`float`）：侵蚀相关参数 1。

*fPara2*（`float`）：侵蚀相关参数 2。

**方式二新增参数**：

*iGroup*（`int`）：目标组号。

**方式三新增参数**：

*iGroupLow*（`int`）：目标组号下限。

*iGroupUp*（`int`）：目标组号上限。

#### 备注

**2026-08-28 实测**：上述 3 种重载在最小砖块网格上均可直接调用，不会抛异常，也未观察到 stdout 的失败提示。应按“3 种重载”理解，而不是把后两个组号参数视为随意可省略的可选项。

> 待确认：`fPara1`、`fPara2` 的具体物理含义与单位，当前文档来源中未找到更明确说明，暂保留真实签名参数名，不自行扩写。

#### 范例

```python
blkdyn.SetErosionPara(0.1, 0.2)
blkdyn.SetErosionPara(0.1, 0.2, 1)
blkdyn.SetErosionPara(0.1, 0.2, 1, 3)
```

<!--HJS_blkdyn_SetMatBySat-->

### SetMatBySat方法

#### 说明

按饱和度设置材料。

#### 格式定义

blkdyn.SetMatBySat(density, young, poisson, cohesion, tension, friction, dilation, groupL, groupU)

#### 参数

*density*（`float`）：材料密度（单位：kg/m<sup>3</sup>）。

*young*（`float`）：弹性模量（单位：Pa）。

*poisson*（`float`）：泊松比。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*tension*（`float`）：抗拉强度（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：°）。

*dilation*（`float`）：剪胀角（单位：°）。

*groupL*（`int`）：施加范围的组号下限。

*groupU*（`int`）：施加范围的组号上限。

#### 备注

**2026-08-28 实测**：在未开启孔隙渗流选项的最小砖块网格上，调用
`blkdyn.SetMatBySat(1000, 2e9, 0.25, 1e6, 5e5, 30, 5, 1, 1)`
时，stdout 会打印：`Error! Pore seepage model option "Config_PoreSeepage" should be opened first.`，函数返回 `-1`，且单元材料值不会被改写。

因此该接口虽然签名明确，但**必须先满足孔隙渗流相关前置开关**，不能把“返回了一个整数”误判为设置成功。

#### 范例

> 待确认：需先在具备孔隙渗流前置设置的模型中进一步核实完整最小示例；当前仅确认真实签名与未满足前置条件时的失败行为。

<!--HJS_blkdyn_SetModelByGroupAndCoord-->

### SetModelByGroupAndCoord方法

#### 说明

按组号和坐标范围设置单元本构模型。

#### 格式定义

blkdyn.SetModelByGroupAndCoord(strModelName, iGrpL, iGrpU, x, y, z)

#### 参数

*strModelName*（`str`，取值见表 3.4，例如 `"none"`、`"linear"`、`"DP"`、`"MC"`、`"SoftenMC"`、`"Joint"`、`"HJC"`、`"MR"`、`"SJRock"`、`"SatRock"` 等）：本构模型名称。

*iGrpL*（`int`）：组号下限。

*iGrpU*（`int`）：组号上限。

*x*（`list[float, float]`，长度固定为 2）：x 坐标下限与上限（单位：m）。

*y*（`list[float, float]`，长度固定为 2）：y 坐标下限与上限（单位：m）。

*z*（`list[float, float]`，长度固定为 2）：z 坐标下限与上限（单位：m）。

#### 备注

**2026-08-28 实测**：
- `blkdyn.SetModelByGroupAndCoord("MC", 1, 1, [0, 1], [0, 2], [0, 2])` 返回 `0`；
- 在 `2×2×2` 最小砖块网格上，上式会把前 4 个单元的 `Model` 值从 `1`（linear）改成 `3`（MC）；
- 旧文档中的 6 个标量坐标写法 `(..., x0, x1, y0, y1, z0, z1)` 不适用于 Python 绑定。

#### 范例

```python
blkdyn.SetModelByGroupAndCoord("MC", 1, 1, [0.0, 1.0], [0.0, 2.0], [0.0, 2.0])
```

<!--HJS_blkdyn_SearchElemInCell-->

### SearchElemInCell方法

#### 说明

搜索某一空间格子内的单元。

#### 格式定义

# 方式一：返回格子内单元总数
blkdyn.SearchElemInCell(fMinX, fMinY, fMinZ, fMaxX, fMaxY, fMaxZ)

# 方式二：以最小/最大坐标数组方式传入
blkdyn.SearchElemInCell(fMin, fMax)

#### 参数

**方式一参数**：

*fMinX*、*fMinY*、*fMinZ*（`float`）：格子最小坐标值（单位：m）。

*fMaxX*、*fMaxY*、*fMaxZ*（`float`）：格子最大坐标值（单位：m）。

**方式二参数**：

*fMin*（`list[float, float, float]`，长度固定为 3）：格子最小坐标。

*fMax*（`list[float, float, float]`，长度固定为 3）：格子最大坐标。

#### 备注

（1）**2026-08-28 实测**：在 `2×2×2` 最小砖块网格上，先执行 `blkdyn.ResetElemCell()`，再调用 `blkdyn.SearchElemInCell(0, 0, 0, 2, 2, 2)`，可返回 `8`。

（2）该函数可与 `blkdyn.GetElemIdInCell(iComp)` 连用，逐个取回搜索到的单元 ID。

（3）**2026-08-28 实测异常**：pybind11 同时暴露了 `blkdyn.SearchElemInCell(fMin, fMax)` 这一列表重载，但在本机 CDEM473 环境下调用该重载时，Python 进程会异常结束：未抛 Python 异常、无返回值、进程退出码为 `1`。因此当前仅建议使用 6 个标量参数的重载。

#### 范例

```python
# 搜索控制盒内的单元总数
blkdyn.ResetElemCell()
totalno = blkdyn.SearchElemInCell(0, 0, 0, 2, 2, 2)
for i in range(1, totalno + 1):
    elem_id = blkdyn.GetElemIdInCell(i)
    print(elem_id)
```

<!--HJS_blkdyn_UpdateJointMesh-->

### UpdateJointMesh方法

#### 说明

更新节理网格。

#### 格式定义

blkdyn.UpdateJointMesh()

#### 参数

无。

#### 备注

**2026-08-28 实测**：在最小砖块网格上可直接调用，未抛异常，也未观察到 stdout 的失败提示。

> 待确认：要观察其真实几何效果，仍需配合已经生成节理网格的模型环境继续验证。

#### 范例

```python
blkdyn.UpdateJointMesh()
```

<!--HJS_blkdyn_UpdateIFaceMesh-->

### UpdateIFaceMesh方法

#### 说明

更新界面网格。

#### 格式定义

blkdyn.UpdateIFaceMesh()

#### 参数

无。

#### 备注

**2026-08-28 实测**：在最小砖块网格上可直接调用，未抛异常，也未观察到 stdout 的失败提示。

> 待确认：要观察其真实几何效果，仍需配合已经生成界面网格的模型环境继续验证。

#### 范例

```python
blkdyn.UpdateIFaceMesh()
```
