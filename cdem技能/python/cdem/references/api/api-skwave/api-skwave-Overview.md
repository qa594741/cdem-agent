<!--HJS_skwave_overview-->

## 冲击波模块

主要介绍冲击波模块特有的接口函数，此类接口函数的对象名为skwave，具体包括冲击波网格创建、计算模型及参数设置、初边值条件设定、单元及节点信息获取及设置等。

冲击波模块涉及的特有JavaScript接口函数如下表。

<div align = "center">冲击波模块涉及的特有接口函数</div>

<table>
      <tr>
        <th>序号</th><th>函数名</th><th>说明</th>
    </tr>
        <td>1</td><td>DefMesh</td><td>创建二维、三维计算域的正交网格。</td>
    </tr>
        <td>2</td><td>SetSolid</td><td rowspan=4>设置固体域（不进行流体计算）</td>
    </tr>
        <td>3</td><td>SetSolidBySphere</td>
    </tr>
        <td>4</td><td>SetSolidByCylinder</td>
    </tr>
        <td>5</td><td>SetSolidByPolygon</td>
    </tr>
        <td>6</td><td>SetGasCloud</td><td rowspan=4>设置可燃气云（设定为1的区域可进行气云燃爆计算）</td>
    </tr>
        <td>7</td><td>SetGasCloudBySphere</td>
    </tr>
        <td>8</td><td>SetGasCloudByCylinder</td>
    </tr>
        <td>9</td><td>SetGasCloudByPolygon</td>
    </tr>
        <td>10</td><td>SetFirePos</td><td>设置可燃气云点火的位置及参数</td>
    </tr>
        <td>11</td><td>Init</td><td rowspan=4>初始化流体参数</td>
    </tr>
        <td>12</td><td>InitBySphere</td>
    </tr>
        <td>13</td><td>InitByCylinder</td>
    </tr>
        <td>14</td><td>InitByPolygon</td>
    </tr>
        <td>15</td><td>SetBound</td><td>设置周边出流条件（透射或固壁）</td>
    </tr>
        <td>16</td><td>SetInflow</td><td>设置周边出流条件</td>
    </tr>
        <td>17</td><td>SetGama</td><td>设置绝热指数的计算形式</td>
    </tr>
        <td>18</td><td>InheritSolid</td><td>从BlockDyna、PDyna中继承固体域</td>
    </tr>
        <td>19</td><td>GetNodeValue</td><td>获得节点信息</td>
    </tr>
        <td>20</td><td>SetNodeValue</td><td>设置节点信息</td>
    </tr>
        <td>21</td><td>GetNodeID</td><td>根据坐标获取节点Id号</td>
    </tr>
</table>


为了进行可燃气体的燃爆计算，需要将全局开关量" SK_GasModel"设置为2。

<!--HJS_skwave_DefMesh-->

### DefMesh方法

#### 说明

设置二维、三维的流体计算域正交网格。

#### 格式定义

skwave.DefMesh(nDim, afLength, anDiv, afOrigin)

#### 参数

*nDim*（`int`）：计算域维度，只能为2或3，代表二维或三维。

*afLength*（`list[float, float, float]`，**固定长度3**）：每个维度方向上的计算长度，单位（m）。**必须传列表，不能拆成独立标量。nDim=2 时也必须传3个元素，第三维填 `0` 占位。**

*anDiv*（`list[int, int, int]`，**固定长度3**）：每个维度方向上的节点分割数，每个分量大于等于2。**必须传列表，不能拆成独立标量。nDim=2 时也必须传3个元素，第三维填 `0` 占位。**

*afOrigin*（`list[float, float, float]`，**固定长度3，必填**）：原点坐标，单位（m）。**nDim=2 时也必须传3个元素，第三维填 `0` 占位。**

> **⚠️ 重要提示（2026-08-30 订正）**：pybind11 绑定层内部固定循环读取 `afLength`/`anDiv`/`afOrigin` 的下标 0/1/2，**不论 nDim 传2还是3都会访问第3个元素**。因此 **nDim=2 时这三个参数也必须传满3个元素（第三维填0），不能只传2个元素**，否则触发 `IndexError: list index out of range`。之前版本的文档只发现了 afOrigin 必填、漏了 afLength/anDiv 同样要垫满3维，导致误判"DefMesh 2D 存在 C++ 层 bug、不能用"——经与作者案例库同名案例对照+实测验证，按下方范例传参即可在 2D 场景下正常使用。

#### 范例

```python
# 创建100m×100m，每个方向分割50个点的二维计算流体域，原点为(0,0)
# 注意：nDim=2 时 afLength/anDiv/afOrigin 仍要传3个元素，第三维填0
skwave.DefMesh(2, [100.0, 100.0, 0], [50, 50, 0], [0, 0, 0])
# 创建100m×100m×100m，每个方向分割50个点，坐标起始点为(50,0,0)的三维计算流体域
skwave.DefMesh(3, [100.0, 100.0, 100.0], [50, 50, 50], [50, 0, 0])
```

<!--HJS_skwave_SetSolid-->

### SetSolid方法

#### 说明

根据坐标设置固体区域（该区域不执行流体计算）。

#### 格式定义

skwave.SetSolid(iflag, fXC, fYC, fZC)

#### 参数

*iflag*（`int`，取值 `0` / `1`）：固体区域标记，`0`表示流体区域，`1`表示固体区域。

*fXC*（`list[float, float]`，长度固定为2，**必填**）：X方向的坐标下限及上限，单位（m）。格式为 `[下限, 上限]`。

*fYC*（`list[float, float]`，长度固定为2，**必填**）：Y方向的坐标下限及上限，单位（m）。格式为 `[下限, 上限]`。

*fZC*（`list[float, float]`，长度固定为2，**必填**）：Z方向的坐标下限及上限，单位（m）。格式为 `[下限, 上限]`。

> **⚠️ 重要提示**：参数结构已变更。旧版文档中的6个标量参数写法已废弃，必须使用3个二元列表参数。

#### 备注

三个坐标范围参数都是必填的，用于指定要设置的坐标区域。

#### 范例

```python
# 当计算域节点落在X[-5,5]，Y[0,10]，Z[0,5]之内，则设置为固体区域
skwave.SetSolid(1, [-5, 5], [0, 10], [0, 5])
```

<!--HJS_skwave_SetSolidBySphere-->

### SetSolidBySphere方法

#### 说明

根据输入的球体区域确定固体区域（该区域不执行流体计算）。

#### 格式定义

skwave.SetSolidBySphere(iType, fCenter, fRad)

#### 参数

*iType*（`int`，取值 `0` / `1`）：固体区域标记，`0`表示流体区域，`1`表示固体区域。

*fCenter*（`list[float, float, float]`，长度固定为3）：球体的中心（单位：m）。**必须传列表，不能拆成独立标量。**

*fRad*（`float`）：球体的半径，单位（m）。

#### 备注

#### 范例

```python
# 对位于半径1m，中心点在(3,3,3)的球内的节点设置为固体区域
skwave.SetSolidBySphere(1, [3,3,3], 1.0)
```

<!--HJS_skwave_SetSolidByCylinder-->

### SetSolidByCylinder方法

#### 说明

根据输入的圆柱区域确定固体区域（该区域不执行流体计算）。

#### 格式定义

skwave.SetSolidByCylinder(iType, fEnd1, fEnd2, fRadIn, fRadOut)

#### 参数

*iType*（`int`，取值 `0` / `1`）：固体区域标记，`0`表示流体区域，`1`表示固体区域。

*fEnd1*（`list[float, float, float]`，长度固定为3）：圆柱轴向上第一个端点的坐标（单位：m）。**必须传列表，不能拆成独立标量。**

*fEnd2*（`list[float, float, float]`，长度固定为3）：圆柱轴向上第二个端点的坐标（单位：m）。**必须传列表，不能拆成独立标量。**

*fRadIn*（`float`）：圆柱体的内半径，单位（m）。

*fRadOut*（`float`）：圆柱体的外半径，单位（m）。

#### 备注

若流体区域的节点位于内、外圆柱面之间，则执行对应的区域设定。

#### 范例

```python
# 根据圆柱体区域设定固体区域
skwave.SetSolidByCylinder(1, [0,0,0], [1,0,0], 0.1, 1.0)
```

<!--HJS_skwave_SetSolidByPolygon-->

### SetSolidByPolygon方法

#### 说明

根据输入的多边形区域域确定固体区域（该区域不执行流体计算）。

#### 格式定义

skwave.SetSolidByPolygon(iType, afCoord)

#### 参数

*iType*（`int`，取值 `0` / `1`）：固体区域标记，`0`表示流体区域，`1`表示固体区域。

*afCoord*（`list[[float, float, float], ...]`，二维列表，每个点为一个三元组 `[x, y, z]`）：多边形节点坐标，N为多边形节点个数，每个点包含3个分量（单位：m）。**必须传二维嵌套列表，不能传一维 list。**

#### 备注

节点个数≥3，节点按顺时针或逆时针排列。

目前仅根据坐标在XY平面内的投影进行判断，若流体研究域的点位于XY平面投影多边形的范围内，则进行相应的设定。

#### 范例

```python
# 根据多边形区域设定固体区域(一维扁平写法)
skwave.SetSolidByPolygon(1, [0,0,0,  1,0,0,  1,1,0])
# 根据多边形区域设定固体区域(二维数组写法)
aCoord = [0] * 3
aCoord[0] = [0, 0, 0]
aCoord[1] = [1, 0, 0]
aCoord[2] = [1, 1, 0]
skwave.SetSolidByPolygon(1, aCoord)
```

<!--HJS_skwave_SetGasCloud-->

### SetGasCloud方法

#### 说明

根据坐标设置可燃气云区域（该区域可执行可燃气云燃爆计算）。

#### 格式定义

skwave.SetGasCloud(iflag, fXC, fYC, fZC)

#### 参数

*iflag*（`int`，取值 `0` / `1`）：可燃气云区域标记，`0`表示普通气体区域，`1`表示可燃气体区域。

*fXC*（`list[float, float]`，长度固定为2，**必填**）：X方向的坐标下限及上限，单位（m）。格式为 `[下限, 上限]`。

*fYC*（`list[float, float]`，长度固定为2，**必填**）：Y方向的坐标下限及上限，单位（m）。格式为 `[下限, 上限]`。

*fZC*（`list[float, float]`，长度固定为2，**必填**）：Z方向的坐标下限及上限，单位（m）。格式为 `[下限, 上限]`。

> **⚠️ 重要提示**：参数结构已变更。旧版文档中的6个标量参数写法已废弃，必须使用3个二元列表参数。

#### 备注

三个坐标范围参数都是必填的，用于指定要设置的坐标区域。

进行可燃气云设置，只有当节点的属性为气体属性时才能设置（不是固体）。

####  范例

```python
# 当计算域节点落在X[-5,5]，Y[0,10]，Z[0,5]之内，则设置为可燃气体区域
skwave.SetGasCloud(1, [-5, 5], [0, 10], [0, 5])
```

<!--HJS_skwave_SetGasCloudBySphere-->

### SetGasCloudBySphere方法

#### 说明

根据输入的球体区域确定可燃气云区域（该区域可执行可燃气云燃爆计算）。

#### 格式定义

skwave.SetGasCloudBySphere(iType, fCenter, fRad)

#### 参数

*iType*（`int`，取值 `0` / `1`）：可燃气云区域标记，`0`表示普通气体区域，`1`表示可燃气体区域。

*fCenter*（`list[float, float, float]`，长度固定为3）：球体的中心（单位：m）。**必须传列表，不能拆成独立标量。**

*fRad*（`float`）：球体的半径，单位（m）。

#### 备注

进行可燃气云设置，只有当节点的属性为气体属性时才能设置（不是固体）。

#### 范例

```python
# 对位于半径1m，中心点在(3,3,3)的球内的节点设置为可燃气体区域
skwave.SetGasCloudBySphere(1, [3,3,3], 1.0)
```

<!--HJS_skwave_SetGasCloudByCylinder-->

### SetGasCloudByCylinder方法

#### 说明

根据输入的圆柱区域确定可燃气云区域（该区域可执行可燃气云燃爆计算）。

#### 格式定义

skwave.SetGasCloudByCylinder(iType, fEnd1, fEnd2, fRadIn, fRadOut)

#### 参数

*iType*（`int`，取值 `0` / `1`）：可燃气云区域标记，`0`表示普通气体区域，`1`表示可燃气体区域。

*fEnd1*（`list[float, float, float]`，长度固定为3）：圆柱轴向上第一个端点的坐标（单位：m）。**必须传列表，不能拆成独立标量。**

*fEnd2*（`list[float, float, float]`，长度固定为3）：圆柱轴向上第二个端点的坐标（单位：m）。**必须传列表，不能拆成独立标量。**

*fRadIn*（`float`）：圆柱体的内半径，单位（m）。

*fRadOut*（`float`）：圆柱体的外半径，单位（m）。

#### 备注

若流体区域的节点位于内、外圆柱面之间，则执行对应的区域设定。

进行可燃气云设置，只有当节点的属性为气体属性时才能设置（不是固体）。

#### 范例

```python
# 根据圆柱体区域设定可燃气体区域
skwave.SetGasCloudByCylinder(1, [0,0,0], [1,0,0], 0.1, 1.0)
```

<!--HJS_skwave_SetGasCloudByPolygon-->

### SetGasCloudByPolygon方法

#### 说明

根据输入的多边形区域域确定可燃气体区域（该区域可执行可燃气云燃爆计算）。

#### 格式定义

skwave.SetGasCloudByPolygon(iType, afCoord)

#### 参数

*iType*（`int`，取值 `0` / `1`）：可燃气云区域标记，`0`表示普通气体区域，`1`表示可燃气体区域。

*afCoord*（`list[[float, float, float], ...]`，二维列表，每个点为一个三元组 `[x, y, z]`）：多边形节点坐标，N为多边形节点个数，每个点包含3个分量（单位：m）。**必须传二维嵌套列表，不能传一维 list。**

#### 备注

节点个数≥3，节点按顺时针或逆时针排列。

目前仅根据坐标在XY平面内的投影进行判断，若流体研究域的点位于XY平面投影多边形的范围内，则进行相应的设定。

进行可燃气云设置，只有当节点的属性为气体属性时才能设置（不是固体）。

#### 范例

```python
# 根据多边形区域设定可燃气云区域(一维扁平写法)
skwave.SetGasCloudByPolygon(1, [0,0,0,  1,0,0,  1,1,0])
# 根据多边形区域设定可燃气云区域(二维数组写法)
aCoord = [0] * 3
aCoord[0] = [0, 0, 0]
aCoord[1] = [1, 0, 0]
aCoord[2] = [1, 1, 0]
skwave.SetGasCloudByPolygon(1, aCoord)
```

<!--HJS_skwave_SetFirePos-->

### SetFirePos方法

#### 说明

设置可燃气体球形点火点位置及点火参数。

#### 格式定义

skwave.SetFirePos(fCenter, fRad, fValue)

#### 参数

*fCenter*（`list[float, float, float]`，长度固定为3，**必填**）：点火点的坐标（单位：m）。

*fRad*（`float`，**必填**）：点火半径（单位：m）。

*fValue*（`list[float, float, float, float, float, float]`，**固定长度6，必填**）：点火参数数组，依次为 `[fDens, fRadVel, fPres, 0, 0, 0]`——前3个为密度、径向速度、压力（对应旧版7标量写法里的 fDens/fRadVel/fPres），后3个暂为保留位，实测填0即可。

#### 备注

点火区域的流速将随着径向距离的增大而线性增大到设定值（中心点的速度为0，边缘点的速度为某个设定值）。

范例：`skwave.SetFirePos([3, 5, 0], 0.5, [1.945, 4.162e2, 6.27e5, 0, 0, 0])`

#### 范例

```python
# 注意：此示例中的 fValue 格式尚未完全确认，仅供参考
# skwave.SetFirePos([300, 250, 250], 20, [...])  # fValue 格式待确认
```

<!--HJS_skwave_Init-->

### Init方法

#### 说明

根据坐标区域对流体域参数进行初始化。

#### 格式定义

skwave.Init(fPress, fDens, fVel, fXC, fYC, fZC)

#### 参数

*fPress*（`float`，**必填**）：压力，单位（Pa）。

*fDens*（`float`，**必填**）：密度，单位（kg/m³）。

*fVel*（`list[float, float, float]`，长度固定为3，**必填**）：流速，单位（m/s）。**必须传列表，不能拆成独立标量。**

*fXC*（`list[float, float]`，长度固定为2，**必填**）：X方向的坐标下限及上限，单位（m）。格式为 `[下限, 上限]`。**必须传二元列表，不能拆成独立标量。**

*fYC*（`list[float, float]`，长度固定为2，**必填**）：Y方向的坐标下限及上限，单位（m）。格式为 `[下限, 上限]`。**必须传二元列表，不能拆成独立标量。**

*fZC*（`list[float, float]`，长度固定为2，**必填**）：Z方向的坐标下限及上限，单位（m）。格式为 `[下限, 上限]`。**必须传二元列表，不能拆成独立标量。**

#### 备注

所有6个参数都是必填的。三个坐标范围参数用于指定要初始化的坐标区域。

#### 范例

```python
# 当计算域节点落在X[-5,5]，Y[0,10]，Z[0,5]之内，则进行初始化
# 初始化压力为1MPa，密度为1.03kg/m³，三个方向流速均为0
skwave.Init(1e6, 1.03, [0, 0, 0], [-5, 5], [0, 10], [0, 5])
```

<!--HJS_skwave_InitBySphere-->

### InitBySphere方法

#### 说明

根据输入的球体区域对流体域进行初始化。

#### 格式定义

skwave.InitBySphere(fPressure, fDensity, fVel, fCenter, fRad)

#### 参数

*fPressure*（`float`）：压力，单位（Pa）。

*fDensity*（`float`）：密度，单位（kg/m<sup>3</sup>）。

*fVel*（`list[float, float, float]`，长度固定为3）：流速，单位（m/s）。**必须传列表，不能拆成独立标量。**

*fCenter*（`list[float, float, float]`，长度固定为3）：球体的中心（单位：m）。**必须传列表，不能拆成独立标量。**

*fRad*（`float`）：球体的半径，单位（m）。

#### 备注

#### 范例

```python
# 对位于半径1m，中心点在(3,3,3)的球内的节点进行初始化
skwave.InitBySphere(1e6, 1.03, [0,0,0], [3,3,3], 1.0)
```

<!--HJS_skwave_InitByCylinder-->

### InitByCylinder方法

#### 说明

根据输入的圆柱区域进行初始化。

#### 格式定义

skwave.InitByCylinder(fPressure, fDensity, fVel, fEnd1, fEnd2, fRadIn, fRadOut)

#### 参数

*fPressure*（`float`）：压力，单位（Pa）。

*fDensity*（`float`）：密度，单位（kg/m<sup>3</sup>）。

*fVel*（`list[float, float, float]`，长度固定为3）：流速，单位（m/s）。**必须传列表，不能拆成独立标量。**

*fEnd1*（`list[float, float, float]`，长度固定为3）：圆柱轴向上第一个端点的坐标（单位：m）。**必须传列表，不能拆成独立标量。**

*fEnd2*（`list[float, float, float]`，长度固定为3）：圆柱轴向上第二个端点的坐标（单位：m）。**必须传列表，不能拆成独立标量。**

*fRadIn*（`float`）：圆柱体的内半径，单位（m）。

*fRadOut*（`float`）：圆柱体的外半径，单位（m）。

#### 备注

若流体区域的节点位于内、外圆柱面之间，则执行对应的初始化操作。

#### 范例

```python
# 根据圆柱体区域设定固体区域
skwave.InitByCylinder(1e5, 1.01, [0,0,0], [0,0,0], [1,0,0], 0.1, 1.0)
```

<!--HJS_skwave_InitByPolygon-->

### InitByPolygon方法

#### 说明

根据输入的多边形区域域进行初始化。

#### 格式定义

skwave.InitByPolygon(fPressure, fDensity, fVel, afCoord)

#### 参数

*fPressure*（`float`）：压力，单位（Pa）。

*fDensity*（`float`）：密度，单位（kg/m<sup>3</sup>）。

*fVel*（`list[float, float, float]`，长度固定为3）：流速，单位（m/s）。**必须传列表，不能拆成独立标量。**

*afCoord*（`list[[float, float, float], ...]`，二维列表，每个点为一个三元组 `[x, y, z]`）：多边形节点坐标，N为多边形节点个数，每个点包含3个分量（单位：m）。**必须传二维嵌套列表，不能传一维 list。**

#### 备注

节点个数≥3，节点按顺时针或逆时针排列。

目前仅根据坐标在XY平面内的投影进行判断，若流体研究域的点位于XY平面投影多边形的范围内，则进行相应的设定。

#### 范例

```python
# 根据多边形区域设定固体区域(一维扁平写法)
skwave.InitByPolygon(1e5, 1.01, [0,0,0], [0,0,0,  1,0,0,  1,1,0])
# 根据多边形区域设定固体区域(二维数组写法)
aCoord = [0] * 3
aCoord[0] = [0, 0, 0]
aCoord[1] = [1, 0, 0]
aCoord[2] = [1, 1, 0]
skwave.InitByPolygon(1e5, 1.01, [0,0,0], aCoord)
```

<!--HJS_skwave_SetBound-->

### SetBound方法

#### 说明

设置模型四周的出流条件。

#### 格式定义

skwave.SetBound(bound)

#### 参数

*bound*（`list[int, ...]`，**必填**）：边界条件列表。**必须传列表，不能拆成独立标量。**

> **⚠️ 重要提示**：
> 1. 现在必须使用一个列表参数，包含6个整数元素。
> 2. 列表元素依次表示：X方向两侧、Y方向两侧、Z方向两侧的出流条件。
> 3. `0`表示透射条件，`1`表示固壁条件。

#### 备注

（1）若所研究的为二维问题，Z方向的两个元素仍然需要传入（通常设为透射条件0）。

（2）软件默认四周为透射边界。

#### 范例

```python
# 设置所有的边界为固壁边界
skwave.SetBound([1, 1, 1, 1, 1, 1])

# 设置X方向为固壁，Y方向为透射，Z方向为透射
skwave.SetBound([1, 1, 0, 0, 0, 0])
```

<!--HJS_skwave_SetInflow-->

### SetInflow方法

#### 说明

设置模型四周的入流条件。

#### 格式定义

skwave.SetInflow(nId, iActFlag, iBoundPos, fDens, fVel, fPres, nRegionType, aRegionV)

#### 参数

*nId*（`int`，**必填**）：边界入流条件ID号，为从1开始的自然数。

*iActFlag*（`int`，取值 `0` / `1`，**必填**）：激活标记，`0`为非激活状态，该Id号设置的入流条件不起作用；`1`为激活状态。

*iBoundPos*（`int`，取值 `1`~`6`，二维模拟时为 `1`~`4`，**必填**）：边界位置代号，分别表示X下限、X上限、Y下限、Y上限、Z下限、Z上限。

*fDens*（`float`，**必填**）：入流位置密度，单位（kg/m³）。

*fVel*（`float`，**必填**）：入流速度，垂直于入流面，正值表示入流，负值表示出流，单位（m/s）。

*fPres*（`float`，**必填**）：入流压力，单位（Pa）。

*nRegionType*（`int`，取值 `1` / `2` / `3`，**必填**）：范围控制类型代号，`1`表示对应位置全部选择，`2`表示长方体框选，`3`表示球形框选。

*aRegionV*（`list[float, ...]`，**必填**）：范围参数。**必须传列表，不能拆成独立标量；当*nRegionType*=1 时仍需传空列表 `[]`。**
- 当*nRegionType*为`1`时，该参数不起作用，但仍需传入空列表 `[]`
- 当*nRegionType*为`2`时，变量个数为6个，分别代表X下限坐标、X上限坐标、Y下限坐标、Y上限坐标、Z下限坐标、Z上限坐标
- 当*nRegionType*为`3`时，变量个数为4个，分别表示球形坐标（XC、YC、ZC）及球体半径（单位：m）

> **⚠️ 重要提示**：
> 1. nRegionType 和 aRegionV 都是**必填参数**，不能省略
> 2. 即使 nRegionType=1（全部选择），aRegionV 也必须传入空列表 `[]`

#### 备注

所有8个参数都是必填的。

#### 范例

```python
# 设置X下限位置的入流条件为：密度130kg/m³，速度1000m/s，压力10MPa
skwave.SetInflow(1, 1, 1, 130, 1000, 1e7, 1, [])

# 通过长方体框选设置入流条件
skwave.SetInflow(1, 1, 4, 130, 1000, 1e7, 2, [6,8,9,11,-1,1])

# 通过球形框选设置入流条件，球心坐标(5,0,0)，球体半径2m
skwave.SetInflow(1, 1, 3, 130, 1000, 1e7, 3, [5,0,0,2])
```

<!--HJS_skwave_SetGama-->

### SetGama方法

#### 说明

设置绝热指数的计算形式。

#### 格式定义

共包含如下2种形式

skwave.SetGama(nMode, afValue)

#### 参数

*nMode*（`int`，取值 `1` / `2` / `3`）：绝热指数的计算形式，`1`表示采用常绝热指数进行计算（采用设置全局变量"SK_Gama"来设置常绝热指数），`2`表示根据朗道爆源模型进行计算，`3`表示根据P-Gama数据对插值进行计算。如果nMode为1，则不需要输入朗道模型参数或P-Gama数据对参数。

*afValue*（`list[float, ...]`）：参数列表。实测 `nMode=2` 时需传一维列表 `[fDens, fD, fQ, fGama1, fGama2]`；`nMode=3` 时也需传一维扁平列表 `[P1, Gama1, P2, Gama2, ...]`，不能传二维列表 `[[P1, Gama1], [P2, Gama2], ...]`。

#### 备注

（1）*nMode*只能为1~3，1表示采用常绝热指数进行计算（采用设置全局变量"SK_Gama"来设置常绝热指数），2表示根据朗道爆源模型进行计算，3表示根据P-Gama数据对插值进行计算。如果nMode为1，则不需要输入朗道模型参数或P-Gama数据对参数。

（2）本命令与dyna.Set("SK_GamaMode")有类似功能，只是通过设置"SK_GamaMode"，只能采用内置的参数进行计算。而采用本命令，则可以指定不同的参数。

（3）当*nMode*为2时，朗道模型起作用，`afValue` 中依次传入 *fDens*、*fD*、*fQ*、*fGama1*、*fGama2*。当某节点的压力大于等于朗道模型中的临界压力（Pk），绝热指数设定为*fGama1*；反之，绝热指数设定为*fGama2*。

（4）当*nMode*为3时，P-Gama数据对起作用，数据对个数至少为2，且压力从小到大排列。实测必须传一维扁平列表，不能传二维对列表，否则会报 `RuntimeError: Unable to cast Python instance of type <class 'list'> to C++ type 'double'`。

#### 范例

```python
# 设置Gama的计算模型是朗道模型模式
skwave.SetGama(2, [1620.0, 6930.0, 4.5e6, 3.0, 4.0 / 3.0])

# 设置Gama的计算模式为常Gama模式（具体 afValue 取值待确认，文档原范例未给出可直接验证的写法）
# skwave.SetGama(1, [...])

# 设置Gama的计算模式为根据P-Gama数据对插值获得Gama
skwave.SetGama(3, [1e6, 1.333, 1e7, 1.8, 1e8, 2.2, 1e9, 3.0])
```

<!--HJS_skwave_InheritSolid-->

### InheritSolid方法

#### 说明

根据BlockDyna的块体或PDyna的颗粒进行固体域的设定。

#### 格式定义

skwave.InheritSolid()

#### 参数

#### 备注

当流体域节点位于块体或颗粒内部，则将该节点设定为固体域。

#### 范例

```python
# 根据块体或颗粒设定固体域
skwave.InheritSolid()
```

<!--HJS_skwave_GetNodeValue-->

### GetNodeValue方法

#### 说明

获得冲击波模块某一Id节点的信息。

####  格式定义

skwave.GetNodeValue(nNodeID, sName)

#### 参数

*nNodeID*（`int`）：节点序号，大于等于1的自然数。

*sName*（`str`，可取值见**附表2**）：变量名。

#### 备注

返回值为浮点型的节点信息；若节点Id非法返回-1，变量名非法返回-2。

> **实测验证**：以下字段名已验证可用：
> - `Coord` - 坐标
> - `Velocity` - 速度
> - `Pressure` - 压力
> - `Density` - 密度
> 
> 注意：某些字段可能会打印警告信息（如"对应的ID号只能为1或3，不能为0"），但仍能成功返回值。

#### 范例

```python
# 获取节点1的坐标
coord = skwave.GetNodeValue(1, "Coord")

# 获取节点1的压力
pressure = skwave.GetNodeValue(1, "Pressure")

# 获取节点1的速度
velocity = skwave.GetNodeValue(1, "Velocity")
```

<!--HJS_skwave_SetNodeValue-->

### SetNodeValue方法

#### 说明

设置冲击波模块某一Id节点的信息。

####  格式定义

skwave.SetNodeValue(nNodeID, sName, fValue)

#### 参数

*nNodeID*（`int`）：节点序号，大于等于1的自然数。

*sName*（`str`，可取值见**附表2**）：变量名。

*fValue*（`float`）：需要设置的变量值。

#### 备注

设置成功，返回0；节点Id非法返回-1，变量名非法返回-2。

> **实测验证**：以下字段名已验证可用：
> - `Coord` - 坐标
> - `Velocity` - 速度
> - `Pressure` - 压力
> - `Density` - 密度
> 
> 注意：某些字段可能会打印警告信息，但仍能成功设置值。

#### 范例

```python
# 设置节点1的坐标
ret = skwave.SetNodeValue(1, "Coord", 0.5)
print(ret)  # 返回 0 表示成功

# 设置节点1的压力
ret = skwave.SetNodeValue(1, "Pressure", 1e6)
```

<!--HJS_skwave_GetNodeID-->

### GetNodeID方法

#### 说明

获得离某一输入坐标最近的节点的ID号。

#### 格式定义

skwave.GetNodeID(fCoord)

#### 参数

*fCoord*（`list[float, float, float]`，长度固定为3）：空间某坐标的三个分量值（单位：m）。

#### 备注

若存在冲击波单元的节点，范围节点ID（大于等于1的自然数）；若模型中部存在冲击波单元的节点，返回-1。

#### 范例

```python
# 返回离坐标(5,5,5)最近的节点Id号
Id = skwave.GetNodeID([5, 5, 5])
```

<!--HJS_skwave_AppendGlobalPara-->

### 可供设置及获取的冲击波相关的全局变量

详解附表1.9。

<!--HJS_skwave_AppendNodeInfo-->

### 可供设置及获取的冲击波节点信息

详见附表19。
