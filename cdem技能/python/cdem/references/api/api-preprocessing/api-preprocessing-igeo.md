<!--HJS_preprocessing_igeo_index-->

# preprocessing API：igeo 几何接口

本文件由原始 `Mesh模块接口参考手册.md` 按 `igeo` 章节整理而来，用于定位 几何对象、点线面体、几何生成、几何变换和几何查询接口。
参数顺序、格式定义、备注和范例以本文件中的具体函数条目为准。

---


通用几何类的接口函数如表所示。

> **命名约定（务必先看）**：下表函数名是**真实 Python 绑定名**，`igeo` 类的方法名一律为 **PascalCase**（首字母大写，如 `GenRectS`、`GenPoint`）。Python 区分大小写，写成 JS 风格的小写首字母（`genRectS`）会直接抛 `AttributeError`。本文下方各函数详情段落的 `###` 标题沿用历史小写写法、仅作锚点用，**调用时一律以本表和详情段落里的代码范例为准**。真实绑定共 54 个方法（`cdem` 1.0.473 实测）。

通用几何类接口

| 序号 | 函数名 | 说明 |
| --- | --- | --- |
| 1 | GenPoint | 建立节点(返回值为节点ID)。 |
| 2 | GenLine | 建立线段(返回值为线段ID)。 |
| 3 | GenCurvedLine | 建立曲线段(返回值为曲线段ID)。 |
| 4 | GenArc | 建立弧线段(返回值为弧线段ID)。 |
| 5 | GenElliArc | 创建椭圆弧(返回值为椭圆弧线段ID)。 |
| 6 | LineInt | 对线段进行求交操作。 |
| 7 | GenLineLoop | 根据多个线段建立LineLoop(返回值为LineLoop的ID)。 |
| 8 | GenCircle | 创建圆形边框(一种LineLoop,返回值为LineLoop的ID)。 |
| 9 | GenEllipse | 建立椭圆边框(一种LineLoop,返回值为LineLoop的ID)。 |
| 10 | GenRect | 建立矩形边框(一种LineLoop,返回值为LineLoop的ID)。 |
| 11 | GenPloygen | 建立多边形边框(一种LineLoop,返回值为LineLoop的ID)。 |
| 12 | GenSurface | 根据多个LineLoop建立平面(返回值为Surface的ID)。 |
| 13 | GenCircleS | 建立圆面(一种Surface,返回值为Surface的ID)。 |
| 14 | GenEllipseS | 建立椭圆面(一种Surface,返回值为Surface的ID)。 |
| 15 | GenRectS | 建立矩形面(一种Surface,返回值为Surface的ID)。 |
| 16 | GenPloygenS | 建立多边形面(一种Surface,返回值为Surface的ID)。 |
| 17 | GenRandomCircleS | 随机产生满足某种分布的一系列圆形面。 |

| 序号 | 函数名 | 说明 |
| --- | --- | --- |
| 18 | GenSurfaceLoop | 创建一个SurfaceLoop,返回SurfaceLoop的ID号。 |
| 19 | GenBrick | 建立长方体面(一种SurfaceLoop,返回值为SurfaceLoop的ID)。 |
| 20 | GenBall | 建立球形面(一种SurfaceLoop,返回值为SurfaceLoop的ID)。 |
| 21 | GenEllipSoid | 建立椭球面(一种SurfaceLoop,返回值为SurfaceLoop的ID)。 |
| 22 | GenCylinder | 建立圆柱体面(一种SurfaceLoop,返回值为SurfaceLoop的ID)。 |
| 23 | GenVolume | 创建一个Volume,返回体的ID号。 |
| 24 | GenBrickV | 建立长方体(一种Volume,返回值为SurfaceLoop的ID)。 |
| 25 | GenBallV | 建立球体(一种Volume,返回值为SurfaceLoop的ID)。 |
| 26 | GenEllipSoidV | 建立拓球体(一种Volume,返回值为SurfaceLoop的ID)。 |
| 27 | GenCylinderV | 建立圆柱体(一种Volume,返回值为SurfaceLoop的ID)。 |
| 28 | Extrude | 平移拉伸几何元素。 |
| 29 | Rotate | 旋转拉伸几何元素。 |
| 30 | Glue | 对面或体进行粘接操作。 |
| 31 | Copy | 平行复制几何元素。 |
| 32 | Move | 平行移动几何元素。 |
| 33 | RotateCopy | 旋转复制几何元素。 |
| 34 | RotateMove | 旋转移动几何元素。 |
| 35 | MirrorCopy | 镜像复制几何元素。 |
| 36 | MirrorMove | 镜像移动几何元素。 |
| 37 | SetHardPointToFace | 在面内压入硬点(画网格时通过该点)。 |
| 38 | SetHardLineToFace | 在面内压入硬线(画网格时通过该线)。 |
| 39 | SetHardPointToVol | 在体内压入硬点(画网格时通过该点)。 |
| 40 | SetHardLineToVol | 在体内压入硬线(画网格时通过该线)。 |
| 41 | SetHardSurfToVol | 在体内压入硬面(画网格时通过该面)。 |
| 42 | SetGroup | 对点、线、线环、面、面环、体等几何元素重新设置组号。 |
| 43 | SetGroupAuto | 对点、线、线环、面、面环、体等进行自动分组。 |
| 44 | SetSize | 根据ID号下限及上限设置点、线、线环、面、面环、体的网格尺寸。 |
| 45 | GetID | 获得离某一坐标最近的点、线、线环、面、面环、体的ID号。 |
| 46 | GetValue | 获取信息。 |
| 47 | SetValue | 设置信息。 |
| 48 | Import | 导入外部几何文件。 |
| 49 | PrintInfo | 打印信息。 |
| 50 | Delete | 删除几何信息。 |
| 51 | DeleteByBound | 删除边界控制下的几何信息。 |
| 52 | Clear | 清除模型中已有的几何信息。 |

以下两个方法在真实 Python 绑定中存在，但原手册表格未收录（1.0.473 实测补入，暂无详情段落，参数需用 `help()` 或实测确认）：

| 序号 | 函数名 | 说明 |
| --- | --- | --- |
| 53 | GenCylinderWithCrack | 建立带裂缝的圆柱体几何。 |
| 54 | GenSurfAuto | 自动生成面（由已有线环/边界自动成面）。 |

<!--HJS_igeo_genPoint-->

### GenPoint方法

**说明**

产生节点,返回节点ID。

**格式定义**

igeo.GenPoint(fx, fy, fz, fsize=None)

**参数**

*fx*、*fy*、*fz*（`float`）：节点的X、Y、Z坐标（单位：m）。

*fsize*（`float`，可选）：该节点区域附近的网格尺寸（单位：m）。如果不写，则采用系统默认值，可通过`igeo.SetValue("Size")`对默认值进行设置。

**备注**

( 1 )如果"IfMerge"为 1 时,执行合并功能,当输入节点与已有节点的容差小于"Tol"时,不新增节 点,返回已有节点的ID。
( 2 )返回值为节点ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
#产生节点
pid1 = igeo.GenPoint(0.0, 0.0, 0.0, 0.01)
pid2 = igeo.GenPoint(1.0, 1.0, 1.0)
```

<!--HJS_igeo_genLine-->

### GenLine方法

**说明**

产生直线段,返回直线段ID。

**格式定义**

包含 2 种格式

```
igeo.GenLine(iID, jID)
igeo.GenLine(fx1, fy1, fz1, fx2, fy2, fz2, fsize1=None, fsize2=None)
```

**参数**

*iID*、*jID*（`int`）：第一个节点及第二个节点的ID号。

*fx1*、*fy1*、*fz1*（`float`）：第一个节点的X、Y、Z坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：第二个节点的X、Y、Z坐标（单位：m）。

*fsize1*、*fsize2*（`float`，可选）：第一个节点及第二个节点的网格尺寸（单位：m）。

**备注**

( 1 )如果"IfMerge"为 1 时,执行合并功能,当输入直线段的节点ID与已有直线段的节点ID一致, 或输入直线段与已有直线段的容差小于"Tol"时,不新增直线段,返回已有直线段的ID。
( 2 )返回值为直线段ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
#产生节点
lid1 = igeo.GenLine(5, 6)
lid2 = igeo.GenLine(0.0, 0.0, 0.0, 1.0, 1.0, 0.0, 0.05, 0.08)
```

<!--HJS_igeo_genCurvedLine-->

### GenCurvedLine方法

**说明**

产生曲线段,返回曲线段ID。

**格式定义**

igeo.GenCurvedLine(aiPointID, sType)

**参数**

*aiPointID*（`list[int, ...]`）：节点ID号数组（元素个数大于等于2）。

*sType*（`str`，取值 `"SPLINE"` / `"BSPLINE"`，不区分大小写）：曲线类型。

**备注**

> **Python 调用注意**：`aiPointID` 必须传列表，至少包含 2 个节点 ID。

( 1 )如果"IfMerge"为 1 时,执行合并功能,当输入曲线段与已有曲线段的容差小于"Tol"时,不新 增曲线段,返回已有曲线段的ID。
( 2 )返回值为曲线段ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
#产生节点
aipoint = [1,2,3,4,5]
lid1 = igeo.GenCurvedLine(aipoint, "SPLINE")
```

<!--HJS_igeo_genArc-->

### GenArc方法

**说明**

产生圆弧,返回圆弧ID。

**格式定义**

包含 2 种格式

```
igeo.GenArc(iID, jID, kID)
igeo.GenArc(afPoint1, afCenter, afPoint2, fsize)
```

**参数**

*iID*、*jID*、*kID*（`int`）：圆弧上第一个节点、圆心点、圆弧上第二个节点的ID值。

*afPoint1*（`list[float, float, float]`，长度固定为3）：圆弧上第一个节点坐标（单位：m）。

*afCenter*（`list[float, float, float]`，长度固定为3）：圆心点坐标（单位：m）。

*afPoint2*（`list[float, float, float]`，长度固定为3）：圆弧上第二个节点坐标（单位：m）。

*fsize*（`float`）：圆弧的网格尺寸（单位：m）。

**备注**

( 1 )如果"IfMerge"为 1 时,执行合并功能,当输入圆弧的节点ID与已有圆弧的节点ID一致,或输入 圆弧与已有圆弧的容差小于"Tol"时,不新增圆弧,返回已有圆弧的ID。
( 2 )返回值为圆弧段ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
#产生圆弧,ID号 1 为圆心点
aid1 = igeo.GenArc(4, 1, 6)
apoint1 = [0.0, 0.0, 0.0]
apoint2 = [1.0, 1.0, 0.0]
acenter = [1.0, 0.0, 0.0]
aid2 = igeo.GenArc(apoint1, acenter , apoint2, 0.5)
```

<!--HJS_igeo_genElliArc-->

### GenElliArc方法

**说明**

产生椭圆弧,返回椭圆弧ID。

**格式定义**

igeo.GenElliArc(i1ID, i2ID, i3ID, i4ID)

**参数**

*i1ID*、*i2ID*、*i3ID*、*i4ID*（`int`）：椭圆弧上第一个节点、圆心点、长轴端点、圆弧上第二个节点的ID值。

**备注**

( 1 )如果"IfMerge"为 1 时,执行合并功能,当输入椭圆弧的节点ID与已有椭圆弧的节点ID一致,或 输入椭圆弧与已有椭圆弧的容差小于"Tol"时,不新增圆弧,返回已有圆弧的ID。
( 2 )椭圆弧第一个节点、第二个节点与圆心点的夹角应小于 180 度,否则无法创建,若夹角等于或 大于 180 度,可分段创建。
( 3 )返回值为圆弧段ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
#产生椭圆弧,ID号 1 为圆心点
id1 = igeo.GenPoint(0, 0, 0, 0.1)
id2 = igeo.GenPoint(5, 0, 0, 0.1)
id3 = igeo.GenPoint(0, 3, 0, 0.1)
line1 = igeo.GenElliArc(id2, id1, id2, id3)
```

<!--HJS_igeo_genLineLoop-->

### GenLineLoop方法

**说明**

产生线段闭环,返回Line Loop的ID。

**格式定义**

igeo.GenLineLoop(aiLineID)

**参数**

*aiLineID*（`list[int, ...]`）：分量个数大于等于2，为线段的ID号，线段ID号的输入顺序没有限定，但所有线段必须形成一个封闭的Loop。

**备注**

> **Python 调用注意**：`aiLineID` 必须传列表，至少包含 2 个线段 ID。

( 1 )返回值为Line Loop的ID号(大于等于 1 的自然数),创建出错返回-1 。

**范例**

```python
#产生由线段ID号为1,2,3,4组成的封闭环
ailineID = [1,2,3,4]
aloopid1 = igeo.GenLineLoop(ailineID)
```

<!--HJS_igeo_genCircle-->

### GenCircle方法

**说明**

产生圆边框(一种Line Loop), 返回Line Loop的ID。

包含 3 种格式:

(1) 5 参数格式

igeo.GenCircle(fcx, fcy, fcz, frad, fsize)

(2) 7 参数格式

igeo.GenCircle(fcx, fcy, fcz, frad, fsize, fdipdir, fdipangle)

(3) 8 参数格式

igeo.GenCircle(fcx, fcy, fcz, frad, fsize, fnx, fny, fnz)

**参数**

*fcx*、*fcy*、*fcz*（`float`）：圆心坐标（单位：m）。

*frad*（`float`）：半径（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

*fdipdir*、*fdipangle*（`float`）：圆面的倾向及倾角（单位：度）。

*fnx*、*fny*、*fnz*（`float`）：圆弧的法向量分量。

**备注**

( 1 )返回值为Line Loop的ID号(大于等于 1 的自然数),创建出错返回-1 。
( 2 )倾向、倾角模式输入时,地面法向为Z轴正方形,倾向 0 °为Y轴正方方,倾向 90 °角为X轴正方 向。
( 3 )法向量 *fnx* 、 *fny* 及 *fnz* 不必单位化,软件内部自动对其进行单位化。

**范例**

```python
#产生圆心(5,5,0),半径0.5m,网格尺寸0.01m的圆边框
aloopid1 = igeo.GenCircle(5.0, 5.0, 0.0, 0.5, 0.01)
#产生圆心(0,0,0),半径1m,网格尺寸0.01m,倾向 30 度,倾角 40 度的圆边框
aloopid2 = igeo.GenCircle(0.0, 0 .0, 0.0, 1.0, 0.01, 30.0, 40.0)
#产生圆心(0,0,0),半径1m,网格尺寸0.01m,法向量为(1,1,1)的圆边框
aloopid3 = igeo.GenCircle(0.0, 0 .0, 0.0, 1.0, 0.01, 1.0, 1.0, 1.0)
```

<!--HJS_igeo_lineInt-->

### LineInt方法

**说明**

对几何模型中的所有线段进行求交操作。

**格式定义**

igeo.LineInt(fTol=None)

**参数**

*fTol*（`float`，可选）：求交后线段合并容差（单位：m）。如果不写，默认采用系统自带容差进行合并。

( 1 )仅当模型中的线段没有上一级拓扑时会执行求交操作。
( 2 )目前仅支持直线段的相交求解。
( 3 )调用正确返回 0 ,出错返回1 。

**范例**

```python
igeo.LineInt(0.01)
igeo.LineInt()
```

<!--HJS_igeo_genEllipse-->

### GenEllipse方法

**说明**

产生椭圆闭环,返回Line Loop的ID。

**格式定义**

igeo.GenEllipse(icID, fXaixs, fYaxis, fAngleX, fAngleY, fAngleZ, fsize)

**参数**

*icID*（`int`）：椭圆闭环的圆心点ID。

*fXaixs*、*fYaxis*（`float`）：椭圆闭环X、Y方向半轴的长度。

*fAngleX*、*fAngleY*、*fAngleZ*（`float`）：椭圆闭环绕X、Y、Z轴的旋转角度（单位：度）。

*fsize*（`float`）：网格尺寸（单位：m）。

**备注**

( 1 )返回值为Line Loop的ID号(大于等于 1 的自然数),创建出错返回-1 。
( 2 )依据右手螺旋准则,大拇指为旋转轴方向,四指方向为旋转角度正方向。

**范例**

```python
#产生椭圆闭环
id1 = igeo.GenPoint(0, 0, 0, 0.1)
lineloop1 = igeo.GenEllipse(id1, 5, 3, 20, 50, 30, 0.2)
```

<!--HJS_igeo_genRect-->

### GenRect方法

**说明**

产生矩形边框(一种Line Loop), 返回Line Loop的ID。

**格式定义**

igeo.GenRect(fx1, fy1, fz1, fx2, fy2, fz2, fsize)

**参数**

*fx1*、*fy1*、*fz1*（`float`）：矩形边框左下角的坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：矩形边框右上角的坐标（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

**备注**

( 1 )返回值为Line Loop的ID号(大于等于 1 的自然数),创建出错返回-1 。

```python
#产生边长为 1 m的正方形。
aloopid1 = igeo.GenRect(0.0, 0.0, 0.0, 1.0, 1.0, 0.0, 0.01)
```

<!--HJS_igeo_genPloygen-->

### GenPloygen方法

**说明**

产生多边形边框(一种Line Loop), 返回Line Loop的ID。

**格式定义**

igeo.GenPloygen(afCoord)

**参数**

*afCoord*（`list[list[float, ...], ...]`，二维列表）：第一维为节点个数，第二维为节点坐标及网格尺寸。实测 `GenPloygen` / `GenPloygenS` 传 3 分量点列表与 4 分量 `[x, y, z, size]` 列表都可调用成功。

**备注**

> **Python 调用注意**：`afCoord` 必须传二维列表，不能改传扁平一维列表；实测每个点既可以写成 `[x, y, z]`，也可以写成 `[x, y, z, size]`。

( 1 )返回值为Line Loop的ID号(大于等于 1 的自然数),创建出错返回-1 。

**范例**

```python
#产生多边形边框。
afcoord = [[0.0, 0.0, 0.0, 0.01],
           [1.0, 0.0, 0.0, 0.05],
           [2.0, 2.0, 0.0, 0.1],
           [2.0, 4.0, 0.0, 0.2],
           [1.0, 3.0, 0.0, 0.4],
           [0.0, 2.0, 0.0, 0.7]]
id = igeo.GenPloygen(afcoord)
```

<!--HJS_igeo_genSurface-->

### GenSurface方法

**说明**

产生面,返回面的ID。

**格式定义**

igeo.GenSurface(aiLineLoopID, iGroup, sType="plane")

**参数**

*aiLineLoopID*（`list[int, ...]`）：分量个数大于等于1，产生面域的闭环ID号，第一个ID为面的外边界，以后的ID为面内部的空腔。

*iGroup*（`int`）：面的组号，也即后续划分网格后的网格组号，大于等于1。

*sType*（`str`，可选，默认为`"plane"`，取值 `"plane"` / `"ruled"`，不区分大小写）：面的类型。

**备注**

> **Python 调用注意**：`aiLineLoopID` 必须传列表，即使只有一个线环 ID 也要加方括号，如 `[1]`。

( 1 )返回值为面的ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
aiLineLoopID1 = [1, 2, 3]
aiLineLoopID2 = [4]
#产生组号为 1 ,包含 2 个空腔的面域。
id1 = igeo.GenSurface(aiLineLoopID1, 1)
#产生组号为 2 的规则曲面
id2 = igeo.GenSurface(aiLineLoopID2, 2, "ruled")
```

<!--HJS_igeo_genCircleS-->

### GenCircleS方法

**说明**

产生圆面(一种Plane Surface), 返回Surface的ID。

**格式定义**

包含 3 种格式:

(1) 6 参数格式

igeo.GenCircleS(fcx, fcy, fcz, frad, fsize, iGroup)

(2) 8 参数格式

igeo.GenCircleS(fcx, fcy, fcz, frad, fsize, iGroup, fdipdir, fdipangle)

(3) 9 参数格式

igeo.GenCircleS(fcx, fcy, fcz, frad, fsize, iGroup, fnx, fny, fnz)

**参数**

*fcx*、*fcy*、*fcz*（`float`）：圆心坐标（单位：m）。

*frad*（`float`）：半径（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：面组号，大于等于1的自然数。

*fdipdir*、*fdipangle*（`float`）：圆面的倾向及倾角（单位：度）。

*fnx*、*fny*、*fnz*（`float`）：圆弧的法向量分量。

( 1 )返回值为Surface的ID号(大于等于 1 的自然数),创建出错返回1 。
( 2 )倾向、倾角模式输入时,地面法向为Z轴正方形,倾向 0 °为Y轴正方方,倾向 90 °角为X轴正方 向。
( 3 )法向量 *fnx* 、 *fny* 及 *fnz* 不必单位化,软件内部自动对其进行单位化。

**范例**

```python
#产生圆心(5,5,0),半径0.5m,网格尺寸0.01m的圆面
aloopid1 = igeo.GenCircleS(5.0, 5.0, 0.0, 0.5, 0.01, 1)
#产生圆心(0,0,0),半径1m,网格尺寸0.01m,倾向 30 度,倾角 40 度的圆面
aloopid2 = igeo.GenCircleS(0.0, 0 .0, 0.0, 1.0, 0.01, 2, 30.0, 40.0)
#产生圆心(0,0,0),半径1m,网格尺寸0.01m,法向量为(1,1,1)的圆面
aloopid3 = igeo.GenCircleS(0.0, 0 .0, 0.0, 1.0, 0.01, 2, 1.0, 1.0, 1.0)
```

<!--HJS_igeo_genEllipseS-->

### GenEllipseS方法

**说明**

产生椭圆面(一种Plane Surface), 返回Surface的ID。

**格式定义**

igeo.GenEllipseS(icID, fXaixs, fYaxis, fAngleX, fAngleY, fAngleZ, fsize, iGroup)

**参数**

*icID*（`int`）：椭圆面的圆心点ID。

*fXaixs*、*fYaxis*（`float`）：椭圆面X、Y方向半轴的长度。

*fAngleX*、*fAngleY*、*fAngleZ*（`float`）：椭圆闭环绕X、Y、Z轴的旋转角度（单位：度）。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：面组号，大于等于1的自然数。

**备注**

( 1 )返回值为Surface的ID号(大于等于 1 的自然数),创建出错返回1 。
( 2 )依据右手螺旋准则,大拇指为旋转轴方向,四指方向为旋转角度正方向。

**范例**

```python
#产生椭圆面
id1 = igeo.GenPoint(0, 0, 0, 0.1)
Ellipse1 = igeo.GenEllipseS(id1, 5, 3, 20, 50, 30, 0.2, 2)
```

<!--HJS_igeo_genRectS-->

### GenRectS方法

**说明**

产生矩形面(一种Plane Surface), 返回Surface的ID。

**格式定义**

igeo.GenRectS(fx1, fy1, fz1, fx2, fy2, fz2, fsize, iGroup)

**参数**

*fx1*、*fy1*、*fz1*（`float`）：矩形边框左下角的坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：矩形边框右上角的坐标（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：面组号，大于等于1的自然数。

**备注**

( 1 )返回值为Surface的ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
#产生边长为 1 m的正方形面,组号为 2 。
aloopid1 = igeo.GenRectS(0.0, 0.0, 0.0, 1.0, 1.0, 0.0, 0.01, 2)
```

<!--HJS_igeo_genPloygenS-->

### GenPloygenS方法

**说明**

产生多边形面(一种Plane Surface), 返回Surface的ID。

**格式定义**

igeo.GenPloygenS(afCoord, iGroup)

**参数**

*afCoord*（`list[list[float, ...], ...]`，二维列表）：第一维为节点个数，第二维为节点坐标及网格尺寸。实测传 3 分量点列表与 4 分量 `[x, y, z, size]` 列表都可调用成功。

*iGroup*（`int`）：面组号，大于等于1的自然数。

**备注**

> **Python 调用注意**：`afCoord` 必须传二维列表，不能改传扁平一维列表；实测每个点既可以写成 `[x, y, z]`，也可以写成 `[x, y, z, size]`。

( 1 )返回值为Surface的ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
#产生多边形平面,组号为 3 。
afcoord = [[0.0, 0.0, 0.0, 0.01],
           [1.0, 0.0, 0.0, 0.05],
           [2.0, 2.0, 0.0, 0.1],
           [2.0, 4.0, 0.0, 0.2],
           [1.0, 3.0, 0.0, 0.4],
           [0.0, 2.0, 0.0, 0.7]]
id = igeo.GenPloygenS(afcoord, 3)
```

<!--HJS_igeo_genRandomCircleS-->

### GenRandomCircleS方法

**说明**

在指定矩形空间内随机产生满足某种分布的一系列圆面。

**格式定义**

igeo.GenRandomCircleS(iTotalNo, afx2, afy2, afz2, sRadType, afRad2, sDipDType, afDipD2, sDipAType, afDipA2, fsize, iGroup)

**参数**

*iTotalNo*（`int`）：圆形面的总数，大于等于1的自然数。

*afx2*（`list[float, float]`，长度固定为2）：X方向的下限及上限（单位：m）。

*afy2*（`list[float, float]`，长度固定为2）：Y方向的下限及上限（单位：m）。

*afz2*（`list[float, float]`，长度固定为2）：Z方向的下限及上限（单位：m）。

*sRadType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：圆半径的随机类型。

*afRad2*（`list[float, float]`，长度固定为2）：圆半径的随机参数。

*sDipDType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：倾向的随机类型。

*afDipD2*（`list[float, float]`，长度固定为2）：倾向的随机参数。

*sDipAType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：倾角的随机类型。

*afDipA2*（`list[float, float]`，长度固定为2）：倾角的随机参数。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：面组号，大于等于1的自然数。

**备注**

> **Python 调用注意**：`afx2`/`afy2`/`afz2` 各含 2 个浮点数，如 `[xmin, xmax]`。

( 1 )倾向及倾角的单位都是角度,倾向在 0 360 度之间,倾角在 0 90 度之间。
( 2 )如果分布模式为"uniform", *fPra1* 及 *fPra2* 分别表示随机参数的下限及上限。
( 3 )如果分布模式为"normal"(随机公式 \$ y= \mu + \sigma x \$ \$ x=\sum\_{n=1}^{12}r\_n -6 \$,\$ \mu \$期望,\$\sigma\$标准差,\$r\_n\$为0-1之间均匀分布随机数),*fPra1*及*fPra2*分别表示随机值的期 望与标准差;正态分布时,如果产生的随机数小于0,强制等于0。
(4)如果分布模式为"weibull",*fPra1*及*fPra2*分别表示威布尔分布的\$k\$及\$\lambda\$值,weibull分 布概率密度函数为\$f(x) = \left{ \begin{array}{l}

\frac{k}{\lambda }{(\frac{x}{\lambda })^{k 1}}{e^{ {{(x/\lambda )}^k}}}\begin{array}{*{20}{c}} {}&{x \ge 0}*

*\end{array}\*

*0\begin{array}{*{20}{c}}

{}&{}&{}&{}&{}&{x < 0}

\end{array}

\end{array} \right.,\$概率为 \$F(x) = 1 {e^{ {{(x/\lambda )}^k}}},\$\$x\$为随机变量,\$\lambda\$>0 为比例因子,\$k\$>0为形状参数(\$k\$=1为指数分布,\$k\$=2为瑞利分布),(数值实现时,随机数公 式\$x = \lambda {( \ln (u))^{1/k}}\\$ ,其中u为0-1的均匀分布值)。

```python
#在面 3 中设置硬点 2
x = [0,100]
y = [0, 100]
z = [0, 100]
frad = [5.0, 10.0]
fdipd = [0, 360]
fdipa = [0,90]
igeo.GenRandomCircleS(200,x, y,z, "uniform", frad, "uniform", fdipd, "uniform",
fdipa, 2, 1)
```

<!--HJS_igeo_genSurfaceLoop-->

### GenSurfaceLoop方法

**说明**

产生面的闭环,返回Surface Loop的ID。

**格式定义**

包含 2 种格式

根据面的ID号数组产生封闭面环

igeo.GenSurfaceLoop(aiSurfaceID)

根据坐标框选产生封闭面环。

igeo.GenSurfaceLoop(fx1, fx2, fy1, fy2, fz1, fz2)

**参数**

*aiSurfaceID*（`list[int, ...]`）：分量个数大于等于2，为面的ID号，面ID号的输入顺序没有限定，但所有面必须形成一个封闭的Loop。

*fx1*、*fx2*（`float`）：X方向的坐标下限及上限（单位：m）。

*fy1*、*fy2*（`float`）：Y方向的坐标下限及上限（单位：m）。

*fz1*、*fz2*（`float`）：Z方向的坐标下限及上限（单位：m）。

**备注**

> **Python 调用注意**：`aiSurfaceID` 必须传列表，至少包含 2 个面 ID。

( 1 )返回值为Surface Loop的ID号(大于等于 1 的自然数),创建出错返回1 。

```python
#产生由面ID号为1,2,3,4组成的封闭面环
aSurface1 = [1,2,3,4]
SurfaceLoop1 = igeo.GenSurfaceLoop(aSurface1)
SurfaceLoop2 = igeo.GenSurfaceLoop(0,100,0,100,0,100)
```

<!--HJS_igeo_genBrick-->

### GenBrick方法

**说明**

产生砖块外表面的Loop,返回面Loop的ID。

**格式定义**

igeo.GenBrick(fx1, fy1, fz1, fx2, fy2, fz2, fsize, iGroup)

**参数**

*fx1*、*fy1*、*fz1*（`float`）：砖块坐下角的坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：砖块右上角的坐标（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：面Loop中各面的组号。

**备注**

( 1 )返回值为面Loop的ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
id1 = igeo.GenBrick(0, 0, 0, 1, 1, 1, 0.2, 1)
```

<!--HJS_igeo_genBall-->

### GenBall方法

**说明**

产生球面的Loop,返回面Loop的ID。

**格式定义**

igeo.GenBall(afCenter, frad, nside)

igeo.GenBall(fcx, fcy, fcz, frad, fsize, iGroup)

**参数**

*afCenter*（`list[float, float, float]`，长度固定为3）：球体中心的坐标（单位：m）。

*nside*（`int`）：球面离散剖分边数。

*fcx*、*fcy*、*fcz*（`float`）：球体中心的坐标（单位：m）。

*frad*（`float`）：球体的半径（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：面Loop中各面的组号。

**备注**

( 1 )返回值为面Loop的ID号(大于等于 1 的自然数),创建出错返回1 。

实测以上两种重载都可调用；若使用中心点重载，中心坐标必须整体传三元列表，不能拆成 3 个标量。

```python
id0 = igeo.GenBall([0, 0, 0], 0.5, 10)
id1 = igeo.GenBall(0, 0, 0,0.5, 0.05, 1)
```

<!--HJS_igeo_genEllipSoid-->

### GenEllipSoid方法

**说明**

产生椭球面(一种SurfaceLoop), 返回SurfaceLoop的ID。

**格式定义**

包含两种调用模式。

模式一，中心点列表模式。

igeo.GenEllipSoid(afCenter, frad1, frad2, frad3, nside)

模式二，沿着坐标轴的旋转角度模式。

igeo.GenEllipSoid(fCoordX, fCoordY, fCoordZ, fXaxis, fYaxis, fZaxis, fsize, iGroup, fAngleX, fAngleY, fAngleZ)

模式三，局部坐标系模式。

igeo.GenEllipSoid(fCoordX, fCoordY, fCoordZ, fXaxis, fYaxis, fZaxis, fsize, iGroup, fxx, fxy, fxz, fyx, fyy, fyz, fzx, fzy, fzz)

**参数**

*afCenter*（`list[float, float, float]`，长度固定为3）：椭球面的球心坐标。

*frad1*、*frad2*、*frad3*（`float`）：椭球三向半轴长度。

*nside*（`int`）：椭球离散剖分边数。

*fCoordX*、*fCoordY*、*fCoordZ*（`float`）：椭球面的球心坐标，依次为X、Y、Z的坐标值。

*fXaxis*、*fYaxis*、*fZaxis*（`float`）：椭球面X、Y、Z方向的半轴长（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：面组号，大于等于1的自然数。

*fAngleX*、*fAngleY*、*fAngleZ*（`float`）：椭球面绕X、Y、Z轴的旋转角度（单位：度）。

*fxx*、*fxy*、*fxz*、*fyx*、*fyy*、*fyz*、*fzx*、*fzy*、*fzz*（`float`）：局部坐标轴的9个分量。

**备注**

( 1 )返回值为SurfaceLoop的ID号(大于等于 1 的自然数),创建出错返回1 。
( 2 )依据右手螺旋准则,大拇指为旋转轴方向,四指方向为旋转角度正方向。

> 待确认：实测角度标量重载 `igeo.GenEllipSoid(0, 0, 0, 1, 1, 1, 0, 0, 0, 0.1, 1)` 可调用成功；但中心点列表重载 `igeo.GenEllipSoid([0, 0, 0], 1, 1, 1, 10)` 会报 `RuntimeError: API call failed with code -1`，其真实可用条件尚未核实清楚。

**范例**

```python
#产生椭球外表面,组号为 1 。
SurfaceLoop1 = igeo.GenEllipSoid(10, 7 , 2 , 6, 5, 4, 0.5, 1, 20, 40, -10)
```

<!--HJS_igeo_genCylinder-->

### GenCylinder方法

**说明**

产生圆柱面的Loop,返回面Loop的ID。

**格式定义**

igeo.GenCylinder(afPoint1, afPoint2, frad, nside)

igeo.GenCylinder(fx1, fy1, fz1, fx2, fy2, fz2, frad1, frad2, fsize1, fsize2, iGroup)

**参数**

*afPoint1*（`list[float, float, float]`，长度固定为3）：圆柱中心轴一侧端点坐标（单位：m）。

*afPoint2*（`list[float, float, float]`，长度固定为3）：圆柱中心轴另一侧端点坐标（单位：m）。

*frad*（`float`）：圆柱半径（单位：m）。

*nside*（`int`）：圆柱侧面离散剖分边数。

*fx1*、*fy1*、*fz1*（`float`）：圆柱中心轴一侧端点坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：圆柱中心轴另一侧端点坐标（单位：m）。

*frad1*（`float`）：内半径尺寸（单位：m），该值如果小于等于0，表示产生实心圆柱。

*frad2*（`float`）：外半径尺寸（单位：m），该值必须大于*frad1*。

*fsize1*、*fsize2*（`float`）：内圆柱面及外圆柱面尺寸（单位：m）。

*iGroup*（`int`）：面Loop中各面的组号。

**备注**

( 1 )返回值为面Loop的ID号(大于等于 1 的自然数),创建出错返回1 。

> 待确认：实测盒参数重载 `igeo.GenCylinder(0, 0, 0, 0, 0, 1, 0.5, 1, 0.1, 0.1, 1)` 可调用成功；但轴线列表重载 `igeo.GenCylinder([0, 0, 0], [0, 0, 1], 1, 10)` 会报 `RuntimeError: API call failed with code -1`。

**范例**

```python
id1 = igeo.GenCylinder(0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.2, 0.5, 0.05, 0.05,
1)
```

<!--HJS_igeo_genVolume-->

### GenVolume方法

**说明**

产生体,返回体的ID。

**格式定义**

igeo.GenVolume(aiSurfaceLoopID, iGroup)

**参数**

*aiSurfaceLoopID*（`list[int, ...]`）：分量个数大于等于1，产生体积所需要的闭环面ID号，第一个ID为体的外边界，以后的ID为体内部的空腔。

*iGroup*（`int`）：面的组号，也即后续划分网格后的网格组号，大于等于1。

**备注**

> **Python 调用注意**：`aiSurfaceLoopID` 必须传列表，即使只有一个面环 ID 也要加方括号，如 `[1]`。

( 1 )返回值为体的ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
aSurfaceLoop1 = [1, 2, 3]
#产生组号为 1 ,包含 2 个空腔的体积。
Volume1 = igeo.GenVolume(aSurfaceLoop1, 1)
```

<!--HJS_igeo_genBrickV-->

### GenBrickV方法

**说明**

产生砖块体,返回体的ID。

**格式定义**

igeo.GenBrickV(afCoord, iGroup)

igeo.GenBrickV(fx1, fy1, fz1, fx2, fy2, fz2, fsize, iGroup)

**参数**

*afCoord*（`list[float, float, float, float, float, float]`，长度固定为6）：砖块坐下角和右上角的坐标，依次为 `[x1, y1, z1, x2, y2, z2]`。实测该重载必须是长度固定为6的一维列表。

*fx1*、*fy1*、*fz1*（`float`）：砖块坐下角的坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：砖块右上角的坐标（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：体的组号，大于等于1的自然数。

( 1 )返回值为体的ID号(大于等于 1 的自然数),创建出错返回1 。

**范例**

```python
id0 = igeo.GenBrickV([0, 0, 0, 1, 1, 1], 1)
id1 = igeo.GenBrickV(0, 0, 0, 1, 1, 1, 0.2, 1)
```

<!--HJS_igeo_genBallV-->

### GenBallV方法

**说明**

产生球体,返回体Loop的ID。

**格式定义**

igeo.GenBallV(afCenter, frad, nside, iGroup)

igeo.GenBallV(fcx, fcy, fcz, frad, fsize, iGroup)

**参数**

*afCenter*（`list[float, float, float]`，长度固定为3）：球体中心的坐标（单位：m）。

*nside*（`int`）：球体离散剖分边数。

*fcx*、*fcy*、*fcz*（`float`）：球体中心的坐标（单位：m）。

*frad*（`float`）：球体的半径（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：体的组号，大于等于1的自然数。

**备注**

( 1 )返回值为体的ID号(大于等于 1 的自然数),创建出错返回1 。

实测以上两种重载都可调用；若使用中心点重载，中心坐标必须整体传三元列表。

**范例**

```python
id0 = igeo.GenBallV([0, 0, 0], 0.5, 10, 1)
id1 = igeo.GenBallV(0, 0, 0,0.5, 0.05, 1)
```

<!--HJS_igeo_genEllipSoidV-->

### GenEllipSoidV方法

**说明**

产生椭球体,返回体的ID。

**格式定义**

包含两种调用模式。

模式一，中心点列表模式

igeo.GenEllipSoidV(afCenter, frad1, frad2, frad3, nside, iGroup)

模式二，沿着坐标轴的旋转角度模式

igeo.GenEllipSoidV(fCoordX, fCoordY, fCoordZ, fXaxis, fYaxis, fZaxis, fsize, iGroup, fAngleX, fAngleY, fAngleZ)

模式三，按照局部坐标系进行旋转。

igeo.GenEllipSoidV(fCoordX, fCoordY, fCoordZ, fXaxis, fYaxis, fZaxis, fsize, iGroup, fxx, fxy, fxz, fyx, fyy, fyz, fzx, fzy, fzz)

**参数**

*afCenter*（`list[float, float, float]`，长度固定为3）：椭球面的球心坐标。

*frad1*、*frad2*、*frad3*（`float`）：椭球三向半轴长度。

*nside*（`int`）：椭球离散剖分边数。

*fCoordX*、*fCoordY*、*fCoordZ*（`float`）：椭球面的球心坐标，依次为X、Y、Z的坐标值。

*fXaxis*、*fYaxis*、*fZaxis*（`float`）：椭球面X、Y、Z方向的半轴长（单位：m）。

*fsize*（`float`）：网格尺寸（单位：m）。

*iGroup*（`int`）：面组号，大于等于1的自然数。

*fAngleX*、*fAngleY*、*fAngleZ*（`float`）：椭圆体绕X、Y、Z轴的旋转角度（单位：度）。

*fxx*、*fxy*、*fxz*、*fyx*、*fyy*、*fyz*、*fzx*、*fzy*、*fzz*（`float`）：局部坐标轴的9个分量。

**备注**

( 1 )返回值为体的ID号(大于等于 1 的自然数),创建出错返回1 。
( 2 )依据右手螺旋准则,大拇指为旋转轴方向,四指方向为旋转角度正方向。

实测中心点列表重载 `igeo.GenEllipSoidV([0, 0, 0], 1, 1, 1, 10, 1)` 与角度标量重载都可调用成功。

**范例**

```python
EllipSoid0 = igeo.GenEllipSoidV([0, 0, 0], 1, 1, 1, 10, 1)
EllipSoid1 = igeo.GenEllipSoidV(20, 30, 5, 10, 8, 5, 1, 3, 20, 40, -10)
```

<!--HJS_igeo_genCylinderV-->

### GenCylinderV方法

**说明**

产生圆柱体,返回体的ID。

**格式定义**

igeo.GenCylinderV(afPoint1, afPoint2, frad, nside, iGroup)

igeo.GenCylinderV(fx1, fy1, fz1, fx2, fy2, fz2, frad1, frad2, fsize1, fsize2, iGroup)

**参数**

*afPoint1*（`list[float, float, float]`，长度固定为3）：圆柱中心轴一侧端点坐标（单位：m）。

*afPoint2*（`list[float, float, float]`，长度固定为3）：圆柱中心轴另一侧端点坐标（单位：m）。

*frad*（`float`）：圆柱半径（单位：m）。

*nside*（`int`）：圆柱侧面离散剖分边数。

*fx1*、*fy1*、*fz1*（`float`）：圆柱中心轴一侧端点坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：圆柱中心轴另一侧端点坐标（单位：m）。

*frad1*（`float`）：内半径尺寸（单位：m），该值如果小于等于0，表示产生实心圆柱。

*frad2*（`float`）：外半径尺寸（单位：m），该值必须大于*frad1*。

*fsize1*、*fsize2*（`float`）：内圆柱面及外圆柱面尺寸（单位：m）。

*iGroup*（`int`）：体的组号，大于等于1的自然数。

**备注**

返回值为体的ID号(大于等于 1 的自然数),创建出错返回1 。

> 待确认：实测盒参数重载 `igeo.GenCylinderV(0, 0, 0, 0, 0, 1, 0.5, 1, 0.1, 0.1, 1)` 可调用成功；但轴线列表重载 `igeo.GenCylinderV([0, 0, 0], [0, 0, 1], 1, 10, 1)` 会报 `RuntimeError: API call failed with code -1`。

**范例**

```python
id1 = igeo.GenCylinderV(0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.2, 0.5, 0.05, 0.05,
1)
```

<!--HJS_igeo_extrude-->

### Extrude方法

**说明**

平移拉伸几何元素。

**格式定义**

igeo.Extrude(sType, aiID, DeltX, DeltY, DeltZ, nsize, fsize, iGroup=None)

**参数**

*sType*（`str`）：几何元素的类型。实测 `Copy/Move/Rotate...` 这类变换接口不能传小写 `"point"` / `"line"` / `"surface"` 等字符串；需使用与范例一致的首字母大写形式，如 `"Point"`、`"Line"`、`"Surface"`、`"Volume"`。

*aiID*（`list[int, ...]`）：所选元素ID的ID号（大于等于1）。

*DeltX*、*DeltY*、*DeltZ*（`float`）：平移拉伸一次x、y、z方向的偏移量（单位：m）。

*nsize*（`int`）：大于等于1，平移拉伸的次数。

*fsize*（`float`）：平移拉伸形成的几何元素的网格尺寸（单位：m）。

*iGroup*（`int`，可选）：平移拉伸形成的几何元素组号，大于等于1的自然数。

**备注**

> **Python 调用注意**：`aiID` 必须传列表，即使只变换一个元素也要加方括号，如 `[1]`。

( 1 )sType为"point"时iGroup不能赋值,为"line"、"lineloop"时iGroup必须赋值,为"surface"时 iGroup赋值与否均可,不赋值时与surface的组号一致。
( 2 )构造aiID的Array整型时,若仅有一个元素,选择"[]"形式,若有 2个及以上数量的元素ID,"[]"和 "new Array"形式均可。
( 3 )调用成功返回 1 ,错误返回1 。

**范例**

```python
#拉伸面 1 和面 2 生成实体
aSurface1 = [Surface1, Surface2]
Ope1 = igeo.Extrude("Surface", aSurface1, 0.2, 0.3, 0.4, 3, 0.3, 2)
```

<!--HJS_igeo_rotate-->

### Rotate方法

**说明**

旋转拉伸几何元素。

**格式定义**

igeo.Rotate(sType, aiID, Point1X, Point1Y, Point1Z, Point2X, Point2Y, Point2Z, fAngle, nsize, fsize, iGroup=None)

**参数**

*sType*（`str`）：几何元素的类型。实测 `Copy/Move/Rotate...` 这类变换接口不能传小写 `"point"` / `"line"` / `"surface"` 等字符串；需使用与范例一致的首字母大写形式，如 `"Point"`、`"Line"`、`"Surface"`、`"Volume"`。

*aiID*（`list[int, ...]`）：所选元素ID的ID号（大于等于1）。

*Point1X*、*Point1Y*、*Point1Z*（`float`）：旋转轴一端的坐标值。

*Point2X*、*Point2Y*、*Point2Z*（`float`）：旋转轴另一端的坐标值。

*fAngle*（`float`）：绕旋转轴旋转拉伸一次的角度（单位：度）。

*nsize*（`int`）：大于等于1，旋转拉伸的次数。

*fsize*（`float`）：旋转拉伸形成的几何元素的网格尺寸（单位：m）。

*iGroup*（`int`，可选）：旋转拉伸形成的几何元素的组号。

**备注**

> **Python 调用注意**：`aiID` 必须传列表，即使只变换一个元素也要加方括号，如 `[1]`。

( 1 )sType为"point"时iGroup不能赋值,为"line"、"lineloop"时iGroup必须赋值,为"surface"时 iGroup赋值与否均可,不赋值时与surface的组号一致。
( 2 )构造aiID的Array整型时,若仅有一个元素,选择"[]"形式,若有 2个及以上数量的元素ID,"[]"和 "new Array"形式均可。
( 3 )调用成功返回 1 ,错误返回1 。

```python
#旋转拉伸面 1 和面 2 生成实体
aSurface1 = [Surface1, Surface2]
Ope1 = igeo.Rotate("Surface", aSurface1, -20, 0, 0, -25, -5, 0, 60, 5, 0.5)
```

<!--HJS_igeo_glue-->

### Glue方法

**说明**

对几何元素进行"粘接"操作,保证接触处网格一致。

**格式定义**

igeo.Glue(sType, iEntity1=None, iEntity2=None)

**参数**

*sType*（`str`，取值 `"surface"` / `"volume"`，大小写均可）：几何元素的类型。

*iEntity1*、*iEntity2*（`int`，可选）：所选元素ID的ID号（大于等于1）。

**备注**

( 1 )sType为"surface"时 *iEntity1* 和 *iEntity2* 可以指定或不指定,若不指定则对整个模型所有可粘接 的面进行操作。
( 2 )sType为"volume"时 *iEntity1* 和 *iEntity2* 必须指定。
( 3 )调用成功返回 1 ,错误返回1 。

**范例**

```python
#对Volume1和Volume2执行glue操作
Ope1 = igeo.Glue("Volume", Volume1, Volume2)
```

<!--HJS_igeo_copy-->

### Copy方法

**说明**

对几何元素进行平移复制操作。

**格式定义**

igeo.Copy(sType, aiID, DeltX, DeltY, DeltZ, nsize)

**参数**

*sType*（`str`）：几何元素的类型。实测 `Copy` 接口传小写 `"line"` 会报 `ValueError: Invalid copy type: line`；应使用首字母大写形式，如 `"Line"`、`"Surface"`、`"Volume"`。

*aiID*（`list[int, ...]`）：所选元素ID的ID号（大于等于1）。

*DeltX*、*DeltY*、*DeltZ*（`float`）：平移复制一次x、y、z方向的偏移量（单位：m）。

*nsize*（`int`）：大于等于1，平移复制的次数。

**备注**

> **Python 调用注意**：`aiID` 必须传列表，即使只变换一个元素也要加方括号，如 `[1]`。

( 1 )构造aiID的Array整型时,若仅有一个元素,选择"[]"形式,若有 2个及以上数量的元素ID,"[]"和 "new Array"形式均可。
( 2 )调用成功返回 1 ,错误返回1 。

```python
#对面集执行copy操作
aSurface1 = [Surface1, Surface2, Surface3]
Ope1 = igeo.Copy("Surface", aSurface1, 1, 4, 2, 5)
```

<!--HJS_igeo_move-->

### Move方法

**说明**

对几何元素进行平移操作。

**格式定义**

igeo.Move(sType, aiID, DeltX, DeltY, DeltZ)

**参数**

*sType*（`str`）：几何元素的类型。实测 `Move` 接口与 `Copy` 一样，应使用首字母大写形式，如 `"Line"`、`"Surface"`、`"Volume"`。

*aiID*（`list[int, ...]`）：所选元素ID的ID号（大于等于1）。

*DeltX*、*DeltY*、*DeltZ*（`float`）：平移的x、y、z方向偏移量（单位：m）。

**备注**

> **Python 调用注意**：`aiID` 必须传列表，即使只变换一个元素也要加方括号，如 `[1]`。

( 1 )构造aiID的Array整型时,若仅有一个元素,选择"[]"形式,若有 2个及以上数量的元素ID,"[]"和 "new Array"形式均可。
( 2 )调用成功返回 1 ,错误返回1 。

**范例**

```python
#对面集执行Move操作
aSurface1 = [Surface1, Surface2, Surface3]
Ope1 = igeo.Move("Surface", aSurface1, 1, 4, 2, 5)
```

<!--HJS_igeo_rotaCopy-->

### RotateCopy方法

**说明**

对几何元素进行旋转复制操作。

**格式定义**

igeo.RotateCopy(sType, aiID, Point1X, Point1Y, Point1Z, Point2X, Point2Y, Point2Z, fAngle, nsize)

**参数**

*sType*（`str`）：几何元素的类型。实测 `RotateCopy`/`RotateMove` 这类接口应使用首字母大写形式，如 `"Line"`、`"Surface"`、`"Volume"`。

*aiID*（`list[int, ...]`）：所选元素ID的ID号（大于等于1）。

*Point1X*、*Point1Y*、*Point1Z*（`float`）：旋转轴一端的坐标值。

*Point2X*、*Point2Y*、*Point2Z*（`float`）：旋转轴另一端的坐标值。

*fAngle*（`float`）：绕旋转轴旋转复制一次的角度（单位：度）。

*nsize*（`int`）：大于等于1，旋转复制的次数。

( 1 )构造aiID的Array整型时,若仅有一个元素,选择"[]"形式,若有 2个及以上数量的元素ID,"[]"和 "new Array"形式均可。
( 2 )调用成功返回 1 ,错误返回1 。

**范例**

```python
#对体集执行rotatecopy操作
aVolume1 = [Volume1, Volume2, Volume3]
Ope1 = igeo.RotateCopy("Volume", aVolume1, -20, -10, 0, -30, 0, 5, 60, 5)
```

<!--HJS_igeo_rotaMove-->

### RotateMove方法

**说明**

对几何元素进行旋转移动操作。

**格式定义**

igeo.RotateMove(sType, aiID, Point1X, Point1Y, Point1Z, Point2X, Point2Y, Point2Z, fAngle)

**参数**

*sType*（`str`）：几何元素的类型。实测 `RotateCopy`/`RotateMove` 这类接口应使用首字母大写形式，如 `"Line"`、`"Surface"`、`"Volume"`。

*aiID*（`list[int, ...]`）：所选元素ID的ID号（大于等于1）。

*Point1X*、*Point1Y*、*Point1Z*（`float`）：旋转轴一端的坐标值。

*Point2X*、*Point2Y*、*Point2Z*（`float`）：旋转轴另一端的坐标值。

*fAngle*（`float`）：绕旋转轴旋转移动的角度（单位：度）。

**备注**

( 1 )构造aiID的Array整型时,若仅有一个元素,选择"[]"形式,若有 2个及以上数量的元素ID,"[]"和 "new Array"形式均可。
( 2 )调用成功返回 1 ,错误返回1 。

**范例**

```python
#对体集执行rotaMove操作
aVolume1 = [Volume1, Volume2, Volume3]
Ope1 = igeo.RotateMove("Volume", aVolume1, -20, -10, 0, -30, 0, 5, 60, 5)
```

<!--HJS_igeo_mirrorCopy-->

### MirrorCopy方法

**说明**

对几何元素进行镜像复制操作。

**格式定义**

igeo.MirrorCopy(sType, aiID, Point1X, Point1Y, Point1Z, Point2X, Point2Y, Point2Z, Point3X, Point3Y, Point3Z)

**参数**

*sType*（`str`）：几何元素的类型。实测 `MirrorCopy`/`MirrorMove` 这类接口应使用首字母大写形式，如 `"Line"`、`"Surface"`、`"Volume"`。

*aiID*（`list[int, ...]`）：所选元素ID的ID号（大于等于1）。

*Point1X*、*Point1Y*、*Point1Z*（`float`）：镜像面一点的坐标值。

*Point2X*、*Point2Y*、*Point2Z*（`float`）：镜像面一点的坐标值。

*Point3X*、*Point3Y*、*Point3Z*（`float`）：镜像面一点的坐标值。

**备注**

> **Python 调用注意**：`aiID` 必须传列表，即使只变换一个元素也要加方括号，如 `[1]`。

( 1 )镜像面内的三点应当不共线。
( 2 )构造aiID的Array整型时,若仅有一个元素,选择"[]"形式,若有 2个及以上数量的元素ID,"[]"和 "new Array"形式均可。
( 3 )调用成功返回 1 ,错误返回1 。

**范例**

```python
#对面集执行Mirrorcopy操作
aSurface1 = [Surface1, Surface2, Surface3]
Ope1 = igeo.MirrorCopy("Surface", aSurface1, -20, 0, 0, 0, 0, 20, -20, 10,
0)
```

<!--HJS_igeo_mirrorMove-->

### MirrorMove方法

**说明**

对几何元素进行镜像移动操作。

**格式定义**

igeo.MirrorMove(sType, aiID, Point1X, Point1Y, Point1Z, Point2X, Point2Y, Point2Z, Point3X, Point3Y, Point3Z)

**参数**

*sType*（`str`）：几何元素的类型。实测 `MirrorCopy`/`MirrorMove` 这类接口应使用首字母大写形式，如 `"Line"`、`"Surface"`、`"Volume"`。

*aiID*（`list[int, ...]`）：所选元素ID的ID号（大于等于1）。

*Point1X*、*Point1Y*、*Point1Z*（`float`）：镜像面一点的坐标值。

*Point2X*、*Point2Y*、*Point2Z*（`float`）：镜像面一点的坐标值。

*Point3X*、*Point3Y*、*Point3Z*（`float`）：镜像面一点的坐标值。

**备注**

> **Python 调用注意**：`aiID` 必须传列表，即使只变换一个元素也要加方括号，如 `[1]`。

( 1 )镜像面内的三点应当不共线。
( 2 )构造aiID的Array整型时,若仅有一个元素,选择"[]"形式,若有 2个及以上数量的元素ID,"[]"和 "new Array"形式均可。
( 3 )调用成功返回 1 ,错误返回1 。

```python
#对面集执行MirrorMove操作
aSurface1 = [Surface1, Surface2, Surface3]
Ope1 = igeo.MirrorMove("Surface", aSurface1, -20, 0, 0, 0, 0, 20, -20, 10,
0)
```

<!--HJS_igeo_setHardPointToFace-->

### SetHardPointToFace方法

**说明**

在平面内设置硬点,剖分网格时强制将该点作为节点。

**格式定义**

igeo.SetHardPointToFace(PointID, FaceID)

**参数**

*PointID*（`int`）：硬点的ID号，大于等于1的自然数。

*FaceID*（`int`）：面的ID号，大于等于1的自然数。

**备注**

( 1 )硬点的创建可通过igeo.GenPoint(<>)实现。
( 2 )调用成功返回 0 ,错误返回1 。

**范例**

```python
#在面 3 中设置硬点 2
id = igeo.SetHardPointToFace(2, 3)
```

<!--HJS_igeo_setHardLineToFace-->

### SetHardLineToFace方法

**说明**

在平面内设置硬线,剖分网格时将该硬线作为网格剖分的边界。

**格式定义**

igeo.SetHardLineToFace(LineID, FaceID)

**参数**

*LineID*（`int`）：硬线的ID号，大于等于1的自然数。

*FaceID*（`int`）：面的ID号，大于等于1的自然数。

**备注**

( 1 )硬线的创建可通过igeo.GenLine(<>)或igeo.GenCurvedLine(<>)实现。
( 2 )调用成功返回 0 ,错误返回1 。

**范例**

```python
#在面 3 中设置硬线 2
id = igeo.SetHardLineToFace(2, 3)
```

<!--HJS_igeo_setHardPointToVol-->

### SetHardPointToVol方法

**说明**

在体内设置硬点,剖分网格时强制将该点作为节点。

**格式定义**

igeo.SetHardPointToVol(PointID, VolID)

**参数**

*PointID*（`int`）：硬点的ID号，大于等于1的自然数。

*VolID*（`int`）：体的ID号，大于等于1的自然数。

**备注**

( 1 )硬点的创建可通过igeo.GenPoint(<>)实现。
( 2 )调用成功返回 0 ,错误返回1 。

**范例**

```python
#在体 3 中设置硬点 2
id = igeo.SetHardPointToVol(2, 3)
```

<!--HJS_igeo_setHardLineToVol-->

### SetHardLineToVol方法

**说明**

在体内内设置硬线,剖分网格时将该硬线作为网格剖分的边界。

**格式定义**

igeo.SetHardLineToVol(LineID, VolID)

**参数**

*LineID*（`int`）：硬线的ID号，大于等于1的自然数。

*VolID*（`int`）：体的ID号，大于等于1的自然数。

**备注**

( 1 )硬线的创建可通过igeo.GenLine(<>)或igeo.GenCurvedLine(<>)实现。
( 2 )调用成功返回 0 ,错误返回1 。

**范例**

```python
#在体 3 中设置硬线 2
id = igeo.SetHardLineToVol(2, 3)
```

<!--HJS_igeo_setHardSurfToVol-->

### SetHardSurfToVol方法

**说明**

在体内内设置硬面,剖分网格时将该硬面作为网格剖分的边界。

**格式定义**

igeo.SetHardSurfToVol(SurfID, VolID)

**参数**

*SurfID*（`int`）：硬面的ID号，大于等于1的自然数。

*VolID*（`int`）：体的ID号，大于等于1的自然数。

( 1 )调用成功返回 0 ,错误返回1 。

**范例**

```python
#在体 3 中设置硬面 2
id = igeo.SetHardSurfToVol(2, 3)
```

<!--HJS_igeo_setGroup-->

### SetGroup方法

**说明**

对点、线、线环、面、面环、体等几何元素进行重新分组。

**格式定义**

igeo.SetGroup(sName, iGroup, iIDLow, iIDUp)

**参数**

*sName*（`str`，取值 `"point"` / `"line"` / `"lineloop"` / `"surface"` / `"surfaceloop"` / `"volume"`，全部为小写）：几何元素的类型。

*iGroup*（`int`）：重新分组的组号，大于等于1的自然数。

*iIDLow*、*iIDUp*（`int`）：几何元素ID号的下限及上限。

**备注**

( 1 )调用成功返回 0 ,错误返回1 。

**范例**

```python
#对id号为 1 3 的体重新命名为组 5
iv = igeo.SetGroup("volume", 5 , 1, 3)
```

<!--HJS_igeo_setGroupAuto-->

### SetGroupAuto方法

**说明**

对点、线、线环、面、面环、体等几何元素按序号进行自动分组。

**格式定义**

igeo.SetGroupAuto(sName, iGrpBeg=1)

**参数**

*sName*（`str`，取值 `"point"` / `"line"` / `"lineloop"` / `"surface"` / `"surfaceloop"` / `"volume"`，全部为小写）：几何元素的类型。

*iGrpBeg*（`int`，可选，默认为`1`）：自动分组的起始组号，大于等于1的自然数。

**备注**

( 1 ) 调用成功返回 0 ,错误返回1 。
( 2 ) 选定几何元素会从起始组号 *iGrpBeg* 开始,逐渐累加形成新组号。

```python
#对体进行自动分组,起始组号为 3
igeo.SetGroupAuto("volume", 3)
```

<!--HJS_igeo_setSize-->

### SetSize方法

**说明**

根据ID号下限及上限设置点、线、线环、面、面环、体的网格尺寸。

**格式定义**

igeo.SetSize(sName, fSize, iIDLow, iIDUp)

**参数**

*sName*（`str`，取值 `"point"` / `"line"` / `"lineloop"` / `"surface"` / `"surfaceloop"` / `"volume"`，全部为小写）：几何元素的类型。

*fSize*（`float`）：所选择实体的网格尺寸（单位：m）。

*iIDLow*、*iIDUp*（`int`）：点ID的下限及上限。

**备注**

( 1 )调用成功返回 0 ,错误返回1 。

**范例**

```python
#设定ID值为 2 10 范围的点的网格尺寸为0.05m
igeo.SetSize("point", 0.05, 2, 10)
```

<!--HJS_igeo_getID-->

### GetID方法

**说明**

获取离某一坐标最近的点、线、线环、面、面环、体的ID值(从 1 开始标号)。

**格式定义**

igeo.GetID(sName, fx, fy, fz)

**参数**

*sName*（`str`，取值 `"point"` / `"line"` / `"lineloop"` / `"surface"` / `"surfaceloop"` / `"volume"`，全部为小写）：几何元素的类型。

*fx*、*fy*、*fz*（`float`）：某一点坐标（单位：m）。

**备注**

( 1 ) 调用成功返回大于 0 的整数,错误返回1 (表示模型中没有该元素存在)。
( 2 ) 元素为"line"、"lineloop"、"surface"、"surfaceloop"、"volume"时,元素的坐标用构成元素的 点集的平均值表示。

```python
#获取离(5,5,5)最近的点的ID值
id = igeo.GetID("point", 5.0, 5.0, 5.0)
```

<!--HJS_igeo_getValue-->

### GetValue方法

**说明**

获取igeo类中的变量值。

**格式定义**

igeo.GetValue(sName, iflag=1)

**参数**

*sName*（`str`）：变量名称。可取值包括合并指标（`"IfMerge"`）、全局容差（`"Size"`）、是否自动显示几何（`"IfIgeoShowAuto"`）。

*iflag*（`int`，可选，默认为`1`）：变量分量ID号，大于等于1的自然数。

**备注**

( 1 ) *sName* 包括合并指标("IfMerge")、全局容差("Size")、是否自动显示几何 ("IfIgeoShowAuto")。
( 2 )调用成功,返回需要获取的参数值;调用失败,返回1 。

**范例**

```python
#获取全局容差
ftol = igeo.GetValue("Tol")
```

<!--HJS_igeo_setValue-->

### SetValue方法

**说明**

设置igeo类中的变量值。

**格式定义**

igeo.SetValue(sName, fValue, iflag=1)

**参数**

*sName*（`str`）：变量名称。可取值包括合并指标（`"IfMerge"`）、全局容差（`"Size"`）、是否自动显示几何（`"IfIgeoShowAuto"`）。

*fValue*（`float`）：设定的值。

*iflag*（`int`，可选，默认为`1`）：变量分量ID号，大于等于1的自然数。

**备注**

( 1 ) *sName* 包括合并指标("IfMerge")、全局容差("Size")、是否自动显示几何 ("IfIgeoShowAuto")。
( 2 )调用成功,返回 0 ;调用失败,返回1 。

**范例**

```python
igeo.SetValue("IfMerge", 1)
```

<!--HJS_igeo_import-->

### Import方法

**说明**

从外部文件导入几何模型。

**格式定义**

igeo.Import(FileType, FilePath=None)

**参数**

*FileType*（`int` 或 `str`）：文件类型。ID号输入为：`1`导入DXF格式几何模型，`2`STL格式的网格导入，`3`-Block3D。字符串输入为：`"dxf"`、`"stl"`、`"blk3d"`，大小写均可。

*FilePath*（`str`，可选）：网格文件的路径及文件名。可以是完整路径，也可以是相对路径，或当前目录下的文件名。也可以为空，如为空，则会跳出对话框，让用户通过界面进行选取。

**备注**

( 1 )从DXF导入时,可导入直线段、多段线、圆弧、椭圆弧等信息。
( 2 )从STL导入时,文本及二进制均可。由于从STL导入的是离散的三角面片,因此软件需要划分大 量时间进行面片的拼合操作,故耗时较长。
( 3 )从Block3D导入时,导入的是BlockCut模块产生的三维块体。

**范例**

```python
igeo.Import("stl")
igeo.Import("dxf","feng.dxf")
igeo.Import("blk3d","block.blk3d_igeo")
```

<!--HJS_igeo_printInfo-->

### PrintInfo方法

**说明**

打印几何信息。

**格式定义**

igeo.PrintInfo(iLevel=1)

**参数**

*iLevel*（`int`，可选，默认为`1`，取值 `1` / `2`）：打印信息的等级。`1`简单信息打印，`2`详细信息打印。

**备注**

调用该函数,将打印点、线、线框、面、面环、体的信息。

```python
igeo.PrintInfo()
igeo.PrintInfo( 2 )
```

<!--HJS_igeo_delete-->

### Delete方法

**说明**

删除几何信息。

**格式定义**

igeo.Delete(sType, aiID, iSubFlag=0)

**参数**

*sType*（`str`，取值 `"point"` / `"line"` / `"lineloop"` / `"surface"` / `"surfaceloop"` / `"volume"`，大小写均可）：几何元素的类型。

*aiID*（`list[int, ...]`）：所选元素ID的ID号（大于等于1）。

*iSubFlag*（`int`，可选，默认为`0`，取值 `0` / `1`）：删除下级元素选项。`0`不删除下级元素，`1`删除下级元素。

**备注**

( 1 )执行还函数后,所有几何元素的序号及ID号将会重新排列。
( 2 )调用成功返回 0 ,调用错误返回1 。

**范例**

```python
aa = [1,2,3]
igeo.Delete("line", aa)
igeo.Delete("volume", aa,1)
```

<!--HJS_igeo_deleteByBound-->

### DeleteByBound方法

**说明**

删除几何边界控制下几何信息。

**格式定义**

igeo.DeleteByBound(sType, afBoundCoord, fZoomR=1.0, iPosFlag=1)

**参数**

*sType*（`str`，取值 `"point"` / `"line"` / `"lineloop"` / `"surface"` / `"surfaceloop"` / `"volume"`，大小写均可）：几何元素的类型。

*afBoundCoord*（`list[float, ...]`）：边界坐标。实测真实绑定要求传扁平一维坐标列表 `[x1, y1, z1, x2, y2, z2, ...]`，不能传二维点列表。

> **Python 调用注意**：`afBoundCoord` 必须传一维扁平列表，不能传 `[[x, y, z], ...]` 形式的二维列表。

*fZoomR*（`float`，可选，默认为`1.0`）：边界坐标的缩放因子，大于0。缩放因子用途，当边界位置不变，调整缩放因子可以更加精细地控制需要删除的对象。

*iPosFlag*（`int`，可选，默认为`1`，取值 `0` / `1`）：边界内外选项。`0`删除边界内部元素，`1`删除边界外部元素。

( 1 )执行还函数后,所有几何元素的序号及ID号将会重新排列。
( 2 )调用成功返回 0 ,调用错误返回1 。
( 3 )目前仅实现了线段删除的功能。

**范例**

```python
acoord = [0,0,0, 10,0,0, 10,8,0, 6,8,0, 4,3,0, 0,3,0]
igeo.DeleteByBound("line",acoord, 1.1)
```

<!--HJS_igeo_clear-->

### Clear方法

**说明**

清除几何信息数据。

**格式定义**

igeo.Clear()

**参数**

**备注**

调用该函数,将清除内存中存储的所有几何信息。

**范例**

```python
igeo.Clear()
```
