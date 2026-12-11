<!--HJS_blkdyn_Static_Boundary_Set-->

## 一般初边值条件设置

工程人员常用接口：根据点，线，面，组号，坐标设计的边界接口函数

一般初边值条件设置中提供了节点速度的固定及解除，静态节点力、面力及速度边界条件的施加，重力的施加，节点速度、位移、应力及孔隙压力的初始化等，函数列表见表3.11。

<center>表3.11一般初边值条件设置的相关函数</center>

<table>
      <tr>
        <th> 序号 </th><th>方法</th><th>说明</th>
    </tr>
         <td>1</td><td>FixV</td><td rowspan=8>将设定范围内的节点速度分量固定为某一设定值。</td>
    </tr>
        <td>2</td><td>FixVByCoord</td>
    </tr>
        <td>3</td><td>FixVByCylinder</td>
    </tr>
        <td>4</td><td>FixVByPlane</td>
    </tr>
        <td>5</td><td>FixVByGroupInterface</td>
    </tr>
        <td>6</td><td>FixBoundVByCoord</td>
    </tr>
        <td>7</td><td>FixVAuto</td>
    </tr>
        <td>8</td><td>FixVByBoundLimit</td>
    </tr>
        <td>9</td><td>FreeV</td><td rowspan=4>解除设定范围内的节点速度约束。</td>
    </tr>
        <td>10</td><td>FreeVByCoord</td>
    </tr>
        <td>11</td><td>FreeVByCylinder</td>
    </tr>
        <td>12</td><td>FreeVByPlane</td>
    </tr>
        <td>13</td><td>ApplyGravity</td><td>施加重力。</td>
    </tr>
        <td>14</td><td>ApplyReactForceByCoord</td><td>施加约束反力。</td>
    </tr>
         <td>15</td><td>ApplyConditionByCoord</td><td rowspan=5>设置单元、节点的静态边界条件，包括设置节点速度、节点力及单面面力等。</td>
    </tr>
        <td>16</td><td>ApplyConditionByPlane</td>
    </tr>
        <td>17</td><td>ApplyConditionByCylinder</td>
    </tr>
        <td>18</td><td>ApplyConditionByGroupAndCoord</td>
    </tr>
        <td>19</td><td>ApplyConditionBySphere</td>
    </tr>
         <td>20</td><td>InitConditionByCoord</td><td rowspan=2>设初始化设定范围内的单元（节点）的速度、位移、正应力、剪应力或孔隙压力。</td>
    </tr>
        <td>21</td><td>InitConditionByGroup</td>
    </tr>
        <td>22</td><td>ApplyRotateCondition</td><td>对设定的单元施加转动条件。</td>
    </tr>
         <td>23</td><td>SetSpringBoundByCoord</td><td rowspan=2>施加弹簧边界条件（包含全局坐标弹簧及局部坐标弹簧两种模式）。</td>
    </tr>
        <td>24</td><td>SetSpringBoundByPlane</td>
    </tr>
        <td>25</td><td>SetSpringBoundState</td><td>设置弹簧边界的工作状态。</td>
    </tr>
        <td>26</td><td>InitialBlockState</td><td>初始化单元及解除面的塑性指示器（清零）。</td>
    </tr>
        <td>27</td><td>CalElemStiffMatrix</td><td>	计算单元的刚度矩阵（当应力计算模式为有限元或弹簧元时必须执行该函数）。</td>
    </tr>
         <td>28</td><td>ClearStress</td><td rowspan=3>对设定范围内的单元的应力及解除力进行清除。</td>
    </tr>
        <td>29</td><td>ClearStressByGroup</td>
    </tr>
        <td>30</td><td>ClearStressByCylinder</td>
    </tr>
        <td>31</td><td>SetSimpleHyFracPram</td><td>设置简单水力压裂参数。</td>
    </tr>
        <td>31b</td><td>SetSimpleHydrFracPram</td><td>设置简单水力压裂参数（另一独立接口，参数与 SetSimpleHyFracPram 不同）。</td>
    </tr>
        <td>32</td><td>SetFluidLevelBound</td><td>设置液位线的空间位置，便于进行孔隙压力计算。</td>
    </tr>
        <td>33</td><td>SetRigidPartByCoord</td><td rowspan=3>将刚性部分的设置，设置后对应的单元不执行力学计算，仅提供固定边界。</td>
    </tr>
        <td>34</td><td>SetRigidPartByElem</td>
    </tr>
        <td>35</td><td>SetRigidPartByGroup</td>
    </tr>
    </table>
<!--HJS_blkdyn_FixV-->

### FixV方法

#### 说明

固定某一方向坐标范围内的速度值。

#### 格式定义

blkdyn.FixV(strDirection, fValue, RegDir, fLow, fUp)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*RegDir*（`str`，取值 `"x"` / `"y"` / `"z"` 之一）：控制方向字符串。

*fLow*、*fUp*（`float`）：对应控制方向的下限值及上限值（单位：m）。
#### 备注

工程人员常用

#### 范例

```python
# 对x=0m的节点进行三个方向的全约束，设定速度为0。
blkdyn.FixV("xyz", 0.0, "x", -0.001, 0.001)
```

<!--HJS_blkdyn_FixVByCoord-->

### FixVByCoord方法

#### 说明

固定坐标范围内的节点速度。

#### 格式定义

blkdyn.FixVByCoord(strDirection, fValue, x0, x1, y0, y1, z0, z1)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。
#### 备注

工程人员常用接口函数

#### 范例

```python
blkdyn.FixVByCoord("x",0.0, 3, 5, 3, 5, -1, 10)
```

<!--HJS_blkdyn_FixVByCylinder-->

### FixVByCylinder方法

#### 说明

对两个圆柱面范围内的节点速度进行固定

#### 格式定义

blkdyn.FixVByCylinder(strDirection, fValue, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*x0*、*y0*、*z0*（`float`）：圆柱轴线某一端的坐标（单位：m）。

*x1*、*y1*、*z1*（`float`）：圆柱轴线另一端的坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。
#### 备注

工程人员常用

#### 范例

```python
blkdyn.FixVByCylinder("x", 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.2, 0.3)
```

<!--HJS_blkdyn_FixVByPlane-->

### FixVByPlane方法

#### 说明

对某平面内的节点进行速度约束。

#### 格式定义

blkdyn.FixVByPlane(strDirection, fValue, nx, ny, nz, ox, oy, oz, fTolerance)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*nx*、*ny*、*nz*（`float`）：平面法向量的三个分量。

*ox*、*oy*、*oz*（`float`）：平面上一点的坐标（单位：m）。

*fTolerance*（`float`）：容差（单位：m）。

#### 备注

工程人员常用。

**2026-08-28 实测**：旧文档中的列表写法 `blkdyn.FixVByPlane("x", 100, origin, normal, 1e-3)` 会抛出 `TypeError: FixVByPlane(): incompatible function arguments`；按上面的标量展开写法可正常调用。

#### 范例

```python
# 将 x=0 平面附近节点的 x 方向速度固定为 100 m/s
blkdyn.FixVByPlane("x", 100.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1e-3)
```


<!--HJS_blkdyn_FixVByGroupInterface-->

### FixVByGroupInterface方法

#### 说明

对两个组号公共面上的节点施加速度约束。

#### 格式定义

blkdyn.FixVByGroupInterface(strDirection, fValue, iGroup1, iGroup2)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*iGroup1*（`int`）：其中一个块体的组号；表示被施加约束的块体所在组号。

*iGroup2*（`int`）：其中另一个块体的组号；表示与块体具有公共面的块体的组号。若*iGroup1*=*iGroup2*，那么组号为*iGroup1*的块体的所有节点均施加约束；如果*iGroup1*>0，*iGroup2*=0，表示组号为*iGroup1*的块体中无公共面的节点施加约束。
#### 备注

工程人员常用

#### 范例

```python
# 若公共面一侧单元的组号为3，另一侧单元的组号为5，则固定该公共面节点的x方向速度为0。
blkdyn.FixVByGroupInterface("x",0.0, 3, 5)
```

<!--HJS_blkdyn_FixBoundVByCoord-->

### FixBoundVByCoord方法

#### 说明

固定坐标范围内单元自由面上的节点速度。

#### 格式定义

blkdyn.FixBoundVByCoord(strDirection, fValue, x0, x1, y0, y1, z0, z1)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。
#### 备注

工程人员常用

如果单元某面的面心在坐标控制范围之内，且这个面没有邻居面（即为自由面），则将该面上的节点进行约束。

#### 范例

```python
blkdyn.FixBoundVByCoord("x",-0.1, -1e5, 1e5, -1e5, 1e5, -5, 5)
```

<!--HJS_blkdyn_FixVByBoundLimit-->

### FixVByBoundLimit方法

#### 说明

按外边界位置固定节点速度。

#### 格式定义

1. `blkdyn.FixVByBoundLimit(strDirection, fValue, strBoundType)`
2. `blkdyn.FixVByBoundLimit(strDirection, fValue, strBoundType, fTol)`

#### 参数

*strDirection*（`str`）：要固定的速度分量。2026-08-28 实测 `"x"` 可用。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*strBoundType*（`str`，取值 `"xlow"` / `"xup"` / `"ylow"` / `"yup"` / `"zlow"` / `"zup"` 之一）：外边界位置标识。

*fTol*（`float`，可选）：边界识别容差（单位：m）。

#### 备注

**2026-08-28 实测**：

- pybind11 暴露的是两个独立重载，不是“可有可无的占位参数”；
- `blkdyn.FixVByBoundLimit("x", 0.0, "xlow")` 与 `blkdyn.FixVByBoundLimit("x", 0.0, "xup", 1e-3)` 均可正常调用；
- 如果把 *strBoundType* 写成 `"left"` 一类旧字符串，Python 层不会抛异常，但 stdout 会打印 `The region limit string could only be "xlow", "xup","ylow", "yup", "zlow", "zup" !`，属于静默失败。

#### 范例

```python
# 固定最小 x 边界上的 x 方向速度
blkdyn.FixVByBoundLimit("x", 0.0, "xlow")

# 固定最大 x 边界上的 x 方向速度，并显式给出容差
blkdyn.FixVByBoundLimit("x", 0.0, "xup", 1e-3)
```


<!--HJS_blkdyn_FixVAuto-->

### FixVAuto方法

#### 说明

以 Z 轴正方向为地面法向，对模型底部及四周进行约束。

#### 格式定义

blkdyn.FixVAuto(fTol)

#### 参数

*fTol*（`float`）：单元自由面法向与 Z 轴间的容差。

#### 备注

若单元自由面的外法线方向与 Z 轴负方向一致，约束这些自由面的 Z 方向；当单元自由面的外法线方向与 Z 轴垂直，约束该自由面的 X 及 Y 方向。

此脚本函数可用于边坡问题、隧道开挖问题边界条件的快速施加。

**2026-08-28 实测**：`blkdyn.FixVAuto()` 无参调用会抛出 `TypeError: FixVAuto(): incompatible function arguments`；`blkdyn.FixVAuto(1e-3)` 可正常调用并返回 `0`。

#### 范例

```python
blkdyn.FixVAuto(1e-3)
```


<!--HJS_blkdyn_FreeV-->

### FreeV方法

#### 说明

解除坐标范围内的速度约束。

#### 格式定义

blkdyn.FreeV(strDirection, RegDir, fLow, fUp)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：解除约束方向名。

*RegDir*（`str`，取值 `"x"` / `"y"` / `"z"` 之一）：控制方向字符串。

*fLow*、*fUp*（`float`）：对应控制方向的下限值及上限值（单位：m）。
#### 备注

#### 范例

```python
# 对y=0.0的节点进行速度解除。
blkdyn.FreeV("xyz", "y", -0.001, 0.001)
```

<!--HJS_blkdyn_FreeVByCoord-->

### FreeVByCoord方法

#### 说明

解除坐标范围内的速度约束。

#### 格式定义

blkdyn.FreeVByCoord(strDirection, x0, x1, y0, y1, z0, z1)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：解除约束方向名。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。
#### 备注

#### 范例

```python
blkdyn.FreeVByCoord("x", 3, 5, 3, 5, -1, 10)
```

<!--HJS_blkdyn_FreeVByCylinder-->

### FreeVByCylinder方法

#### 说明

解除两个圆柱面范围内的节点速度约束。

#### 格式定义

blkdyn.FreeVByCylinder(strDirection, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：解除约束方向名。

*x0*、*y0*、*z0*（`float`）：圆柱轴线某一端的坐标（单位：m）。

*x1*、*y1*、*z1*（`float`）：圆柱轴线另一端的坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。
#### 备注

#### 范例

```python
blkdyn.FreeVByCylinder("x", 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 5.99, 6.01)
```

<!--HJS_blkdyn_FreeVByPlane-->

### FreeVByPlane方法

#### 说明

解除设定平面内节点的速度约束。

#### 格式定义

blkdyn.FreeVByPlane(strDirection, nx, ny, nz, ox, oy, oz, fTolerance)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：解除约束方向名。

*nx*、*ny*、*nz*（`float`）：平面法向量的三个分量。

*ox*、*oy*、*oz*（`float`）：平面上一点的坐标（单位：m）。

*fTolerance*（`float`）：容差（单位：m）。

#### 备注

**2026-08-28 实测**：旧文档中的列表写法 `blkdyn.FreeVByPlane("x", origin, normal, 1e-3)` 会抛出 `TypeError: FreeVByPlane(): incompatible function arguments`；按上面的标量展开写法可正常调用。

#### 范例

```python
# 解除 x=0 平面附近节点的 x 方向速度约束
blkdyn.FreeVByPlane("x", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1e-3)
```


<!--HJS_blkdyn_ApplyGravity-->

### ApplyGravity方法

#### 说明

施加重力，执行此命令实质上是将模型内每个节点的质量与节点加速度分量相乘，得到三个方向的重力。加入流体后，如果想更新各节点质量，直接调用该函数，所有节点质量便更新为饱和质量。

#### 格式定义

blkdyn.ApplyGravity()

#### 参数

无。
#### 备注

工程人员常用接口函数

当给块体单元赋材料或者修正单元材料时，已经施加了重力；调用本函数后将对所有节点的重力设成零后重新计算一遍重力。

#### 范例

```python
blkdyn.ApplyGravity()
```

<!--HJS_blkdyn_ApplyReactForceByCoord-->

### ApplyReactForceByCoord方法

#### 说明

根据坐标范围，施加约束反力。

#### 格式定义

blkdyn.ApplyReactForceByCoord(strDirection, x0, x1, y0, y1, z0, z1)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 之一）：所施加的反力方向名。

*x0*、*x1*（`float`）：X方向坐标的下限及上限值（单位：m）。

*y0*、*y1*（`float`）：Y方向坐标的下限及上限值（单位：m）。

*z0*、*z1*（`float`）：Z方向坐标的下限及上限值（单位：m）。

#### 备注

工程人员常用接口函数。

执行该命令后，坐标控制范围内的节点反力将作为外力施加至节点上。

#### 范例

```python
blkdyn.ApplyReactForceByCoord("xyz", -0.001, 0.001, -1e5, 1e5, -1e5, 1e5)
```

<!--HJS_blkdyn_ApplyConditionByCoord-->

### ApplyConditionByCoord方法

#### 说明

若单元面心（面力控制）或节点坐标（节点速度及节点力控制）位于坐标范围内，则施加相应的静态边界条件。（注：节点力、面载荷都是累加的）

#### 格式定义

blkdyn.ApplyConditionByCoord(strCondition, xvalue, yvalue, zvalue, x0, x1, y0, y1, z0, z1, fArrayGrad, ifNormal)

#### 参数

*strCondition*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型，包括静态速度、节点力、面力载荷等。

*xvalue*、*yvalue*、*zvalue*（`float`）：全局坐标下三个方向分量的基础值。

*x0*、*x1*（`float`）：选择范围的 x 坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的 y 坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的 z 坐标下限及上限（单位：m）。

*fArrayGrad*（`list[float, float, float, float, float, float, float, float, float]`，长度固定为 9）：表示三个基础值随 x、y、z 坐标变化的梯度；前三个对应 *xvalue* 的变化，中间三个对应 *yvalue* 的变化，最后三个对应 *zvalue* 的变化。

*ifNormal*（`bool`）：是否为法向面力施加。只有当 *strCondition* 为 `"face_force"` 时起作用。

#### 备注

工程人员常用接口函数。

（1）*ifNormal* 只有当 *strCondition* 为 `"face_force"` 时起作用，其他施加类型时不起作用。

（2）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，则三个基础值中只有 *zvalue* 起作用，表示法向面力；对应 9 个梯度中只有最后三个分量起作用。正值表示拉伸，负值表示压缩。

（3）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加，将两个切向分量也施加为切向面力，此时 9 个梯度分量都会起作用。

#### 范例

```python
# 设置 9 个变化梯度
gradient = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

# 若单元面心位于坐标范围内，则施加面力
blkdyn.ApplyConditionByCoord("face_force", 0.0, -1e6, 0.0, -4.0, 4.0, 0.1999, 0.2001, -1.0, 10.0, gradient, False)
```


<!--HJS_blkdyn_ApplyConditionByPlane-->

### ApplyConditionByPlane方法

#### 说明

当单元面心或节点坐标位于某平面内，则对单元面或节点施加对应静态条件。（注：节点力、面载荷都是累加的）

#### 格式定义

blkdyn.ApplyConditionByPlane(strCondition, xvalue, yvalue, zvalue, fArrayNormal, fArrayOrigin, fArrayGrad, fTolerance, ifNormal)

#### 参数

*strCondition*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型，包括静态速度、节点力、面力载荷等。

*xvalue*、*yvalue*、*zvalue*（`float`）：全局坐标下三个方向分量的基础值。

*fArrayNormal*（`list[float, float, float]`，长度固定为 3）：平面法向。

*fArrayOrigin*（`list[float, float, float]`，长度固定为 3）：平面上一点的坐标（单位：m）。

*fArrayGrad*（`list[float, float, float, float, float, float, float, float, float]`，长度固定为 9）：表示三个基础值随 x、y、z 坐标变化的梯度；前三个对应 *xvalue* 的变化，中间三个对应 *yvalue* 的变化，最后三个对应 *zvalue* 的变化。

*fTolerance*（`float`）：容差（单位：m）。

*ifNormal*（`bool`）：是否为法向面力施加。只有当 *strCondition* 为 `"face_force"` 时起作用。

#### 备注

工程人员常用

（1）*ifNormal* 只有当 *strCondition* 为 `"face_force"` 时起作用，其他施加类型时不起作用。

（2）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，则三个基础值中只有 *zvalue* 起作用，表示法向面力；对应 9 个梯度中只有最后三个分量起作用。

（3）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加，将两个切向分量也施加为切向面力，此时 9 个梯度分量都会起作用。

（4）**2026-08-28 实测**：旧文档把三个基础值写成一个三元列表，并把梯度列表放在平面参数前面；按旧写法调用会抛出 `TypeError: ApplyConditionByPlane(): incompatible function arguments`。按上面的真实顺序可正常调用。

#### 范例

```python
# 设定 9 个变化梯度
gradient = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
normal = [1.0, 1.0, 1.0]
origin = [0.0, 2.0, 0.0]

# 若单元面心位于平面内，则在该面施加面力
blkdyn.ApplyConditionByPlane("face_force", 0.0, -1e6, 0.0, normal, origin, gradient, 1e-3, False)
```


<!--HJS_blkdyn_ApplyConditionByCylinder-->

### ApplyConditionByCylinder方法

#### 说明

当单元面心或节点坐标位于两个圆柱面内，则对单元面或节点施加对应静态条件。（注：节点力、面载荷都是累加的）

#### 格式定义

blkdyn.ApplyConditionByCylinder(strCondition, xvalue, yvalue, zvalue, x0, y0, z0, x1, y1, z1, fRad1, fRad2, fArrayGrad, ifNormal)

#### 参数

*strCondition*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型，包括静态速度、节点力、面力载荷等。

*xvalue*、*yvalue*、*zvalue*（`float`）：全局坐标下三个方向分量的基础值。

*x0*、*y0*、*z0*（`float`）：圆柱轴线一端点的坐标（单位：m）。

*x1*、*y1*、*z1*（`float`）：圆柱轴线另一端点的坐标（单位：m）。

*fRad1*、*fRad2*（`float`）：圆柱体内半径及外半径（单位：m）。

*fArrayGrad*（`list[float, float, float, float, float, float, float, float, float]`，长度固定为 9）：表示三个基础值随 x、y、z 坐标变化的梯度；前三个对应 *xvalue* 的变化，中间三个对应 *yvalue* 的变化，最后三个对应 *zvalue* 的变化。

*ifNormal*（`bool`）：是否为法向面力施加。只有当 *strCondition* 为 `"face_force"` 时起作用。

#### 备注

（1）*ifNormal* 只有当 *strCondition* 为 `"face_force"` 时起作用，其他施加类型时不起作用。

（2）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，则三个基础值中只有 *zvalue* 起作用，表示法向面力；对应 9 个梯度中只有最后三个分量起作用。

（3）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加，将两个切向分量也施加为切向面力，此时 9 个梯度分量都会起作用。

（4）**2026-08-28 实测**：旧文档把三个基础值写成一个三元列表，并把梯度列表放在圆柱参数前面；按旧写法调用会抛出 `TypeError: ApplyConditionByCylinder(): incompatible function arguments`。按上面的真实顺序可正常调用。

#### 范例

```python
gradient = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
blkdyn.ApplyConditionByCylinder("face_force", 0.0, -1e6, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.1, 0.2, gradient, False)
```


<!--HJS_blkdyn_ApplyConditionByGroupAndCoord-->

### ApplyConditionByGroupAndCoord方法

#### 说明

若单元面心位于坐标范围内，且单元位于组号范围内，则施加相应的静态边界条件。

#### 格式定义

blkdyn.ApplyConditionByGroupAndCoord(strCondition, xvalue, yvalue, zvalue, GroupL, GroupU, x, y, z, fArrayGrad, ifNormal)

#### 参数

*strCondition*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型，包括静态速度、节点力、面力载荷等。

*xvalue*、*yvalue*、*zvalue*（`float`）：全局坐标下三个方向分量的基础值。

*GroupL*、*GroupU*（`int`）：组号的下限值及上限值。

*x*、*y*、*z*（均为 `list[float, float]`，长度固定为 2，形式 `[下限, 上限]`）：坐标范围（单位：m）。

*fArrayGrad*（`list[float, float, float, float, float, float, float, float, float]`，长度固定为 9）：表示三个基础值随 x、y、z 坐标变化的梯度；前三个对应 *xvalue* 的变化，中间三个对应 *yvalue* 的变化，最后三个对应 *zvalue* 的变化。

*ifNormal*（`bool`）：是否为法向面力施加。只有当 *strCondition* 为 `"face_force"` 时起作用。

#### 备注

工程人员常用接口函数。

（1）采用此接口函数，节点速度与节点力为替换模式、面力为累加模式。

（2）*ifNormal* 只有当 *strCondition* 为 `"face_force"` 时起作用，其他施加类型时不起作用。

（3）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，则三个基础值中只有 *zvalue* 起作用，表示法向面力；对应 9 个梯度中只有最后三个分量起作用。

（4）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加，将两个切向分量也施加为切向面力，此时 9 个梯度分量都会起作用。

（5）**2026-08-28 实测**：旧文档把三个基础值写成一个三元列表，并把坐标范围写成 6 个独立标量；按旧写法调用会抛出 `TypeError: ApplyConditionByGroupAndCoord(): incompatible function arguments`。真实接口要求把 x、y、z 范围分别写成 3 个二元列表。

#### 范例

```python
gradient = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
blkdyn.ApplyConditionByGroupAndCoord("face_force", 0.0, -1e6, 0.0, 1, 11, [-4.0, 4.0], [0.1999, 0.2001], [-1.0, 10.0], gradient, False)
```


<!--HJS_blkdyn_ApplyConditionBySphere-->

### ApplyConditionBySphere方法

#### 说明

若单元面心位于内、外球半径之间，则施加相应的静态边界条件。

#### 格式定义

blkdyn.ApplyConditionBySphere(strCondition, xvalue, yvalue, zvalue, fCenter, frad1, frad2, fArrayGrad, ifNormal)

#### 参数

*strCondition*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型，包括静态速度、节点力、面力载荷等。

*xvalue*、*yvalue*、*zvalue*（`float`）：全局坐标下三个方向分量的基础值。

*fCenter*（`list[float, float, float]`，长度固定为 3）：球心坐标（单位：m）。

*frad1*、*frad2*（`float`）：球的内半径及外半径（单位：m）。

*fArrayGrad*（`list[float, float, float, float, float, float, float, float, float]`，长度固定为 9）：表示三个基础值随 x、y、z 坐标变化的梯度；前三个对应 *xvalue* 的变化，中间三个对应 *yvalue* 的变化，最后三个对应 *zvalue* 的变化。

*ifNormal*（`bool`）：是否为法向面力施加。只有当 *strCondition* 为 `"face_force"` 时起作用。

#### 备注

（1）采用此接口函数，节点速度与节点力为替换模式、面力为累加模式。

（2）*ifNormal* 只有当 *strCondition* 为 `"face_force"` 时起作用，其他施加类型时不起作用。

（3）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，则三个基础值中只有 *zvalue* 起作用，表示法向面力；对应 9 个梯度中只有最后三个分量起作用。

（4）如果施加类型为 `"face_force"` 且 *ifNormal* 为 `True`，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加，将两个切向分量也施加为切向面力，此时 9 个梯度分量都会起作用。

（5）**2026-08-28 实测**：旧文档把三个基础值写成一个三元列表，并把球心拆成 3 个独立标量；按旧写法调用会抛出 `TypeError: ApplyConditionBySphere(): incompatible function arguments`。真实接口要求球心为一个三元列表。

#### 范例

```python
gradient = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
blkdyn.ApplyConditionBySphere("face_force", 0.0, -1e6, 0.0, [0.0, 0.0, 0.0], 0.99, 1.01, gradient, False)
```


<!--HJS_blkdyn_InitConditionByCoord-->

### InitConditionByCoord方法

#### 说明

当单元体心坐标或节点坐标位于坐标控制范围之内，初始化速度、位移、正应力、剪应力或孔隙压力等参数。

#### 格式定义

blkdyn.InitConditionByCoord(strCondition, xvalue, yvalue, zvalue, fArrayGrad, x0, x1, y0, y1, z0, z1)

#### 参数

*strCondition*（`str`，取值 `"velocity"` / `"displace"` / `"stress"` / `"tstress"` / `"fpp"` 之一）：包括初始化速度"velocity"（三个方向）、位移"displace"（三个方向）、正应力"stress"（三个正应力，sxx、syy、szz），剪应力"tstress"（三个剪应力，sxy，syz，szx），孔隙水压力"fpp"（一个值）。

*xvalue*、*yvalue*、*zvalue*（`float`）：**三个独立参数**（不是数组），表示全局坐标下三个方向分量的基础值。

*fArrayGrad*（`list[float, float, float, float, float, float, float, float, float]`，长度固定为9）：表示每个基础值随着x、y、z坐标的变化梯度；前三个对应第一个基础值的变化，中间三个对应第二个基础值的变化，最后三个对应第三个基础值的变化。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。
#### 备注

工程人员常用接口函数。

（1）对应速度、位移及孔隙压力的初始化，控制范围坐标指的是节点坐标；如果对应力进行初始化，控制范围的坐标指的是单元体心。

（2）在初始化位移时，如果已经开启了大变形，则位移初始化后，软件内部对每个节点的初始坐标进行了更新，将当前坐标定义为初始坐标。

（3）如果为初始化孔隙压力，三个基础值中只有第一个值起作用，9个梯度中也只有前三个梯度起作用。

#### 范例

```python
# 定义三个方向基础值
xvalue, yvalue, zvalue = 0.0, 0.0, 0.0
# 定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
# 将控制范围内的位移清零
blkdyn.InitConditionByCoord("displace", xvalue, yvalue, zvalue, gradient, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
```

<!--HJS_blkdyn_InitConditionByGroup-->

### InitConditionByGroup方法

#### 说明

当单元体心坐标或节点坐标位于坐标控制范围之内，初始化速度、位移、正应力、剪应力或孔隙压力等参数。

#### 格式定义

blkdyn.InitConditionByGroup(strCondition, xvalue, yvalue, zvalue, fArrayGrad, iGroupLow, iGroupUp)

#### 参数

*strCondition*（`str`，取值 `"velocity"` / `"displace"` / `"stress"` / `"tstress"` / `"fpp"` 之一）：包括初始化速度"velocity"（三个方向）、位移"displace"（三个方向）、正应力"stress"（三个正应力，sxx、syy、szz），剪应力"tstress"（三个剪应力，sxy，syz，szx），孔隙水压力"fpp"（一个值）。

*xvalue*、*yvalue*、*zvalue*（`float`，**不能合并成一个 list 传**）：全局坐标下三个方向分量的基础值（依次对应 x、y、z 方向）。

*fArrayGrad*（`list[float, float, float, float, float, float, float, float, float]`，长度固定为9）：表示每个基础值随着x、y、z坐标的变化梯度；前三个对应第一个基础值的变化，中间三个对应第二个基础值的变化，最后三个对应第三个基础值的变化。

*iGroupLow*、*iGroupUp*（`int`）：组号范围选择的上下限。
#### 备注

工程人员常用接口函数。

（1）对应速度、位移及孔隙压力的初始化，控制范围坐标指的是节点坐标；如果对应力进行初始化，控制范围的坐标指的是单元体心。

（2）在初始化位移时，如果已经开启了大变形，则位移初始化后，软件内部对每个节点的初始坐标进行了更新，将当前坐标定义为初始坐标。

（3）如果为初始化孔隙压力，三个基础值中只有第一个值起作用，9个梯度中也只有前三个梯度起作用。

#### 范例

```python
# 定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
# 将组号1到3范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", 0.0, 0.0, 0.0, gradient, 1, 3)
```

<!--HJS_blkdyn_ApplyRotateCondition-->

### ApplyRotateCondition方法

#### 说明

对设定组号范围内的单元施加转动条件。

#### 格式定义

blkdyn.ApplyRotateCondition(IDNo, ox, oy, oz, nx, ny, nz, RotaVel, AxialVel, gvx, gvy, gvz, GroupLow, GroupUp)

#### 参数

*IDNo*（`int`）：转动施加序号（从 1 开始）。

*ox*、*oy*、*oz*（`float`）：转动原点坐标（单位：m）。

*nx*、*ny*、*nz*（`float`）：转轴方向的三个分量。

*RotaVel*（`float`）：转动速度（单位：转/秒）。

*AxialVel*（`float`）：轴向速度（单位：m/s）。

*gvx*、*gvy*、*gvz*（`float`）：全局速度三个分量（单位：m/s）。

*GroupLow*、*GroupUp*（`int`）：组号范围选择的下限及上限。

#### 备注

工程人员常用接口函数。

当 `"If_Rota_Use_Nodal_Coord"` 开关为 1 时，*ox*、*oy*、*oz* 为轴向上第一点坐标，*nx*、*ny*、*nz* 为轴线上第二点坐标，软件内部将根据距离自动搜索与两个坐标最近的节点；在计算转动时，将根据两个节点坐标计算法向。

**2026-08-28 实测**：旧文档把原点、法向和全局速度分别写成三个列表；按旧写法调用会抛出 `TypeError: ApplyRotateCondition(): incompatible function arguments`。真实接口要求全部展开为标量。

#### 范例

```python
blkdyn.ApplyRotateCondition(1, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 3.0, 5.0, 3.0, 3.0, 3.0, 1, 100)
```


<!--HJS_blkdyn_SetSpringBoundByCoord-->

### SetSpringBoundByCoord方法

#### 说明

当单元面的面心在坐标控制范围之内，对该面施加弹簧边界。

#### 格式定义

blkdyn.SetSpringBoundByCoord(iType, fk1, fk2, fk3, fx1, fx2, fy1, fy2, fz1, fz2)

#### 参数

*iType*（`int`）：弹簧条件类型，只能为1或2。1表示**局部**坐标系下的弹簧；2表示**全局**坐标系下的弹簧。

*fk1*（`float`）：局部坐标系下，表征切向1单位面积刚度；全局坐标系下，表示X方向单元面积刚度。（单位：Pa/m）

*fk2*（`float`）：局部坐标系下，表征切向2单位面积刚度；全局坐标系下，表示Y方向单元面积刚度。（单位：Pa/m）

*fk3*（`float`）：局部坐标系下，表征法向单位面积刚度；全局坐标系下，表示Z方向单元面积刚度。（单位：Pa/m）

*fx1*、*fx2*（`float`）：X坐标范围的下限及上限（单位：m）。

*fy1*、*fy2*（`float`）：Y坐标范围的下限及上限（单位：m）。

*fz1*、*fz2*（`float`）：Z坐标范围的下限及上限（单位：m）。
#### 备注

只有自由面及没有接触的弹簧面，方面被选中进行施加。

#### 范例

```python
# 根据坐标范围设定边界条件
blkdyn.SetSpringBoundByCoord(1, 1e10, 0, 0, -0.01, 0.01, -100, 100, -100, 100)
```

<!--HJS_blkdyn_SetSpringBoundByPlane-->

### SetSpringBoundByPlane方法

#### 说明

当单元面的面心位于某平面的容差范围内时，施加弹簧边界条件。

#### 格式定义

blkdyn.SetSpringBoundByPlane(iType, fk1, fk2, fk3, fox, foy, foz, fnx, fny, fnz, ftol)

#### 参数

*iType*（`int`）：弹簧条件类型，只能为1或2。1表示**局部**坐标系下的弹簧；2表示**全局**坐标系下的弹簧。

*fk1*（`float`）：局部坐标系下，表征切向1单位面积刚度；全局坐标系下，表示X方向单元面积刚度。（单位：Pa/m）

*fk2*（`float`）：局部坐标系下，表征切向2单位面积刚度；全局坐标系下，表示Y方向单元面积刚度。（单位：Pa/m）

*fk3*（`float`）：局部坐标系下，表征法向单位面积刚度；全局坐标系下，表示Z方向单元面积刚度。（单位：Pa/m）

*fox*、*foy*、*foz*（`float`）：平面内一点的坐标（单位：m）。

*fnx*、*fny*、*fnz*（`float`）：平面法向量的三个分量（可以不是单位法向量，软件内部自动进行归一化）。

*ftol*（`float`）：容差（单位：m）。
#### 备注

只有自由面及没有接触的弹簧面，方面被选中进行施加。

#### 范例

```python
# 根据平面设定弹簧边界条件，原点[0,0,0]，法向[1,1,0]，容差0.01
blkdyn.SetSpringBoundByPlane(2, 0, 0, 1e10, 0, 0,0, 1,1,0, 0.01)
```

<!--HJS_blkdyn_SetSpringBoundState-->

### SetSpringBoundState方法

#### 说明

设置弹簧边界条件的工作状态。

#### 格式定义

blkdyn.SetSpringBoundState(iState, iIDLow, iIDUp)

#### 参数

*iState*（`int`）：弹簧边界状态，只能为0或1，0表示钝化弹簧边界，1表示激活边界。

*iIDLow*、*iIDUp*（`int`）：弹簧边界施加ID号的下限及上限（从1开始）。
#### 备注

弹簧边界的施加ID号从1开始起算，每执行一次弹簧边界的施加操作，ID号增加1。

#### 范例

```python
# 将弹簧边界施加号为1-2号的边界进行钝化
blkdyn.SetSpringBoundState(0, 1, 2)
```

<!--HJS_blkdyn_InitialBlockState-->

### InitialBlockState方法

#### 说明

清除单元及界面上的塑性指示器。

#### 格式定义

blkdyn.InitialBlockState()

#### 参数

无。
#### 备注

#### 范例

```python
# 清除单元及界面上的塑性指示器
blkdyn.InitialBlockState()
```

<!--HJS_blkdyn_CalElemStiffMatrix-->

### CalElemStiffMatrix方法

#### 说明

用于计算每个单元的刚度矩阵（对于四边形、三棱柱及六面体，采用混合离散方式，计算子四面体的刚度阵）。

#### 格式定义

blkdyn.CalElemStiffMatrix()

#### 参数

无。
#### 备注

当单元计算模型为有限元或弹簧元时，必须执行该函数；且必须在核心求解前执行该函数。

#### 范例

```python
# 计算每个单元的刚度矩阵
blkdyn.CalElemStiffMatrix()
```

<!--HJS_blkdyn_ClearStress-->

### ClearStress方法

#### 说明

清除所有单元的应力，并清除弹簧力。

#### 格式定义

blkdyn.ClearStress()

#### 参数

无。
#### 备注

#### 范例

```python
# 应力全部清除
blkdyn.ClearStress()
```

<!--HJS_blkdyn_ClearStressByGroup-->

### ClearStressByGroup方法

#### 说明

对某一特定组号的单元进行应力清除，并清除弹簧力。

#### 格式定义

blkdyn.ClearStressByGroup(igroup)

#### 参数

*igroup*（`int`）：组号。
#### 备注

#### 范例

```python
# 将组号为1的单元的应力清除
blkdyn.ClearStressByGroup(1)
```

<!--HJS_blkdyn_ClearStressByCylinder-->

### ClearStressByCylinder方法

#### 说明

若单元的体心位于内外圆柱面确定的范围内，则将该单元的应力及弹簧接触力进行清除。

#### 格式定义

blkdyn.ClearStressByCylinder(point1, point2, fRad1, fRad2)

#### 参数

*point1*、*point2*（`list[float, float, float]`，长度固定为3）：圆柱轴线的两个端点坐标（单位：m）。

*fRad1*、*fRad2*（`float`）：圆柱面的内半径及外半径（单位：m）。
#### 备注

#### 范例

```python
# 指定第一个端点的坐标
coord1 = [0.0, 0.0, 0.0]
# 指定第二个端点的坐标
coord2 = [1.0, 0.0, 0.0]
blkdyn.ClearStressByCylinder(coord1, coord2, 1.0, 3.0)
```

<!--HJS_blkdyn_SetSimpleHyFracPram-->

### SetSimpleHyFracPram方法

#### 说明

设置简单水力压裂模式对应的参数。在简单水力压裂模式下，不做渗流应力耦合计算，一旦单元边界出现破裂，立即施加水压力。

#### 格式定义

blkdyn.SetSimpleHyFracPram(IDNo, BoundType, fBoundV1, fBoundV2, fCent, IfCal)

#### 参数

*IDNo*（`int`）：简单水力压裂参数的需要，从1开始；

*BoundType*（`int`）：水压加载类型，值只能为1及2。1-压力边界，2-流量边界。

*fBoundV1*（`float`）：如果为压力边界，该值表示注入位置的压力；如果为流量边界，该值表示注入位置的流量。

*fBoundV2*（`float`）：如果为压力边界，该值表示每米压力衰减值；如果为流量边界，该值表示流体的体积模量。

*fCent*（`list[float, float, float]`，长度固定为3）：水压注入点的坐标（单位：m）。**必须传三元列表 `[x, y, z]`，不能拆成 3 个独立标量**。

*IfCal*（`bool`）：是否开启本序号对应的简单压裂计算。
#### 备注

（1）简单水力压裂模式，必须在设置了接触面的情况下才起作用。此外，只有当接触面为真实破裂面或为预定义面（参看blkdyn.SetPreIFace……系列函数）时，才施加对应的压力。

（2）在刚开始计算时，由于没有破裂出现，所以必须指定水压注入点附近的单元为真实破裂面（可设置需要定义的破裂面的粘聚力、抗拉强度及内摩擦角为0，这样在拉力或剪力作用下必然会破裂），或通过blkdyn.SetPreIFace系列函数设定为预定义面。

（3）当加载类型为压力加载时，某一位置的压力施加值为                                ，*P*0为注入点压力值，*ξ*为每米压力衰减值（单位：Pa/m），*d*为施加点到注入点的直线距离。

（4）通过函数dyna.Set设置"XYZ_Range"，可将简单水力压裂的作用范围限制在某一坐标范围内。

#### 范例

```python
# 指定施加点坐标
fC = [0.0, 0.0, 0.0]
# 指定简单水力压裂参数
blkdyn.SetSimpleHyFracPram(1, 1, 1e6, 0.9, fC, True)
```

<!--HJS_blkdyn_SetSimpleHydrFracPram-->

### SetSimpleHydrFracPram方法

#### 说明

设置简单水力压裂模式对应的参数（与 SetSimpleHyFracPram 是两个独立存在的接口，参数结构不同，不是同一接口的改名或拼写变体）。

#### 格式定义

blkdyn.SetSimpleHydrFracPram(IDNo, fP, fCent, fRad, AttCoeff, IfCal)

#### 参数

*IDNo*（`int`）：简单水力压裂参数的序号，从1开始。

*fP*（`float`）：注入位置的压力值。

*fCent*（`list[float, float, float]`，长度固定为3）：水压注入点的坐标（单位：m）。**必须传三元列表 `[x, y, z]`，不能拆成 3 个独立标量**。

*fRad*（`float`）：注入影响半径。

*AttCoeff*（`float`）：压力衰减系数。

*IfCal*（`bool`）：是否开启本序号对应的简单压裂计算。

#### 备注

> 待确认：`fRad`、`AttCoeff` 的具体物理含义与取值范围尚未通过实测或案例核实，暂按 pybind11 签名的参数名直译，使用前建议进一步核实。

#### 范例

```python
# 指定施加点坐标
fC = [0.0, 0.0, 0.0]
blkdyn.SetSimpleHydrFracPram(1, 1e6, fC, 3.0, 0.9, True)
```

<!--HJS_blkdyn_SetFluidLevelBound-->

### SetFluidLevelBound方法

#### 说明

通过读入流体自由面位置文件的方式设置流体的液位线，液位线以下将按照流体密度及重力加速度自动计算孔隙压力；如果开启渗流计算，则同时将孔隙饱和度设置为1。

#### 格式定义

blkdyn.SetFluidLevelBound(strFileName, fDensity, fGravity, GrpLow, GrpUp)

#### 参数

*strFileName*（`str`）：液位线文件名；

*fDensity*（`float`）：流体密度（单位：kg/m<sup>3</sup>）。

*fGravity*（`float`）：重力加速度值的绝对值（单位：m/s<sup>2</sup>）。

*GrpLow*、*GrpUp*（`int`）：组号下限及组号上限。

#### 备注

> 待确认：2026-08-28 在导入 `C:/Temp/cdem_api_test/two_boxes.msh`、并先执行 `dyna.Set("Config_PoreSeepage 1")` 后，调用 `blkdyn.SetFluidLevelBound("C:/Temp/cdem_api_test/water3D.dat", 1000.0, 9.81, 1, 1)` 仍直接异常退出，进程退出码为 `3221225725`。当前只能确认 pybind11 暴露了这一参数签名，仍需继续核实液位文件格式要求或底层实现问题。

#### 范例

> 待确认：本轮未得到可稳定复现成功的正式范例。

<!--HJS_blkdyn_SetRigidPartByCoord-->

### SetRigidPartByCoord方法

#### 说明

按坐标设置刚性部分。

#### 格式定义

blkdyn.SetRigidPartByCoord(iPart, x1, x2, y1, y2, z1, z2)

#### 参数

*iPart*（`int`）：刚性部分编号，从 1 开始。

*x1*、*x2*（`float`）：X 方向坐标的下限及上限（单位：m）。

*y1*、*y2*（`float`）：Y 方向坐标的下限及上限（单位：m）。

*z1*、*z2*（`float`）：Z 方向坐标的下限及上限（单位：m）。

#### 备注

> 已确认为 CDEM473 本身缺陷（非前置条件缺失）：2026-08-28 先执行 `blkdyn.SetGroupByCoord(1, [-1e5,1e5], [-1e5,1e5], [-1e5,1e5])` 完成分组、再执行 `blkdyn.SetModelByCoord("none", -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)` 完成材料模型设置这一标准前置流程后，调用 `blkdyn.SetRigidPartByCoord(1, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)` 仍会导致进程直接崩溃，退出码 `-1073741571`（即 `0xC00000FD`，STATUS_STACK_OVERFLOW，栈溢出），不抛出任何 Python 异常。已排除"前置环境未搭建"这一可能，判定为 CDEM473 底层实现本身的缺陷，暂无已知可绕过的调用方式。

#### 范例

> 无法给出正式范例：该接口在当前 CDEM473 版本下调用即崩溃，见上方备注。


<!--HJS_blkdyn_SetRigidPartByElem-->

### SetRigidPartByElem方法

#### 说明

按单元设置刚性部分。

#### 格式定义

blkdyn.SetRigidPartByElem()

#### 参数

无。

#### 备注

> 已确认为 CDEM473 本身缺陷：2026-08-28 在导入 `C:/Temp/cdem_api_test/two_boxes.msh` 后调用 `blkdyn.SetRigidPartByElem()`（该接口无参数，前置条件差异不影响判定），进程直接崩溃，退出码 `-1073741571`（即 `0xC00000FD`，STATUS_STACK_OVERFLOW，栈溢出），不抛出任何 Python 异常。与 `SetRigidPartByCoord`、`SetRigidPartByGroup` 出现的是同一类崩溃，判定为 CDEM473 底层实现本身的缺陷。

#### 范例

> 无法给出正式范例：该接口在当前 CDEM473 版本下调用即崩溃，见上方备注。


<!--HJS_blkdyn_SetRigidPartByGroup-->

### SetRigidPartByGroup方法

#### 说明

按组设置刚性部分。

#### 格式定义

blkdyn.SetRigidPartByGroup(iPart, iGrp, jGrp)

#### 参数

*iPart*（`int`）：刚性部分编号，从 1 开始。

*iGrp*、*jGrp*（`int`）：组号范围下限及上限。

#### 备注

> 已确认为 CDEM473 本身缺陷（非前置条件缺失）：2026-08-28 先执行 `blkdyn.SetGroupByCoord(1, [-1e5,1e5], [-1e5,1e5], [-1e5,1e5])` 完成分组、再执行 `blkdyn.SetModelByCoord("none", -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)` 完成材料模型设置这一标准前置流程后，调用 `blkdyn.SetRigidPartByGroup(1, 1, 1)` 仍会导致进程直接崩溃，退出码 `-1073741571`（即 `0xC00000FD`，STATUS_STACK_OVERFLOW，栈溢出），不抛出任何 Python 异常。已排除"前置环境未搭建"这一可能，判定为 CDEM473 底层实现本身的缺陷，暂无已知可绕过的调用方式。

#### 范例

> 无法给出正式范例：该接口在当前 CDEM473 版本下调用即崩溃，见上方备注。


<!--HJS_blkdyn_ApplyDynaSinVarByCoord-->

### ApplyDynaSinVarByCoord方法

#### 说明

当单元面心或节点坐标位于坐标控制范围内，施加正弦函数变化的动态边界条件。

#### 格式定义

blkdyn.ApplyDynaSinVarByCoord(name, if_set, c0, c1, c2, fKesai, fAmp, fCycle, fIniPhase, fBegTime, fFinTime, x0, x1, y0, y1, z0, z1)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*c0*、*c1*、*c2*（`float`）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fKesai*（`float`）：衰减指数。

*fAmp*（`float`）：振幅（单位：m/s 或 N 或 Pa）。

*fCycle*（`float`）：周期（单位：s）。

*fIniPhase*（`float`）：初相位。

*fBegTime*、*fFinTime*（`float`）：开始时间及结束时间（单位：s）。

*x0*、*x1*、*y0*、*y1*、*z0*、*z1*（`float`）：坐标下限及上限（单位：m）。

#### 备注

工程人员常用。

（1）当前时间位于 *fBegTime* 与 *fFinTime* 之间时，根据以下公式计算当前载荷值。
$$
{F_i} = {\lambda _i}A{e^{ - \xi wt}}\sin(wt + \phi ),w = \frac{{2\pi }}{T}
$$
其中，*F<sub>i</sub>* 为第 *i* 个方向的载荷值（速度、节点力或面力），*λ<sub>i</sub>* 即为每个方向的载荷系数，衰减项 *ξ*、振幅 *A*、周期 *T*、初相位 *φ*、*t* 为当前时间。

（2）如果施加类型为 `"face_force"` 且 *if_set* 为真，则三个载荷系数中只有 *c2* 起作用，表示法向面力系数，且正值表示拉伸，负值表示压缩。

（3）如果施加类型为 `"face_force"` 且 *if_set* 为真，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加，将两个切向也施加上切向面力。

（4）**2026-08-28 实测**：旧文档把三个系数写成单个列表 `coeff`，并把坐标范围写成 3 个二元列表；按旧写法调用会抛出 `TypeError: ApplyDynaSinVarByCoord(): incompatible function arguments`。真实接口要求把系数与坐标范围全部展开为标量。

#### 范例

```python
blkdyn.ApplyDynaSinVarByCoord("velocity", True, 0.0318, 0.0, 0.0, 0.0, 1.0, 0.002, 0.0, 0.0, 0.2, -0.01, 0.01, -1.0, 1.0, -1.0, 10.0)
```


<!--HJS_blkdyn_ApplyDynaLineVarByCoord-->

### ApplyDynaLineVarByCoord方法

#### 说明

当单元体心或节点坐标位于坐标控制范围之内，施加线性变化的动态边界条件（线段载荷）。

#### 格式定义

blkdyn.ApplyDynaLineVarByCoord(name, if_set, c0, c1, c2, fT0, fV0, fT1, fV1, x0, x1, y0, y1, z0, z1)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*c0*、*c1*、*c2*（`float`）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fT0*、*fV0*（`float`）：线段起始时间及起始值（单位：s；m/s 或 N 或 Pa）。

*fT1*、*fV1*（`float`）：线段结束时间及结束值（单位：s；m/s 或 N 或 Pa）。

*x0*、*x1*、*y0*、*y1*、*z0*、*z1*（`float`）：坐标下限及上限（单位：m）。

#### 备注

（1）如果当前时间位于 *fT0* 与 *fT1* 之间，根据以下公式计算当前载荷值，为
$$
{F_i} = {\lambda _i}\left[ {\frac{{fV1 - fV0}}{{fT1 - fT0}}(t - fT0) + fV0} \right]
$$
其中，*F<sub>i</sub>* 为第 *i* 个方向的载荷值（速度、节点力或面力），*λ<sub>i</sub>* 即为每个方向的载荷系数，*t* 为当前时间。

（2）如果施加类型为 `"face_force"` 且 *if_set* 为真，则三个载荷系数中只有 *c2* 起作用，表示法向面力系数，且正值表示拉伸，负值表示压缩。

（3）如果施加类型为 `"face_force"` 且 *if_set* 为真，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加，将两个切向也施加上切向面力。

（4）**2026-08-28 实测**：旧文档把三个系数写成单个列表 `coeff`，并把坐标范围写成 3 个二元列表；按旧写法调用会抛出 `TypeError: ApplyDynaLineVarByCoord(): incompatible function arguments`。真实接口要求把系数与坐标范围全部展开为标量。

#### 范例

```python
blkdyn.ApplyDynaLineVarByCoord("face_force", True, 0.0, 0.0, -1e6, 0.0, 0.0, 1.0, 2e6, -0.01, 0.01, -1.0, 1.0, -1.0, 10.0)
```


<!--HJS_blkdyn_ApplyDynaVarFromFileByCoord-->

### ApplyDynaVarFromFileByCoord方法

#### 说明

当单元体心或节点坐标位于坐标控制范围之内，施加动态边界条件，载荷值从文件中读入。

#### 格式定义

blkdyn.ApplyDynaVarFromFileByCoord(name, if_set, c0, c1, c2, fname, x0, x1, y0, y1, z0, z1)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*c0*、*c1*、*c2*（`float`）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fname*（`str`）：文本文件名。

*x0*、*x1*、*y0*、*y1*、*z0*、*z1*（`float`）：坐标下限及上限（单位：m）。

#### 备注

（1）文本文件格式为：第一行为载荷序列个数，第二行开始为载荷施加的时间（单位：s）及施加值（单位：m/s 或 N 或 Pa），中间用空格分开。

（2）如果施加类型为 `"face_force"` 且 *if_set* 为真，则三个载荷系数中只有 *c2* 起作用，表示法向面力系数，且正值表示拉伸，负值表示压缩。

（3）如果施加类型为 `"face_force"` 且 *if_set* 为真，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加，将两个切向也施加上切向面力。

（4）**2026-08-28 实测**：旧文档把三个系数写成单个列表 `coeff`，并把坐标范围写成 3 个二元列表；按旧写法调用会抛出 `TypeError: ApplyDynaVarFromFileByCoord(): incompatible function arguments`。真实接口要求把系数与坐标范围全部展开为标量。

#### 范例

```python
# 其中 dyn.txt 需按接口要求预先写好时间-载荷序列
blkdyn.ApplyDynaVarFromFileByCoord("face_force", False, 5e6, 0.0, 0.0, "dyn.txt", -0.01, 0.01, -1.0, 1.0, -1.0, 10.0)
```


<!--HJS_blkdyn_ApplyDynaSinVarByCylinder-->

### ApplyDynaSinVarByCylinder方法

#### 说明

当单元面心或节点坐标位于圆柱区域内，施加正弦函数变化的动态边界条件。

#### 格式定义

blkdyn.ApplyDynaSinVarByCylinder(name, if_set, c0, c1, c2, fKesai, fAmp, fCycle, fIniPhase, fBegTime, fFinTime, p1x, p1y, p1z, p2x, p2y, p2z, fRad1, fRad2)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*c0*、*c1*、*c2*（`float`）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fKesai*、*fAmp*、*fCycle*、*fIniPhase*、*fBegTime*、*fFinTime*：含义同 `ApplyDynaSinVarByCoord`。

*p1x*、*p1y*、*p1z*（`float`）：圆柱轴线一端点坐标（单位：m）。

*p2x*、*p2y*、*p2z*（`float`）：圆柱轴线另一端点坐标（单位：m）。

*fRad1*、*fRad2*（`float`）：圆柱体内半径及外半径（单位：m）。

#### 备注

（1）如果施加类型为 `"face_force"` 且 *if_set* 为真，则三个载荷系数中只有 *c2* 起作用，表示法向面力系数。

（2）如果施加类型为 `"face_force"` 且 *if_set* 为真，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加。

（3）**2026-08-28 实测**：旧文档把三个系数写成单个列表 `coeff`，并把圆柱轴线两端写成两个三元列表；按旧写法调用会抛出 `TypeError: ApplyDynaSinVarByCylinder(): incompatible function arguments`。真实接口要求全部展开为标量。

#### 范例

```python
blkdyn.ApplyDynaSinVarByCylinder("velocity", True, 0.0318, 0.0, 0.0, 0.0, 1.0, 0.002, 0.0, 0.0, 0.2, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.2, 0.3)
```


<!--HJS_blkdyn_ApplyDynaLineVarByCylinder-->

### ApplyDynaLineVarByCylinder方法

#### 说明

当单元面心或节点坐标位于圆柱区域内，施加线性变化的动态边界条件（线段载荷）。

#### 格式定义

blkdyn.ApplyDynaLineVarByCylinder(name, if_set, c0, c1, c2, fT0, fV0, fT1, fV1, p1x, p1y, p1z, p2x, p2y, p2z, fRad1, fRad2)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*c0*、*c1*、*c2*（`float`）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fT0*、*fV0*、*fT1*、*fV1*：含义同 `ApplyDynaLineVarByCoord`。

*p1x*、*p1y*、*p1z*（`float`）：圆柱轴线一端点坐标（单位：m）。

*p2x*、*p2y*、*p2z*（`float`）：圆柱轴线另一端点坐标（单位：m）。

*fRad1*、*fRad2*（`float`）：圆柱体内半径及外半径（单位：m）。

#### 备注

（1）如果施加类型为 `"face_force"` 且 *if_set* 为真，则三个载荷系数中只有 *c2* 起作用，表示法向面力系数。

（2）如果施加类型为 `"face_force"` 且 *if_set* 为真，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加。

（3）**2026-08-28 实测**：旧文档把三个系数写成单个列表 `coeff`，并把圆柱轴线两端写成两个三元列表；按旧写法调用会抛出 `TypeError: ApplyDynaLineVarByCylinder(): incompatible function arguments`。真实接口要求全部展开为标量。

#### 范例

```python
blkdyn.ApplyDynaLineVarByCylinder("face_force", True, 0.0, 0.0, -1e6, 0.0, 0.0, 1.0, 2e6, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.2, 0.3)
```


<!--HJS_blkdyn_ApplyDynaVarFromFileByCylinder-->

### ApplyDynaVarFromFileByCylinder方法

#### 说明

当单元面心或节点坐标位于圆柱区域内，施加动态边界条件，载荷值从文件中读入。

#### 格式定义

blkdyn.ApplyDynaVarFromFileByCylinder(name, if_set, c0, c1, c2, fname, p1x, p1y, p1z, p2x, p2y, p2z, fRad1, fRad2)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*c0*、*c1*、*c2*（`float`）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fname*（`str`）：文本文件名。

*p1x*、*p1y*、*p1z*（`float`）：圆柱轴线一端点坐标（单位：m）。

*p2x*、*p2y*、*p2z*（`float`）：圆柱轴线另一端点坐标（单位：m）。

*fRad1*、*fRad2*（`float`）：圆柱体内半径及外半径（单位：m）。

#### 备注

（1）文本文件格式为：第一行为载荷序列个数，第二行开始为载荷施加的时间及载荷值。

（2）如果施加类型为 `"face_force"` 且 *if_set* 为真，则三个载荷系数中只有 *c2* 起作用，表示法向面力系数。

（3）如果施加类型为 `"face_force"` 且 *if_set* 为真，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加。

（4）真实接口要求全部展开为标量。

#### 范例

```python
# 其中 dyn.txt 需按接口要求预先写好时间-载荷序列
blkdyn.ApplyDynaVarFromFileByCylinder("face_force", False, 5e6, 0.0, 0.0, "dyn.txt", 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.2, 0.3)
```


<!--HJS_blkdyn_ApplyDynaSinVarByGCD-->

### ApplyDynaSinVarByGCD方法

#### 说明

根据组号、坐标及法向联合选择单元节点，施加正弦函数变化的动态边界条件。

#### 格式定义

blkdyn.ApplyDynaSinVarByGCD(name, if_set, c0, c1, c2, fKesai, fAmp, fCycle, fIniPhase, fBegTime, fFinTime, g0, g1, cx0, cx1, cy0, cy1, cz0, cz1, d0, d1, d2, d3, d4)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*c0*、*c1*、*c2*（`float`）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fKesai*、*fAmp*、*fCycle*、*fIniPhase*、*fBegTime*、*fFinTime*：含义同 `ApplyDynaSinVarByCoord`。

*g0*、*g1*（`int`）：组号下限及上限。

*cx0*、*cx1*、*cy0*、*cy1*、*cz0*、*cz1*（`float`）：坐标范围下限及上限（单位：m）。

*d0*（数值标志，只能为 `0` 或 `1`）：是否考虑法向选择；`0` 表示不考虑，`1` 表示考虑。

*d1*、*d2*、*d3*（`float`）：法向量三个分量。

*d4*（`float`）：法向筛选容差，通常位于 `0.0`～`1.0` 之间。

#### 备注

（1）如果施加类型为 `"face_force"` 且 *if_set* 为真，则三个载荷系数中只有 *c2* 起作用，表示法向面力系数。

（2）如果施加类型为 `"face_force"` 且 *if_set* 为真，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加。

（3）真实接口要求把这些信息全部展开为标量。

#### 范例

```python
blkdyn.ApplyDynaSinVarByGCD("velocity", False, 1.0, 0.0, 0.0, 0.0, 100.0, 2e-3, 0.0, 0.0, 0.2, 1, 3, -1e5, -0.9, -1e5, 1e5, -1e5, 1e5, 1, -1.0, 0.0, 0.0, 0.5)
```


<!--HJS_blkdyn_ApplyDynaLineVarByGCD-->

### ApplyDynaLineVarByGCD方法

#### 说明

根据组号、坐标及法向联合选择单元节点，施加线性变化的动态边界条件（线段载荷）。

#### 格式定义

blkdyn.ApplyDynaLineVarByGCD(name, if_set, c0, c1, c2, fT0, fV0, fT1, fV1, g0, g1, cx0, cx1, cy0, cy1, cz0, cz1, d0, d1, d2, d3, d4)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*c0*、*c1*、*c2*（`float`）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fT0*、*fV0*、*fT1*、*fV1*：含义同 `ApplyDynaLineVarByCoord`。

*g0*、*g1*（`int`）：组号下限及上限。

*cx0*、*cx1*、*cy0*、*cy1*、*cz0*、*cz1*（`float`）：坐标范围下限及上限（单位：m）。

*d0*（数值标志，只能为 `0` 或 `1`）：是否考虑法向选择；`0` 表示不考虑，`1` 表示考虑。

*d1*、*d2*、*d3*（`float`）：法向量三个分量。

*d4*（`float`）：法向筛选容差，通常位于 `0.0`～`1.0` 之间。

#### 备注

（1）如果施加类型为 `"face_force"` 且 *if_set* 为真，则三个载荷系数中只有 *c2* 起作用，表示法向面力系数。

（2）如果施加类型为 `"face_force"` 且 *if_set* 为真，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加。

（3）真实接口要求把这些信息全部展开为标量。

#### 范例

```python
blkdyn.ApplyDynaLineVarByGCD("velocity", False, 1.0, 0.0, 0.0, 0.0, 0.0, 2e-3, 100.0, 1, 3, -1e5, -0.9, -1e5, 1e5, -1e5, 1e5, 1, -1.0, 0.0, 0.0, 0.5)
```


<!--HJS_blkdyn_ApplyDynaVarFromFileByGCD-->

### ApplyDynaVarFromFileByGCD方法

#### 说明

根据组号、坐标及法向联合选择单元节点，施加动态边界条件，载荷值从文件中读入。

#### 格式定义

blkdyn.ApplyDynaVarFromFileByGCD(name, if_set, c0, c1, c2, fname, g0, g1, cx0, cx1, cy0, cy1, cz0, cz1, d0, d1, d2, d3, d4)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*c0*、*c1*、*c2*（`float`）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fname*（`str`）：文本文件名。

*g0*、*g1*（`int`）：组号下限及上限。

*cx0*、*cx1*、*cy0*、*cy1*、*cz0*、*cz1*（`float`）：坐标范围下限及上限（单位：m）。

*d0*（数值标志，只能为 `0` 或 `1`）：是否考虑法向选择；`0` 表示不考虑，`1` 表示考虑。

*d1*、*d2*、*d3*（`float`）：法向量三个分量。

*d4*（`float`）：法向筛选容差，通常位于 `0.0`～`1.0` 之间。

#### 备注

（1）文本文件格式为：第一行为载荷序列个数，第二行开始为载荷施加的时间及载荷值。

（2）如果施加类型为 `"face_force"` 且 *if_set* 为真，则三个载荷系数中只有 *c2* 起作用，表示法向面力系数。

（3）如果施加类型为 `"face_force"` 且 *if_set* 为真，可通过 `dyna.Set("If_Local_Apply 1")` 开启局部坐标施加。

（4）真实接口要求把这些信息全部展开为标量。

#### 范例

```python
# 其中 dyn.txt 需按接口要求预先写好时间-载荷序列
blkdyn.ApplyDynaVarFromFileByGCD("face_force", False, 5e6, 0.0, 0.0, "dyn.txt", 1, 3, -1e5, -0.9, -1e5, 1e5, -1e5, 1e5, 1, -1.0, 0.0, 0.0, 0.5)
```


<!--HJS_blkdyn_ApplyDynaVarFromFileBySphere-->

### ApplyDynaVarFromFileBySphere方法

#### 说明

在球形区域内施加动态边界条件，载荷值从文件中读入。

#### 格式定义

blkdyn.ApplyDynaVarFromFileBySphere(name, if_set, coeff, fname, fCenter, fRad1, fRad2)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` / `"face_force"` 之一）：施加类型。

*if_set*（`bool`）：设置方式。对于 `"velocity"`，如果为 `True`，表示基础值为 0 时约束该方向速度。对于 `"face_force"`，如果为 `True`，表示采用局部坐标系。

*coeff*（`list[float, float, float]`，长度固定为 3）：三个方向的载荷系数（*λ<sub>i</sub>*）。

*fname*（`str`）：文本文件名。

*fCenter*（`list[float, float, float]`，长度固定为 3）：球心坐标（单位：m）。

*fRad1*、*fRad2*（`float`）：球形区域的内半径及外半径（单位：m）。

#### 备注

（1）文本文件格式为：第一行为载荷序列个数，第二行开始为载荷施加的时间及载荷值。

（2）**2026-08-28 实测**：`blkdyn.ApplyDynaVarFromFileBySphere("face_force", False, [5e6, 0, 0], "dyn.txt", [0.0, 0.0, 0.0], 0.1, 0.2)` 可正常调用并返回 `0`。

#### 范例

```python
# 其中 dyn.txt 需按接口要求预先写好时间-载荷序列
blkdyn.ApplyDynaVarFromFileBySphere("face_force", False, [5e6, 0.0, 0.0], "dyn.txt", [0.0, 0.0, 0.0], 0.1, 0.2)
```


<!--HJS_blkdyn_SetQuietBoundByCoord-->

### SetQuietBoundByCoord方法

#### 说明

当单元体心坐标位于坐标控制范围之内，施加无反射边界（静态边界）。

#### 格式定义

blkdyn.SetQuietBoundByCoord(x1, x2, y1, y2, z1, z2)

#### 参数

*x1*、*x2*、*y1*、*y2*、*z1*、*z2*（`float`）：坐标的下限及上限（单位：m）。
#### 备注

无反射主要是为了在动态计算中消除人工边界引起的虚假反射而设置的粘性边界条件，施加的位置为块体单元的边界面。

#### 范例

```python
# 无反射边界
blkdyn.SetQuietBoundByCoord(-10,10, -10,10, -10,10)
```

<!--HJS_blkdyn_SetQuietBoundByCylinder-->

### SetQuietBoundByCylinder方法

#### 说明

当单元某面的面心位于某一空心圆柱内时，施加无反射边界条件（静态边界）。

#### 格式定义

blkdyn.SetQuietBoundByCylinder(point1, point2, fRad1, fRad2)

#### 参数

*point1*、*point2*（`list[float, float, float]`，长度固定为3）：圆柱轴线的两个端点坐标（单位：m）。

*fRad1*、*fRad2*（`float`）：圆柱面的内半径及外半径（单位：m）。
#### 备注

无反射主要是为了在动态计算中消除人工边界引起的虚假反射而设置的粘性边界条件，施加的位置为块体单元的边界面。

#### 范例

```python
# 定义圆柱端点1的坐标
end1 = [0.0, 0.0, 0.0]
# 定义圆柱端点2的坐标
end2 = [1.0, 0.0, 0.0]
# 在半径为10m的圆柱面上施加无反射边界
blkdyn.SetQuietBoundByCylinder(end1, end2, 9.999, 10.001)
```

<!--HJS_blkdyn_SetQuietBoundByPlane-->

### SetQuietBoundByPlane方法

#### 说明

当单元某面面心的坐标到设定面的距离小于容差限定值时，施加无反射边界条件。

#### 格式定义

blkdyn.SetQuietBoundByPlane(n, origin, tol)

#### 参数

*n*（`list[float, float, float]`，长度固定为3）：平面法向3个分量。

*origin*（`list[float, float, float]`，长度固定为3）：平面一点的坐标（单位：m）。

*tol*（`float`）：容差（单位：m）。
#### 备注

无反射主要是为了在动态计算中消除人工边界引起的虚假反射而设置的粘性边界条件，施加的位置为块体单元的边界面。

#### 范例

```python
# 设置平面法向
n = [0.0,1.0,0.0]
# 设置平面上一点
origin = [-1.0,1.0,1.0]
blkdyn.SetQuietBoundByPlane(n,origin, 1e-3)
```

<!--HJS_blkdyn_SetQuietBoundBySphere-->

### SetQuietBoundBySphere方法

#### 说明

球形区域设置静力边界。

#### 格式定义

blkdyn.SetQuietBoundBySphere(fCenter, fRad1, fRad2)

#### 参数

*fCenter*（`list[float, float, float]`，长度固定为3）：球心坐标（单位：m）。**必须传包含3个浮点数的列表，不能拆成3个独立参数**。

*fRad1*（`float`）：内半径（单位：m）。

*fRad2*（`float`）：外半径（单位：m）。

#### 备注

2026-08-28 实测：调用 `blkdyn.SetQuietBoundBySphere([0.5,0.5,0.5], 0.0, 1.0)` 返回 `None`，调用成功。

#### 范例

```python
blkdyn.SetQuietBoundBySphere([0.0, 0.0, 0.0], 0.1, 0.2)
```

<!--HJS_blkdyn_SetFreeFieldBound-->

### SetFreeFieldBound方法

#### 说明

施加二维自由场边界条件及三维Plane自由场边界条件（三维时还需要施加Column自由场条件，方可对反射波进行全面吸收）。

#### 格式定义

blkdyn.SetFreeFieldBound(strDirName, fLow, fUp)

#### 参数

*strDirName*（`str`，取值 `"x"` / `"y"` / `"z"` 之一）：自由场施加方向。

*fLow*、*fUp*（`float`）：设定方向的范围控制（单位：m）。
#### 备注

自由场也是为了消除人工边界的影响，它的适用范围较无反射条件（静态条件）的范围广。施加自由场后，将在施加的一侧向外产生一排自由场单元，用于吸收虚假振动。三维自由场单元还应该包括Column自由场单元。进行三维问题的无反射计算，必须同时包含Plane及Column两种自由场单元，且Column单元的施加应在Plane单元的后面。

#### 范例

```python
# 对x=0m的面施加自由场边界
blkdyn.SetFreeFieldBound("x", -0.001, 0.001)
```

<!--HJS_blkdyn_SetFreeFieldBound3DColumn-->

### SetFreeFieldBound3DColumn方法

#### 说明

施加三维Column自由场单元，此单元的施加必须在三维Plane自由场单元施加完毕后进行，软件会根据Plane自由场单元的位置，在两个相互垂直的Plane自由场交界处产生一排Column自由场单元。

#### 格式定义

blkdyn.SetFreeFieldBound3DColumn()

#### 参数

无。

#### 备注

> 待确认：2026-08-28 在先执行 `blkdyn.SetFreeFieldBound("x", -1, 1)` 后再调用 `blkdyn.SetFreeFieldBound3DColumn()`，stdout 先后打印 `Error. The normal direction of the face of free field element should be parallel to one direction of Cartesian coordinates.` 与 `This free field condition applied successfully.`，随后进程仍异常退出，退出码为 `3221225477`。因此当前还不能给出可确认生效的正式范例。

#### 范例

> 待确认：本轮未得到可稳定复现成功的正式范例。

<!--HJS_blkdyn_ApplyShockWaveByCoord-->

### ApplyShockWaveByCoord方法

#### 说明

根据坐标施加冲击波动态边界条件。当单元面心位于设定的坐标范围内，且单元面迎着炸药方向，施加冲击波载荷。

#### 格式定义

blkdyn.ApplyShockWaveByCoord(fEquiTNTMass, px, py, pz, fDetoTime, fSoundVel, fExpIndex, xmin, xmax, ymin, ymax, zmin, zmax)

#### 参数

*fEquiTNTMass*（`float`）：等效TNT质量（单位：kg）。

*px*、*py*、*pz*（`float`）：炸药爆炸点的空间坐标（单位：m）。

*fDetoTime*（`float`）：炸药起爆时间（单位：s）。

*fSoundVel*（`float`）：空气声速（单位：m/s）。

*fExpIndex*（`float`）：空气冲击波衰减指数（无单位）。

*xmin*、*xmax*、*ymin*、*ymax*、*zmin*、*zmax*（`float`）：坐标下限及上限（单位：m）。

#### 备注

块体模块将根据冲击波计算经验公式，计算出不同作用点的冲击波到达时间、上升沿持续时间、峰值压力、下降沿持续时间等，并以动态面载荷的形式施加于自由单元的表面。

#### 范例

```python
blkdyn.ApplyShockWaveByCoord(100.0, 5, 2, 3, 0, 340, 1.0, 0.299, 9.701, -1, 3.81, 0.299, 5.701)
```

<!--HJS_blkdyn_SetShockWaveBound-->

### SetShockWaveBound方法

#### 说明

设置冲击波边界。

#### 格式定义

blkdyn.SetShockWaveBound(fEquiTNTMass, px, py, pz, fDetoTime, fSoundVel, fExpIndex, xmin, xmax, ymin, ymax, zmin, zmax)

#### 参数

*fEquiTNTMass*（`float`）：等效 TNT 质量（单位：kg）。

*px*、*py*、*pz*（`float`）：炸药爆炸点的空间坐标（单位：m）。

*fDetoTime*（`float`）：炸药起爆时间（单位：s）。

*fSoundVel*（`float`）：空气声速（单位：m/s）。

*fExpIndex*（`float`）：空气冲击波衰减指数（无单位）。

*xmin*、*xmax*、*ymin*、*ymax*、*zmin*、*zmax*（`float`）：坐标下限及上限（单位：m）。

#### 备注

**2026-08-28 实测**：按当前格式调用 `blkdyn.SetShockWaveBound(100.0, 5, 2, 3, 0, 340, 1.0, 0.299, 9.701, -1, 3.81, 0.299, 5.701)` 可正常返回 `0`。

#### 范例

```python
blkdyn.SetShockWaveBound(100.0, 5.0, 2.0, 3.0, 0.0, 340.0, 1.0, 0.299, 9.701, -1.0, 3.81, 0.299, 5.701)
```


<!--HJS_blkdyn_StopCal-->

### StopCal方法

#### 说明

停止计算。

#### 格式定义

blkdyn.StopCal()

#### 参数

无。

#### 范例

```python
blkdyn.StopCal()
```

