<!--HJS_dyna_Solve_Set-->

## 求解过程设置

求解过程设置中提供了计算时步自动修正、核心求解、安全系数求解、保存文件、调入文件等函数，函数列表见表2.3。

<center>表2.3求解过程设置的相关函数</center>

| **序号** | **方法**          | **说明**                                                     |
| -------- | ----------------- | ------------------------------------------------------------ |
| 1        | TimeStepCorrect   | 根据单元（颗粒）性质自动计算可以让显示迭代顺利进行的最大时间步长。 |
| 2        | ScaleTimeStep     | 通过调整单元（颗粒）性质（密度、质量、模量、刚度等），实现采用某一特定时步计算的目的。 |
| 3        | Solve             | 核心求解（求解至稳定或求解若干步退出）                       |
| 4        | DynaCycle         | 动态求解，求解至设定时间退出。                               |
| 5        | SuperCal          | 超级求解                                                     |
| 6        | SolveFos          | 安全系数二分法求解                                           |
| 7        | SolveFosByCriDisp | 基于临界位移的安全系数求解                                   |
| 8        | Save              | 保存二进制数据文件*.sav，供重启动分析使用。                  |
| 9        | Restore           | 重启动分析或后处理分析时调入*.sav文件。                      |

常用值得是基本任何工厂都可能用的上

工程人员常用：Solve、DynaCycle、

可能使用是在特殊工况下才会用，一般不用：

可能使用：  Restore、Save、  ScaleTimeStep、  TimeStepCorrect、SolveFos、  SolveFosByCriDisp

<!--HJS_dyna_TimeStepCorrect-->

### TimeStepCorrect方法

#### 说明

根据单元（颗粒、杆件）等性质自动计算可以让显示迭代顺利进行的最大时间步长。

#### 格式定义

dyna.TimeStepCorrect(fCoeff=1.0)

#### 参数

*fCoeff*（`float`，可选，默认为`1.0`）：时步比例因子，需要大于0，即根据自动计算获得的时步乘以该比例因子，获得最终计算时步。

#### 备注

执行该函数时分别计算块体时步、渗流时步、温度时步及杆件时步的临界值，并取其中的最小值作为迭代时步。

#### 范例

```python
#计算最大时间步长
dyna.TimeStepCorrect()
dyna.TimeStepCorrect(0.5)
```

<!--HJS_dyna_ScaleTimeStep-->

### ScaleTimeStep方法

#### 说明

通过调整单元（颗粒、杆件）性质自动将时步调整至设定值。

#### 格式定义

dyna.ScaleTimeStep(fTimeStep, fSaftetyFactor, nType)

#### 参数

*fTimeStep*（`float`）：设定的时步，需要大于0.0，执行此命令后可用该时步进行计算。

*fSaftetyFactor*（`float`）：安全系数，为fTimeStep预留的保险系数，确保采用fTimeStep可以顺利迭代计算。

*nType*（`int`）：调整类型，只能为1或2。为`1`表示通过调整密度实现特定时步；为`2`表示通过调整模量实现特定时步。

#### 备注

在进行动态计算时，存在因为单元尺寸过小、过扁、或材料参数差异过大，导致计算时步过小的现象；这将严重影响计算耗时。采用本命令后，通过调整局部单元的材料参数，可将这些单元的时步调整至设定值，从而增大了计算时步，节省了计算时间。

此函数应在材料参数全部输入完毕后，计算之前执行。

#### 范例

```python
#将计算时步调整为5ms
dyna.ScaleTimeStep(5e-3, 1.0, 1)
dyna.ScaleTimeStep(5e-3, 1.5, 2)
```

<!--HJS_dyna_Solve-->

### Solve方法

#### 说明

核心求解。

#### 格式定义

包含两种函数形式。

dyna.Solve()

求解至稳定，即不平衡率达到"UnBalance_Ratio"设定的值或达到2亿步。

dyna.Solve(iIter)

求解iIter步后自动退出求解。

#### 参数

*iIter*（`int`，可选）：本次求解的迭代步数。不传则求解至稳定。

#### 备注

#### 范例

```python
#核心计算
dyna.Solve()
```

<!--HJS_dyna_DynaCycle-->

### DynaCycle方法

#### 说明

动态计算。

#### 格式定义

dyna.DynaCycle(fTime)

#### 参数

*fTime*（`float`）：计算到多少时间，全量值（单位：s）

#### 备注

无反射，自由场等条件均需在DynaCycle求解中起作用。

#### 范例

```python
#计算到100s
dyna.DynaCycle(100)
```

<!--HJS_dyna_SuperCal-->

### SuperCal方法

#### 说明

超级计算。

#### 格式定义

dyna.SuperCal(MinIter, MaxIter, UnBalRatio, HistNo, IfLargerThan, SettedKeyValue)

#### 参数

*MinIter*（`int`）：计算步数的下限（至少迭代这个步数，大于等于1）。

*MaxIter*（`int`）：计算步数的上限值（最多计算这么多步）。

*UnBalRatio*（`float`）：不平衡率，系统不平衡率小于该值，则退出求解。

*HistNo*（`int`）：表示监测点的序号（起始监测点号为1），监测点的添加可通过dyna.Monitor函数实现。

*IfLargerThan*（`int`，取值`0`或`1`）：为`0`表示监测点的值小于设定值时退出求解，为`1`表示监测点的值大于设定值时退出求解。

*SettedKeyValue*（`float`）：设定值的大小。

#### 备注

该函数执行时，首先需利用dyna.Monitor函数设定监测点及需要监测的内容，而后将监测序号*HistNo*填入该函数，在核心计算的每个时步，自动判断监测点的值是否满足设定的条件，从而确定是否退出求解。

#### 范例

```python
#超级计算
dyna.SuperCal(10,1000,1e-5,1, 1, 1e6)
```

<!--HJS_dyna_SolveFos-->

### SolveFos方法

#### 说明

安全系数的二分法求解，返回值为最终的安全系数值。

#### 格式定义

dyna.SolveFos(typical_step, totalstage, displimit, x, y, z, save_filename)

#### 参数

*typical_step*（`int`）：表示初始阶段计算的时步数（推荐值为5000）。

*totalstage*（`int`）：总共计算的阶段数，每个stage中的计算时步数为初始时步*ypical_step*的一半。

*displimit*（`float`）：为位移上限值，超过该值，退出本次迭代（单位：m）。

*x*、*y*、*z*（均为`float`）：观察节点的坐标值（单位：m）。**必须拆成3个独立标量参数传入，不能把坐标写成单个列表 ` [x, y, z] ` 传入。**

*save_filename*（`str`）：sav文件的文件名，每次二分法的初始阶段调入该文件。

#### 备注

安全系数上限与下限之差除以上限与下限的平均值小于0.01，认为安全系数求解精度满足要求，系统停止安全系数求解。用户也可通过点击软件的退出求解按钮来提前结束安全系数的求解。

软件中首先找到离设定坐标最近的点，安全系数求解时获取该点位移总量，如果该位移超过displimit，则判定为不稳定。

调入save文件主要用于节省后续计算时间，即基于save文件中保存的场进行计算。

每一组强度参数下的求解，只有当系统不平衡率小于设定值（通过dyna.Set设置"UnBalance_Ratio"实现）时，才表示该组参数稳定，此时获得安全系数下限值。

有4种情况可以判定模型在该组参数下不稳定：

（1）  系统不平衡率超过了100；

（2）  系统中设定节点（离坐标最近的点）的位移超过了displimit设定的值；

（3）  后一个stage的平均不平衡率与前一个stage相比变化很小，fabs( stage(i+1) – stage(i) ) / stage(i) < 0.005；

（4）  计算了step + 0.5 × step × stage 的时步后，任何不能小于设定的不平衡率。

注意：计算安全系数，单元模型需要开启塑性模型，计算时宜用小变形，大变形容易因网格畸变导致发散。如果有节理，节理模型开启断裂模型。

#### 范例

```python
#设置观察点的位置并求解安全系数
fos = dyna.SolveFos(5000, 8, 1.0, 10.0, 10.0, 0.0, "static.sav")
print(fos)
```

<!--HJS_dyna_SolveFosByCriDisp-->

### SolveFosByCriDisp方法

#### 说明

仅通过关键点的位移是否超出设定值来进行安全系数的求解，返回值为最终的安全系数。

#### 格式定义

dyna.SolveFosByCriDisp(TotalStepForLoop, displimit, x, y, z, save_filename)

#### 参数

*TotalStepForLoop*（`int`）：设定的迭代时间步。

*displimit*（`float`）：位移上限值（单位：m），超过该值，退出求解。

*x*、*y*、*z*（均为`float`）：设定观察点的坐标（单位：m）。**必须拆成3个独立标量参数传入，不能把坐标写成单个列表 ` [x, y, z] ` 传入。**

*save_filename*（`str`）：sav文件的文件名，每次二分法的初始阶段调入该文件。

#### 备注

安全系数上限与下限之差除以上限与下限的平均值小于0.01，认为安全系数求解精度满足要求，系统停止安全系数求解。用户也可通过点击软件的退出求解按钮来提前结束安全系数的求解。

在设定的迭代时步（TotalStepForLoop）内，如果设定点的总位移超过设定值（displimit），则不稳定性。

在设定的迭代时步（step）内，如果设定点的总位移超过设定值（displimit），不稳定性，找到安全系数上限值；如果迭代步完成后位移仍然在设定范围内，安全，找到下限值。

注意：计算安全系数，块体模型需要开启塑性模型，计算时最好用小变形，大变形容易因网格畸变导致发散。如果有节理，节理模型开启断裂模型。

#### 范例

```python
#定义观察点坐标并求解安全系数
fos = dyna.SolveFosByCriDisp(6000, 1e-3, 10.0, 10.0, 0.0, "static.sav")
print(fos)
```

<!--HJS_dyna_Save-->

### Save方法

#### 说明

存储二进制save文件，供后续重启动计算及后处理使用。

#### 格式定义

dyna.Save(FileName)

#### 参数

*FileName*（`str`）：save文件的文件名（扩展名为.sav）。

#### 备注

在核心计算过程中，如果"SaveFile_Out"为1，则每隔"Output_Interval"设定的时步，自动在Result文件夹创建%d.sav的save文件（%d为当前时步）。

#### 范例

```python
#在当前文件夹下存储名为feng.sav的save文件
dyna.Save("feng.sav")
```

<!--HJS_dyna_Restore-->

### Restore方法

#### 说明

调入*.sav二进制文件，并执行后续的计算或后处理分析工作。

#### 格式定义

dyna.Restore(FileName)

#### 参数

*FileName*（`str`）：save文件的文件名（扩展名为.sav）。

#### 备注

为了节省存储空间，save文件仅存储了用于后续计算的核心数据，对于网格信息及一些全局数据等并未进行存储。因此，在调入.sav文件之前，需调入对应的网格，执行相应的操作（如接触面切割、材料参数幅值、全局参数幅值、边界条件施加等）后，方可调入.sav文件。

一般而言，在命令流文件中的哪个位置存储的.sav文件，需要将dyna.Restore函数写在该位置，然后重新运行一下命令流，进行.sav文件的读入。

调入.sav文件时，可屏蔽相应的核心求解函数，仅执行一些条件施加函数。

#### 范例

```python
#从D盘根目录调入文件名为dyna.sav的save文件
dyna.Restore("D:\dyna.sav")
```
