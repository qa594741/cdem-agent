<!--HJS_pdyna_BoundCond-->

## 颗粒初边值条件设置

本节主要介绍颗粒初边值条件的设置，接口函数具体见表3.4。

<div align = "center">表3.4颗粒本构及参数设置的相关函数</div>

<table>
    <tr>
        <th>序号</th><th>函数名</th><th>说明</th>
    </tr>
        <td>1</td><td>FixV</td><td rowspan="5">固定颗粒的平动速度</td>
    </tr>
        <td>2</td><td>FixVByGroup</td>
    </tr>
        <td>3</td><td>FixVByCoord</td>
    </tr>
        <td>4</td><td>FixVByPlane</td>
    </tr>
        <td>5</td><td>FixVByCylinder</td>
    </tr>
        <td>6</td><td>AdvFixV</td><td rowspan="4">按空间梯度固定颗粒的平动速度</td>
    </tr>
        <td>7</td><td>AdvFixVByCoord</td>
    </tr>
        <td>8</td><td>AdvFixVByPlane</td>
    </tr>
        <td>9</td><td>AdvFixVByCylinder</td>
    </tr>
        <td>10</td><td>FreeV</td><td rowspan="5">解除颗粒的平动速度约束</td>
    </tr>
        <td>11</td><td>FreeVByGroup</td>
    </tr>
        <td>12</td><td>FreeVByCoord</td>
    </tr>
        <td>13</td><td>FreeVByPlane</td>
    </tr>
        <td>14</td><td>FreeVByCylinder</td>
    </tr>
        <td>15</td><td>FixRotaV</td><td>约束颗粒的转动速度</td>
    </tr>
        <td>16</td><td>FreeRotaV</td><td>解除颗粒的转动速度约束</td>
    </tr>
        <td>17</td><td>InitCondByGroup</td><td>设定颗粒位移、速度的初始值</td>
    </tr>
        <td>18</td><td>InitState</td><td>初始化颗粒状态</td>
    </tr>
        <td>19</td><td>ApplyGravity</td><td>单独施加颗粒的重力</td>
    </tr>
        <td>20</td><td>ApplyForce</td><td>在颗粒上施加节点力</td>
    </tr>
        <td>21</td><td>ApplyFaceForce</td><td>在颗粒上施加面力</td>
    </tr>
        <td>22</td><td>ApplyMoment</td><td>在颗粒上施加转矩</td>
    </tr>
        <td>23</td><td>ApplyDynaCondSinByCoord</td><td rowspan="3">在颗粒上施加动态边界条件</td>
    </tr>
        <td>24</td><td>ApplyDynaCondLineByCoord</td>
    </tr>
        <td>25</td><td>ApplyDynaCondFileByCoord</td>
    </tr>
        <td>26</td><td>ApplyQuietBoundByCoord</td><td>施加无反射边界条件（静态边界条件）</td>
    </tr>
        <td>27</td><td>InheritInfoFromBlock</td><td>从块体中继承速度、位置等信息</td>
    </tr>
        <td>28</td><td>ExportInfo</td><td>输出vtk及文本型的颗粒信息</td>
    </tr>
</table>

<!--HJS_pdyna_FixV-->


### FixV方法

#### 说明

固定颗粒的平动速度。

#### 格式定义

pdyna.FixV(strDirection, fValue, RegDir, fLow, fUp)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*RegDir*（`str`，取值 `"x"` / `"y"` / `"z"` 三者之一）：控制方向字符串。

*fLow*、*fUp*（均为`float`）：对应控制方向的下限值及上限值（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FixV("xyz", 0.0, "x", -0.01, 0.01)
```

<!--HJS_pdyna_FixVByGroup-->

### FixVByGroup方法

#### 说明

当颗粒组号位于下限及上限之间，固定该颗粒的平动速度。

#### 格式定义

pdyna.FixVByGroup(strDirection, fValue, iGrpL, iGrpU)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*iGrpL*、*iGrpU*（均为`int`）：颗粒组号的下限及上限。

#### 范例

```python
pdyna.FixVByGroup("xyz", 0.0, 1, 3)
```

<!--HJS_pdyna_FixVByCoord-->

### FixVByCoord方法

#### 说明

当颗粒体心坐标位于坐标范围内时，固定颗粒的平动速度。

#### 格式定义

pdyna.FixVByCoord(strDirection, fValue, x0, x1, y0, y1, z0, z1)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FixVByCoord("xyz", 0.0, -0.01, 0.01, -1e4, 1e4, -1e4, 1e4)
```

<!--HJS_pdyna_FixVByPlane-->

### FixVByPlane方法

#### 说明

当颗粒体心坐标到平面的距离小于容差时固定颗粒的平动速度。

#### 格式定义

pdyna.FixVByPlane(strDirection, fValue, nx, ny, nz, ox, oy, oz, fTol)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*nx*、*ny*、*nz*（均为`float`）：指定平面的单位法向量分量。注意需逐个传入，不可传 list。

*ox*、*oy*、*oz*（均为`float`）：平面上一点的坐标（单位：m）。注意需逐个传入，不可传 list。

*fTol*（`float`）：容差，到平面的距离（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FixVByPlane("xyz", 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1e-2)
```

<!--HJS_pdyna_FixVByCylinder-->

### FixVByCylinder方法

#### 说明

当颗粒体心坐标位于两个圆柱面内部时固定颗粒的平动速度。

#### 格式定义

pdyna.FixVByCylinder(strDirection, fValue, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*x0*、*y0*、*z0*（均为`float`）：圆柱轴线某一端的坐标（单位：m）。

*x1*、*y1*、*z1*（均为`float`）：圆柱轴线另一端的坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FixVByCylinder("xyz", 0.0, 0.0, 0.0, 0.0, 10.0, 0.0, 0.0, 1.0, 5.0)
```

<!--HJS_pdyna_AdvFixV-->

### AdvFixV方法

#### 说明

固定颗粒的平动速度（可以考虑固定速度值的空间梯度变化）。

#### 格式定义

pdyna.AdvFixV(strDirection, fValue, afGrad, RegDir, fLow, fUp)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*afGrad*（`list[float, float, float]`，长度固定为3）：沿着x、y、z三个坐标方向的梯度。注意必须传 list，不可逐个传入。

*RegDir*（`str`，取值 `"x"` / `"y"` / `"z"` 三者之一）：控制方向字符串。

*fLow*、*fUp*（均为`float`）：对应控制方向的下限值及上限值（单位：m）。

#### 备注

（1）  只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

（2）  施加至某一颗粒的最终速度为：*Vel* = *fValue* + *Grad*[0]×*x* + *Grad*[1]×*y* + Grad[2]×*z*。（x、y、z为颗粒体心坐标值）

#### 范例

```python
grad = [10.0, 0.0, 0.0]
pdyna.AdvFixV("xyz", 0.1, grad[0], grad[1], grad[2], "x", -0.01, 0.01)
```

<!--HJS_pdyna_AdvFixVByCoord-->

### AdvFixVByCoord方法

#### 说明

当颗粒体心坐标位于坐标范围内时，固定颗粒的平动速度（可以考虑固定速度值的空间梯度变化）。

#### 格式定义

pdyna.AdvFixVByCoord(strDirection, fValue, gx, gy, gz, x0, x1, y0, y1, z0, z1)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*gx*、*gy*、*gz*（均为`float`）：沿着x、y、z三个坐标方向的梯度。注意需逐个传入，不可传 list。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

（1）  只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

（2）  施加至某一颗粒的最终速度为：*Vel* = *fValue* + *Grad*[0]×*x* + *Grad*[1]×*y* + Grad[2]×*z*。（x、y、z为颗粒体心坐标值）

#### 范例

```python
grad = [10.0, 0.0, 0.0]
pdyna.AdvFixVByCoord("xyz", 0.1, grad[0], grad[1], grad[2], -0.01, 0.01, -1e4, 1e4, -1e4, 1e4)
```

<!--HJS_pdyna_AdvFixVByPlane-->

### AdvFixVByPlane方法

#### 说明

当颗粒体心坐标到平面的距离小于容差时固定颗粒的平动速度（可以考虑固定速度值的空间梯度变化）。

#### 格式定义

pdyna.AdvFixVByPlane(strDirection, fValue, gx, gy, gz, nx, ny, nz, ox, oy, oz, fTol)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*gx*、*gy*、*gz*（均为`float`）：沿着x、y、z三个坐标方向的梯度。注意需逐个传入，不可传 list。

*nx*、*ny*、*nz*（均为`float`）：指定平面的单位法向量分量。注意需逐个传入，不可传 list。

*ox*、*oy*、*oz*（均为`float`）：平面上一点的坐标（单位：m）。注意需逐个传入，不可传 list。

*fTol*（`float`）：容差，到平面的距离（单位：m）。

#### 备注

（1）  只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

（2）  施加至某一颗粒的最终速度为：*Vel* = *fValue* + *Grad*[0]×*x* + *Grad*[1]×*y* + Grad[2]×*z*。（x、y、z为颗粒体心坐标值）

#### 范例

```python
n = [0.0,1.0,0.0]
origin = [0.0,0.0,0.0]
grad = [10.0, 0.0, 0.0]
pdyna.AdvFixVByPlane("xyz", 0.1, grad[0], grad[1], grad[2], n[0], n[1], n[2], origin[0], origin[1], origin[2], 1e-2)
```

<!--HJS_pdyna_AdvFixVByCylinder-->

### AdvFixVByCylinder方法

#### 说明

当颗粒体心坐标位于两个圆柱面内部时固定颗粒的平动速度（可以考虑固定速度值的空间梯度变化）。

#### 格式定义

pdyna.AdvFixVByCylinder(strDirection, fValue, gx, gy, gz, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：m/s）。

*gx*、*gy*、*gz*（均为`float`）：沿着x、y、z三个坐标方向的梯度。注意需逐个传入，不可传 list。

*x0*、*y0*、*z0*（均为`float`）：圆柱轴线某一端的坐标（单位：m）。

*x1*、*y1*、*z1*（均为`float`）：圆柱轴线另一端的坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

（1）  只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

（2）  施加至某一颗粒的最终速度为：*Vel* = *fValue* + *Grad*[0]×*x* + *Grad*[1]×*y* + Grad[2]×*z*。（x、y、z为颗粒体心坐标值）

#### 范例

```python
grad = [10.0, 0.0, 0.0]
pdyna.AdvFixVByCylinder("xyz", 0.1, grad[0], grad[1], grad[2], 0.0, 0.0, 0.0, 10.0, 0.0, 0.0, 1.0, 5.0)
```

<!--HJS_pdyna_FreeV-->

### FreeV方法

#### 说明

解除颗粒的平动速度约束。

#### 格式定义

pdyna.FreeV(strDirection, RegDir, fLow, fUp)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*RegDir*（`str`，取值 `"x"` / `"y"` / `"z"` 三者之一）：控制方向字符串。

*fLow*、*fUp*（均为`float`）：对应控制方向的下限值及上限值（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FreeV("xyz", "x", -0.01, 0.01)
```

<!--HJS_pdyna_FreeVByGroup-->

### FreeVByGroup方法

#### 说明

当颗粒组号位于下限及上限之间，解除该颗粒的平动速度约束。

#### 格式定义

pdyna.FreeVByGroup(strDirection, iGrpL, iGrpU)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*iGrpL*、*iGrpU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

#### 范例

```python
pdyna.FreeVByGroup("xyz", 2, 2)
```

<!--HJS_pdyna_FreeVByCoord-->

### FreeVByCoord方法

#### 说明

当颗粒体心坐标位于坐标范围内时，解除颗粒的平动速度约束。

#### 格式定义

pdyna.FreeVByCoord(strDirection, x0, x1, y0, y1, z0, z1)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FreeVByCoord("xyz", -0.01, 0.01, -1e4, 1e4, -1e4, 1e4)
```

<!--HJS_pdyna_FreeVByPlane-->

### FreeVByPlane方法

#### 说明

当颗粒体心坐标到平面的距离小于容差时解除颗粒的平动速度约束。

#### 格式定义

pdyna.FreeVByPlane(strDirection, nx, ny, nz, ox, oy, oz, fTol)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*nx*、*ny*、*nz*（均为`float`）：指定平面的单位法向量分量。注意需逐个传入，不可传 list。

*ox*、*oy*、*oz*（均为`float`）：平面上一点的坐标（单位：m）。注意需逐个传入，不可传 list。

*fTol*（`float`）：容差，到平面的距离（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FreeVByPlane("xyz", 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1e-2)
```

<!--HJS_pdyna_FreeVByCylinder-->

### FreeVByCylinder方法

#### 说明

当颗粒体心坐标位于两个圆柱面内部时解除颗粒的平动速度约束。

#### 格式定义

pdyna.FreeVByCylinder(strDirection, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*x0*、*y0*、*z0*（均为`float`）：圆柱轴线某一端的坐标（单位：m）。

*x1*、*y1*、*z1*（均为`float`）：圆柱轴线另一端的坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FreeVByCylinder("xyz", 0.0, 0.0, 0.0, 10.0, 0.0, 0.0, 1.0, 5.0)
```

<!--HJS_pdyna_FixRotaV-->

### FixRotaV方法

#### 说明

固定颗粒的转动速度。

#### 格式定义

pdyna.FixRotaV(strDirection, fValue, RegDir, fLow, fUp)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*fValue*（`float`）：固定的速度值（单位：度/秒）。

*RegDir*（`str`，取值 `"x"` / `"y"` / `"z"` 三者之一）：控制方向字符串。

*fLow*、*fUp*（均为`float`）：对应控制方向的下限值及上限值（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FixRotaV("xyz", 0.0, "x", -0.01, 0.01)
```

<!--HJS_pdyna_FreeRotaV-->

### FreeRotaV方法

#### 说明

解除颗粒的转动速度。

#### 格式定义

pdyna.FreeRotaV(strDirection, RegDir, fLow, fUp)

#### 参数

*strDirection*（`str`，取值 `"x"` / `"y"` / `"z"` / `"xy"` / `"yz"` / `"zx"` / `"xyz"` 七者之一）：约束方向名。

*RegDir*（`str`，取值 `"x"` / `"y"` / `"z"` 三者之一）：控制方向字符串。

*fLow*、*fUp*（均为`float`）：对应控制方向的下限值及上限值（单位：m）。

#### 备注

只有当颗粒的体心坐标位于设定的坐标范围内时，才能被选中。

#### 范例

```python
pdyna.FreeRotaV("xyz", "x", -0.01, 0.01)
```

<!--HJS_pdyna_InitCondByGroup-->

### InitCondByGroup方法

#### 说明

当颗粒组号位于下限及上限之间，设定该颗粒的初始值。

#### 格式定义

pdyna.InitCondByGroup(sIniType, vx, vy, vz, groupL, groupU)

#### 参数

*sIniType*（`str`，取值 `"displace"` / `"velocity"` / `"rotadisp"` / `"rotavel"` 四者之一）：颗粒信息初始的类型。

*vx*、*vy*、*vz*（均为`float`）：三个方向的初始化值。注意需逐个传入，不可传 list。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

#### 范例

```python
pdyna.InitCondByGroup("displace", 0.0, 0.0, 0.0, 1, 100)
```

<!--HJS_pdyna_InitState-->

### InitState方法

#### 说明

清除颗粒的破坏状态，恢复至初始接触状态。

#### 格式定义

包含3种调用方式。

第一种，所有颗粒均进行初始化。

pdyna.InitState()

第二种，某一特定的组号进行初始化。

pdyna.InitState(iGroup)

第三种，位于组号下限及上限之间的颗粒进行初始化。

pdyna.InitState(groupL, groupU)

#### 参数

*iGroup*（`int`）：颗粒组号。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

l 主要初始化内容包括：颗粒自身的破坏指标，颗粒与颗粒之间、颗粒与块体之间、颗粒与刚性面之间的破坏指标。

l 此命令执行后，将当前所有接触对均设为初始接触，此后可重新设置颗粒接触的强度。

#### 范例

```python
# 对组号1-100之间的颗粒进行状态初始化
pdyna.InitState(1,100)
```

<!--HJS_pdyna_ApplyGravity-->

### ApplyGravity方法

#### 说明

单独施加颗粒的重力。

#### 格式定义

pdyna.ApplyGravity(gx, gy, gz)

#### 参数

*gx*、*gy*、*gz*（均为`float`）：三个方向的重力加速度值（单位：m/s<sup>2</sup>）。

#### 备注

在使用pdyna.SetMat类接口函数进行颗粒材料参数施加时，已经根据全局重力加速度（通过dyna.Set("Gravity")进行设置）自动计算了颗粒的重力。如果想使用局部重力加速度值进行颗粒重力的单独设置，可利用本接口函数。

#### 范例

```python
pdyna.ApplyGravity(0.0, -9.8, 0.0)
```

<!--HJS_pdyna_ApplyForce-->

### ApplyForce方法

#### 说明

当颗粒体心坐标位于坐标范围内时，在该颗粒上设置集中力。

#### 格式定义

pdyna.ApplyForce(vx, vy, vz, x0, x1, y0, y1, z0, z1)

#### 参数

*vx*、*vy*、*vz*（均为`float`）：三个方向的集中力（单位：N）。注意需逐个传入，不可传 list。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

#### 范例

```python
pdyna.ApplyForce(1e5, 0.0, 0.0, -1e5, 1e5, -0.01, 0.01, -1e5, 1e5)
```

<!--HJS_pdyna_ApplyFaceForce-->

### ApplyFaceForce方法

#### 说明

当颗粒体心坐标位于坐标范围内时，在该颗粒上设置面力。

#### 格式定义

pdyna.ApplyFaceForce(vx, vy, vz, x0, x1, y0, y1, z0, z1)

#### 参数

*vx*、*vy*、*vz*（均为`float`）：三个方向的面力（单位：Pa）。注意需逐个传入，不可传 list。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

设置面力时，输入值的量纲为应力的量纲。该输入的应力需要乘以颗粒的等效面积转化为节点力后施加于颗粒上。二维颗粒的等效面积为颗粒直径，三维颗粒的等效面积为颗粒的最大截面积（赤道面积）。

#### 范例

```python
pdyna.ApplyFaceForce(1e5, 0.0, 0.0, -1e5, 1e5, -0.01, 0.01, -1e5, 1e5)
```

<!--HJS_pdyna_ApplyMoment-->

### ApplyMoment方法

#### 说明

当颗粒体心坐标位于坐标范围内时，在该颗粒上设置转矩。

#### 格式定义

pdyna.ApplyMoment(vx, vy, vz, x0, x1, y0, y1, z0, z1)

#### 参数

*vx*、*vy*、*vz*（均为`float`）：三个方向的力矩（单位：N·m）。注意需逐个传入，不可传 list。

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

#### 范例

```python
pdyna.ApplyMoment(1e5, 0.0, 0.0, -1e5, 1e5, -0.01, 0.01, -1e5, 1e5)
```

<!--HJS_pdyna_ApplyDynaCondSinByCoord-->

### ApplyDynaCondSinByCoord方法

#### 说明

当颗粒体心坐标位于设定坐标范围内时，在该颗粒上施加正弦形式的动态边界条件。

#### 格式定义

pdyna.ApplyDynaCondSinByCoord(name, cx, cy, cz, fKesai, fAmp, fCycle, fIniPhase, fBegTime, fFinTime, x0, x1, y0, y1, z0, z1)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` 二者之一）：施加类型。

*cx*、*cy*、*cz*（均为`float`）：三个方向的载荷系数（*λi*）。注意需逐个传入，不可传 list。

*fKesai*（`float`）：衰减指数。

*fAmp*（`float`）：振幅（单位：m/s或N）。

*fCycle*（`float`）：周期（单位：s）。

*fIniPhase*（`float`）：初相位。

*fBegTime*（`float`）：开始时间（单位：s）。

*fFinTime*（`float`）：结束时间（单位：s）。

*x0*、*x1*、*y0*、*y1*、*z0*、*z1*（均为`float`）：对应坐标轴方向的范围下限及上限（单位：m），逐个传入，不可传 list。

#### 备注

当前时间位于*fBegTime*与*fFinTime*之间时，根据以下公式计算当前载荷值。
$$
{F_i} = {\lambda _i}A{e^{ - \xi wt}}\sin (wt + \phi ),w = \frac{{2\pi }}{T}
$$
其中，*Fi*为第*i*个方向的载荷值（速度、节点力），*λi*即为每个方向的载荷系数，衰减项  、振幅  、周期  、初相位  、*t*为当前时间。

#### 范例

```python
# 设定三个方向载荷系数
cx, cy, cz = 1.0, 0, 0
# 设定动态速度边界
pdyna.ApplyDynaCondSinByCoord("force", cx, cy, cz, 0.0, 1e5, 0.1, 0.0, 0.0, 1.0, -0.01, 0.01, -1.0, 1.0, -1.0, 10.0)
```

<!--HJS_pdyna_ApplyDynaCondLineByCoord-->

### ApplyDynaCondLineByCoord方法

#### 说明

当颗粒体心坐标位于设定坐标范围内时，在该颗粒上施加线段形式的动态边界条件。

#### 格式定义

pdyna.ApplyDynaCondLineByCoord(name, cx, cy, cz, fT0, fV0, fT1, fV1, x, y, z)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` 二者之一）：施加类型。

*cx*、*cy*、*cz*（均为`float`）：三个方向的载荷系数（*λi*）。注意需逐个传入，不可传 list。

*fT0*（`float`）：线段起始时间（单位：s）。

*fV0*（`float`）：线段起始值（单位：m/s或N或Pa）。

*fT1*（`float`）：线段结束时间（单位：s）。

*fV1*（`float`）：线段结束值（单位：m/s或N或Pa）。

*x*、*y*、*z*（均为`list[float, float]`，长度固定为2，形式`[下限, 上限]`）：对应坐标轴方向的范围下限及上限（单位：m）。注意必须传 list，不可逐个传入两个浮点数。

#### 备注

如果当前时间位于*fT0*与*fT1*之间，根据以下公式计算当前载荷值，为
$$
{F_i} = {\lambda _i}\left[ {\frac{{fV1 - fV0}}{{fT1 - fT0}}(t - fT0) + fV0} \right]
$$
其中，*Fi*为第*i*个方向的载荷值（速度、节点力），*λi*即为每个方向的载荷系数，*t*为当前时间。

#### 范例

```python
# 设定三个方向载荷系数
cx, cy, cz = 1.0, 0, 0
# x方向下限及上限
x= [-0.01,0.01]
# y方向下限及上限
y= [-1.0,1.0]
# z方向下限及上限
z= [-1.0,10.0]
# 设定动态速度边界
pdyna.ApplyDynaCondLineByCoord("force", cx, cy, cz, 0.0, 0.0, 1.0, 1e5, x, y, z)
```

<!--HJS_pdyna_ApplyDynaCondFileByCoord-->

### ApplyDynaCondFileByCoord方法

#### 说明

当颗粒体心坐标位于设定坐标范围内时，在该颗粒上施加动态边界条件，载荷序列从文本文件读入。

#### 格式定义

pdyna.ApplyDynaCondFileByCoord(name, cx, cy, cz, fname, x, y, z)

#### 参数

*name*（`str`，取值 `"velocity"` / `"force"` 二者之一）：施加类型。

*cx*、*cy*、*cz*（均为`float`）：三个方向的载荷系数（*λi*）。注意需逐个传入，不可传 list。

*fname*（`str`）：文本文件名。

*x*、*y*、*z*（均为`list[float, float]`，长度固定为2，形式`[下限, 上限]`）：对应坐标轴方向的范围下限及上限（单位：m）。注意必须传 list，不可逐个传入两个浮点数。

#### 备注

文本文件的格式类型为：第一行为载荷序列个数，第二行开始为载荷施加的时间（单位：s）及施加的值（单位：m/s或N或Pa），中间用空格分开（载荷格式如下图）。



<div align = "center">外部导入载荷格式</div>

#### 范例

```python
# 设定三个方向载荷系数
cx, cy, cz = 1.0, 0, 0
# x方向下限及上限
x= [-0.01,0.01]
# y方向下限及上限
y= [-1.0,1.0]
# z方向下限及上限
z= [-1.0,10.0]
# 设定动态速度边界
pdyna.ApplyDynaCondFileByCoord("force", cx, cy, cz, "dynaData.txt", x, y, z)
```

<!--HJS_pdyna_ApplyQuietBoundByCoord-->

### ApplyQuietBoundByCoord方法

#### 说明

当颗粒体心坐标位于设定坐标范围内时，在该颗粒上施加无反射边界条件（静态边界条件）。

#### 格式定义

pdyna.ApplyQuietBoundByCoord(x0, x1, y0, y1, z0, z1)

#### 参数

*x0*、*x1*（均为`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（均为`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（均为`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

当颗粒设定为静态边界条件的颗粒后，在进行动态计算时，将根据颗粒在三个方向的速度自动在三个方向上施加速度反力，实现应力波的透射过程。

#### 范例

```python
pdyna.ApplyQuietBoundByCoord(-1e5, 1e5, -0.01, 0.01, -1e5, 1e5)
```

<!--HJS_pdyna_InheritInfoFromBlock-->

### InheritInfoFromBlock方法

#### 说明

颗粒信息从指定组号的块体单元中继承，继承的内容位置、速度等。

#### 格式定义

pdyna.InheritInfoFromBlock(groupL, groupU, iDelFlag=1)

#### 参数

*groupL*（`int`）：组号下限。

*groupU*（`int`）：组号上限。

*iDelFlag*（`int`，可选，默认为`1`）：颗粒从块体中继承速度后是否直接置空单元（一种"删除操作"），`0`表示不置空，`1`表示置空。

#### 备注

（1）从块体中继承信息时，颗粒的模型可以为任意模型（包括空模型"none"），但块体的模型必须为非空模型。

（2）当颗粒体心位移某块体内部，且该块体的组号位于上下限范围内时，才执行继承操作。

#### 范例

```python
pdyna.InheritInfoFromBlock(1, 10)
```

<!--HJS_pdyna_ExportInfo-->

### ExportInfo方法

#### 说明

导出颗粒的材料参数及边界条件等信息，供第三方软件查看。

#### 格式定义

pdyna.ExportInfo(strFileName="PDyna")

#### 参数

*strFileName*（`str`，可选，默认为`"PDyna"`）：文件名（含路径，不含扩展名）。

#### 备注

执行后将在指定路径下产生两个文件，一个是扩展名为vtk格式的文件，可被Paraview软件读入并查看数据；一个是扩展名为dat的数据，可以被origin或excel等软件读入，进行数据处理。

#### 范例

```python
pdyna.ExportInfo()
pdyna.ExportInfo("ThisPrj")
```
