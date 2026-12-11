<!--HJS_pdyna_NoSpherical_Particle-->

## 非球形颗粒接口

本节主要介绍非球形颗粒的 接口，具体见表3.6。

<div align = "center">表3.6 非球形颗粒计算接口</div>

| 序号 | 函数名                    | 说明                                                     |
| ---- | ------------------------- | -------------------------------------------------------- |
| 1    | CrtEllipsePart            | 创建单个椭圆形颗粒                                       |
| 2    | CrtEllipsoidPart          | 创建单个椭球体颗粒                                       |
| 3    | CrtPolygonPart            | 创建单个多边形颗粒                                       |
| 4    | CrtPolyhedronPart         | 创建单个多面体颗粒                                       |
| 5    | CrtPolyhedronPartSTL      | 基于STL文件创建单个多面体颗粒                            |
| 6    | CrtEllipsePartFromFile    | 导入PDyna格式的球颗粒文件，并基于此创建椭圆形颗粒        |
| 7    | CrtEllipsoidPartFromFile  | 导入PDyna格式的球颗粒文件，并基于此创建椭球体颗粒        |
| 8    | CrtPolygonPartFromFile    | 导入PDyna格式的球颗粒文件，并基于此创建多边形颗粒        |
| 9    | CrtPolyhedronPartFromFile | 导入PDyna格式的球颗粒文件及STL文，并基于此创建多面体颗粒 |
| 10   | ImportPartGenvi           | 导入Genvi格式的网格文件，创建多边形及多面体颗粒          |
| 11   | ImportPartGenviPar        | 导入GenviPar格式的网格文件，创建椭圆及椭球颗粒           |
| 12   | ExportPartGenvi           | 导出Genvi格式的网格文件                                  |
| 13   | ExportPartGenviPar        | 导出GenviPar格式的网格文件                               |
| 14   | SetPartMat                | 设置颗粒Part的材料参数                                   |
| 15   | RandomizePartMat          | 对Part的材料参数进行随机                                 |
| 16   | SetPartVel                | 设置Part的平动速度                                       |
| 17   | SetPartRotaVel            | 设置Part的转动速度                                       |
| 18   | SetPartForce              | 设置Part的外力                                           |
| 19   | SetPartMoment             | 设置Part的转矩                                           |
| 20   | ExportPartInfo            | 导出Part的信息                                           |



<!--HJS_pdyna_NoSpherical_Particle_CrtEllipsePart---->

###  CrtEllipsePart方法

#### 说明

通过输入质心坐标、长轴半径、短轴半径、旋转角度等参数，创建单个二维椭圆颗粒。

#### 格式定义

pdyna.CrtEllipsePart(nGrp, fCenterX, fCenterY, fCenterZ, fRad1, fRad2, fSita=0.0, nSeg=30)

#### 参数

*nGrp*（`int`）：颗粒组号。

*fCenterX*、*fCenterY*、*fCenterZ*（均为`float`）：椭圆中心点的坐标（单位：m）。

*fRad1*、*fRad2*（均为`float`）：椭圆局部坐标系下X轴及Y轴上的半径（单位：m）。

*fSita*（`float`，可选，默认为`0.0`）：椭圆绕着Z轴的旋转角度（单位：度）。

*nSeg*（`int`，可选，默认为`30`）：椭圆的分段数量（≥3）。

#### 备注

（1）所创建的椭圆位于X-Y平面内，垂直于Z轴；

（2）分段数*nSeg*主要用于接触检测，分段数越多，接触检索越精确，但计算耗时越大。

#### 范例

```python
pdyna.CrtEllipsePart(1, 0, 2, 0, 1, 2,30,50)
pdyna.CrtEllipsePart(1, 0, 7, 0, 3, 1,10,50)
```



<!--HJS_pdyna_NoSpherical_Particle_CrtEllipsoidPart---->

### CrtEllipsoidPart方法

#### 说明

通过输入质心坐标、三个主轴方向上的颗粒半径、旋转轴、旋转角度等参数，创建单个三维椭球颗粒。

#### 格式定义

pdyna.CrtEllipsoidPart(nGrp, cx, cy, cz, fRad1, fRad2, fRad3, nx=0.0, ny=0.0, nz=1.0, fSita=0.0, nSegLongitude=20, nSegLatitude=20)

#### 参数

*nGrp*（`int`）：颗粒组号。

*cx*、*cy*、*cz*（均为`float`）：椭球中心点的坐标（单位：m）。注意需逐个传入，不可传 list。

*fRad1*、*fRad2*、*fRad3*（均为`float`）：椭球局部坐标系下X轴、Y轴及Z轴上的半径（单位：m）。

*nx*、*ny*、*nz*（均为`float`，可选，默认`nx=0.0, ny=0.0, nz=1.0`）：旋转轴的方向矢量分量。注意需逐个传入，不可传 list。

*fSita*（`float`，可选，默认为`0.0`）：椭球绕着旋转轴的旋转角度（单位：度）。

*nSegLongitude*、*nSegLatitude*（均为`int`，可选，默认为`20`）：椭球经度方向及维度方向的分段数量（≥3）。

#### 备注

分段数*nSegLongitude*, *nSegLatitude*主要用于接触检测，分段数越多，接触检索越精确，但计算耗时越大。

#### 范例

```python
pdyna.CrtEllipsoidPart(1, 5, 5, 5, 3, 1, 2, 1, 0, 0, 30)
```



<!--HJS_pdyna_NoSpherical_Particle_CrtPolygonPart---->

### CrtPolygonPart方法

#### 说明

通过输入逆时针或者顺时针排列的多边形节点坐标及离散颗粒半径，实现二维多边形颗粒的创建。

#### 格式定义

pdyna.CrtPolygonPart(nGrp, afCoordInput, fDiscreteRadius)

#### 参数

*nGrp*（`int`）：颗粒组号。

*afCoordInput*（`list[[float, float], ...]`，二维列表，每个元素为 `[x, y]` 坐标）：顶点坐标，第一维度表示顶点数量（N），第二维度表示顶点坐标，包含2个分量，X坐标及Y坐标（单位：m）。注意必须传二维嵌套 list，不可传一维 list。

*fDiscreteRadius*（`float`）：多边形边界填充颗粒的半径（单位：m）。

#### 备注

（1）组成多边形的顶点数量N应该大于等于3；

（2）多边形位于XY平面内，垂直于Z轴；

（3）*fDiscreteRadius*主要用填充边界颗粒，用于接触检测，半径越小，填充的颗粒越多，接触检索越精确，但计算耗时越大。

#### 范例

```python
# 设置多边形
fpoly1 = [[0,0],[2,1],[1,1.5]]
fpoly2 = [[3,1],[6,2],[5,3],[4,3]]
fpoly3 = [[-1,2],[2,3],[1,4],[0,3],[-0.5,2.5]]
fpoly4 = [[0,4],[3,5],[4,6],[2,5]]

pdyna.CrtPolygonPart(1, fpoly1, 0.1)
pdyna.CrtPolygonPart(2, fpoly2, 0.1)
pdyna.CrtPolygonPart(3, fpoly3, 0.1)
pdyna.CrtPolygonPart(4, fpoly4, 0.1)
```



<!--HJS_pdyna_NoSpherical_Particle_CrtPolyhedronPart---->

### CrtPolyhedronPart方法

#### 说明

通过输入构成多面体的顶点坐标、组成每个面的顶点数量、每个面顶点的全局节点索引号、离散颗粒半径等，实现三维多面体颗粒的创建。

#### 格式定义

pdyna.CrtPolyhedronPart(nGrp, afCoordInput, nFaceNodeSum, aFaceNodeID, fDiscreteRadius)

#### 参数

*nGrp*（`int`）：颗粒组号。

*afCoordInput*（`list[[float, float, float], ...]`，二维列表，每个元素为 `[x, y, z]` 坐标）：顶点坐标，第一维度表示顶点数量（N），第二维度表示顶点坐标，包含3个分量，X坐标、Y坐标及Z坐标（单位：m）。注意必须传二维嵌套 list，不可传一维 list。

*nFaceNodeSum*（`list[int, ...]`）：多面体表面面片的构成顶点数量，每个面片的顶点数应该大于等于3。注意必须传 list，不可逐个传入。

*aFaceNodeID*（`list[list[int, ...], ...]`，二维列表）：多面体表面面片顶点的全局序号，包含M行（M应该大于等于4，表示构成多面体的面片数），每行包含K个值（K为构成某个面片的顶点数量，K应该大于等于3）。注意必须传二维嵌套 list。

*fDiscreteRadius*（`float`）：多面体边界填充颗粒的半径（单位：m）。

#### 备注

（1）组成多面体的顶点数量N应该大于等于4；

（2）*fDiscreteRadius*主要用填充边界颗粒，用于接触检测，半径越小，填充的颗粒越多，接触检索越精确，但计算耗时越大。

#### 范例

```python
# 设置多面体
Coord = [[-1,-1,4],[1,-1,4],[1,1,4],[1,-1,6]]
FaceNodeSum = [3, 3, 3, 3]
FaceNode = [[0,2,1], [0,3,2], [0,1,3], [1,2,3]]
pdyna.CrtPolyhedronPart(2, Coord, FaceNodeSum, FaceNode, 0.05)
```



<!--HJS_pdyna_NoSpherical_Particle_CrtPolyhedronPartSTL---->

### CrtPolyhedronPartSTL方法

#### 说明

导入STL格式的多面体文件，并基于该文件创建多面体颗粒。

#### 格式定义

pdyna.CrtPolyhedronPartSTL(strSTLFile, nGroupNo, afCenter, fMaxLength, nRandomDirFlag, Type=1, Value=5)

#### 参数

*strSTLFile*（`str`）：STL格式网格文件的文件名。

*nGroupNo*（`int`）：颗粒组号。

*afCenter*（`list[float, float, float]`，长度固定为3）：创建的多面体的质心坐标分量（单位：m）。注意必须传 list，不可逐个传入。

*fMaxLength*（`float`）：创建的多面体的最大长度（单位：m）。

*nRandomDirFlag*（`int`）：是否开展方向随机，0表示不开展，1表示开展。

*Type*（`int`，可选，默认为`1`）：多面体颗粒填充类型，只能为1或2，1表示按照分段数进行颗粒填充，2表示按照指定的颗粒半径进行填充。

*Value*（`int`或`float`，可选，默认为`5`）：当Type=1时，该值为整型，表示分段数；当Type=2时，该值为浮点型，表示颗粒半径（单位：m）。

#### 备注

（1）一个STL文件里面的内容表征一个多面体；导入STL文件后，软件内部会根据设定的体心坐标及最大长度，旋转角度等等导入的STL文件所表示的多面体进行调整；

（2）由于软件采用填充球的方式实现颗粒接触，故设置的Type及Value，主要用于进行产生填充球，进行后续颗粒接触计算。

#### 范例

```python
fCenter = [0,0,2]
pdyna.CrtPolyhedronPartSTL("R001.stl", 1, fCenter, 2.0, 1,  1, 1)
fCenter = [5,0,2]
pdyna.CrtPolyhedronPartSTL("R002.stl", 2, fCenter, 2.0, 1,  1, 1)
```



<!--HJS_pdyna_NoSpherical_Particle_CrtEllipsePartFromFile---->

### CrtEllipsePartFromFile方法

#### 说明

基于PDyna格式文件中的圆颗粒信息创建椭圆形颗粒。

#### 格式定义

pdyna.CrtEllipsePartFromFile(strFile, strRad1ScaleType, fR1Para1, fR1Para2, strRad2ScaleType, fR2Para1, fR2Para2, strSitaRandomType, fSitaPara1, fSitaPara2, nSeg=36)

#### 参数

*strFile*（`str`）：PDyna格式颗粒文件的文件名（含路径）。

*strRad1ScaleType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：半径R1缩放因子的随机类型。

*fR1Para1*、*fR1Para2*（均为`float`）：半径R1缩放因子的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*strRad2ScaleType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：半径R2缩放因子的随机类型。

*fR2Para1*、*fR2Para2*（均为`float`）：半径R2缩放因子的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*strSitaRandomType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：旋转角θ的随机类型。

*fSitaPara1*、*fSitaPara2*（均为`float`）：旋转角θ的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*nSeg*（`int`，可选，默认为36）：椭圆的分段数，必须大于等于3。

#### 备注

（1）半径缩放因子为1，表示椭圆的最大半径为圆形颗粒的半径。

（2）*nSeg*分段数越多，填充颗粒越多，接触检索越精确，但计算耗时越大。

#### 范例

```python
# 导入pdyna格式的颗粒并创建椭圆
pdyna.CrtEllipsePartFromFile("1m-1m-ball.dat", "uniform", 0.8,1, "uniform", 0.2,1, "uniform", 0.0, 360.0, 12)
```



<!--HJS_pdyna_NoSpherical_Particle_CrtEllipsoidPartFromFile---->

### CrtEllipsoidPartFromFile方法

#### 说明

基于PDyna格式文件中的球颗粒信息创建椭球形颗粒。

#### 格式定义

pdyna.CrtEllipsoidPartFromFile(strFile, strRad1ScaleType, fR1Para1, fR1Para2, strRad2ScaleType, fR2Para1, fR2Para2, strRad3ScaleType, fR3Para1, fR3Para2, nSegLongitude=36, nSegLatitude=36)

#### 参数

*strFile*（`str`）：PDyna格式颗粒文件的文件名（含路径）。

*strRad1ScaleType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：半径R1缩放因子的随机类型。

*fR1Para1*、*fR1Para2*（均为`float`）：半径R1缩放因子的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*strRad2ScaleType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：半径R2缩放因子的随机类型。

*fR2Para1*、*fR2Para2*（均为`float`）：半径R2缩放因子的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*strRad3ScaleType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：半径R3缩放因子的随机类型。

*fR3Para1*、*fR3Para2*（均为`float`）：半径R3缩放因子的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*nSegLongitude*、*nSegLatitude*（均为`int`，可选，默认为36）：经度方向及维度方向分割数，必须大于等于3。

#### 备注

（1）半径缩放因子为1，表示椭球的最大半径为球形颗粒的半径。

（2）*nSegLongitude*及*nSegLatitude*分段数越多，填充颗粒越多，接触检索越精确，但计算耗时越大。

#### 范例

```python
# 导入pdyna格式的颗粒并创建椭球
pdyna.CrtEllipsoidPartFromFile("Rad4m.dat", "uniform", 0.8,1, "uniform", 0.2,1, "uniform", 0.2, 1.0, 12, 12)
```



<!--HJS_pdyna_NoSpherical_Particle_CrtPolygonPartFromFile---->

### CrtPolygonPartFromFile方法

#### 说明

基于PDyna格式文件中的圆颗粒信息创建多边形形颗粒。

#### 格式定义

pdyna.CrtPolygonPartFromFile(strFile, strRad1ScaleType, fR1Para1, fR1Para2, strRad2ScaleType, fR2Para1, fR2Para2, strSitaRandomType, fSitaPara1, fSitaPara2, nEdgeLow, nEdgeUp, fRadomCoeff, nSeg=36)

#### 参数

*strFile*（`str`）：PDyna格式颗粒文件的文件名（含路径）。

*strRad1ScaleType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：半径R1缩放因子的随机类型。

*fR1Para1*、*fR1Para2*（均为`float`）：半径R1缩放因子的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*strRad2ScaleType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：半径R2缩放因子的随机类型。

*fR2Para1*、*fR2Para2*（均为`float`）：半径R2缩放因子的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*strSitaRandomType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：旋转角θ的随机类型。

*fSitaPara1*、*fSitaPara2*（均为`float`）：旋转角θ的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*nEdgeLow*、*nEdgeUp*（均为`int`）：多边形边数量下限及上限值，必须大于等于3，且*nEdgeLow* < *nEdgeUp*。

*fRadomCoeff*（`float`）：表示坐标点随机度，介于0-1之间（如为0，则产生规则多边形）。

*nSeg*（`int`，可选，默认为36）：椭圆的分段数，必须大于等于3。

#### 备注

（1）创建多边形的思路为，首先基于球形颗粒位置及半径创建椭圆，然后在椭圆上随机选点创建多边形。

（2）半径缩放因子为1，表示椭圆的最大半径为圆形颗粒的半径。

（3）*nSeg*分段数越多，填充颗粒越多，接触检索越精确，但计算耗时越大。

#### 范例

```python
# 导入pdyna格式的颗粒并创建多边形
pdyna.CrtPolygonPartFromFile("1m-1m-ball.dat", "uniform", 0.8,1, "uniform", 0.2,1, "uniform", 0.0, 360.0, 3, 6, 0.5, 12)
```



<!--HJS_pdyna_NoSpherical_Particle_CrtPolyhedronPartFromFile---->

### CrtPolyhedronPartFromFile方法

#### 说明

基于PDyna格式文件中的球颗粒信息及STL文件中的多面体颗粒信息，创建多面体颗粒群。

#### 格式定义

pdyna.CrtPolyhedronPartFromFile(strSTLFile, strPDynaFile, strSizeScaleType, fPara1, fPara2, nGrpLow, nGrpUp, nRandomDirFlag, Type=1, Value=5)

#### 参数

*strSTLFile*（`str`）：STL格式多面体文件的文件名（含路径）。

*strPDynaFile*（`str`）：PDyna格式颗粒文件的文件名（含路径）。

*strSizeScaleType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：尺寸缩放因子的随机类型。

*fPara1*、*fPara2*（均为`float`）：尺寸缩放因子的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*nGrpLow*、*nGrpUp*（均为`int`）：适用于填充多面体的颗粒组号下限及上限。

*nRandomDirFlag*（`int`）：是否开展方向随机，0表示不开展，1表示开展。

*Type*（`int`，可选，默认为`1`）：多面体颗粒填充类型，只能为1或2，1表示按照分段数进行颗粒填充，2表示按照指定的颗粒半径进行填充。

*Value*（`int`或`float`，可选，默认为`5`）：当Type=1时，该值为整型，表示分段数；当Type=2时，该值为浮点型，表示颗粒半径（单位：m）。

#### 备注

（1）一个STL文件里面的内容表征一个多面体；导入STL文件后，软件内部会根据设定的体心坐标及最大长度，旋转角度等等导入的STL文件所表示的多面体进行调整；

（2）由于软件采用填充球的方式实现颗粒接触，故设置的Type及Value，主要用于进行产生填充球，进行后续颗粒接触计算。

（3）尺寸缩放因子为1，表示多面体的最大尺寸为颗粒的直径。

#### 范例

```python
# 导入STL文件及PDyna文件创建多面体群
pdyna.CrtPolyhedronPartFromFile("SiglePar.stl", "pdyna-par.dat", "uniform", 1, 1.0, 1, 111, 1,2,0.003)
```



<!--HJS_pdyna_NoSpherical_Particle_ImportPartGenvi---->

### ImportPartGenvi方法

#### 说明

导入Genvi格式的网格文件，并将网格文件中的三角形、四边形及多边形单元创建为多边形颗粒，将网格文件中的四面体、三棱柱、金字塔、六面体及多面体单元创建为多面体颗粒。

#### 格式定义

pdyna.ImportPartGenvi(FileName, Type=1, Value=5)

#### 参数

*FileName*（`str`）：Genvi格式的网格文件文件名（含路径）。

*Type*（`int`，可选，默认为`1`）：多面体颗粒填充类型，只能为1或2，1表示按照分段数进行颗粒填充，2表示按照指定的颗粒半径进行填充。

*Value*（`int`或`float`，可选，默认为`5`）：当Type=1时，该值为整型，表示分段数；当Type=2时，该值为浮点型，表示颗粒半径（单位：m）。

#### 备注

导入Genvi格式的网格文件后，自动进行识别，并自动创建多边形或多面体颗粒。

> 待确认：已用最小自造 `test.gvx` 文件实际调用，返回 `Failed to run ImportPartGenvi`。当前仍缺少可稳定通过的最小 Genvi 文件样例，故暂保留原说明文字。

#### 范例

```python
# 导入genvi格式的网格文件，创建多边形或多面体颗粒
pdyna.ImportPartGenvi("my.gvx")
pdyna.ImportPartGenvi("block3d.gvx", 1,10)
```



<!--HJS_pdyna_NoSpherical_Particle_ImportPartGenviPar---->

### ImportPartGenviPar方法

#### 说明

导入GenviPar格式的颗粒文件。

#### 格式定义

pdyna.ImportPartGenviPar(FileName, nSeg=3)

#### 参数

*FileName*（`str`）：GenviPar格式的颗粒文件文件名（含路径）。

*nSeg*（`int`，可选，默认为`3`）：分段数（该变量为预留字段，对目前支持的椭圆及椭球，不起作用）。

#### 备注

无。

> 2026-08-30 订正：此前用最小自造 `test.gvpx` 文件测试报 `Failed to run ImportPartGenviPar`，一度被误判为接口/文档存疑。经用官方真实样例文件（`ellipse.gvpx`/`ellipsoid.gvpx`）实测，接口调用**成功**，签名与本文档描述一致，问题在自造测试文件本身格式无效，与接口无关。

#### 范例

```python
# 导入genviPar格式的颗粒文件
pdyna.ImportPartGenviPar("ellipse.gvpx")
```



<!--HJS_pdyna_NoSpherical_Particle_ExportPartGenvi---->

### ExportPartGenvi方法

#### 说明

从颗粒Part列表中导出多边形、多面体、椭圆及椭球颗粒，并存储为Genvi网格格式。

#### 格式定义

pdyna.ExportPartGenvi(FileName)

#### 参数

*FileName*（`str`）：Genvi格式的网格文件文件名（含路径）。

#### 备注

椭圆及椭球的导出按照分割后的多边形及多面体形式导出。

#### 范例

```python
# 导出genvi格式的网格文件
pdyna.ExportPartGenvi("my.gvx")
```



<!--HJS_pdyna_NoSpherical_Particle_ExportPartGenviPar---->

### ExportPartGenviPar方法

#### 说明

从颗粒Part列表中导出椭圆形及椭球体颗粒文件，并存储为GenviPar网格格式。

#### 格式定义

pdyna.ExportPartGenviPar(FileName)

#### 参数

*FileName*（`str`）：GenviPar格式的网格文件文件名（含路径）。

#### 备注

无。

#### 范例

```python
# 导出genviPar格式的网格文件
pdyna.ExportPartGenviPar("my.gvpx")
```



 <!--HJS_pdyna_NoSpherical_Particle_SetPartMat---->

### SetPartMat方法

#### 说明

设置非球形颗粒的材料参数。

#### 格式定义

该接口函数为重载函数，包含3种调用方式。

（1）所有part颗粒都设置统一的参数

pdyna.SetPartMat(density, young, poisson, tension, cohesion, friction, localdamp, localdamprota, viscdamp)

（2）对组号为igroup的组颗粒施加参数

pdyna.SetPartMat(density, young, poisson, tension, cohesion, friction, localdamp, localdamprota, viscdamp, igroup)

（3）对组号位于groupL及groupU下限及上限之间的颗粒施加参数

pdyna.SetPartMat(density, young, poisson, tension, cohesion, friction, localdamp, localdamprota, viscdamp, groupL, groupU)

#### 参数

*density*（`float`）：密度（单位：kg/m3）。

*young*（`float`）：弹性模量（单位：Pa）。

*poisson*（`float`）：泊松比。

*tension*（`float`）：抗拉强度（单位：Pa）。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：度）。

*localdamp*（`float`）：平动局部阻尼。

*localdamprota*（`float`）：转动局部阻尼。

*viscdamp*（`float`）：粘性阻尼（临界阻尼比）。

*igroup*（`int`）：颗粒组号。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

对颗粒Part施加材料参数后，每个Part包含的颗粒也会自动施加对应的材料参数。

#### 范例

```python
# 设置非球形颗粒的材料参数，依次为密度、弹性模量、泊松比、抗拉强度、粘聚力、内摩擦角、平动局部阻尼、转动局部阻尼、粘性阻尼系数（临界阻尼比）
pdyna.SetPartMat(2500, 5e7, 0.25, 0.0, 0.0, 10, 0.01, 0.1, 0.1)
```



 <!--HJS_pdyna_NoSpherical_Particle_RandomizePartMat---->

### RandomizePartMat方法

#### 说明

通过随机方式设置非球形颗粒的材料参数。

#### 格式定义

pdyna.RandomizePartMat(sMatName, RandomType, pra1, pra2, groupL, groupU)

#### 参数

*sMatName*（`str`，取值 `"density"` / `"young"` / `"poisson"` / `"cohesion"` / `"tension"` / `"friction"` / `"localdamp"` / `"localdamprota"` / `"viscdamp"` 九者之一）：可随机的材料参数名称。

*RandomType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：材料参数随机模式。

*pra1*、*pra2*（均为`float`）：材料参数的随机参数。如果分布模式为`"uniform"`，*pra1*及*pra2*分别表示颗粒半径的下限及上限；如果分布模式为`"normal"`，*pra1*及*pra2*分别表示颗粒半径的期望及标准差；如果分布模式为`"weibull"`，*pra1*及*pra2*分别表示随机参数中的*k*值及*λ*值。

*groupL*、*groupU*（均为`int`）：颗粒组号的下限及上限。

#### 备注

对颗粒Part施加随机材料参数后，每个Part包含的颗粒也会自动施加对应的材料参数。

#### 范例

```python
pdyna.RandomizePartMat("density", "uniform", 1900, 2400, 1,11)

pdyna.RandomizePartMat("young", "normal", 3e9, 3e8, 1,11)

pdyna.RandomizePartMat("poisson", "normal", 0.3, 0.05, 1,11)

pdyna.RandomizePartMat("cohesion", "weibull", 1.4, 1e6, 1,11)

pdyna.RandomizePartMat("tension", "weibull", 0.9, 1e6, 1,11)

pdyna.RandomizePartMat("friction", "uniform", 10,30, 1,11)

pdyna.RandomizePartMat("localdamp", "uniform",0.1, 0.2, 1,11)

pdyna.RandomizePartMat("viscdamp", "uniform",0.1, 0.2, 1,11)

pdyna.RandomizePartMat("localdamprota", "uniform",0.05, 0.1, 1,11)
```



 <!--HJS_pdyna_NoSpherical_Particle_SetPartVel---->

### SetPartVel方法

#### 说明

设置颗粒Part的平动速度。

#### 格式定义

该接口函数为重载函数，包含两种调用方式。

（1）根据组号下限及上限设置平动速度条件

pdyna.SetPartVel(afVel, abFixed, GroupLow, GroupU)

（2）根据质心坐标范围设置平动速度条件

pdyna.SetPartVel(afVel, abFixed, fXLow, fXUp, fYLow, fYUp, fZLow, fZUp)

#### 参数

*afVel*（`list[float, float, float]`，长度固定为3）：施加平动速度的值（单位：m/s），包含X、Y、Z三个分量。注意必须传 list，不可逐个传入。

*abFixed*（`list[int, int, int]`，长度固定为3，各元素只能为0或1）：是否固定某一个方向的平动速度，0表示不固定，1表示固定。注意必须传 list，不可逐个传入。

*GroupLow*、*GroupU*（均为`int`）：组号的下限及上限值。

*fXLow*、*fXUp*（均为`float`）：X方向坐标的下限及上限（单位：m）。

*fYLow*、*fYUp*（均为`float`）：Y方向坐标的下限及上限（单位：m）。

*fZLow*、*fZUp*（均为`float`）：Z方向坐标的下限及上限（单位：m）。

#### 备注

无。

#### 范例

```python
pdyna.SetPartVel([0, 0, 0], [1, 1, 1], 1, 1)
```



 <!--HJS_pdyna_NoSpherical_Particle_SetPartRotaVel---->

### SetPartRotaVel方法

#### 说明

设置颗粒Part的转动速度。

#### 格式定义

该接口函数为重载函数，包含两种调用方式。

（1）根据组号下限及上限设置转动速度条件

pdyna.SetPartRotaVel(wx, wy, wz, fixX, fixY, fixZ, GroupLow, GroupUp)

（2）根据质心坐标范围设置转动速度条件

pdyna.SetPartRotaVel(wx, wy, wz, fixX, fixY, fixZ, fXLow, fXUp, fYLow, fYUp, fZLow, fZUp)

#### 参数

*wx*、*wy*、*wz*（均为`float`）：施加转动速度的值（单位：rad/s），包含X、Y、Z三个分量。注意需逐个传入，不可传 list。

*fixX*、*fixY*、*fixZ*（均为`bool`）：是否固定对应方向的转动速度。注意需逐个传入，不可传 list。

*GroupLow*、*GroupU*（均为`int`）：组号的下限及上限值。

*fXLow*、*fXUp*（均为`float`）：X方向坐标的下限及上限（单位：m）。

*fYLow*、*fYUp*（均为`float`）：Y方向坐标的下限及上限（单位：m）。

*fZLow*、*fZUp*（均为`float`）：Z方向坐标的下限及上限（单位：m）。

#### 备注

无。

#### 范例

```python
pdyna.SetPartRotaVel(0.0, 0.0, 0.0, True, True, True, 1, 1)
```



 <!--HJS_pdyna_NoSpherical_Particle_SetPartForce---->

### SetPartForce方法

#### 说明

设置颗粒Part的外力边界条件。

#### 格式定义

该接口函数为重载函数，包含两种调用方式。

（1）根据组号下限及上限设置外力边界条件

pdyna.SetPartForce(fx, fy, fz, GroupLow, GroupU)

（2）根据质心坐标范围设置外力边界条件

pdyna.SetPartForce(fx, fy, fz, fXLow, fXUp, fYLow, fYUp, fZLow, fZUp)

#### 参数

*fx*、*fy*、*fz*（均为`float`）：施加外力的值（单位：N），包含X、Y、Z三个分量。注意需逐个传入，不可传 list。

*GroupLow*、*GroupU*（均为`int`）：组号的下限及上限值。

*fXLow*、*fXUp*（均为`float`）：X方向坐标的下限及上限（单位：m）。

*fYLow*、*fYUp*（均为`float`）：Y方向坐标的下限及上限（单位：m）。

*fZLow*、*fZUp*（均为`float`）：Z方向坐标的下限及上限（单位：m）。

#### 备注

无。

#### 范例

```python
pdyna.SetPartForce(0.0, 1e5, 0.0, 1, 1)
```



 <!--HJS_pdyna_NoSpherical_Particle_SetPartMoment---->

### SetPartMoment方法

#### 说明

设置颗粒Part的外力矩边界条件。

#### 格式定义

该接口函数为重载函数，包含两种调用方式。

（1）根据组号下限及上限设置外力矩边界条件

pdyna.SetPartMoment(mx, my, mz, GroupLow, GroupU)

（2）根据质心坐标范围设置外力矩边界条件

pdyna.SetPartMoment(mx, my, mz, fXLow, fXUp, fYLow, fYUp, fZLow, fZUp)

#### 参数

*mx*、*my*、*mz*（均为`float`）：施加外力矩的值（单位：N.m），包含X、Y、Z三个分量。注意需逐个传入，不可传 list。

*GroupLow*、*GroupU*（均为`int`）：组号的下限及上限值。

*fXLow*、*fXUp*（均为`float`）：X方向坐标的下限及上限（单位：m）。

*fYLow*、*fYUp*（均为`float`）：Y方向坐标的下限及上限（单位：m）。

*fZLow*、*fZUp*（均为`float`）：Z方向坐标的下限及上限（单位：m）。

#### 备注

无。

#### 范例

```python
pdyna.SetPartMoment(0.0, 1e5, 0.0, 1, 1)
```



 <!--HJS_pdyna_NoSpherical_Particle_ExportPartInfo---->

### ExportPartInfo方法

#### 说明

导出颗粒Part的信息。

#### 格式定义

pdyna.ExportPartInfo(FileName="PDynaPart")

#### 参数

*FileName*（`str`，可选，默认为`"PDynaPart"`），导出文件的文件名（不包含扩展名），如果不写，默认文件名为“PDynaPart”。

#### 备注

执行后将在设定路径下产生vtk格式及文本格式的数据文件，文件中包含了part材料参数数据、约束数据等信息。

#### 范例

```python
pdyna.ExportPartInfo()
pdyna.ExportPartInfo("Test")
```
