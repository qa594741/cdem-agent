<!--HJS_blkdyn_ExportData-->

## 信息输出设置

信息输出设置中提供了单元网格输出、单元信息输出、接触面信息输出、块体基本曲线输出、监测信息后处理输出等多个函数，函数列表见表3.14。

<center>表3.14信息输出设置的相关函数</center>

<table>
      <tr>
        <th>序号</th><th>方法</th><th>说明</th>
    </tr>
         <td>1</td><td>ExportGrid</td><td rowspan=2>将块体模块中的网格导出为其他类型的网格。</td>
    </tr>
        <td>2</td><td>ExportGridByGroup</td>
    </tr>
        <td>3</td><td>ExportElemDataByGroup</td><td rowspan=2>单元信息的输出。</td>
    </tr>
        <td>4</td><td>ExportElemDataByCoord</td>
    </tr>
        <td>5</td><td>ExportIntInfo</td><td rowspan=4>接触面信息的输出。</td>
    </tr>
        <td>6</td><td>ExportIntDataByGroupInS</td>
    </tr>
        <td>7</td><td>ExportIntDataByPlane</td>
    </tr>
        <td>8</td><td>ExportIntDataByTable</td>
    </tr>
         <td>9</td><td>ExportGradationCurveByGroup</td><td rowspan=2>块体级配曲线输出。</td>
    </tr>
        <td>10</td><td>ExportGradationCurveByCoord</td>
    </tr>
         <td>11</td><td>ExportResultDataByLine</td><td>空间线段上的单元结果信息插值输出。</td>
    </tr>
    <td>12</td><td>ExportVolumeInfoExceedMagDisp</td><td>超过设定位移的单元、接触面体积信息输出。</td>
    </tr>
    <td>13</td><td>ExportTerrainData</td><td>导出导出某一位移值的Grid格式的滑床网格及滑体网格。</td>
     </tr>
         <td>14</td><td>ExportBCInfo</td><td>导出边界条件信息。</td>
     </tr>
         <td>15</td><td>ExportDynaBCInfo</td><td>导出动力边界条件信息。</td>
     </tr>
         <td>16</td><td>ExportMoitorFilePost</td><td>导出监测文件后处理。</td>
     </tr>
         <td>17</td><td>ExportSystemEnergy</td><td>导出系统能量。</td>
     </tr>
         <td>18</td><td>ExportTecplotFile</td><td>导出Tecplot格式文件。</td>
     </tr>
</table>



<!--HJS_blkdyn_ExportGrid-->

### ExportGrid方法

#### 说明

将块体动力学软件中的网格导出为其他类型的网格。

#### 格式定义

blkdyn.ExportGrid(format, filename='')

#### 参数

*format*（`int 或 str`）：输出文件类型，可以为 ID 号，也可以为字符串。

（1）ID号输入为：1-输出为Patran网格，2-输出为Flac3D网格，3-输出为Ansys网格，4-输出为AnsysBlkDyn网格，5-输出为GiD网格。

（2）字符串输入为："Patran"、"Flac3D"、"Ansys"、"AnsysBlkDyn"、"GiD"，大小写均可。

*filename*（`str`，可选，默认为`''`）：网格文件的导出路径及文件名。可以是完整路径、相对路径或当前目录下的文件名；留空时将在 Result 文件夹下产生对应网格文件。

#### 备注

工程人员常用接口函数

#### 范例

```python
blkdyn.ExportGrid(2, "feng.flac3d")
blkdyn.ExportGrid("gid")
```

<!--HJS_blkdyn_ExportGridByGroup-->

### ExportGridByGroup方法

#### 说明

当单元组号与设定组号一致时，对特定组号的网格进行输出。

#### 格式定义

blkdyn.ExportGridByGroup(aGroup)

#### 参数

*aGroup*（`list[int, ...]`）：输出的组号数组。

#### 备注

在当前文件夹产生AnsysBlkDyn格式的网格文件，网格文件名为：Gird_Export_By_Group_AnsysBlkDyn_Type.dat

#### 范例

```python
# 对某几组的特定网格进行输出
aGroup = [1,2,3,5,10]
blkdyn.ExportGridByGroup(aGroup)
```

<!--HJS_blkdyn_ExportElemDataByGroup-->

### ExportElemDataByGroup方法

#### 说明

当单元组号与设定组号一致时，输出单元的几何、材料及损伤破坏信息。

#### 格式定义

blkdyn.ExportElemDataByGroup(groupL, groupU, filename)

#### 参数

*groupL*、*groupU*（`int`）：组的上限、下限

*filename*（`str`）：输出信息的文件名

#### 备注

#### 范例

```python
# 打印组号1-10之间块体的信息，并存储在elem.dat文件中。
blkdyn.ExportElemDataByGroup(1, 10,"elem.dat")
```

<!--HJS_blkdyn_ExportElemDataByCoord-->

### ExportElemDataByCoord方法

#### 说明

当单元体心坐标位于坐标控制范围之内，输出单元的几何、材料及损伤破坏信息。

#### 格式定义

blkdyn.ExportElemDataByCoord(x, y, z, filename)

#### 参数

*x*、*y*、*z*（`list[float, float]`，长度固定为2）：坐标下限及上限

*filename*（`str`）：输出信息的文件名

#### 备注

#### 范例

```python
# 打印单元信息，并存储在文件名为feng.dat的文本文件中。
x = [-10,10]
y = [-10,10]
z = [-10,10]
blkdyn.ExportElemDataByCoord(x,y,z,"feng.dat")
```

<!--HJS_blkdyn_ExportIntInfo-->

### ExportIntInfo方法

#### 说明

打印接触弹簧的接触信息及插值信息。

#### 格式定义

blkdyn.ExportIntInfo(filename)

#### 参数

*filename*（`str`）：打印文件的文件名

#### 备注

#### 范例

```python
# 打印弹簧的接触信息及插值信息，并存储在spring.txt的文本文件中。
blkdyn.ExportIntInfo("spring.txt")
```

<!--HJS_blkdyn_ExportIntDataByGroupInS-->

### ExportIntDataByGroupInS方法

#### 说明

当接触面两侧的组号与设定组号一致时，打印接触弹簧几何位置、材料参数、损伤破坏情况、应力及位移情况。

#### 格式定义

blkdyn.ExportIntDataByGroupInS(igroup, jgroup, filename)

#### 参数

*igroup*、*jgroup*（`int`）：接触面两侧单元的组号。

*filename*（`str`）：打印文件的文件名

#### 备注

当输入两个组号（*igroup*, *jgroup*）时，对有接触对的弹簧才起作用。如果 *igroup* 及 *jgroup* 均为 0，表示接触对两侧块体相同组号时赋值；如果 *igroup* 及 *jgroup* 均为 -1，表示接触对两侧块体不同组号时赋值。

#### 范例

```python
# 打印组1与组2交界面处的弹簧信息
blkdyn.ExportIntDataByGroupInS(1,2,"feng.txt")
```

<!--HJS_blkdyn_ExportIntDataByPlane-->

### ExportIntDataByPlane方法

#### 说明

当接触弹簧位于某一平面内时，打印接触弹簧几何位置、材料参数、损伤破坏情况、应力及位移情况。

#### 格式定义

blkdyn.ExportIntDataByPlane(n, origin, tol, filename)

#### 参数

*n*（`list[float, float, float]`，长度固定为3）：平面法向分量。

*origin*（`list[float, float, float]`，长度固定为3）：平面内一点坐标（单位：m）。

*tol*（`float`）：容差（单位：m）。

*filename*（`str`）：输出文件名。

#### 备注

#### 范例

```python
# 某一平面内的弹簧信息打印
n = [0.0, 1.0, 0.0]
origin = [10.0, 10.0, 10.0]
blkdyn.ExportIntDataByPlane(n, origin, 2.0, "spring.txt")
```

<!--HJS_blkdyn_ExportIntDataByTable-->

### ExportIntDataByTable方法

#### 说明

当接触弹簧的X、Y坐标位移Table表格数据圈定的多边形之内时，打印接触弹簧几何位置、材料参数、损伤破坏情况、应力及位移情况。

#### 格式定义

blkdyn.ExportIntDataByTable(TableName, filename)

#### 参数

*TableName*（`str`）：Table表格的名字

*filename*（`str`）：打印文件的文件名

#### 备注

*Table*列表的创建方式见2.12.1节中的dyna.CreateTable函数。

#### 范例

```python
# 当接触弹簧坐标位于Table1指定的多边形内部时，打印弹簧信息
blkdyn.ExportIntDataByTable("Table1","feng.dat")
```

<!--HJS_blkdyn_ExportGradationCurveByGroup-->

### ExportGradationCurveByGroup方法

#### 说明

当单元组号与设定组号一致时，输出块体的级配曲线信息。

#### 格式定义

blkdyn.ExportGradationCurveByGroup(Lgroup, Ugroup)

#### 参数

*Lgroup*、*Ugroup*（`int`）：单元组号的下限及上限。

#### 备注

执行该函数后，软件会对组号下限及上限范围内的独立块体进行统计，并在当前文件夹下产生"块体级配曲线.dat"的文本文件（该文件包含：序号、体积（面积）、特征尺寸、最大尺寸、通过率、独立块体三个方向的速度），同时在当前文件夹下产生AnsysBlkDyn格式的Distribution_Block_Ansys_To_BlkDyn.dat网格文件（每个独立块体用不同的组号表示）。

#### 范例

```python
# 对组号为1-10范围内的块体进行级配曲线输出
blkdyn.ExportGradationCurveByGroup(1, 10)
```

<!--HJS_blkdyn_ExportGradationCurveByCoord-->

### ExportGradationCurveByCoord方法

#### 说明

当单元所有节点的原始坐标位于坐标控制范围之内时，对该单元进行块度统计，并输出级配曲线。

#### 格式定义

blkdyn.ExportGradationCurveByCoord(x, y, z)

#### 参数

*x*、*y*、*z*（`list[float, float]`，长度固定为2）：坐标下限及上限。

#### 备注

执行该函数后，软件会对坐标范围内的独立块体进行统计，并在当前文件夹下产生"块体级配曲线.dat"的文本文件（该文件包含：序号、体积（面积）、特征尺寸、最大尺寸、通过率、独立块体三个方向的速度），同时在当前文件夹下产生AnsysBlkDyn格式的Distribution_Block_Ansys_To_BlkDyn.dat网格文件（每个独立块体用不同的组号表示）。

#### 范例

```python
# 块体级配曲线输出
x = [-10,10]
y = [-10,10]
z = [-10,10]
blkdyn.ExportGradationCurveByCoord(x,y,z)
```

<!--HJS_blkdyn_ExportResultDataByLine-->

### ExportResultDataByLine方法

#### 说明

输出一条线段上的块体信息。

#### 格式定义

blkdyn.ExportResultDataByLine(parme_name, xyz1, xyz2, total_no)

#### 参数

*parme_name*（`str`）：可输出2.10.1节Monitor函数中"block"监测类型下的所有内容，如"xdis"、"sxx"等。

*xyz1*、*xyz2*（`list[float, float, float]`，长度固定为3）：线段两个端点坐标（单位：m）

*total_no*（`int`）：输出点的个数

#### 备注

执行该函数后，将在当前文件夹下产生LineData.txt，并将结果输出至该文件；多次执行该函数，将在LineData.txt文件的尾部续写入新的结果。

#### 范例

```python
# 输出一条线段上的x方向的位移信息，并插值生成100个点。
xyz1 = [0.0,0.0,0.0]
xyz2 = [10.0,10.0,10.0]
blkdyn.ExportResultDataByLine("xdis", xyz1, xyz2, 100)
```



<!--HJS_blkdyn_ExportVolumeInfoExceedMagDisp-->

### ExportVolumeInfoExceedMagDisp方法

#### 说明

统计系统中总位移大于设定值的单元及弹簧信息（如数量、体积等），并进行输出。

#### 格式定义

blkdyn.ExportVolumeInfoExceedMagDisp(initial_step, interval, number, magvalue)

#### 参数

*initial_step*（`int`）：初始时步（第一个Save文件的文件名，不含扩展名）

*interval*（`int`）：间隔时步

*number*（`int`）：读入文件数量

*magvalue*（`float`）：位移阈值

#### 备注

执行该函数后，会按照设置调入 `Result` 文件夹下自动创建的 Save 文件，统计位移信息，并在当前文件夹下输出“总位移大于设定值的单元及弹簧信息.dat”。

**2026-08-28 实测**：在 `BlockSlopeFall.msh` 模型上先执行 `dyna.Solve(2)`，会报 `RuntimeError: locale::facet::_S_create_c_locale name not valid`；随后继续调用 `blkdyn.ExportVolumeInfoExceedMagDisp(1, 1, 1, 0.0)`，同样报出该错误。因此当前只能确认参数个数与顺序，尚无法给出稳定可运行的范例。



<!--HJS_blkdyn_ExportTerrainData-->

### ExportTerrainData方法

#### 说明

导出 Grid 格式的地形文件及滑体文件，供 gflow 软件计算使用。

#### 格式定义

blkdyn.ExportTerrainData(fx, fy, nXNo, nYNo, fCriDisp, fZeroTol=-1e20, strFilename='CdemGrid.dat')

#### 参数

*fx*（`list[float, float]`，长度固定为2）：导出区域 X 方向的最小、最大坐标（单位：m）。

*fy*（`list[float, float]`，长度固定为2）：导出区域 Y 方向的最小、最大坐标（单位：m）。

*nXNo*、*nYNo*（`int`）：导出区域 X、Y 方向格点数。

*fCriDisp*（`float`）：临界位移（单位：m），超过该位移时判定为滑体。

*fZeroTol*（`float`，可选，默认为`-1e20`）：零坐标容差（运行时签名实测值）。

*strFilename*（`str`，可选，默认为`'CdemGrid.dat'`）：输出基名；执行时会自动生成带后缀的地形/滑体文件。

#### 备注

实测空模型下调用 `blkdyn.ExportTerrainData([537340, 537454], [378140, 378248], 100, 100, 1.5)` 可正常返回 `0`。

#### 范例

```python
# 导出地形文件及滑体文件
fx = [537340, 537454]
fy = [378140, 378248]
blkdyn.ExportTerrainData(fx, fy, 100, 100, 1.5)
```



<!--HJS_blkdyn_GetData-->

## 信息设置及获取

信息设置及获取模块，包含了单元信息、节点信息、接触面信息的获取及设置等函数，具体如表3.15所示。

<center>表3.15辅助功能设置的相关函数</center>

| **序号** | **方法**         | **说明**                                       |
| -------- | ---------------- | ---------------------------------------------- |
| 1        | GetElemID        | 获得离某一坐标最近的单元ID号。                 |
| 2        | GetNodeID        | 获得离某一坐标最近的节点ID号。                 |
| 3        | GetSpringID      | 获得离某一坐标最近的半弹簧ID号。               |
| 4        | GetFaceID        | 获得某一个单元中，离某一坐标最近的局部面ID号。 |
| 5        | GetElemValue     | 获得某一单元序号的值。                         |
| 6        | GetElemFaceValue | 获得某一单元序号及局部面序号的值。             |
| 7        | GetNodeValue     | 获得某一节点序号的值。                         |
| 8        | GetSpringValue   | 获得某一弹簧序号的值。                         |
| 9        | SetElemValue     | 设置某一单元序号的值。                         |
| 12       | SearchElemInCell | 搜索坐标上下限控制下的单元，返回单元总数。     |
| 13       | GetElemIdInCell  | 返回某一个单元的ID号。                         |
| 14       | GetCellIDNearCoord | 获取坐标附近单元ID。                       |
| 15       | GetCellInfo      | 获取单元信息。                               |
| 16       | GetElemValueFast | 快速获取单元值。                             |
| 17       | GetNodeValueFast | 快速获取节点值。                             |
| 18       | GetValue         | 获取值。                                     |
| 19       | SetElemValueFast | 快速设置单元值。                             |
| 20       | SetHistReginInfo | 设置历史区域信息。                           |
| 21       | SetNodeValueFast | 快速设置节点值。                             |
| 22       | SetNodeValueJS   | JS方式设置节点值。                           |
| 22b      | SetSpringValueJS | JS方式设置弹簧值。                           |
| 23       | SetValue         | 设置值。                                     |
| 24       | PrintDamageGrade | 打印损伤等级。                               |

<!--HJS_blkdyn_GetElemID-->

### GetElemID方法

#### 说明

获取离某一坐标点最近的单元序号（靠单元体心判断），返回值可赋给JavScript变量。

#### 格式定义

blkdyn.GetElemID(xcoord, ycoord, zcoord)

#### 参数

*xcoord*、*ycoord*、*zcoord*（`float`）：三个坐标分量（单位：m）。

#### 备注

返回值-1，表示系统中未包含单元。

#### 范例

```python
IDNo = blkdyn.GetElemID(5.0, 5.0, 5.0)
```

<!--HJS_blkdyn_GetNodeID-->

### GetNodeID方法

#### 说明

获取离某一坐标点最近的节点序号，返回值可赋给JavScript变量。

#### 格式定义

blkdyn.GetNodeID(xcoord, ycoord, zcoord)

#### 参数

*fx*、*fy*、*fz*（`float`）：三个坐标分量（单位：m）。

#### 备注

返回值-1，表示系统中未包含节点。

#### 范例

```python
IDNo = blkdyn.GetNodeID(5.0, 5.0, 5.0)
```

<!--HJS_blkdyn_GetSpringID-->

### GetSpringID方法

#### 说明

获取离某一坐标点最近的半弹簧序号（靠半弹簧缩进位置坐标判断），返回值可赋给JavScript变量。

#### 格式定义

blkdyn.GetSpringID(xcoord, ycoord, zcoord)

#### 参数

*fx*、*fy*、*fz*（`float`）：三个坐标分量（单位：m）。

#### 备注

返回值-1，表示系统中未包含半弹簧。

#### 范例

```python
IDNo = blkdyn.GetSpringID(5.0, 5.0, 5.0)
```

<!--HJS_blkdyn_GetFaceID-->

### GetFaceID方法

#### 说明

获取某一单元上离某一坐标点最近的面的局部序号（靠面心坐标判断），返回值可赋给JavScript变量。

#### 格式定义

blkdyn.GetFaceID(ElementID, xcoord, ycoord, zcoord)

#### 参数

*ElementID*（`int`）：单元的 ID 号，从 1 开始。

*fx*、*fy*、*fz*（`float`）：三个坐标分量（单位：m）。

#### 备注

返回值-1，表示系统中未包含单元的面。

#### 范例

```python
IDNo = blkdyn.GetFaceID(100, 5.0, 5.0, 5.0)
```

<!--HJS_blkdyn_GetElemValue-->

### GetElemValue方法

#### 说明

获取某一 ID 序号对应的单元信息。

#### 格式定义

blkdyn.GetElemValue(ielem, msValueName, iflag)

#### 参数

*ielem*（`int`）：单元的 ID 号，从 1 开始。

*msValueName*（`str`，可取值见**附表2**）：可供获取的单元信息。

*iflag*（`int`）：获取变量的分量 ID 号。

#### 备注

实测 `iflag` 为必填参数；省略时会抛出 `TypeError`。

#### 范例

```python
# 获取第100号单元的体心坐标
xc = blkdyn.GetElemValue(100, "Centroid", 1)
yc = blkdyn.GetElemValue(100, "Centroid", 2)
zc = blkdyn.GetElemValue(100, "Centroid", 3)
```

<!--HJS_blkdyn_GetElemFaceValue-->

### GetElemFaceValue方法

#### 说明

获取某一 ID 序号单元对应的某一局部面信息。

#### 格式定义

blkdyn.GetElemFaceValue(ielem, iface, msValueName, iflag)

#### 参数

*ielem*（`int`）：单元的 ID 号，从 1 开始。

*iface*（`int`）：单元的局部面号，从 1 开始；三角形单元为 1-3，六面体单元为 1-6。

*msValueName*（`str`，可取值见**附表5**）：可供获取的局部面信息。

*iflag*（`int`）：获取变量的分量 ID 号。

#### 备注

实测 Python 接口只有 4 个入参，不存在原文档中的 `fValue` 入参。

#### 范例

```python
# 获取第100号单元第4号面的面心坐标
xc = blkdyn.GetElemFaceValue(100, 4, "FaceCenter", 1)
yc = blkdyn.GetElemFaceValue(100, 4, "FaceCenter", 2)
zc = blkdyn.GetElemFaceValue(100, 4, "FaceCenter", 3)
```

<!--HJS_blkdyn_GetNodeValue-->

### GetNodeValue方法

#### 说明

获取某一 ID 序号对应的节点信息。

#### 格式定义

blkdyn.GetNodeValue(inode, msValueName, iflag)

#### 参数

*inode*（`int`）：节点的 ID 号，从 1 开始。

*msValueName*（`str`，可取值见**附表3**）：可供获取的节点信息。

*iflag*（`int`）：获取变量的分量 ID 号。

#### 备注

实测 `iflag` 为必填参数；省略时会抛出 `TypeError`。

#### 范例

```python
# 获取第100号节点3个方向的位移分量
xdis = blkdyn.GetNodeValue(100, "Displace", 1)
ydis = blkdyn.GetNodeValue(100, "Displace", 2)
zdis = blkdyn.GetNodeValue(100, "Displace", 3)
```

<!--HJS_blkdyn_GetSpringValue-->

### GetSpringValue方法

#### 说明

获取某一 ID 序号对应的弹簧信息。

#### 格式定义

blkdyn.GetSpringValue(ispring, msValueName, iflag)

#### 参数

*ispring*（`int`）：弹簧的 ID 号，从 1 开始。

*msValueName*（`str`，可取值见**附表4**）：可供获取的弹簧信息。

*iflag*（`int`）：获取变量的分量 ID 号。

#### 备注

实测 `iflag` 为必填参数；省略时会抛出 `TypeError`。

#### 范例

```python
# 获取第100号弹簧的法向刚度
kn = blkdyn.GetSpringValue(100, "Kn", 1)
```

<!--HJS_blkdyn_SetElemValue-->

### SetElemValue方法

#### 说明

设置某一 ID 序号对应的单元信息。

#### 格式定义

blkdyn.SetElemValue(ielem, msValueName, iflag, fValue)

#### 参数

*ielem*（`int`）：单元的 ID 号，从 1 开始。

*msValueName*（`str`，可取值见**附表2**）：可供设置的单元信息。

*iflag*（`int`）：设置变量的分量 ID 号。

*fValue*（`float`）：需要设置的值。

#### 备注

实测 `iflag` 为必填参数，且参数顺序在 `fValue` 之前；按旧文档顺序调用会抛出 `TypeError`。

#### 范例

```python
# 设置第100号单元Y方向的正应力（ID号为2）为1MPa
blkdyn.SetElemValue(100, "Stress", 2, 1e6)
# 设置第100号单元的弹性模量为3GPa（标量分量号写1）
blkdyn.SetElemValue(100, "Young", 1, 3e9)
```


<!--HJS_blkdyn_SearchElemInCell-->

### SearchElemInCell方法

#### 说明

搜索某一空间格子内的单元。该接口实测存在两种调用形式。

#### 格式定义

blkdyn.SearchElemInCell(fMinX, fMinY, fMinZ, fMaxX, fMaxY, fMaxZ)

或

blkdyn.SearchElemInCell(fMin, fMax)

#### 参数

**标量坐标形式：**

*fMinX*、*fMinY*、*fMinZ*（`float`）：格子的最小坐标值（单位：m）。

*fMaxX*、*fMaxY*、*fMaxZ*（`float`）：格子的最大坐标值（单位：m）。

**列表坐标形式：**

*fMin*、*fMax*（`list[float, float, float]`，长度固定为3）：格子最小/最大坐标。

#### 备注

（1）标量坐标形式返回格子内单元总数，可与 `blkdyn.GetElemIdInCell(iComp)` 连用。**2026-08-28 实测**：在 `BlockSlopeFall.msh` 模型上，围绕第1号单元体心调用 `blkdyn.SearchElemInCell(cx-1, cy-1, cz-1, cx+1, cy+1, cz+1)` 返回 `82`，随后 `blkdyn.GetElemIdInCell(1)` 返回 `1`。

（2）列表坐标形式在空模型下实测 `blkdyn.SearchElemInCell([0, 0, 0], [1, 1, 1])` 返回 `[]`；但在 `BlockSlopeFall.msh` 模型上调用同签名形式时，Python 进程会直接退出，退出码为 `1`。因此该重载目前只能保留为“存在但不稳定”。

#### 范例

```python
# 形式1：已在 BlockSlopeFall.msh 模型上实测可用
totalno = blkdyn.SearchElemInCell(4, 4, 4, 6, 6, 6)
for i in range(1, totalno + 1):
    elem_id = blkdyn.GetElemIdInCell(i)
    print(elem_id)
```

<!--HJS_blkdyn_GetElemIdInCell-->

### GetElemIdInCell方法

#### 说明

返回格子内某一单元的ID号。

#### 格式定义

blkdyn.GetElemIdInCell(iComp)

#### 参数

*iComp*（`int`）：单元索引号，大于等于1，小于最大单元数。

#### 备注

（1）  返回值为某一索引号对应的单元ID。

（2）  此函数与函数blkdyn.SearchElemInCell()连用，返回与设定格子区域内可能发生作用的潜在单元。

#### 范例

```python
# 搜索最小坐标[4,4,4]与最大坐标[6,6,6]控制下的格子内的单元
totalno = blkdyn.SearchElemInCell(4, 4, 4, 6, 6, 6)
print(totalno, " elements in cell.")
for i in range(1, totalno + 1):
    id = blkdyn.GetElemIdInCell(i)
    print(id)
```

<!--HJS_blkdyn_ExportBCInfo-->

### ExportBCInfo方法

#### 说明

导出边界条件信息。

#### 格式定义

blkdyn.ExportBCInfo()

#### 参数

无。

#### 备注

实测空模型下可直接调用，返回 `0`。

#### 范例

```python
blkdyn.ExportBCInfo()
```

<!--HJS_blkdyn_ExportDynaBCInfo-->

### ExportDynaBCInfo方法

#### 说明

导出动力边界条件信息。

#### 格式定义

blkdyn.ExportDynaBCInfo()

#### 参数

无。

#### 备注

实测空模型下可直接调用，返回 `0`。

#### 范例

```python
blkdyn.ExportDynaBCInfo()
```

<!--HJS_blkdyn_ExportMoitorFilePost-->

### ExportMoitorFilePost方法

#### 说明

导出监测文件后处理。

#### 格式定义

blkdyn.ExportMoitorFilePost(initial_step, interval, number)

#### 参数

*initial_step*（`int`）：起始步编号。

*interval*（`int`）：步长间隔。

*number*（`int`）：输出次数或总步数计数参数。

#### 备注

**2026-08-28 实测**：在 `BlockSlopeFall.msh` 最小模型上先执行 `dyna.Solve(2)`，会报 `RuntimeError: locale::facet::_S_create_c_locale name not valid`；随后继续调用 `blkdyn.ExportMoitorFilePost(1, 1, 1)`，同样报出该错误。因此当前只能确认 Python 暴露了这 3 个整型入参，尚无法给出稳定可运行的范例。

<!--HJS_blkdyn_ExportSystemEnergy-->

### ExportSystemEnergy方法

#### 说明

导出系统能量。

#### 格式定义

blkdyn.ExportSystemEnergy(initial_step, interval, number)

#### 参数

*initial_step*（`int`）：起始步编号。

*interval*（`int`）：步长间隔。

*number*（`int`）：输出次数或总步数计数参数。

#### 备注

**2026-08-28 实测**：在导入 `BlockSlopeFall.msh`、完成接触面与材料初始化后调用 `blkdyn.ExportSystemEnergy(1, 1, 1)`，会报 `RuntimeError: locale::facet::_S_create_c_locale name not valid`。当前只能确认参数个数与顺序，无法给出稳定可运行的范例。

<!--HJS_blkdyn_ExportTecplotFile-->

### ExportTecplotFile方法

#### 说明

导出 Tecplot 格式文件。

#### 格式定义

blkdyn.ExportTecplotFile(strFilename)

#### 参数

*strFilename*（`str`）：输出文件名。

#### 备注

**2026-08-28 实测**：在导入 `BlockSlopeFall.msh`、完成接触面与材料初始化后调用 `blkdyn.ExportTecplotFile("result_tecplot.dat")`，Python 进程会直接退出，退出码为 `1`，未抛出 Python 异常，且目录下未生成目标文件。当前只能确认该签名已暴露，稳定可用性待确认。

<!--HJS_blkdyn_GetCellIDNearCoord-->

### GetCellIDNearCoord方法

#### 说明

获取给定坐标附近的单元 ID 信息。

#### 格式定义

blkdyn.GetCellIDNearCoord(fx, fy, fz)

#### 参数

*fx*、*fy*、*fz*（`float`）：三个坐标分量（单位：m）。

#### 返回值

`list[int]`：返回值始终为长度固定为 3 的整型列表 `[id1, id2, id3]`，即使只有一个有效 ID 也是列表形式。

#### 备注

空模型下实测返回 `[-1, -1, -1]`。

#### 范例

```python
cell_ids = blkdyn.GetCellIDNearCoord(0.0, 0.0, 0.0)
```

<!--HJS_blkdyn_GetCellInfo-->

### GetCellInfo方法

#### 说明

获取当前单元胞信息。

#### 格式定义

blkdyn.GetCellInfo()

#### 参数

无。

#### 返回值

`tuple`：返回值为三元组 `(list[float], list[float], list[int])`，每个列表长度固定为 3。即使只有一个有效值，各分量也始终为列表形式。

#### 备注

各数组物理含义仍需结合案例进一步核实。

#### 范例

```python
cell_info = blkdyn.GetCellInfo()
```

<!--HJS_blkdyn_GetElemValueFast-->

### GetElemValueFast方法

#### 说明

快速获取单元值。

#### 格式定义

blkdyn.GetElemValueFast(ElemID, NameFlag)

#### 参数

*ElemID*（`int`）：单元的 ID 号，从 1 开始。

*NameFlag*（`int`）：待获取单元信息的编号标识。

#### 返回值

`list`：返回值始终为列表形式，即使只有一个元素也是 `[value]` 而非裸值。

#### 备注

**2026-08-28 实测**：在 `BlockSlopeFall.msh` 模型上调用 `blkdyn.GetElemValueFast(1, 1)` 可返回空列表 `[]`，但当前仍无法仅凭该结果确认 `NameFlag` 的实际映射及返回值含义。

<!--HJS_blkdyn_GetNodeValueFast-->

### GetNodeValueFast方法

#### 说明

快速获取节点值。

#### 格式定义

blkdyn.GetNodeValueFast(NodeID, NameFlag)

#### 参数

*NodeID*（`int`）：节点的 ID 号，从 1 开始。

*NameFlag*（`int`）：待获取节点信息的编号标识。

#### 返回值

`list`：返回值始终为列表形式，即使只有一个元素也是 `[value]` 而非裸值。

#### 备注

**2026-08-28 实测**：在 `BlockSlopeFall.msh` 模型上调用 `blkdyn.GetNodeValueFast(1, 24)` 时，Python 进程会直接退出，退出码为 `1`，未抛出 Python 异常。因此当前虽然能确认函数签名存在，但稳定可用性待确认。

<!--HJS_blkdyn_GetValue-->

### GetValue方法

#### 说明

获取全局或公共控制值。

#### 格式定义

blkdyn.GetValue(msValueName, iflag)

#### 参数

*msValueName*（`str`）：待获取的变量名。

*iflag*（`int`）：变量分量号或附加标识。

#### 返回值

`float`：返回单个标量值，不是列表。

#### 备注

实测 `blkdyn.GetValue("Time_Step", 1)` 返回 `0.0001`。

#### 范例

```python
time_step = blkdyn.GetValue("Time_Step", 1)
```

<!--HJS_blkdyn_PrintDamageGrade-->

### PrintDamageGrade方法

#### 说明

打印损伤等级。

#### 格式定义

blkdyn.PrintDamageGrade()

#### 参数

无。

#### 备注

**2026-08-28 实测**：直接调用 `blkdyn.PrintDamageGrade()` 时，stdout 会提示全局选项 `Damage_Grade_Option` 应先设为 `1`；在 `BlockSlopeFall.msh` 模型上先设 `dyna.Set("Damage_Grade_Option 1")` 后再次调用，又会触发底层断言并使进程退出，原文包含 `The upper and lower limits of the coordinates entered are error, please check.`。当前无法给出稳定可运行的范例。

<!--HJS_blkdyn_SetElemValueFast-->

### SetElemValueFast方法

#### 说明

快速设置单元值。

#### 格式定义

blkdyn.SetElemValueFast(ElemID, NameFlag, fValue)

#### 参数

*ElemID*（`int`）：单元的 ID 号，从 1 开始。

*NameFlag*（`int`）：待设置单元信息的编号标识。

*fValue*（`list`）：需要设置的值列表。**即使只设置一个值，也必须传 `[value]` 形式，不能传裸的 `value`**。传裸浮点数会抛出 `TypeError`。

#### 备注

**2026-08-28 实测**：在 `BlockSlopeFall.msh` 模型上调用 `blkdyn.SetElemValueFast(1, 1, [0.123])` 可返回 `0`，但配套的 `blkdyn.GetElemValueFast(1, 1)` 返回空列表 `[]`，因此当前仍无法确认 `NameFlag` 的实际映射和设置是否真正生效。

<!--HJS_blkdyn_SetHistReginInfo-->

### SetHistReginInfo方法

#### 说明

设置历史区域信息。

#### 格式定义

blkdyn.SetHistReginInfo(strType, strName, nCoordType, nValueType, nRegionType, afRegion)

#### 参数

*strType*（`str`）：历史信息类型字符串。

*strName*（`str`）：历史信息名称字符串。

*nCoordType*（`int`）：坐标类型编号。**2026-08-28 实测**：仅接受 `1`（原始坐标）或 `2`（当前坐标）。

*nValueType*（`int`）：值类型编号。**2026-08-28 实测**：仅接受 `1`（average value）或 `2`（sum value）。

*nRegionType*（`int`）：区域类型编号。**2026-08-28 实测**：仅接受 `1`（box region）、`2`（sphere region）或 `3`（group region）。

*afRegion*（`list[float, float, float, float, float, float, float, float, float, float]`，长度固定为10）：区域定义数组。**必须传长度为 `10` 的一维列表**；长度不足会抛出 `ValueError: 区域信息数组必须包含10个元素`。

#### 备注

**2026-08-28 实测**：在 `BlockSlopeFall.msh` 模型上调用
`blkdyn.SetHistReginInfo("block", "xdis", 1, 1, 1, [xmin, xmax, ymin, ymax, zmin, zmax, 0, 0, 0, 0])`
可返回 `0`。其中 `afRegion` 在 box region 情况下后 4 个数值的具体物理含义仍需结合更完整案例继续核实。

#### 范例

```python
cell_min, cell_max, _ = blkdyn.GetCellInfo()
xmin, ymin, zmin = cell_min
xmax, ymax, zmax = cell_max

blkdyn.SetHistReginInfo(
    "block",
    "xdis",
    1,
    1,
    1,
    [xmin, xmax, ymin, ymax, zmin, zmax, 0, 0, 0, 0],
)
```

<!--HJS_blkdyn_SetNodeValueFast-->

### SetNodeValueFast方法

#### 说明

快速设置节点值（原文档 `SetNodeValue` 在 CDEM473 中已不存在，实测确认本接口为其替代接口之一）。

#### 格式定义

blkdyn.SetNodeValueFast(NodeID, NameFlag, fValue)

#### 参数

*NodeID*（`int`）：节点的ID号，从1开始。

*NameFlag*（`int`）：待设置的节点信息标识（对应原 `msValueName` 的编号形式，具体编号含义待确认见备注）。

*fValue*（`list`）：需要设置的值。**即使只设置一个值，也必须传 `[value]` 形式，不能传裸的 `value`**。传裸浮点数会抛出 `TypeError`。

#### 备注

**2026-08-28 实测**：`NameFlag=24` 时，可稳定对应节点 `LocalDamp`。在 `BlockSlopeFall.msh` 模型上，`blkdyn.SetNodeValueFast(1, 24, [0.321])` 返回 `0`，随后用 `blkdyn.GetNodeValue(1, "LocalDamp", 1)` 读回值为 `0.321`。

#### 范例

```python
# NameFlag=24 已实测对应节点 LocalDamp
blkdyn.SetNodeValueFast(1, 24, [0.321])
```

<!--HJS_blkdyn_SetNodeValueJS-->

### SetNodeValueJS方法

#### 说明

JS方式设置节点值（原文档 `SetNodeValue` 在 CDEM473 中已不存在，实测确认本接口为其替代接口之一，参数形式与旧 `SetNodeValue` 基本一致）。

#### 格式定义

blkdyn.SetNodeValueJS(inode, msValueName, iflag, fValue)

#### 参数

*inode*（`int`）：节点的ID号，从1开始。

*msValueName*（`str`，可取值见**附表3**）：可供设置的节点信息。

*iflag*（`int`）：设置变量的分量ID号，如果为标量，写1。

*fValue*（`float`）：需要设置的值。**本接口这里要求传裸标量，不能写成 `[value]` 列表**；这与 `SetNodeValueFast(..., fValue)` 的列表写法不同。

#### 备注

**2026-08-28 实测**：在 `BlockSlopeFall.msh` 模型上调用 `blkdyn.SetNodeValueJS(1, "LocalDamp", 1, 0.123)` 返回 `0`，随后用 `blkdyn.GetNodeValue(1, "LocalDamp", 1)` 可读回 `0.123`。这说明 Python 端的实际参数顺序确为 `inode, msValueName, iflag, fValue`。

#### 范例

```python
# 将第1号节点的 LocalDamp 设置为 0.123，并可通过 GetNodeValue 读回
blkdyn.SetNodeValueJS(1, "LocalDamp", 1, 0.123)
```

<!--HJS_blkdyn_SetSpringValueJS-->

### SetSpringValueJS方法

#### 说明

JS方式设置半弹簧值（原文档 `SetSpringValue` 在 CDEM473 中已不存在，实测确认本接口为其替代接口）。

#### 格式定义

blkdyn.SetSpringValueJS(ispring, msValueName, iflag, fValue)

#### 参数

*ispring*（`int`）：半弹簧的ID号，从1开始。

*msValueName*（`str`，可取值见**附表4**）：可供设置的半弹簧信息。

*iflag*（`int`）：设置变量的分量ID号，如果为标量，写1。

*fValue*（`float`）：需要设置的值。**本接口这里要求传裸标量，不能写成 `[value]` 列表**；这与 `SetNodeValueFast` / `SetElemValueFast` 的列表写法不同。

#### 备注

**2026-08-28 实测**：在 `BlockSlopeFall.msh` 模型上分别调用 `blkdyn.SetSpringValueJS(1, "Kn", 1, 2e10)` 与 `blkdyn.SetSpringValueJS(1, "FractureEnergy", 1, 100.0)`，Python 进程都会直接退出，退出码为 `1`，未抛出 Python 异常。因此当前只能确认参数顺序，无法确认该接口在本机 CDEM473 环境下稳定可用。

<!--HJS_blkdyn_SetValue-->

### SetValue方法

#### 说明

设置全局或公共控制值。

#### 格式定义

blkdyn.SetValue(cmdPram)

#### 参数

*cmdPram*（`str`）：按命令字符串形式传入的设置项。**必须整体写成单个字符串传入，不能拆成列表或多个独立参数**。

#### 备注

实测 `blkdyn.SetValue("Output_Interval 100")` 可直接调用并返回 `0`。

#### 范例

```python
blkdyn.SetValue("Output_Interval 100")
```

