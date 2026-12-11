<!--HJS_preprocessing_imeshing_index-->

# preprocessing API：imeshing 网格接口

本文件由原始 `Mesh模块接口参考手册.md` 按 `imeshing` 章节整理而来，用于定位 网格剖分、颗粒/单元生成、网格变换、分组和提交接口。
参数顺序、格式定义、备注和范例以本文件中的具体函数条目为准。

---


参数化网格类的接口函数如下表所示

> **命名约定（务必先看）**：下表函数名是**真实 Python 绑定名**，`imeshing`（`iMeshing()` 的实例）方法名一律为 **PascalCase**。Python 区分大小写，写 JS 风格的小写首字母（`genMeshByGmsh`）会直接抛 `AttributeError`。真实绑定共 68 个方法（`cdem` 1.0.473 实测）。
>
> **注意与 `igeo` 的差异**：旋转复制/移动在 `igeo` 里叫 `RotateCopy`/`RotateMove`，在 `imeshing` 里叫 **`RotaCopy`/`RotaMove`**（无 `te`）。两个类命名不一致，按各自表格写，不要互相套用。

| 序号 | 函数名               | 说明                                                         |
| ---- | -------------------- | ------------------------------------------------------------ |
| 1    | GenMeshByGmsh        | 对igeo产生的参数化几何模型进行网格剖分,剖分时将借助Gmsh软件实现,并自动将产生的网格导入至imeshing模块。 |
| 2    | GenParRandomByCoord  | 根据坐标创建随机分布的颗粒。                                 |
| 3    | GenParRegularByCoord | 根据坐标创建规则分布的颗粒。                                 |
| 4    | GenParSingle         | 单独创建一个颗粒。                                           |
| 5    | GenParLine           | 在一条直线上创建颗粒。                                       |
| 6    | GenParCircle         | 在一条圆线上创建颗粒。                                       |
| 7    | GenBar               | 参数化创建杆件。                                             |
| 8    | GenBrick2D           | 参数化创建二维砖块。                                         |
| 9    | GenTri               | 参数化创建三角形。                                           |
| 10   | GenQuad              | 参数化创建四边形。                                           |
| 11   | GenCircle            | 参数化创建圆形。                                             |
| 12   | GenBrick3D           | 参数化创建三维砖块。                                         |
| 13   | GenHex               | 参数化创建六面体。                                           |
| 14   | GenCylinder          | 参数化创建圆柱体                                             |
| 15   | GenSurfMesh          | 通过读入散点文件,插值生成用规则四边形或三角形表征的曲面(面单元) |
| 16   | Extrude              | 对选择集中的线单元、面单元进行拉伸。                         |
| 17   | RotaExtrude          | 对选择集中的线单元、面单元进行旋转拉伸操作                   |
| 18   | AdvExtrude        | 对选择集中的线单元、面单元进行指定路径的拉伸。               |
| 19   | ProjExtrude       | 对选择集中的线单元、面单元进行投影拉伸。                     |
| 20   | Extract           | 析出选择集中单元的边界。                                     |
| 21   | Move              | 对选择集中的单元进行平移。                                   |
| 22   | RotaMove          | 对选择集中的单元进行旋转移动。                               |
| 23   | Copy              | 对选择集中的单元进行复制。                                   |
| 24   | RotaCopy          | 对选择集中的单元进行旋转复制。                               |
| 25   | Mirror            | 对选择集中的单元进行镜像。                                   |
| 26   | Zoom              | 对选择集中的单元沿着某一点进行缩放。                         |
| 27   | ZoomAndTorsion    | 对选择集中的单元沿着某一根轴进行缩放及扭转。                 |
| 28   | Split             | 将选择集中的四边形单元分解成三角形单元,将三棱柱、金字塔、六面体单元分解为四面体单元。 |
| 29   | Refine            | 对选定的区域进行网格细化,目前仅实现了二维单元的细化。        |
| 30   | Merge             | 将满足容差的单元节点进行合并。                               |
| 31   | Delete            | 删除指定的单元,并删除孤立节点。                              |
| 32   | SetGroupByImage   | 根据bmp图片的颜色进行重新分组。                              |
| 33   | SetGroupByImage2  | 根据bmp图片的颜色进行重新分组。                              |
| 34   | SetGroupByStratum | 根据地层信息文件对网格进行重新分组。                         |
| 35   | GetValue          | 获取信息。                                                   |
| 36   | SetValue          | 设置信息。                                                   |
| 37   | Clear             | 清除imeshing中的网格信息。                                   |
| 38   | Import            | 导入外部网格文件。`strType` 支持：`ansys`/`gid`/`midas`/`gmsh`/`stl`/`flac3d`/`patran`/`abaqus`/`pdyna`（9种）。 |
| 39   | Export            | 导出网格文件。`strType` 支持：`genvi`/`ansysblkdyn`/`pdyna`/`paraview`/`stl`（5种）。 |

### 真实绑定中存在但原手册未收录的方法（1.0.473 实测补入）

下列方法在 `cdem` 1.0.473 的 `iMeshing` 绑定中确实存在，但原 JS 版手册表格未收录，本文也暂无对应详情段落。参数与用法需用 `help(imeshing.方法名)` 或实测确认，**不要凭名字猜参数**。

| 分类 | 方法名 | 说明 |
| --- | --- | --- |
| 单元生成 | GenTet / GenWedge / GenPyramid | 参数化创建四面体 / 三棱柱 / 金字塔单元。 |
| 网格导入导出 | Import / Export / ExportBound / SplitAndExport | 导入外部网格、导出网格、导出边界、拆分后导出。`Import`/`Export` 的格式与文件名约定见下方 [Import/Export 格式表](#网格导入导出接口)。 |
| 单元选择集 | SelElemByBox / SelElemByCylinder / SelElemBySphere / SelElemByPlane / SelElemByPlaneDir / SelElemByGroup | 按几何条件或组号建立**单元**选择集。 |
| 单元面选择集 | SelElemFaceByBox / SelElemFaceByCylinder / SelElemFaceBySphere / SelElemFaceByPlane / SelElemFaceByPlaneDir / SelElemFaceByGroup | 按几何条件或组号建立**单元面**选择集（施加面荷载/边界常用）。 |
| 节点选择集 | SelNodeByBox / SelNodeByCylinder / SelNodeBySphere / SelNodeByPlane / SelNodeByPlaneDir / SelNodeByGroup | 按几何条件或组号建立**节点**选择集。 |
| 分组 | SetGroupByBox / SetGroupByID / SetGroupByName / SetGroupByPlane / SetGroupBySelection | 按盒域 / ID / 名称 / 平面 / 当前选择集设置组号。 |
| 信息 | PrintInfo | 打印当前网格信息。 |

<!--HJS_imeshing_genMeshByGmsh-->

### GenMeshByGmsh方法

**说明**

借助Gmsh软件进行网格剖分。

**格式定义**

imeshing.GenMeshByGmsh(iDim, sFileName="CDEM")

**参数**

*iDim*（`int`，取值 `1` / `2` / `3` / `12` / `13` / `23` / `123`）：网格剖分类型，`1`仅一维剖分、`2`仅二维剖分、`3`仅三维剖分、`12`一、二维剖分、`13`一、三维剖分、`23`二、三维剖分、`123`一、二、三维剖分。

*sFileName*（`str`，可选，默认为`"CDEM"`）：所生成的几何文件及调用gmsh.exe所产生的网格文件的文件名（不含扩展名）。

**备注**

( 1 )调用Gmsh进行网格剖分时,首先将在当前工作目录下产生可被Gmsh软件读取的 *sFileName*.igeo几何文件,而后在后台调用gmsh.exe,在当前目录下产生 *sFileName* .msh网格文件。
( 2 )划分网格时,如果本级几何没有赋存于上一级几何上,方可对本级几何剖分网格。

**范例**

```python
#产生二维网格
imeshing.GenMeshByGmsh( 2 )
#产生三维网格
imeshing.GenMeshByGmsh( 3 ,"myMesh")
```

<!--HJS_imeshing_genParRandomByCoord-->

### GenParRandomByCoord方法

**说明**

在指定坐标范围内创建随机分布的颗粒。

**格式定义**

imeshing.GenParRandomByCoord(iTotalNo, iType, sGroup, sRandomType, fpara1, fpara2, fx1, fx2, fy1, fy2, fz1, fz2)

**参数**

*iTotalNo*（`int`）：创建随机颗粒的个数，大于等于1。

*iType*（`int`，取值 `2` / `3`）：创建随机颗粒的类型，`2`为二维，`3`为三维。

*sGroup*（`str`）：创建随机颗粒的组名称。

*sRandomType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 三者之一）：随机类型。

*fpara1*、*fpara2*（`float`）：半径的随机变量值。如果分布模式为`"uniform"`，分别表示随机参数的下限及上限；如果为`"normal"`，分别表示期望与标准差；如果为`"weibull"`，分别表示形状参数$k$及比例因子$\lambda$。

*fx1*、*fx2*（`float`）：X方向的下限及上限坐标（单位：m）。

*fy1*、*fy2*（`float`）：Y方向的下限及上限坐标（单位：m）。

*fz1*、*fz2*（`float`）：Z方向的下限及上限坐标（单位：m）。

**备注**

(1)如果分布模式为"uniform",*fPra1*及*fPra2*分别表示随机参数的下限及上限。
(2)如果分布模式为"normal"(随机公式\$y=\mu+\sigma x,x=\sum\_{n=1}^{12}r\_n-6\$, \$\mu\$期 望,\$\sigma\$标准差,\$ r\_n\$为0-1之间均匀分布随机数),*fPra1*及*fPra2*分别表示随机值的期望与标 准差;正态分布时,如果产生的随机数小于0,强制等于0。
(3)如果分布模式为"weibull",*fPra1*及*fPra2*分别表示威布尔分布的\$k\$及\$\lambda\$值,weibull分 布概率密度函数为\$f(x) = \left{ \begin{array}{l}

\frac{k}{\lambda }{(\frac{x}{\lambda })^{k 1}}{e^{ {{(x/\lambda )}^k}}}\begin{array}{*{20}{c}} {}&{x \ge 0}*

*\end{array}\*

*0\begin{array}{*{20}{c}}

{}&{}&{}&{}&{}&{x < 0}

\end{array}

\end{array} \right.,\$概率为 \$F(x) = 1 {e^{ {{(x/\lambda )}^k}}},\$\$x\$为随机变量,\$\lambda\$>0 为比例因子,\$k\$>0为形状参数(\$k\$=1为指数分布,\$k\$=2为瑞利分布),(数值实现时,随机数公 式\$x = \lambda {( \ln (u))^{1/k}}\\$ ,其中u为0-1的均匀分布值)。

**范例**

```python
#创建组名称为"rock",均匀分布,半径下限0.05,上限0.08的 1 万个颗粒。
imeshing.GenParRandomByCoord( 10000 , 3, "rock", "uniform", 0. 0 5, 0. 0 8, 0, 10, 0, 10, 0, 10)
```

<!--HJS_imeshing_genParRegularByCoord-->

### GenParRegularByCoord方法

**说明**

在指定坐标范围内创建规则分布的颗粒。

**格式定义**

imeshing.GenParRegularByCoord(iType, sGroup, frad, fx1, fx2, fy1, fy2, fz1, fz2)

**参数**

*iType*（`int`，取值 `2` / `3`）：创建颗粒的类型，`2`为二维，`3`为三维。

*sGroup*（`str`）：创建颗粒的组名称。

*frad*（`float`）：半径值（单位：m）。

*fx1*、*fx2*（`float`）：X方向的下限及上限坐标（单位：m）。

*fy1*、*fy2*（`float`）：Y方向的下限及上限坐标（单位：m）。

*fz1*、*fz2*（`float`）：Z方向的下限及上限坐标（单位：m）。

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
#创建组名称为"rock",半径为0.5的颗粒。
imeshing.GenParRegularByCoord(3, "rock", 0.5, 0, 10, 0, 10, 0, 10)
```

<!--HJS_imeshing_genParSingle-->

### GenParSingle方法

**说明**

创建单独一个颗粒。

**格式定义**

imeshing.GenParSingle(iType, sGroup, frad, fx, fy, fz)

**参数**

*iType*（`int`，取值 `2` / `3`）：创建颗粒的类型，`2`为二维，`3`为三维。

*sGroup*（`str`）：创建颗粒的组名称。

*frad*（`float`）：半径值（单位：m）。

*fx*、*fy*、*fz*（`float`）：颗粒体心坐标（单位：m）。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
#创建组名称为"rock",半径为0.5m,体心坐标为(0,0,0)的一个三维颗粒。
imeshing.GenParSingle(3, "rock", 0.5, 0 , 0, 0)
```

<!--HJS_imeshing_genParLine-->

### GenParLine方法

**说明**

在一条线上创建颗粒。

**格式定义**

imeshing.GenParLine(iType, sGroup, iTotalNo, frad, fx1, fy1, fz1, fx2, fy2, fz2)

**参数**

*iType*（`int`，取值 `2` / `3`）：创建颗粒的类型，`2`为二维，`3`为三维。

*sGroup*（`str`）：创建颗粒的组名称。

*iTotalNo*（`int`）：颗粒个数，大于等于1。

*frad*（`float`）：半径值（单位：m）。

*fx1*、*fy1*、*fz1*（`float`）：线段一个端点的坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：线段另一个端点的坐标（单位：m）。

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
#在线段上创建组名称为"rock",半径为0.5m的 10 个颗粒。
imeshing.GenParLine(3, "rock", 10, 0.5, 0, 0, 0, 10, 10, 0)
```

<!--HJS_imeshing_genParCircle-->

### GenParCircle方法

**说明**

在一个圆圈上创建颗粒。

**格式定义**

imeshing.GenParCircle(iType, sGroup, TotalNo, BallRad, CircleRad, CenterX, CenterY, CenterZ, NormalX, NormalY, NormalZ)

**参数**

*iType*（`int`，取值 `2` / `3`）：创建颗粒的类型，`2`为二维，`3`为三维。

*sGroup*（`str`）：创建颗粒的组名称。

*TotalNo*（`int`）：颗粒个数，大于等于1。

*BallRad*（`float`）：颗粒半径（单位：m）。

*CircleRad*（`float`）：圆圈的半径（单位：m）。

*CenterX*、*CenterY*、*CenterZ*（`float`）：圆圈的中心坐标（单位：m）。

*NormalX*、*NormalY*、*NormalZ*（`float`）：圆圈的单位法向向量分量。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
#圆圈中心坐标(0,0,0),法向(0,0,1),圆圈半径 3 m,颗粒半径0.2m,颗粒数量 50 个。
imeshing.GenParCircle(3, "rock", 50, 0. 2 , 3 , 0, 0, 0, 0, 0, 1 )
```

<!--HJS_imeshing_genBar-->

### GenBar方法

**说明**

参数化产生杆件单元。

**格式定义**

imeshing.GenBar(sGroup, fx1, fy1, fz1, fx2, fy2, fz2, iNo)

**参数**

*sGroup*（`str`）：组的名称。

*fx1*、*fy1*、*fz1*（`float`）：杆件第一点的坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：杆件第二点的坐标（单位：m）。

*iNo*（`int`）：杆件的分割单元数（大于等于1）。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
imeshing.GenBar( "pile", 0,0,0,0,10,0,10)
```

<!--HJS_imeshing_genBrick2D-->

### GenBrick2D方法

**说明**

参数化产生二维砖块网格。

**格式定义**

imeshing.GenBrick2D(sGroup, fLX, fLY, iNX, iNY, fOriginX=0, fOriginY=0)

**参数**

*sGroup*（`str`）：组的名称。

*fLX*、*fLY*（`float`）：砖块X方向及Y方向的长度（单位：m）。

*iNX*、*iNY*（`int`）：砖块X方向及Y方向的网格数（大于等于1）。

*fOriginX*、*fOriginY*（`float`，可选，默认为`0`）：砖块最小点的坐标（单位：m）。

**备注**

调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
imeshing.GenBrick2D("rock", 1.5, 2.5, 10, 50, 10, 10)
```

<!--HJS_imeshing_genTri-->

### GenTri方法

**说明**

参数化产生三角形网格。

**格式定义**

imeshing.GenTri(sGroup, afCoord, iNX, iNY, fRatioX=1, fRatioY=1)

**参数**

*sGroup*（`str`）：组的名称。

*afCoord*（`list[float, ...]`）：三个顶点的坐标，顺时针或逆时针方向（单位：m）。实测真实绑定要求传扁平一维坐标列表，如 `[x1, y1, z1, x2, y2, z2, x3, y3, z3]`，不能传二维点列表。

*iNX*、*iNY*（`int`）：X方向、Y方向的网格数（大于等于1）。

*fRatioX*、*fRatioY*（`float`，可选，默认为`1`）：X方向、Y方向的网格尺寸增大比例。默认为1倍变化比例，即网格均匀分布。

( 1 ) 调用成功,范围 0 ;调用失败,返回1 。
( 2 ) 第一点、第二点为X方向,第三点为Y方向,与第三点相连的单元为三角形,其余单元为四边 形。

**范例**

```python
afcoord = [0,0,0, 5,0,0, 5,5,0]
imeshing.GenTri("trd", afcoord, 10, 10, 1.1, 1.2)
```

<!--HJS_imeshing_genQuad-->

### GenQuad方法

**说明**

参数化产生四边形网格。

**格式定义**

imeshing.GenQuad(sGroup, afCoord, iNX, iNY, fRatioX=1, fRatioY=1)

**参数**

*sGroup*（`str`）：组的名称。

*afCoord*（`list[float, ...]`）：四个顶点的坐标，顺时针或逆时针方向（单位：m）。实测真实绑定要求传扁平一维坐标列表，不能传二维点列表。

*iNX*、*iNY*（`int`）：X方向、Y方向的网格数（大于等于1）。

*fRatioX*、*fRatioY*（`float`，可选，默认为`1`）：X方向、Y方向的网格尺寸增大比例。默认为1倍变化比例，即网格均匀分布。

即网格均匀分布)

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
afcoord = [0,0,0, 5,0,0, 5,3,0, 1,4,0]
imeshing.GenQuad("rock", afcoord, 10, 10, 1.1, 1.2)
```

<!--HJS_imeshing_genCircle-->

### GenCircle方法

**说明**

参数化产生圆形网格。

**格式定义**

imeshing.GenCircle(sGroup, fRadIn, fRadOut, iNoRad, iNoCir, fX=0, fY=0, fZ=0, fnx=0, fny=0, fnz=1, Deg1=0, Deg2=360)

**参数**

*sGroup*（`str`）：组的名称。

*fRadIn*（`float`）：圆内半径，如果小于等于0，表示实心圆；如果大于0，表示空心圆环（单位：m）。

*fRadOut*（`float`）：圆外半径，需要大于内半径（单位：m）。

*iNoRad*、*iNoCir*（`int`）：径向及环向网格数（大于等于1）。

*fX*、*fY*、*fZ*（`float`，可选，默认为`0`）：圆心坐标（单位：m）。

*fnx*、*fny*、*fnz*（`float`，可选）：圆的单位法向量分量。

*Deg1*、*Deg2*（`float`，可选，默认`Deg1=0`、`Deg2=360`）：圆起始角度及终止角度（创建非完整圆）。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第一种调用形式
imeshing.GenCircle("rock1", 2.0, 5.0, 20, 50)
# 第二种调用形式
imeshing.GenCircle("rock2", 2.0, 5.0, 20, 30, 10, 0, 0)
# 第三种调用形式
imeshing.GenCircle("rock3", 2.0, 5.0, 20, 30, 20, 0, 0, 1.0, 1.0, 1.0)
# 第四种调用形式
imeshing.GenCircle("rock4", 2.0, 5.0, 20, 30, 30, 0, 0, 0.0, 0.0, 1.0, 30.0, 150.0)
```

<!--HJS_imeshing_genBrick3D-->

### GenBrick3D方法

**说明**

参数化产生二维砖块网格。

**格式定义**

imeshing.GenBrick3D(sGroup, fLX, fLY, fLZ, iNX, iNY, iNZ, fOriginX=0, fOriginY=0, fOriginZ=0)

**参数**

*sGroup*（`str`）：组的名称。

*fLX*、*fLY*、*fLZ*（`float`）：砖块X方向、Y方向及Z方向的长度（单位：m）。

*iNX*、*iNY*、*iNZ*（`int`）：砖块X方向、Y方向及Z方向的网格数（大于等于1）。

*fOriginX*、*fOriginY*、*fOriginZ*（`float`，可选，默认为`0`）：砖块最小点的坐标（单位：m）。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

```python
imeshing.GenBrick3D("rock", 5.0, 5.0, 5.0, 10, 10, 10)
```

<!--HJS_imeshing_genHex-->

### GenHex方法

**说明**

参数化产生六面体网格。

**格式定义**

imeshing.GenHex(sGroup, afCoord, iNX, iNY, iNZ, fRatioX=1, fRatioY=1, fRatioZ=1)

**参数**

*sGroup*（`str`）：组的名称。

*afCoord*（`list[float, ...]`）：8个顶点的坐标，先写第一个面的四个点坐标（顺时针或逆时针方向），再写对侧面的四个点坐标（和第一个面的顺序及起点位置一致）（单位：m）。实测真实绑定要求传扁平一维坐标列表，不能传二维点列表。

*iNX*、*iNY*、*iNZ*（`int`）：X方向、Y方向、Z方向的网格数（大于等于1）。

*fRatioX*、*fRatioY*、*fRatioZ*（`float`，可选，默认为`1`）：X方向、Y方向、Z方向的网格尺寸增大比例。默认为1倍变化比例，即网格均匀分布。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
afcoord = [0,0,0, 5,0,0, 5,3,0, 1,4,0,
           0,0,2, 5,0,3, 5,3,4, 1,4,5]
imeshing.GenHex("rock", afcoord, 50, 50, 50, 1.05, 1.05, 1.05)
```

<!--HJS_imeshing_genCylinder-->

### GenCylinder方法

**说明**

参数化产生圆柱体网格。

**格式定义**

imeshing.GenCylinder(sGroup, fRadIn, fRadOut, fx1, fy1, fz1, fx2, fy2, fz2, iNoRad, iNoCir, iNoH, Deg1=0, Deg2=360)

**参数**

*sGroup*（`str`）：组的名称。

*fRadIn*（`float`）：圆内半径，如果小于等于0，表示实心圆；如果大于0，表示空心圆环（单位：m）。

*fRadOut*（`float`）：圆外半径，需要大于内半径（单位：m）。

*fx1*、*fy1*、*fz1*（`float`）：柱体轴向上第一个端点坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：柱体轴向上第二个端点坐标（单位：m）。

*iNoRad*、*iNoCir*、*iNoH*（`int`）：径向、环向及高度方向网格数（大于等于1）。

*Deg1*、*Deg2*（`float`，可选，默认`Deg1=0`、`Deg2=360`）：圆起始角度及终止角度（创建非完整圆）。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第一种调用形式
imeshing.GenCylinder("rock1", 2.0, 5.0, 0.0, 0.0, 0.0, 5.0, 0.0, 0.0, 10, 50, 10)
# 第二种调用形式
imeshing.GenCylinder("rock1", 2.0, 5.0, 0.0, 0.0, 0.0, 5.0, 0.0, 0.0, 10, 50, 10, 0, 180)
```

<!--HJS_imeshing_genSurfMesh-->

### GenSurfMesh方法

**说明**

根据点云文本文件创建表面网格。

**格式定义**

imeshing.GenSurfMesh(sGroup, sFileName, iNX, iNY, sType="quad", sMethod="invdist1", bIsExportFlag=False, strExpGridFile="")

**参数**

*sGroup*（`str`）：组的名称。

*sFileName*（`str`）：点云数据文件名称（含路径及扩展名），如果为空字符串`""`，则会自动跳出对话框进行文件拾取。

*iNX*、*iNY*（`int`）：X方向及Y方向网格数。

*sType*（`str`，可选，默认为`"quad"`，取值 `"quad"` / `"tri"`）：网格类型。

*sMethod*（`str`，可选，默认为`"invdist1"`，取值 `"invdist1"` / `"invdist2"` / `"kriging"`）：插值方法。`"invdist1"`为全域反距离法（距离指数为2），`"invdist2"`为局域反距离法（距离指数为1），`"kriging"`为普通克里金法。

*bIsExportFlag*（`bool`，可选，默认为`False`）：是否输出 GdemGrid 格式网格文件。

*strExpGridFile*（`str`，可选，默认为空字符串）：GdemGrid格式的网格文件名；在表面网格生成后自动产生；如果为空字符串，则不输出GdemGrid格式的网格文件。

**备注**

(3) 调用成功,范围0;调用失败,返回-1。
(4) 点云数据格式为:每行3列,分别表示X、Y、Z的值。

```python
# 第一种调用形式
imeshing.GenSurfMesh("rock1", "D:/point.txt", 100, 100)
# 第二种调用形式
imeshing.GenSurfMesh("rock1", "D:/point.txt", 100, 100, "tri")
# 第三种调用形式
imeshing.GenSurfMesh("rock1", "D:/point.txt", 100, 100, "quad", "invdist1")
# 第四种调用形式
imeshing.GenSurfMesh("rock1", "D:/point.txt", 100, 100, "quad", "invdist1", True, "surf.dat")
```

<!--HJS_imeshing_extrude-->

### Extrude方法

**说明**

将线网格拉伸成面、面网格拉伸成体网格。

**格式定义**

共包含三种格式定义:

(1) imeshing.Extrude(deltX, deltY, deltZ, TotalSeg, EraseFlag=1)：将当前的所有网格均进行拉伸。
(2) imeshing.Extrude(deltX, deltY, deltZ, TotalSeg, EraseFlag=1, str_GrpName=None)：将当前某一组的网格进行拉伸。
(3) imeshing.Extrude(deltX, deltY, deltZ, TotalSeg, EraseFlag=1, fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格进行拉伸。

**参数**

*deltX*、*deltY*、*deltZ*（`float`）：X、Y、Z方向的拉伸长度（单位：m）。

*TotalSeg*（`int`）：拉伸方向的数量。

*EraseFlag*（`int`，可选，默认为`1`，取值 `0` / `1`）：`0`表示拉伸后不删除原网格，`1`表示拉伸后删除原网格。

*str_GrpName*（`str`，可选）：字符内容为组号。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

```python
# 第 1 种格式
imeshing.Extrude(0, 0, 1, 3, 1)
# 第 2 种格式
imeshing.Extrude(0, 0, 1, 3, 1, "1")
# 第 3 种格式（坐标框选）
imeshing.Extrude(0, 0, 1, 3, 1, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_rotaExtrude-->

### RotaExtrude方法

**说明**

将线网格旋转拉伸成面网格、面网格旋转拉伸成体网格。

**格式定义**

共包含三种格式定义:

(1) imeshing.RotaExtrude(fx1, fy1, fz1, fx2, fy2, fz2, fAngle, TotalSeg, EraseFlag=1)：将当前的所有网格均进行旋转拉伸。
(2) imeshing.RotaExtrude(fx1, fy1, fz1, fx2, fy2, fz2, fAngle, TotalSeg, EraseFlag=1, str_GrpName=None)：将当前某一组的网格进行旋转拉伸。
(3) imeshing.RotaExtrude(fx1, fy1, fz1, fx2, fy2, fz2, fAngle, TotalSeg, EraseFlag=1, fx1b, fx2b, fy1b, fy2b, fz1b, fz2b)：将坐标框选范围内的网格进行旋转拉伸。

**参数**

*fx1*、*fy1*、*fz1*（`float`）：旋转轴上第一点的坐标。

*fx2*、*fy2*、*fz2*（`float`）：旋转轴上第二点的坐标。

*fAngle*（`float`）：旋转角度，-360到360°之间，不能为0°。

*TotalSeg*（`int`）：旋转拉伸方向的数量。

*EraseFlag*（`int`，可选，默认为`1`，取值 `0` / `1`）：`0`表示拉伸后不删除原网格，`1`表示拉伸后删除原网格。

*str_GrpName*（`str`，可选）：字符内容为组号。

*fx1b*、*fx2b*、*fy1b*、*fy2b*、*fz1b*、*fz2b*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第 1 种格式
imeshing.RotaExtrude(-1, 0, 0, -1, 1, 0, 270, 50, 0)
# 第 2 种格式
imeshing.RotaExtrude(-1, 0, 0, -1, 1, 0, 270, 50, 0, "1")
# 第 3 种格式（坐标框选）
imeshing.RotaExtrude(-1, 0, 0, -1, 1, 0, 270, 50, 0, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_advExtrude-->

### AdvExtrude方法

**说明**

将线单元或面单元进行指定路径的拉伸。

**格式定义**

共包含三种格式定义:

(1) imeshing.AdvExtrude(afCoord, fsize, EraseFlag=1, CSFlag=0)：将当前的所有网格均进行指定路径的拉伸。
(2) imeshing.AdvExtrude(afCoord, fsize, EraseFlag=1, CSFlag=0, str_GrpName=None)：将当前某一组的网格进行指定路径的拉伸。
(3) imeshing.AdvExtrude(afCoord, fsize, EraseFlag=1, CSFlag=0, fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格进行指定路径的拉伸。

**参数**

*afCoord*（`list[float, ...]`）：拉伸路径（多段线），由一系列三维点组成。真实绑定把它暴露为扁平一维坐标列表，实测可用形式如 `[x1, y1, z1, x2, y2, z2, ...]`。

*fsize*（`float`）：拉伸网格的尺寸。

*EraseFlag*（`int`，可选，默认为`1`，取值 `0` / `1`）：`0`表示拉伸后不删除原网格，`1`表示拉伸后删除原网格。

*CSFlag*（`int`，可选，默认为`0`，取值 `0` / `1`）：`0`表示所拉伸的界面不是垂直界面，`1`表示所拉伸的界面是垂直截面。如果为垂直界面，则当拉伸原面的法向与第一条线段的方向不一致时，将会对拉伸截面进行旋转后进行拉伸。

*str_GrpName*（`str`，可选）：字符内容为组号。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 创建拉伸路径
afCoord = [0.5, 0.5, 0,
           0.5, 0.5, 5,
           5.5, 0.5, 5,
           5.5, 0.5, 0,
           10.5, 0.5, 0,
           10.5, 0.5, 5]
# 第 1 种格式
imeshing.AdvExtrude(afCoord, 0.2, 1, 0)
# 第 2 种格式
imeshing.AdvExtrude(afCoord, 0.2, 1, 0, "1")
# 第 3 种格式（坐标框选）
imeshing.AdvExtrude(afCoord, 0.2, 1, 0, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_projExtrude-->

### ProjExtrude方法

**说明**

将线单元或面单元向某一平面进行投影拉伸。

**格式定义**

共包含三种格式定义:

(1) imeshing.ProjExtrude(fx, fy, fz, fnx, fny, fnz, TotalSeg, EraseFlag=1)：将当前的所有网格均进行投影拉伸。
(2) imeshing.ProjExtrude(fx, fy, fz, fnx, fny, fnz, TotalSeg, EraseFlag=1, str_GrpName=None)：将当前某一组的网格进行投影拉伸。
(3) imeshing.ProjExtrude(fx, fy, fz, fnx, fny, fnz, TotalSeg, EraseFlag=1, fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格进行投影拉伸。

**参数**

*fx*、*fy*、*fz*（`float`）：投影平面上的一点坐标（单位：m）。

*fnx*、*fny*、*fnz*（`float`）：投影平面的单位法向量。

*TotalSeg*（`int`）：拉伸方向的数量。

*EraseFlag*（`int`，可选，默认为`1`，取值 `0` / `1`）：`0`表示拉伸后不删除原网格，`1`表示拉伸后删除原网格。

*str_GrpName*（`str`，可选）：字符内容为组号。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第 1 种格式
imeshing.ProjExtrude(0, 0, 0, 0, 0, 1, 10, 1)
# 第 2 种格式
imeshing.ProjExtrude(0, 0, 0, 0, 0, 1, 10, 1, "1")
# 第 3 种格式（坐标框选）
imeshing.ProjExtrude(0, 0, 0, 0, 0, 1, 10, 1, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_extract-->

### Extract方法

**说明**

将当前选择集下的体网格的边界进行析出成面网格。

**格式定义**

imeshing.Extract(strGrpNameNew, EraseFlag)

imeshing.Extract(strGrpNameNew, EraseFlag, strGrpName)

imeshing.Extract(strGrpNameNew, EraseFlag, fx1, fx2, fy1, fy2, fz1, fz2)

**参数**

*strGrpNameNew*（`str`）：析出后新面的组号名称。

*EraseFlag*（`int`，取值 `0` / `1`）：`0`表示析出后不删除原有单元，`1`表示析出后删除原有单元。

*strGrpName*（`str`，第 2 种格式）：对当前某一组析出。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

```python
# 第 1 种格式
imeshing.Extract("newgrp", 1)
```

<!--HJS_imeshing_move-->

### Move方法

**说明**

将网格进行平移操作。

**格式定义**

共包含三种格式定义:

(1) imeshing.Move(deltX, deltY, deltZ)：将当前的所有网格均进行平移。
(2) imeshing.Move(deltX, deltY, deltZ, str_GrpName)：将当前某一组的网格进行平移。
(3) imeshing.Move(deltX, deltY, deltZ, fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格进行平移。

**参数**

*deltX*、*deltY*、*deltZ*（`float`）：三个方向的平移距离（单位：m）。

*str_GrpName*（`str`）：字符内容为组号。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第 1 种格式
imeshing.Move(1.0, 0.0, 0.0)
# 第 2 种格式
imeshing.Move(1.0, 0.0, 0.0, "1")
# 第 3 种格式（坐标框选）
imeshing.Move(1.0, 0.0, 0.0, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_rotaMove-->

### RotaMove方法

**说明**

将网格进行旋转移动操作。

**格式定义**

共包含三种格式定义:

(1) imeshing.RotaMove(fx1, fy1, fz1, fx2, fy2, fz2, DeltaAngle)：将当前的所有网格均进行旋转移动操作。
(2) imeshing.RotaMove(fx1, fy1, fz1, fx2, fy2, fz2, DeltaAngle, str_GrpName)：将当前某一组的网格进行旋转移动操作。
(3) imeshing.RotaMove(fx1, fy1, fz1, fx2, fy2, fz2, DeltaAngle, fx1b, fx2b, fy1b, fy2b, fz1b, fz2b)：将坐标框选范围内的网格进行旋转移动操作。

**参数**

*fx1*、*fy1*、*fz1*（`float`）：旋转轴第一点的坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：旋转轴第二点的坐标（单位：m）。

*DeltaAngle*（`float`）：旋转角度（单位：度）。

*str_GrpName*（`str`）：字符内容为组号。

*fx1b*、*fx2b*、*fy1b*、*fy2b*、*fz1b*、*fz2b*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第 1 种格式
imeshing.RotaMove(0, 0, -1, 0, 0, 1, 30)
# 第 2 种格式
imeshing.RotaMove(0, 0, -1, 0, 0, 1, 30, "1")
# 第 3 种格式（坐标框选）
imeshing.RotaMove(0, 0, -1, 0, 0, 1, 30, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_copy-->

### Copy方法

**说明**

将网格进行平移复制操作。

**格式定义**

共包含三种格式定义:

(1) imeshing.Copy(deltX, deltY, deltZ, CpyNo)：将当前的所有网格均进行平移复制操作。
(2) imeshing.Copy(deltX, deltY, deltZ, CpyNo, str_GrpName)：将当前某一组的网格进行平移复制操作。
(3) imeshing.Copy(deltX, deltY, deltZ, CpyNo, fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格进行平移复制操作。

**参数**

*deltX*、*deltY*、*deltZ*（`float`）：三个方向的平移距离（单位：m）。

*CpyNo*（`int`）：复制个数，大于等于1。

*str_GrpName*（`str`）：字符内容为组号。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

```python
# 第 1 种格式
imeshing.Copy(1.0, 0.0, 0.0, 5)
# 第 2 种格式
imeshing.Copy(1.0, 0.0, 0.0, 5, "1")
# 第 3 种格式（坐标框选）
imeshing.Copy(1.0, 0.0, 0.0, 5, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_rotaCopy-->

### RotaCopy方法

**说明**

将网格进行旋转复制操作。

**格式定义**

共包含三种格式定义:

(1) imeshing.RotaCopy(fx1, fy1, fz1, fx2, fy2, fz2, DeltaAngle, CpyNo)：将当前的所有网格均进行旋转复制操作。
(2) imeshing.RotaCopy(fx1, fy1, fz1, fx2, fy2, fz2, DeltaAngle, CpyNo, str_GrpName)：将当前某一组的网格进行旋转复制操作。
(3) imeshing.RotaCopy(fx1, fy1, fz1, fx2, fy2, fz2, DeltaAngle, CpyNo, fx1b, fx2b, fy1b, fy2b, fz1b, fz2b)：将坐标框选范围内的网格进行旋转复制操作。

**参数**

*fx1*、*fy1*、*fz1*（`float`）：旋转轴第一点的坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：旋转轴第二点的坐标（单位：m）。

*DeltaAngle*（`float`）：旋转角度（单位：度）。

*CpyNo*（`int`）：复制个数，大于等于1。

*str_GrpName*（`str`）：字符内容为组号。

*fx1b*、*fx2b*、*fy1b*、*fy2b*、*fz1b*、*fz2b*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第 1 种格式
imeshing.RotaCopy(0, 0, -1, 0, 0, 1, 30, 5)
# 第 2 种格式
imeshing.RotaCopy(0, 0, -1, 0, 0, 1, 30, 5, "1")
# 第 3 种格式（坐标框选）
imeshing.RotaCopy(0, 0, -1, 0, 0, 1, 30, 5, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_mirror-->

### Mirror方法

**说明**

将网格进行镜像复制。

共包含三种格式定义:

(1) imeshing.Mirror(fx1, fy1, fz1, fx2, fy2, fz2, fx3, fy3, fz3)：将当前的所有网格均进行镜像复制。
(2) imeshing.Mirror(fx1, fy1, fz1, fx2, fy2, fz2, fx3, fy3, fz3, str_GrpName)：将当前某一组的网格进行镜像复制。
(3) imeshing.Mirror(afcoord1, afcoord2, afcoord3, fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格进行镜像复制。

**参数**

*afcoord1*、*afcoord2*、*afcoord3*（均为`list[float, float, float]`，长度固定为3）：镜像平面上的三个点坐标。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

*str_GrpName*（`str`）：字符内容为组号。



**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第 1 种格式
imeshing.Mirror([0, 0, 0], [1, 0, 0], [1, 0, 1])
# 第 2 种格式
imeshing.Mirror([0, 0, 0], [1, 0, 0], [1, 0, 1], "1")
# 第 3 种格式（坐标框选）
imeshing.Mirror([0, 0, 0], [1, 0, 0], [1, 0, 1], 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_zoom-->

### Zoom方法

**说明**

将网格进行沿着某一点进行缩放操作。

**格式定义**

共包含三种格式定义:

(1) imeshing.Zoom(fx, fy, fz, fRatio)：将当前的所有网格均沿着某一点进行缩放操作。
(2) imeshing.Zoom(fx, fy, fz, fRatio, str_GrpName)：将当前某一组的网格沿着某一点进行缩放操作。
(3) imeshing.Zoom(fx, fy, fz, fRatio, fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格沿着某一点进行缩放操作。

**参数**

*fx*、*fy*、*fz*（`float`）：缩放基点坐标（单位：m）。

*fRatio*（`float`）：缩放比例，大于0（大于1表示放大，0到1之间表示缩小）。

*str_GrpName*（`str`）：字符内容为组号。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

**范例**

```python
# 第 1 种格式
imeshing.Zoom(0, 0, 1, 0.6)
# 第 2 种格式
imeshing.Zoom(0, 0, 1, 0.6, "1")
# 第 3 种格式（坐标框选）
imeshing.Zoom(0, 0, 1, 0.6, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_zoomAndTorsion-->

### ZoomAndTorsion方法

**说明**

将网格进行沿着某一轴进行缩放及扭转操作。

**格式定义**

共包含三种格式定义:

(1) imeshing.ZoomAndTorsion(fx1, fy1, fz1, fx2, fy2, fz2, fZoom1, fZoom2, fDeg1=0, fDeg2=0)：将当前的所有网格均沿着某一轴进行缩放及扭转操作。
(2) imeshing.ZoomAndTorsion(fx1, fy1, fz1, fx2, fy2, fz2, fZoom1, fZoom2, fDeg1, fDeg2, str_GrpName)：将当前某一组的网格沿着某一轴进行缩放及扭转操作。
(3) imeshing.ZoomAndTorsion(fx1, fy1, fz1, fx2, fy2, fz2, fZoom1, fZoom2, fDeg1, fDeg2, fx1b, fx2b, fy1b, fy2b, fz1b, fz2b)：将坐标框选范围内的网格沿着某一轴进行缩放及扭转操作。

**参数**

*fx1*、*fy1*、*fz1*（`float`）：旋转轴线段第一点的坐标（单位：m）。

*fx2*、*fy2*、*fz2*（`float`）：旋转轴线段第二点的坐标（单位：m）。

*fZoom1*、*fZoom2*（`float`）：旋转轴第一点及第二点的缩放比例，大于0.0（大于1表示放大，0到1之间表示缩小）。

*fDeg1*、*fDeg2*（`float`，可选，默认为`0`）：旋转轴第一点及第二点的扭转角度（单位：°）。

*str_GrpName*（`str`）：字符内容为组号。

*fx1b*、*fx2b*、*fy1b*、*fy2b*、*fz1b*、*fz2b*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )若节点在旋转轴线段之外,不执行缩放或扭转操作;若节点在旋转轴线段之内,按照线性插值进 行缩放及扭转操作。
( 2 )调用成功,范围 0 ;调用失败,返回1 。

```python
# 第 1 种格式
imeshing.ZoomAndTorsion(0, 0, 0, 0, 1, 0, 0.5, 1.5, 0.0, 720.0)
# 第 2 种格式
imeshing.ZoomAndTorsion(0, 0, 0, 0, 1, 0, 0.5, 1.5, 0.0, 720.0, "1")
# 第 3 种格式（坐标框选）
imeshing.ZoomAndTorsion(0, 0, 0, 0, 1, 0, 0.5, 1.5, 0.0, 720.0, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_split-->

### Split方法

**说明**

将四边形单元分解成三角形单元,将三棱柱、金字塔、六面体单元分解为四面体单元。

**格式定义**

共包含三种格式定义:

(1) imeshing.Split(iType=1)：将当前的所有网格均进行分解。
(2) imeshing.Split(iType, str_GrpName)：将当前某一组的网格进行分解。
(3) imeshing.Split(iType, fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格进行分解。

**参数**

*iType*（`int`，可选，默认为`1`，取值 `1` / `2` / `3`）：单元分解类型。`1`表示按模式1进行分解，`2`表示按模式2进行分解，`3`表示模式1及模式2中随机选一种进行分解。

*str_GrpName*（`str`）：字符内容为组号。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第 1 种格式
imeshing.Split(1)
# 第 2 种格式
imeshing.Split(1, "1")
# 第 3 种格式（坐标框选）
imeshing.Split(1, 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_refine-->

### Refine方法

**说明**

对选择集中的二维单元或三维单元进行细化。

共包含三种格式定义:

(1) imeshing.Refine()：将当前的所有网格均进行细化。
(2) imeshing.Refine(str_GrpName)：将当前某一组的网格进行细化。
(3) imeshing.Refine(fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格进行细化。

**参数**

*str_GrpName*（`str`）：组号名称，可在Genvi平台左侧树形栏MeshFactory中查看。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 3 种格式）：坐标框选范围。

**备注**

(1) 调用成功,范围0;调用失败,返回-1。如果调用成功,则将把选中的二维单元拆分成一系列三角 形;将对选中的三维单元拆分成一系列四面体。
(2) 二维单元支持三角形及四边形,三维单元支持四面体、三棱柱、金字塔及六面体。
(3) 目前,仅实现了二维单元的细化。

**范例**

```python
# 第一种格式
imeshing.Refine()
# 第二种格式，对组名称为"soil"的单元进行细化
imeshing.Refine("soil")
# 第三种格式（坐标框选）
imeshing.Refine(0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_merge-->

### Merge方法

**说明**

将满足容差的单元节点进行合并。

**格式定义**

imeshing.Merge()

**参数**

无。

**备注**

1. ( 1 )调用成功,范围 0 ;调用失败,返回1 。
2. ( 2 )可通过imeshing.SetValue("Tol")进行容差控制。

**范例**

```python
# 对满足容差的节点进行合并
imeshing.Merge()
```

<!--HJS_imeshing_delete-->

### Delete方法

**说明**

将设定类型的单元进行删除。

**格式定义**

共包含三种格式定义:

(1) imeshing.Delete(sType="all")：将当前的所有网格均进行删除。
(2) imeshing.Delete(sType, str_GrpName)：将当前某一组的网格进行删除。
(3) imeshing.Delete(sType, x0, x1, y0, y1, z0, z1)：将坐标框选范围内的网格进行删除。

**参数**

*sType*（`str`，可选，默认为`"all"`，取值 `"all"` / `"par"` / `"bar"` / `"tri"` / `"quad"` / `"tet"` / `"pyra"` / `"wedge"` / `"hex"` 之一）：单元类型。

*str_GrpName*（`str`）：字符内容为组号。

*x0*、*x1*、*y0*、*y1*、*z0*、*z1*（`float`，第 3 种格式）：坐标框选范围。

**备注**

( 1 )调用成功,范围 0 ;调用失败,返回1 。

**范例**

```python
# 第 1 种格式
imeshing.Delete("all")
# 第 2 种格式
imeshing.Delete("all", "1")
# 第 3 种格式（坐标框选）
imeshing.Delete("all", 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_SetGroupByImage-->

### SetGroupByImage方法

**说明**

根据bmp图片的像素颜色对所选择的网格重新分组。

**格式定义**

imeshing.SetGroupByImage(iDivNo=100, sName=None)

**参数**

*iDivNo*（`int`，可选，默认为`100`）：颜色值分段数目。

*sName*（`str`，可选）：bmp图像的文件路径及文件名称。可以不写，不写则自动跳出文件选择对话框，进行鼠标选择。

**备注**

(1) 调用成功，返回0；调用失败，返回-1。
(2) 调用本函数，首先将图片中的颜色进行灰度转换，然后获取灰度值的最大及最小值，而后将最大及最小值之间分割为*iDivNo*份，若单元所有节点的灰度平均值位于某一分段内，将该单元设置为对应组号。
(3) 所调入图片的格式必须为bmp格式，仅支持8位、24位及32位bmp图片。
(4) 调用该函数后，将在当前工作路径下产生"BitMapColor.txt"文本文件，该文本文件记录了每个像素点的RGB值及灰度值。
(5) 选择单元后，软件自动计算单元X坐标及Y坐标的上下限，然后和图片的X方向及Y方向的像素进行匹配。

```python
# 进行界面选择,选择需要重新分组的单元（GUI交互操作，脚本中通过平台界面完成）
# sel.pick()
# 对当前选择集进行重新分组,读入image.bmp的图片,对最大灰度及最小灰度值间分割50份
mesh.SetGroupByImage(50, "image.bmp")
```

<!--HJS_imeshing_SetGroupByImage2-->

### SetGroupByImage2方法

**说明**

根据bmp图片的像素颜色对所选择的网格重新分组。

**格式定义**

imeshing.SetGroupByImage2(afRGBT, sName=None)

**参数**

*afRGBT*（`list[[float, float, float, float], ...]`，二维列表，每个元素为四元组 `[R, G, B, 容差]`）：需要重新分组的RGB值及容差值，每个分量包含4个元素，分别为R、G、B三色值（0-255之间），第四个元素为色值容差。

*sName*（`str`，可选）：bmp图像的文件路径及文件名称。可以不写，不写则自动跳出文件选择对话框，进行鼠标选择。

**备注**

(1) 调用成功,范围0;调用失败,返回-1。
(2) 调用本函数,将根据用户输入的颜色及容差值,对图片所有像素进行循环,当单元各节点的平均 RGB颜色值在容差范围之内,则设定该单元为设定组号。
(3) 所调入图片的格式必须为bmp格式,仅支持8位、24位及32位bmp图片。
(4) 调用该函数后,将在当前工作路径下产生" BitMapColor.txt"文本文件,该本文文件记录了每个 像素点的RGB值及灰度值。
(5) 选择单元后,软件自动计算单元X坐标及Y坐标的上下限,然后和图片的X方向及Y方向的像素进 行匹配。

**范例**

```python
# 进行界面选择,选择需要重新分组的单元（GUI交互操作，脚本中通过平台界面完成）
# sel.pick()
# 对当前选择集进行重新分组,读入image.bmp的图片,对黑色(0,0,0)区域进行重新分组,容差为50
mesh.SetGroupByImage2([0, 0, 0, 50], "image.bmp")
```

<!--HJS_imeshing_setGroupByStratum-->

### SetGroupByStratum方法

**说明**

根据地层信息文件对网格进行重新分组。

**格式定义**

共包含三种格式定义:

(1) imeshing.SetGroupByStratum()：将所有网格进行地层设置。
(2) imeshing.SetGroupByStratum(strFileName)：将所有网格进行地层设置。
(3) imeshing.SetGroupByStratum(strFileName, strGroup)：将当前某一组的网格进行地层设置。
(4) imeshing.SetGroupByStratum(strFileName, fx1, fx2, fy1, fy2, fz1, fz2)：将坐标框选范围内的网格进行地层设置。

**参数**

*strFileName*（`str`，可选）：地层信息的文件路径及文件名称。可以不写，不写则自动跳出文件选择对话框，进行鼠标选择。

*strGroup*（`str`）：组号名称，可在Genvi平台左侧树形栏MeshFactory中查看。

*fx1*、*fx2*、*fy1*、*fy2*、*fz1*、*fz2*（`float`，第 4 种格式）：坐标框选范围。

(1) 调用成功,范围0;调用失败,返回-1。
(2) 地层信息文件是一个文本文件,内容包含了地层数量(大于等于1的自然数),自上而下每个地 层的网格文件名(每个文件为GdemGrid格式文件)。
(3) 算法实施时,根据所选定的单元的体心,判定该单元位于哪个地层内,并将该单元的组号修改为 Layer\_i(i为地层id号)。
(4) 需要注意的是,地层信息文件(即下图中的arrange.txt)中,地层网格文件名的排列顺序为按照 高程自上而下,即靠近地表的地层放在前面。



GdemGrid网格文件

**范例**

```python
# 第一种格式
imeshing.SetGroupByStratum()
imeshing.SetGroupByStratum("arrange.txt")
# 第二种格式
imeshing.SetGroupByStratum("arrange.txt", "Grp_1")
# 第三种格式（坐标框选）
imeshing.SetGroupByStratum("arrange.txt", 0, 1, 0, 1, 0, 1)
```

<!--HJS_imeshing_getValue-->

### GetValue方法

**说明**

获取mesh类中的变量值。

**格式定义**

imeshing.GetValue(sName, iflag=1)

**参数**

*sName*（`str`）：变量名称。可取值包括合并指标（`"IfMerge"`）、全局容差（`"Size"`）、全局网格尺寸（`"Tol"`）、二维网格剖分类型（`"MeshType2D"`）、三维网格剖分类型（`"MeshType3D"`）、是否自动向Genvi平台推送网格（`"IfCommitMeshAuto"`）、质点的显示尺寸（`"MassPointSize"`）。

*iflag*（`int`，可选，默认为`1`）：变量分量ID号，大于等于1的自然数。

**范例**

```python
# 获取全局容差
ftol = imeshing.GetValue("Tol")
```

<!--HJS_imeshing_setValue-->

### SetValue方法

**说明**

设置mesh类中的变量值。

**格式定义**

imeshing.SetValue(sName, fValue, iflag=1)

**参数**

*sName*（`str`）：变量名称。可取值包括合并指标（`"IfMerge"`）、全局容差（`"Size"`）、全局网格尺寸（`"Tol"`）、二维网格剖分类型（`"MeshType2D"`）、三维网格剖分类型（`"MeshType3D"`）、是否自动向Genvi平台推送网格（`"IfCommitMeshAuto"`）、质点的显示尺寸（`"MassPointSize"`）。

*fValue*（`float`）：设定的值。

*iflag*（`int`，可选，默认为`1`）：变量分量ID号，大于等于1的自然数。

**备注**

( 1 ) *sName* 包括合并指标("IfMerge")、 全局容差("Size")及全局网格尺寸("Tol"),二维网格 剖分类型("MeshType2D")、三维网格剖分类型("MeshType3D")、是否自动向Genvi平台推送 imeshing模块创建的网格("IfCommitMeshAuto")、质点的显示尺寸("MassPointSize")。
( 2 )"MeshType2D"包含允许的整数代号为: 1 、 2 、 5 、 6 、 7 、 8 ,分别表示: 1=MeshAdapt,2=Automatic,5=Delaunay,6=Frontal,7=bamg,8=delquad。默认值为 2 。
( 3 )"MeshType3D"包含允许的整数代号为: 1 、 4 、 5 、 6 、 7 ,分别表示:1=Delaunay, 4=Frontal,5=Frontal Delaunay,6=Frontal Hex,7=MMG3D(默认为 1 )。
( 4 )调用成功,返回 0 ;调用失败,返回1 。

**范例**

```python
imeshing.SetValue("IfMerge", 1)
```

<!--HJS_imeshing_clear-->

### Clear方法

**说明**

清除mesh中的网格及节点数据。

**格式定义**

imeshing.Clear()

**参数**

**备注**

调用该函数,将清除内存中存储的所有网格信息。

**范例**

```python
imeshing.Clear()
```

---

## 网格导入导出接口

Python 绑定中没有独立的 `imesh` 类，JS 版本的 `imesh.importXxx(file)` / `imesh.exportXxx(...)` 分格式方法统一收编进 `imeshing` 类的两个方法：`imeshing.Import(strType, fileName)` 与 `imeshing.Export(strType, fileName)`，格式名作第一个字符串参数传入。

### Import/Export 格式对照表

| 序号 | JS 原方法名        | 说明                                           |
| ---- | ----------------- | ---------------------------------------------- |
| 1    | importAnsys       | 导入Ansys软件生成的计算网格。                  |
| 2    | importGid         | 导入Gid软件生成的计算网格。                    |
| 3    | importMidas       | 导入Midas软件生成的计算网格。                  |
| 4    | importGmsh        | 导入Gmsh软件生成的计算网格。                   |
| 5    | importStl         | 导入STL格式的三角网格。                        |
| 6    | importFlac3d      | 导入Flac3d软件生成的计算网格。                 |
| 7    | importPatran      | 导入Patran软件生成的计算网格。                 |
| 8    | importAbaqus      | 导入Abaqus软件生成的计算网格。                 |
| 9    | importPDyna       | 导入PDyna格式的计算网格。                      |
| 10   | exportGenvi       | 导出Genvi格式的计算网格。                      |
| 11   | exportAnsysBlkdyn | 导出Ansys转BlockDyna格式的网格。               |
| 12   | exportPDyna       | 导出PDyna格式的网格。                          |

> 依据：`imeshing::ImportGrid` 支持的 `strType` 全集为 `patran/ansys/flac3d/gid/abaqus/gmsh/midas/stl/pdyna`（9种）；`imeshing::ExportGrid` 支持 `ansysblkdyn/pdyna/stl/paraview/genvi`（5种）。

<!--HJS_imesh_importAnsys-->

### importAnsys方法

**说明**

导入Ansys软件生成的计算网格。

**格式定义**

imeshing.Import("ansys", FilePath)

> **Python 调用注意**：真实绑定要求第二个参数传字符串文件名，不能省略，也不能传列表。

**参数**

*FilePath*（`str`）：网格文件的路径及文件名。

**范例**

```python
imeshing.Import("ansys", "ansys.dat")
```

<!--HJS_imesh_importGid-->

### importGid方法

**说明**

导入Gid软件生成的计算网格。

**格式定义**

imeshing.Import("gid", FilePath=None)

> **Python 调用注意**：`FilePath` 可空，但类型仍然是 `str`，不能传 `list`。

**参数**

*FilePath*（`str`，可选）：网格文件的路径及文件名。可以是完整路径，也可以是相对路径，或当前目录下的文件名。也可以为空，如为空，则会跳出对话框，让用户通过界面进行选取。

**备注**

( 1 )网格导入采用了追加导入的方式。每导入一次网格,便会在GENVI平台的网格处新创建一个几何 网格。
( 2 )从GiD导入,在GiD菜单FILE—>Export—>ASCII project,将在指定目录下创建*.gid*文件夹,该文 件夹中的文本文件.msh即为导入时的网格。
( 3 )此命令等同于GENVI平台的文件->导入->Gid网格。

**范例**

```python
imeshing.Import("gid", "gid.msh")
```

<!--HJS_imesh_importMidas-->

### importMidas方法

**说明**

导入Midas软件生成的计算网格。

**格式定义**

imeshing.Import("midas", FilePath=None)

> **Python 调用注意**：`FilePath` 可空，但类型仍然是 `str`，不能传 `list`。

**参数**

*FilePath*（`str`，可选）：网格文件的路径及文件名。

**范例**

```python
imeshing.Import("midas", "Midas.fpn")
```

<!--HJS_imesh_importGmsh-->

### importGmsh方法

**说明**

导入Gmsh软件生成的计算网格。

**格式定义**

imeshing.Import("gmsh", FilePath=None)

> **Python 调用注意**：`FilePath` 可空，但类型仍然是 `str`，不能传 `list`。

**参数**

*FilePath*（`str`，可选）：网格文件的路径及文件名。可以是完整路径，也可以是相对路径，或当前目录下的文件名。也可以为空，如为空，则会跳出对话框，让用户通过界面进行选取。

**备注**

( 1 )网格导入采用了追加导入的方式。每导入一次网格,便会在GENVI平台的网格处新创建一个几何 网格。
( 2 )从Gmsh导入,首先利用Gmsh开源软件进行建模并划分网格,同时分物理组(Physical Surface/Volume),否则将存在点、线、面、体单元全部导出的现象。而后从File菜单下的Save mesh 选项导出网格。
( 3 )此命令等同于GENVI平台的文件->导入->Gmsh网格。

**范例**

```python
imeshing.Import("gmsh", "Gmsh.msh")
```

<!--HJS_imesh_importStl-->

### importStl方法

**说明**

导入STL格式的三角网格。

**格式定义**

imeshing.Import("stl", FilePath=None)

> **Python 调用注意**：`FilePath` 可空，但类型仍然是 `str`，不能传 `list`。

**参数**

*FilePath*（`str`，可选）：网格文件的路径及文件名。

**范例**

```python
imeshing.Import("stl", "STL.stl")
```

<!--HJS_imesh_importFlac3d-->

### importFlac3d方法

**说明**

导入Flac3d软件生成的计算网格。

**格式定义**

imeshing.Import("flac3d", FilePath=None)

> **Python 调用注意**：`FilePath` 可空，但类型仍然是 `str`，不能传 `list`。

**参数**

*FilePath*（`str`，可选）：网格文件的路径及文件名。可以是完整路径，也可以是相对路径，或当前目录下的文件名。也可以为空，如为空，则会跳出对话框，让用户通过界面进行选取。

**备注**

( 1 )网格导入采用了追加导入的方式。每导入一次网格,便会在GENVI平台的网格处新创建一个几何 网格。
( 2 )从Flac3D中导入时,组号必需为大于等于 1 的自然数,可在Flac3D的命令行中输入expgrid \*\*\*.flac3d,然后通过本命令流导入。
( 3 )此命令等同于GENVI平台的文件->导入->FLAC3D文件。

**范例**

```python
imeshing.Import("flac3d", "Flac3d.flac3d")
```

<!--HJS_imesh_importPatran-->

### importPatran方法

**说明**

导入Patran软件生成的计算网格。

**格式定义**

imeshing.Import("patran", FilePath=None)

**参数**

*FilePath*（`str`，可选）：网格文件的路径及文件名。

**范例**

```python
imeshing.Import("patran", "Patran.out")
```

<!--HJS_imesh_importAbaqus-->

### importAbaqus方法

**说明**

导入Abaqus软件生成的计算网格。

**格式定义**

imeshing.Import("abaqus", FilePath=None)

**参数**

*FilePath*（`str`，可选）：网格文件的路径及文件名。可以是完整路径，也可以是相对路径，或当前目录下的文件名。也可以为空，如为空，则会跳出对话框，让用户通过界面进行选取。

**备注**

( 1 )网格导入采用了追加导入的方式。每导入一次网格,便会在GENVI平台的网格处新创建一个几何 网格。
( 2 )从ABAQUS导入,支持的网格格式包括C3D8、C3D8R、C3D6、C3D4、C2D3、S3R、CPS3、 CPE3、C2D4、C2D4R、S4R、CPS4、CPS4R、CPE4、CPE4R,导入的是\*.inp文件。
( 3 )此命令等同于GENVI平台的文件->导入->Abaqus网格。

**范例**

```python
imeshing.Import("abaqus", "Abaqus.inp")
```

<!--HJS_imesh_importPDyna-->

### importPDyna方法

**说明**

导入PDyna格式的计算网格。

**格式定义**

imeshing.Import("pdyna", FilePath=None)

**参数**

*FilePath*（`str`，可选）：网格文件的路径及文件名。可以是完整路径，也可以是相对路径，或当前目录下的文件名。也可以为空，如为空，则会跳出对话框，让用户通过界面进行选取。

> **Python 调用注意**：`FilePath` 虽可空，但类型仍必须是字符串，不能传列表。

**备注**

( 1 )网格导入采用了追加导入的方式。每导入一次网格,便会在GENVI平 台的网格处新创建一个几何网格。
( 2 )导入PDyna格式的颗粒(文件扩展名为.dat),其文件格式为

第一行为颗粒总数;

第二行为表头,分别为颗粒序号,类型( 1 表示二维、2 表示 3 维),颗粒组号,颗粒本构模型号,颗 粒半径,颗粒体心X坐标,颗粒体心Y坐标,颗粒体心Z坐标;

后续若干行(行数为颗粒总数)为具体颗粒的数值。

( 3 )此命令等同于GENVI平台的文件->导入->P-Dyna网格。

**范例**

```python
imeshing.Import("pdyna", "PDyna.dat")
```

<!--HJS_imesh_exportGenvi-->

### exportGenvi方法

**说明**

导出Genvi通用网格文件。

**格式定义**

imeshing.Export("genvi", strFileName=None)

**参数**

*strFileName*（`str`，可选）：网格文件名（含路径）（文件扩展名为gvx）。若不写，则自动弹出文件选择对话框。

**备注**

( 1 )若 *strFileName* 不写,则自动弹出文件选择对话框,通过鼠标键盘选取输出路径并设定文件名 称。
( 2 )调入成功后,将在对应路径下产生Genvi通用网格格式文件。
( 3 )Genvi通用网格文件支持颗粒、线段、三角形、四边形、四面体、金字塔、三棱柱、六面体、多 边形、多面体等多种单元类型(文件格式说明详见附录2 )。
( 4 ) Python 侧无需传入 `oMesh` 网格对象参数——`imeshing.Export` 是 `imeshing` 实例上的方法，作用于当前实例持有的网格。

**范例**

```python
#输出Genvi通用网格文件
imeshing.Export("genvi", "block.gvx")
```

<!--HJS_imesh_exportAnsysBlkdyn-->

### exportAnsysBlkdyn方法

**说明**

导出Ansys转BlockDyna格式的网格。

**格式定义**

imeshing.Export("ansysblkdyn", strFileName=None)

**参数**

*strFileName*（`str`，可选）：网格文件名（含路径）（文件扩展名为dat）。

**备注**

( 1 )若 *strFileName* 不写,则自动弹出文件选择对话框,通过鼠标键盘选取输出路径并设定文件名 称。
( 2 )调入成功后,将在对应路径下产生Ansys转BlockDyna格式的网格文件。
( 3 )AnsysBlkdyn的网格文件支持杆件、三角形、四边形、四面体、三棱柱、金字塔、六面体等单元 类型。
( 4 ) Python 侧无需传入 `oMesh` 网格对象参数——`imeshing.Export` 是 `imeshing` 实例上的方法，作用于当前实例持有的网格。

**范例**

```python
# 输出Ansys转BlockDyna格式的网格文件
imeshing.Export("ansysblkdyn", "blkdyn.dat")
```

<!--HJS_imesh_exportPDyna-->

### exportPDyna方法

**说明**

导出PDyna格式的二维圆形及三维球形颗粒。

**格式定义**

imeshing.Export("pdyna", strFileName=None)

**参数**

*strFileName*（`str`，可选）：网格文件名（含路径）（文件扩展名为dat）。

**备注**

( 1 )若 *strFileName* 不写,则自动弹出文件选择对话框,通过鼠标键盘选取输出路径并设定文件名 称。
( 2 )调入成功后,将在对应路径下产生PDyna格式的颗粒文件。
( 3 )PDyna格式的颗粒文件支持二维圆形颗粒及三维球形颗粒。
( 4 ) Python 侧无需传入 `oMesh` 网格对象参数——`imeshing.Export` 是 `imeshing` 实例上的方法，作用于当前实例持有的网格。

**范例**

```python
# 输出PDyna格式的颗粒文件
imeshing.Export("pdyna", "pdyna.dat")
```

---

## 附录

<!--HJS_append_AuxInfo_overview-->

<!--HJS_append_AuxInfo_1_AnsysExportCmd-->

### 附录1 Ansys输出网格的命令流

利用Ansys软件建立计算网格,供CDyna导入时,需要在Ansys下调入以下APDL命令流,即可在D盘根 目录下产生ansys.dat的网格文件,该网格文件可被CDyna中的块体模块及刚性面模块调入。用户可修 改以下APDL命令流中的文件存储路径,实现其他路径下文件的存储。

调用时,需要将以下脚本存储为文本文档,并存储至D盘根目录下;若用户希望存储至其他路径,需要 在脚本中将对应的路径修改为所设定的路径。

使用ANSYS软件划分网格时,三维单元采用solid45或solid185进行剖分。二维单元采用plane42进行剖 分,若软件GUI中无法选择plane42单元,可在命令行中输入"et, 1, plane42"进行设置。

```
/prep7
*MSG,ui
ANSYS to Dyna Suite, version=1.0 !
NUMMRG,NODE, , , ,LOW
NUMMRG,ELEM, , , ,LOW
nsel,all
esel,all
node_1=1
node_2=2
node_3=3
node_4=4
node_5=5
node_6=6
```

```
node_7=7
node_8=8
NUMCMP,ALL ! 压缩节点号和单元号以及材料号
*get,NodeNum,node,,NUM,MAX
*get,EleNum,elem,,NUM,MAX
*dim,NodeData,array,NodeNum,3
*dim,EleData,array,EleNum,8
*Dim,EleMat,array,EleNum,1,1
*do,i,1,NodeNum
*get,NodeData(i,1),node,i,LOC,x
*get,NodeData(i,2),node,i,LOC,y
*get,NodeData(i,3),node,i,LOC,z
*enddo
*vget,EleData(1,node_1),elem,1,NODE,node_1
*vget,EleData(1,node_2),elem,1,NODE,node_2
*vget,EleData(1,node_3),elem,1,NODE,node_3
*vget,EleData(1,node_4),elem,1,NODE,node_4
*vget,EleData(1,node_5),elem,1,NODE,node_5
*vget,EleData(1,node_6),elem,1,NODE,node_6
*vget,EleData(1,node_7),elem,1,NODE,node_7
*vget,EleData(1,node_8),elem,1,NODE,node_8
*vget,EleMat(1),ELEM,1,ATTR,MAT
!写节点数据到文件,该脚本的路径为D盘根目录,用户可按需进行修改。
*CFOPEN,ansys,dat,D:\
*vwrite, nodenum, elenum
```

```
%20I%20I
*vwrite,sequ,NodeData(1,1),NodeData(1,2),NodeData(1,3)
%20I%20.10G%20.10G%20.10G
*vwrite,sequ,EleData(1,1),EleData(1,2),EleData(1,3),EleData(1,4),EleData(1,5),El
eData(1,6),EleData(1,7),EleData(1,8), EleMat(1)
%20I%20I%20I%20I%20I%20I%20I%20I%20I%20I
*cfclos
*MSG,ui
File is created in D:\!
```

### 附录2 Genvi通用网格格式说明

**基本原则**

(1)不空行。

(2)通过空格进行数据、字符串的分割,不可使用(Tab、"\t")进行分割。

**表头**

(1)第一行为表头,名称必须为"Genvi General Mesh Format 1.0"。

**节点**

(1)第二行为节点关键字及节点个数"Nodes N";

(2)紧随其后的为N行的节点信息,每行包含4个数,分别为节点序号及3个节点坐标(如果为二维, 可为2个节点坐标);

**单元**

(1)第N+3行,为单元关键字及单元个数"Elems M";

(2)紧随其后的为单元信息,初多面体单元外,共M行,每行包括单元序号、单元类型、单元组号、 单元标签号、单元节点序号,若为颗粒,还包含颗粒半径等信息。

(3)目前支持的单元类型包

括:"Par"、"Bar2"、"Tri3"、"Quad4"、"Tet4"、"Pyra5"、"Wed6"、"Hex8"、"Poly2D"、"Poly3D"。

(4)单元组号及单元标签号为大于等于1的自然数。

(5)若为颗粒"Par",则书写完单元节点序号后,最后一个为颗粒半径。

(5)若为多面体"Poly3D",在常规单元行之后,下一行为单元面总数K,而后为K行的每个单元面的组 成序号(单元内局点序号,从1开始)。

**组号名称**

(1) 在单元书写完毕之后,为可选的输入项。

(2) 组号输入项为组号关键词和组号数量"GrpNames X"。

(3) 而后为X个行的组号名称信息,每行包含2个数,第一个为组号序号,第二个为组号名称。

(4) 如果某单元的组号没有对应的组号名称,则将组号(序号)作为该组的名称。

**标签号名称**

(1) 在单元书写完毕之后,为可选的输入项。

(2) 标签号输入项为标签号关键词和组号数量"TagNames Y"

(3) 而后为Y个行的标签号名称信息,每行包含2个数,第一个为标签号序号,第二个为标签号名 称。

(4) 目前此项功能为备用,将来可用于区分不同的力学属性(如固体单元、流体单元等)。

**Genvi平台如何导入**

(1) 通过菜单导入,文件->导入->Genvi通用网格

**示例**

(1)颗粒网格示例

```
Genvi General Mesh Format 1.0
Nodes 4
1 0 0 0
2 1 0 0
3 1 1 0
4 0 1 0
Elems 4
1 Par 1 1 1 0.1
2 Par 2 1 2 0.2
3 Par 3 1 3 0.3
4 Par 4 1 4 0.4
GrpNames 1
2 feng
```

**(2)四边形网格示例**

```
Genvi General Mesh Format 1.0
Nodes 4
```

```
1 0 0 0
2 1 0 0
3 1 1 0
4 0 1 0
Elems 1
1 Quad4 2 1 1 2 3 4
GrpNames 1
1 feng
```

**(3)多边形网格示例**

```
Genvi General Mesh Format 1.0
Nodes 11
1 0 0 0
2 1 0 0
3 1.5 0.5 0
4 2 1.5 0
5 0 1 0
6 4 4 0
7 5 4.5 0
8 5.5 7 0
9 4.5 6 0
10 4 6 0
11 3 5
Elems 2
1 Poly2D 1 1 1 2 3 4 5
2 Poly2D 2 1 6 7 8 9 10 11
GrpNames 2
1 block1
2 block2
```

**(4)多面体网格示例**

```
Genvi General Mesh Format 1.0
Nodes 5
1 0 0 0
2 1 0 0
3 1 1 0
4 0 1 0
5 0.5 0.5 1
Elems 1
1 Poly3D 1 1 1 2 3 4 5
5
1 2 3 4
1 2 5
2 3 5
3 4 5
4 1 5
GrpNames 1
1 block1
```

### 附录3 Genvi颗粒网格格式说明

**基本原则**

(1)不空行。

(2)通过空格进行数据、字符串的分割,不可使用(Tab、"\t")进行分割。

**表头**

(1)第一行为表头,名称必须为" Genvi General Particle Format 1.0"。

**颗粒**

(1)第二行为颗粒数量关键字及颗粒个数" Num N"。

(2)紧随其后的为N行的颗粒信息,每行包含的数据量根据颗粒类型的不同而不同;但每一行的第1个 元素为颗粒序号(大于等于1的整型),第2个元素为颗粒类型(字符串型),第3个元素为颗粒组号 (大于等于1的整型),第4个元素为颗粒类型号(Tag)号(大于等于1的整型),第5个及之后的元 素,根据颗粒类型的不同而不同。

(3)颗粒类型目前仅支持"Par"、"PoCir"、"PoElli"、"PoCyli"。

(4)若颗粒类型为"Par",表示三维球形颗粒(采用Genvi平台高性能球形颗粒进行三维渲染展示)。 该行共包含8个元素,依次为:1-颗粒序号(整型)、2-颗粒类型(为"Par",字符串型)、3-颗粒组号 (整型)、4-颗粒Tag号(整型)、5-颗粒体心X方向坐标(浮点型)、6-颗粒体心Y方向坐标(浮点 型)、7-颗粒体心Z方向坐标(浮点型)、8-颗粒半径(浮点型)。

(5)若颗粒类型为"PoCir",表示二维圆形颗粒(采用Genvi平台通用多边形单元进行渲染展示)。该 行有2种数据格式,一种格式包含9个元素,一种包含12个元素;如果为9个元素的情况,依次为1-颗粒 序号(整型)、2-颗粒类型(为" PoCir",字符串型)、3-颗粒组号(整型)、4-颗粒Tag号(整型)、 5-构成圆形的多边形数量(整型),6-颗粒体心X方向坐标(浮点型)、7-颗粒体心Y方向坐标(浮点 型)、8-颗粒体心Z方向坐标(浮点型)、9-颗粒半径(浮点型);如果为12个元素的情况,前9个元素 与之前的一致,后3个元素表示圆面的法向在X轴、Y轴、Z轴的分量(若该三个元素不写,则默认的圆面 法向为Z坐标的方向,),此三个法向分量不用归一化,软件读入时自动会进行归一化操作。

(6)若颗粒类型为"PoElli",表示二维椭圆形颗粒(采用Genvi平台通用多边形单元进行渲染展示)。 该行有2种数据格式,一种格式包含11个元素,一种包含16个元素;如果为11个元素的情况,依次为1颗粒序号(整型)、2-颗粒类型(为" PoCir",字符串型)、3-颗粒组号(整型)、4-颗粒Tag号(整 型)、5-构成椭圆形的多边形数量(整型),6-颗粒体心X方向坐标(浮点型)、7-颗粒体心Y方向坐标 (浮点型)、8-颗粒体心Z方向坐标(浮点型)、9-颗粒在X轴上的半径(浮点型,半径1)、10-颗粒在 Y轴上的半径(浮点型,半径2、11-颗粒绕着Z轴的旋转角(浮点型,11个元素的格式下,认为椭圆形 颗粒的法向为Z坐标方向);若为16个元素的情况,前10个元素与之前的一致,后6个参数分别表示半 径1的方向分量(3个元素,浮点型)及半径2的方向分量(3个元素,浮点型)。16元素模式下,沿着 半径的方向分量不用归一化,软件读入时自动会进行归一化操作。

(7)若颗粒类型为"PoCyli",表示三维圆柱体颗粒(采用Genvi平台通用多面体单元进行渲染展示)。 该行有2种数据格式,一种格式包含11个元素,一种包含14个元素;如果为11个元素的情况,依次为1颗粒序号(整型)、2-颗粒类型(为" PoCir",字符串型)、3-颗粒组号(整型)、4-颗粒Tag号(整 型)、5-圆柱体圆周的分割数量(整型),6-圆柱体高方向的分割数量(整型),7-颗粒体心X方向坐标 (浮点型)、8-颗粒体心Y方向坐标(浮点型)、9-颗粒体心Z方向坐标(浮点型)、10-圆柱体半径 (浮点型)、11-圆柱体高度(浮点型),11参数下,默认圆柱体的轴向为Z坐标方向;若为14个元 素,前11个元素与之前的一致,后3个元素分别表示圆柱体的轴向在X轴的分量、Y轴的分量及Z轴的分 量(3个分量不用归一化,软件读入时自动会进行归一化操作)。

**组号名称**

(1)在单元书写完毕之后,为可选的输入项。

(2)组号输入项为组号关键词和组号数量"GrpNames X"

(3)而后为X个行的组号名称信息,每行包含2个数,第一个为组号序号,第二个为组号名称。

(4)如果某单元的组号没有对应的组号名称,则将组号(序号)作为该组的名称。

**标签号名称**

(1)在单元书写完毕之后,为可选的输入项。

(2)标签号输入项为标签号关键词和组号数量"TagNames Y"

(3)而后为Y个行的标签号名称信息,每行包含2个数,第一个为标签号序号,第二个为标签号名称。

(4)如果某单元的标签号没有对应的标签名称,则将标签号(序号)作为该标签的名称。

(5)目前此项功能为备用,将来可用于区分不同的力学属性(如固体单元、流体单元等)。

**Genvi平台如何导入**

(1)通过菜单导入,文件->导入->Genvi颗粒网格。

**示例**

(1)二维颗粒及三维颗粒示例

```
Genvi General Particle Format 1.0
Num 4
1 PoCir 1 1 20 0 0 0 0.5 0 0 1
2 Par 2 1 4 4 0 0.2
3 Par 3 1 6 6 0 0.3
4 Par 4 1 8 6 0 0.4
GrpNames 1
2 feng
```

**(2)椭圆形颗粒示例**

```
Genvi General Particle Format 1.0
Num 4
1 PoElli 1 1 20 0 0 0 0.5 0.4 0
2 PoElli 2 1 20 2 0 0 0.5 0.3 30
3 PoElli 3 1 20 2 2 0 0.5 0.2 60
4 PoElli 4 1 20 0 2 0 0.5 0.1 120
GrpNames 1
2 feng
```

**(3)圆柱体颗粒示例**

```
Genvi General Particle Format 1.0
Num 4
1 PoCyli 1 1 20 1 0 0 0 0.5 0.5 0 1 0
2 PoCyli 2 1 20 1 2 0 0 0.5 1.0 1 1 1
```

```
3 PoCyli 3 1 20 1 2 2 0 0.5 1.5 3 1 2
4 PoCyli 4 1 20 1 0 2 0 0.5 2.0
GrpNames 1
2 feng
```

**(4)二维圆形网格改变构成圆形的多边形数量**

```
Genvi General Particle Format 1.0
Num 4
1 PoCir 1 1 4 0 0 0 0.5
2 PoCir 2 1 5 2 0 0 0.5
3 PoCir 3 1 6 2 2 0 0.5
4 PoCir 4 1 7 0 2 0 0.5
GrpNames 1
2 feng
```

