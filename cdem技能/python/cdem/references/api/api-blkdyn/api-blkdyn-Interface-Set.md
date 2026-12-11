<!--HJS_blkdyn_Interface_Set-->

## 接触面设置

接触面设置中提供了根据单元自由面设置接触、单元公共面切割设置接触及设置接触后网格信息更新等多个功能函数，函数列表见表3.2。

<center>表3.2接触面设置的相关函数</center>

<table>
      <tr>
        <th>序号</th><th>函数名</th><th>说明</th>
    </tr>
         <td>1</td><td>CrtBoundIFaceByCoord</td><td rowspan=3>将设定范围内的单元的自由面设置为接触面。基于单元的自由面创建接触面，不会新增节点；仅对该面设置接触弹簧，进行后续的接触计算。</td>
    </tr>
        <td>2</td><td>CrtBoundIFaceByGroup</td>
    </tr>
        <td>3</td><td>CrtBoundIFaceByPlaneAndGroup</td>
    </tr>
        <td>4</td><td>CrtIFace</td><td rowspan=8>将设定范围的单元面切割为接触面，执行这些函数后，将会新增节点，各单元间的拓扑将发生变化，软件内部将通过合并节点的方式自动调整各单元间的拓扑关系。单元面执行接触面切割后，将会在该面上设置弹簧，以便后续接触计算。</td>
    </tr>
        <td>5</td><td>CrtIFaceByCoord</td>
    </tr>
        <td>6</td><td>CrtIFaceByGroup</td>
    </tr>
        <td>7</td><td>CrtIFaceByGroupRange</td>
    </tr>
        <td>8</td><td>CrtIFaceByDirection</td>
    </tr>
        <td>9</td><td>CrtIFaceByCylinder</td>
    </tr>
        <td>10</td><td>CrtIFaceByPlaneAndGroup</td>
    </tr>
        <td>11</td><td>CrtIFaceByLine</td>
    </tr>
        <td>12</td><td>SetRigidElemByGroup</td><td rowspan=4>将刚性墙的设置及取消，设置刚性墙后，对应的单元不执行力学计算，仅提供固定边界。</td>
    </tr>
        <td>13</td><td>SetRigidElemByCoord</td>
    </tr>
        <td>14</td><td>UnsetRigidElemByGroup</td>
    </tr>
        <td>15</td><td>UnsetRigidElemByCoord</td>
    </tr>
        <td>16</td><td>UpdateIFaceMesh</td><td>设置接触面后，更新相应的网格拓扑信息，并进行接触对的首次寻找及插值系数的首次计算。当所有接触面全部设置完毕后，方可使用该函数，且必须使用该函数进行相关信息的更新及初始化。</td>
    </tr>
        <td>17</td><td>UpdateJointMesh</td><td>更新节理网格。</td>
    </tr>
        <td>18</td><td>SetPreIFaceByGroup</td><td rowspan=7>设定预定义接触面，这些接触面在计算时将自动显示出来，便于观察。此外，当某接触面设定为预定义面，则SetSimpleHyFracPram函数施加的压力将起作用。</td>
    </tr>
        <td>19</td><td>SetPreIFaceByLine</td>
    </tr>
        <td>20</td><td>SetPreIFaceByFriction</td>
    </tr>
        <td>21</td><td>SetPreIFaceByCoord</td>
    </tr>
        <td>22</td><td>SetPreIFaceByPlane</td>
    </tr>
        <td>23</td><td>SetPreIFaceByDirection</td>
    </tr>
        <td>24</td><td>SetPreIFaceByCylinder</td>
    </tr>
    </table>
<!--HJS_blkdyn_CrtBoundIFaceByCoord-->

### CrtBoundIFaceByCoord方法

#### 说明

将某坐标范围内的单元的自由表面（无邻居单元的面）设定为接触面。

#### 格式定义

blkdyn.CrtBoundIFaceByCoord(x0, x1, y0, y1, z0, z1)

#### 参数

*x0*（float）：选择范围的x坐标下限（单位：m）。

*x1*（float）：选择范围的x坐标上限（单位：m）。

*y0*（float）：选择范围的y坐标下限（单位：m）。

*y1*（float）：选择范围的y坐标上限（单位：m）。

*z0*（float）：选择范围的z坐标下限（单位：m）。

*z1*（float）：选择范围的z坐标上限（单位：m）。

#### 备注

若某单元的自由表面的面心位于*x0*, *x1*, *y0*, *y1*, *z0*, *z1*控制的长方体内部（含边界），则将该面设置为接触面。

#### 范例

```python
# 将设定坐标范围内的自由表面设置为接触面。
blkdyn.CrtBoundIFaceByCoord(-1,1,-5,5,-1e5,1e5)
```

<!--HJS_blkdyn_CrtBoundIFaceByGroup-->

### CrtBoundIFaceByGroup方法

#### 说明

将某一组号的单元的自由表面（无邻居单元的面）设定为接触面。

#### 格式定义

blkdyn.CrtBoundIFaceByGroup(iMainGroup)

#### 参数

*iMainGroup*（int）：进行接触面设置的单元组号。

#### 备注

工程人员常用接口函数

基于单元的自由面创建接触面，不会新增节点；仅对该面设置接触弹簧，进行后续的接触计算。

#### 范例

```python
# 将组号为5的单元的自由表面设置为接触面。
blkdyn.CrtBoundIFaceByGroup(5)
```

<!--HJS_blkdyn_CrtIFace-->

### CrtIFace方法

#### 说明

将指定范围的面切割为接触面。

#### 格式定义

共包含三种类型的函数格式。

blkdyn.CrtIFace()

所有单元面均切割为接触面。

blkdyn.CrtIFace(iGroup)

单元组号为iGroup的单元面切割为接触面：组 iGroup 内部的全部公共面都切开（用户 2026-12-06 确认）。

> Python 版真实签名是 `CrtIFace(vGroup1=0, vGroup2=0)`，单参数写法在签名上等同于 `CrtIFace(iGroup, 0)`，而两参数格式里"一侧有效组号、另一侧为 0"的说明是"切该组的自由界面"，两处说法看起来冲突。用户确认单参数写法是把组内全部切开；求解器恢复后再用小例子实测核对一次。想避免歧义时，可写成 `CrtIFace(iGroup, iGroup)` 切组内公共面。

blkdyn.CrtIFace(iGroup, jGroup)

某公共面两侧的单元组号一侧为iGroup，另一侧为jGroup时，将该公共面切割为接触面。如果两个组号均为0，表示公共面两侧组号一致时均执行切割；如果两个组号均为-1，表示公共面两侧组号不一致时全部切；如果一侧组号大于0（有效组号），另一侧为0，表示切割该组号所对应单元的自由界面；如果一侧组号大于0（有效组号），另一侧为-1，表示切割该组号所对应单元的非自由面。

#### 参数

*iGroup*（int）：公共面一侧的单元组号。

*jGroup*（int）：公共面另一侧的单元组号。

#### 备注

工程人员常用接口函数

无参数调用 `CrtIFace()` 一次性创建所有组的组内与组间接触面，是最简单可靠的写法。注意只设组间接触面（如仅 `CrtIFace(1,2)`）而不设组内接触面（`CrtIFace(1,1)`）时，该组单元互相"焊死"，无论受力多大都不会开裂飞散。

#### 范例

```python
blkdyn.CrtIFace()
blkdyn.CrtIFace(1)
blkdyn.CrtIFace(1,2)
```

<!--HJS_blkdyn_CrtBoundIFaceByPlaneAndGroup-->

### CrtBoundIFaceByPlaneAndGroup方法

#### 说明

将设定平面及设定组号控制的单元的自由面设定为接触面。

#### 格式定义

blkdyn.CrtBoundIFaceByPlaneAndGroup(fArrayNormal, fArrayOrigin, fTolerance, iGroup)

#### 参数

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：面的单位法向。

*fArrayOrigin*（`list[float, float, float]`，长度固定为3）：面上一点的坐标（单位：m）。

*fTolerance*（`float`）：判断是否位于面上的容差，即面心点到该平面的距离（单位：m）。

*iGroup*（`int`）：需要进行接触面设置的组号。

#### 备注

若某单元的组号为 *iGroup*，且该单元的自由面的面心到由 *fArrayOrigin* 及 *fArrayNormal* 确定的平面的距离小于等于 *fTolerance*，则将该单元的该自由面设定为接触面。

#### 范例

```python
# 设置面的法向
normal = [1.0, 0.0, 0.0]
# 设置面上一点
origin = [0.0, 0.0, 0.0]
# 将单元组号为2，且到设定面的距离小于1e-3m的自由面设定为接触面。
blkdyn.CrtBoundIFaceByPlaneAndGroup(normal, origin, 1e-3, 2)
```

<!--HJS_blkdyn_CrtIFaceByCoord-->

### CrtIFaceByCoord方法

#### 说明

若某单元某面的面心位于设定的坐标范围内，则将该面切割为接触面。

#### 格式定义

blkdyn.CrtIFaceByCoord(x0, x1, y0, y1, z0, z1)

#### 参数

*x0*（float）：选择范围的x坐标下限（单位：m）。

*x1*（float）：选择范围的x坐标上限（单位：m）。

*y0*（float）：选择范围的y坐标下限（单位：m）。

*y1*（float）：选择范围的y坐标上限（单位：m）。

*z0*（float）：选择范围的z坐标下限（单位：m）。

*z1*（float）：选择范围的z坐标上限（单位：m）。

#### 备注

无。

#### 范例

```python
blkdyn.CrtIFaceByCoord(-3.0, 3.0, -5.0, 5.0, -1.0, 1.0)
```

<!--HJS_blkdyn_CrtIFaceByGroup-->

### CrtIFaceByGroup方法

#### 说明

若某公共面两侧单元的组号分别为*iGroup1*及*iGroup2*，将该公共面设定为接触面。

#### 格式定义

blkdyn.CrtIFaceByGroup(iGroup1, iGroup2)

#### 参数

*iGroup1*（int）：公共面一侧的单元组号。当两个组号均为0时，表示公共面两侧组号一致时均执行切割；当两个组号均为-1时，表示公共面两侧组号不一致时全部切；当一侧组号大于0（有效组号），另一侧为0时，表示切割该组号所对应单元的自由界面；当一侧组号大于0（有效组号），另一侧为-1时，表示切割该组号所对应单元的非自由面。

*iGroup2*（int）：公共面另一侧的单元组号。

#### 备注

工程人员常用接口函数

#### 范例

```python
# 将一侧为组号1，另一侧为组号2的公共面切割为接触面。
blkdyn.CrtIFaceByGroup(1,2)
# 如果公共面两侧的组号不一致，则将该公共面切割为接触面。
blkdyn.CrtIFaceByGroup(-1,-1)
```

<!--HJS_blkdyn_CrtIFaceByGroupRange-->

### CrtIFaceByGroupRange方法

#### 说明

将组号下限及上限范围内的单元的面全部切割为接触面。

#### 格式定义

blkdyn.CrtIFaceByGroupRange(iGroupLow, iGroupUp)

#### 参数

*iGroupLow*（int）：组号下限。

*iGroupUp*（int）：组号上限。

#### 备注

工程人员常用接口函数

#### 范例

```python
# 若单元的组号为1、2、3、4，则将该单元的所有面切割为接触面。
blkdyn.CrtIFaceByGroupRange(1,4)
```

<!--HJS_blkdyn_CrtIFaceByDirection-->

### CrtIFaceByDirection方法

#### 说明

将单元面的法向与设定法向一致的单元面切割为接触面。

#### 格式定义

blkdyn.CrtIFaceByDirection(fNx, fNy, fNz)

#### 参数

*fNx*、*fNy*、*fNz*（`float`）：设定法向的三个分量，分量不需要归一化，软件内部自动执行归一化处理。

#### 备注

若某单元的面法向与设定法向点积的绝对值大于0.999，则将该面进行切割，设定为接触面。

#### 范例

```python
# 沿 x 方向法向切割生成接触面
blkdyn.CrtIFaceByDirection(1.0, 0.0, 0.0)
```

<!--HJS_blkdyn_CrtIFaceByCylinder-->

### CrtIFaceByCylinder方法

#### 说明

若单元某面的面心位于空心圆柱的范围内，则将该面切割为接触面。

#### 格式定义

blkdyn.CrtIFaceByCylinder(x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*x0*（float）：圆柱轴线某一端的x坐标（单位：m）。

*y0*（float）：圆柱轴线某一端的y坐标（单位：m）。

*z0*（float）：圆柱轴线某一端的z坐标（单位：m）。

*x1*（float）：圆柱轴线另一端的x坐标（单位：m）。

*y1*（float）：圆柱轴线另一端的y坐标（单位：m）。

*z1*（float）：圆柱轴线另一端的z坐标（单位：m）。

*fRad1*（float）：圆柱体内半径（单位：m）。

*fRad2*（float）：圆柱体外半径（单位：m）。

#### 备注

无。

#### 范例

```python
# 将内半径为3m，外半径为5m，高为2m的圆柱控制范围内的面切割为接触面。
blkdyn.CrtIFaceByCylinder(0.0, 0.0, -1.0, 0.0, 0.0, 1.0, 3.0, 5.0)
```

<!--HJS_blkdyn_CrtIFaceByPlaneAndGroup-->

### CrtIFaceByPlaneAndGroup方法

#### 说明

若某单元属于设定组号，且该单元的某个面的面心坐标到设定平面的距离小于设定值，则将该面切割为接触面。

#### 格式定义

blkdyn.CrtIFaceByPlaneAndGroup(nx, ny, nz, ox, oy, oz, tol=0.01, igroup=-1)

#### 参数

*nx*, *ny*, *nz*（法向分量）

*ox*, *oy*, *oz*（平面一点坐标）

*tol*（`float`，可选，默认为`0.01`）

*igroup*（`int`，可选，默认为`-1`）

#### 备注

若某单元的组号为 *iGroup*，且该单元的某面的面心到由平面法向及平面上一点确定的平面的距离小于等于 *fTolerance*，则将该单元的该面切割为接触面。

#### 范例

```python
# 平面法向为 x 方向，平面过点 (1, 0, 0)
blkdyn.CrtIFaceByPlaneAndGroup(1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1e-3, 2)
```

<!--HJS_blkdyn_CrtIFaceByLine-->

### CrtIFaceByLine方法

#### 说明

若单元某面的面心到设定线段的距离小于设定的容差，则将该面切割为接触面。

#### 格式定义

blkdyn.CrtIFaceByLine(x1, y1, z1, x2, y2, z2, tol)

#### 参数

*x1*, *y1*, *z1*（第一个点坐标）

*x2*, *y2*, *z2*（第二个点坐标）

*tol*（容差）

#### 备注

当单元某面的面心到由两个端点确定的线段的距离小于 *fTolerance*，则将该面切割为接触面。

该函数仅适用于二维接触面的切割生成；对于三维接触面的切割，当容差调大后，类似于切割出一个圆柱体区域（两端为球体）。

#### 范例

```python
# 将面心到指定线段距离小于0.2m的单元面切割为接触面。
blkdyn.CrtIFaceByLine(0.0, 0.0, 0.0, 1.0, 1.0, 0.0, 0.2)
```

<!--HJS_blkdyn_SetRigidElemByGroup-->

### SetRigidElemByGroup方法

#### 说明

将某一特定组号的单元设置为刚性墙体，只提供接触检测的边界，单元自身不参与应力计算。

#### 格式定义

blkdyn.SetRigidElemByGroup(iGroup)

#### 参数

*iGroup*（int）：需要设置的组号。

#### 备注

刚性墙体只提供接触边界，不计算弹性力；当单元较多且部分单元仅起到提供接触边界的作用时，可将这些单元设置为刚性墙体，从而简化计算。

#### 范例

```python
blkdyn.SetRigidElemByGroup(1)
```

<!--HJS_blkdyn_SetRigidElemByCoord-->

### SetRigidElemByCoord方法

#### 说明

将某一特定组号的单元设置为刚性墙体，只提供接触检测的边界，单元自身不参与应力计算。

#### 格式定义

blkdyn.SetRigidElemByCoord(x0, x1, y0, y1, z0, z1)

#### 参数

*x0*（float）：选择范围的x坐标下限（单位：m）。

*x1*（float）：选择范围的x坐标上限（单位：m）。

*y0*（float）：选择范围的y坐标下限（单位：m）。

*y1*（float）：选择范围的y坐标上限（单位：m）。

*z0*（float）：选择范围的z坐标下限（单位：m）。

*z1*（float）：选择范围的z坐标上限（单位：m）。

#### 备注

刚性墙体只提供接触边界，不计算弹性力；当单元较多且部分单元仅起到提供接触边界的作用时，可将这些单元设置为刚性墙体，从而简化计算。

#### 范例

```python
blkdyn.SetRigidElemByCoord(-1.0,1.0,-5.0, 5.0, -1e5,1e5)
```

<!--HJS_blkdyn_UnsetRigidElemByGroup-->

### UnsetRigidElemByGroup方法

#### 说明

解除某组号对应单元的刚性墙设置。

#### 格式定义

blkdyn.UnsetRigidElemByGroup(iGroup)

#### 参数

*iGroup*（int）：要设置的组号。

#### 备注

无。

#### 范例

```python
blkdyn.UnsetRigidElemByGroup(1)
```

<!--HJS_blkdyn_UnsetRigidElemByCoord-->

### UnsetRigidElemByCoord方法

#### 说明

解除某坐标范围内单元的刚性墙设置。

#### 格式定义

blkdyn.UnsetRigidElemByCoord(x0, x1, y0, y1, z0, z1)

#### 参数

*x0*（float）：选择范围的x坐标下限（单位：m）。

*x1*（float）：选择范围的x坐标上限（单位：m）。

*y0*（float）：选择范围的y坐标下限（单位：m）。

*y1*（float）：选择范围的y坐标上限（单位：m）。

*z0*（float）：选择范围的z坐标下限（单位：m）。

*z1*（float）：选择范围的z坐标上限（单位：m）。

#### 备注

无。

#### 范例

```python
blkdyn.UnsetRigidElemByCoord(-1.0,1.0,-5.0, 5.0, -1e5,1e5)
```

<!--HJS_blkdyn_UpdateIFaceMesh-->

### UpdateIFaceMesh方法

#### 说明

更新网格的拓扑信息，首次寻找接触对，并计算插值系数。

#### 格式定义

blkdyn.UpdateIFaceMesh()

#### 参数

无。

#### 备注

工程人员常用接口函数

若计算接触碰撞等非连续问题，必须设置接触面，当所有的接触面设置完毕且刚性墙设置完毕后，必须借助本函数进行网格拓扑的调整及接触信息的初始化。

#### 范例

```python
# 接触面设置后，更新网格拓扑信息，寻找接触。
blkdyn.UpdateIFaceMesh()
```

<!--HJS_blkdyn_UpdateJointMesh-->

### UpdateJointMesh方法

#### 说明

更新节理网格。

#### 格式定义

blkdyn.UpdateJointMesh()

#### 参数

无。

#### 范例

```python
# 更新节理网格
blkdyn.UpdateJointMesh()
```

<!--HJS_blkdyn_SetPreIFaceByGroup-->

### SetPreIFaceByGroup方法

#### 说明

根据接触面两侧的组号设定预定义界面。

#### 格式定义

blkdyn.SetPreIFaceByGroup(ifRealJoint, iGroup, jGroup)

#### 参数

*ifRealJoint*（`bool`）：是否设定为预定义界面。为`True`表示设定，为`False`表示取消设定。

*iGroup*（`int`）：接触面一侧的组号。如果两个组号均为0，表示公共面两侧组号一致时进行设定；如果两个组号均为-1，表示公共面两侧组号不一致时进行设定。

*jGroup*（`int`）：接触面另一侧的组号。

#### 备注

（1）当某接触面为预定义面时，将在结果云图中以线段方式显示该接触面，不管接触面是否发生破断。

（2）简单水力压裂时（参看 blkdyn.SetSimpleHyFracPram(...)），在预定义界面上将会出现水压力。

#### 范例

```python
# 将组号为1及2的交界面对应的接触面设定为预定义界面。
blkdyn.SetPreIFaceByGroup(True, 1, 2)
```

<!--HJS_blkdyn_SetPreIFaceByLine-->

### SetPreIFaceByLine方法

#### 说明

当接触面面心坐标位于线段附近时，将接触面设定为预定义界面。

#### 格式定义

blkdyn.SetPreIFaceByLine(ifRealJoint, fArrayCoord1, fArrayCoord2, fTol)

#### 参数

*ifRealJoint*（`bool`）：是否设定为预定义界面。为`True`表示设定，为`False`表示取消设定。

*fArrayCoord1*（`list[float, float, float]`）

*fArrayCoord2*（`list[float, float, float]`）

*fTol*（`float`）

#### 备注

（1）当某接触面为预定义面时，将在结果云图中以线段方式显示该接触面，不管接触面是否发生破断。

（2）简单水力压裂时（参看 blkdyn.SetSimpleHyFracPram(...)），在预定义界面上将会出现水压力。

#### 范例

```python
# 根据线段坐标设定预定义界面。
blkdyn.SetPreIFaceByLine(True, [0.0, 0.0, 0.0], [1.0, 1.0, 0.0], 0.001)
```

<!--HJS_blkdyn_SetPreIFaceByFriction-->

### SetPreIFaceByFriction方法

#### 说明

当接触面上设定的摩擦角介于输入的摩擦角下限及上限之间时，将该接触面设定为预定义界面。

#### 格式定义

blkdyn.SetPreIFaceByFriction(ifRealJoint, fFricLow, fFricUp)

#### 参数

*ifRealJoint*（`bool`）：是否设定为预定义界面。为`True`表示设定，为`False`表示取消设定。

*fFricLow*（`float`）：内摩擦角下限（单位：度）。

*fFricUp*（`float`）：内摩擦角上限（单位：度）。

#### 备注

（1）当某接触面为预定义面时，将在结果云图中以线段方式显示该接触面，不管接触面是否发生破断。

（2）简单水力压裂时（参看 blkdyn.SetSimpleHyFracPram(...)），在预定义界面上将会出现水压力。

#### 范例

```python
# 将摩擦角在15°到16°之间的接触面设定为预定义接触面。
blkdyn.SetPreIFaceByFriction(True, 15, 16)
```

<!--HJS_blkdyn_SetPreIFaceByCoord-->

### SetPreIFaceByCoord方法

#### 说明

当接触面面心坐标位于设定坐标范围内时，将该接触面设定为预定义界面。

#### 格式定义

blkdyn.SetPreIFaceByCoord(ifRealJoint, x, y, z)

#### 参数

*ifRealJoint*（`bool`）：是否设定为预定义界面。为`True`表示设定，为`False`表示取消设定。

*x*（`list[float, float]`，长度固定为2）：x 坐标的下限和上限（单位：m）。

*y*（`list[float, float]`，长度固定为2）：y 坐标的下限和上限（单位：m）。

*z*（`list[float, float]`，长度固定为2）：z 坐标的下限和上限（单位：m）。

#### 备注

（1）当某接触面为预定义面时，将在结果云图中以线段方式显示该接触面，不管接触面是否发生破断。

（2）简单水力压裂时（参看 blkdyn.SetSimpleHyFracPram(...)），在预定义界面上将会出现水压力。

#### 范例

```python
blkdyn.SetPreIFaceByCoord(True, [-0.001, 0.001], [-1, 1], [-100, 100])
```

<!--HJS_blkdyn_SetPreIFaceByPlane-->

### SetPreIFaceByPlane方法

#### 说明

当接触面面心坐标位于某设定平面范围内时，将该接触面设定为预定义界面。

#### 格式定义

blkdyn.SetPreIFaceByPlane(ifRealJoint, fArrayNormal, fArrayOrigin, fTol)

#### 参数

*ifRealJoint*（`bool`）：是否设定为预定义界面。为`True`表示设定，为`False`表示取消设定。

*fArrayNormal*（`list[float, float, float]`）

*fArrayOrigin*（`list[float, float, float]`）

*fTol*（`float`）

#### 备注

（1）当某接触面为预定义面时，将在结果云图中以线段方式显示该接触面，不管接触面是否发生破断。

（2）简单水力压裂时（参看 blkdyn.SetSimpleHyFracPram(...)），在预定义界面上将会出现水压力。

#### 范例

```python
# 平面过点 (0, 0, 0)，法向为 x 方向，容差 1 mm
blkdyn.SetPreIFaceByPlane(True, [1.0, 0.0, 0.0], [0.0, 0.0, 0.0], 1e-3)
```

<!--HJS_blkdyn_SetPreIFaceByDirection-->

### SetPreIFaceByDirection方法

#### 说明

当接触面的法向与设定法向的点积大于某一值时，将该接触面设定为预定义界面。

#### 格式定义

blkdyn.SetPreIFaceByDirection(ifRealJoint, fArrayNormal, fTol)

#### 参数

*ifRealJoint*（`bool`）：是否设定为预定义界面。为`True`表示设定，为`False`表示取消设定。

*fArrayNormal*（`list[float, float, float]`）

*fTol*（`float`）

#### 备注

（1）当某接触面为预定义面时，将在结果云图中以线段方式显示该接触面，不管接触面是否发生破断。

（2）简单水力压裂时（参看 blkdyn.SetSimpleHyFracPram(...)），在预定义界面上将会出现水压力。

#### 范例

```python
blkdyn.SetPreIFaceByDirection(True, [1.0, 0.0, 0.0], 0.999)
```

<!--HJS_blkdyn_SetPreIFaceByCylinder-->

### SetPreIFaceByCylinder方法

#### 说明

当接触面面心坐标位于内外圆柱之间时，将该接触面设定为预定义界面。

#### 格式定义

blkdyn.SetPreIFaceByCylinder(ifRealJoint, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*ifRealJoint*（`bool`）：是否设定为预定义界面。为`True`表示设定，为`False`表示取消设定。

*x0*（`float`）：圆柱某一端点的x坐标（单位：m）。

*y0*（`float`）：圆柱某一端点的y坐标（单位：m）。

*z0*（`float`）：圆柱某一端点的z坐标（单位：m）。

*x1*（`float`）：圆柱另一端点的x坐标（单位：m）。

*y1*（`float`）：圆柱另一端点的y坐标（单位：m）。

*z1*（`float`）：圆柱另一端点的z坐标（单位：m）。

*fRad1*（`float`）：圆柱的内半径（单位：m）。

*fRad2*（`float`）：圆柱的外半径（单位：m）。

#### 备注

（1）当某接触面为预定义面时，将在结果云图中以线段方式显示该接触面，不管接触面是否发生破断。

（2）简单水力压裂时（参看 blkdyn.SetSimpleHyFracPram(...)），在预定义界面上将会出现水压力。

#### 范例

```python
blkdyn.SetPreIFaceByCylinder(True, 0, 0, 0, 10, 0, 0, 0.1, 0.5)
```

