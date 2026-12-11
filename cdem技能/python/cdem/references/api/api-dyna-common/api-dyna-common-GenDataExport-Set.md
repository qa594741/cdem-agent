<!--HJS_dyna_GenDataExport_Set-->

## 通用信息输出设置

信息输出设置中提供了随机参数输出、单元网格输出、单元信息输出、接触面信息输出、块体基本曲线输出、监测信息后处理输出等多个函数，函数列表见表2.5。

<center>表2.5信息输出设置的相关函数</center>

| **序号** | **方法**                | **说明**                                       |
| -------- | ----------------------- | ---------------------------------------------- |
| 1        | GenRandomValue          | 产生一个满足随机分布的实数。                   |
| 2        | GenRandomLines          | 产生随机分布的线段。                           |
| 3        | GenRandomJoints2D       | 产生满足某一特征的二维随机节理。               |
| 4        | ExportSystemEnergy      | 系统能量输出。                                 |
| 5        | ExportMoitorFilePost    | 后处理监测内容输出。                           |
| 6        | ExportSortedDataByGroup | 单元信息、接触面信息、颗粒信息的数据拣选输出。 |
| 7        | ExportSortedDataByCoord | 单元信息、接触面信息、颗粒信息的数据拣选输出。 |

函数使用频率说明：

  ExportSystemEnergy 可能用上

<!--HJS_dyna_GenRandomValue-->

### GenRandomValue方法

#### 说明

产生一个满足某种分布的随机参数。

#### 格式定义

dyna.GenRandomValue(sType, fPra1, fPra2)

#### 参数

*sType*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 之一）：随机类型。

*fPra1*（`float`）：随机参数。

*fPra2*（`float`）：随机参数。

#### 备注

（1）如果分布模式为"uniform"，*fPra1*及*fPra2*分别表示随机参数的下限及上限。

（2）如果分布模式为"normal"（随机公式$y=\mu+\sigma x$, $x=\sum_{n=1}^{12}r_n -6$，$ \mu $期望，$\sigma$标准差，$r_n$为0-1之间均匀分布随机数），*fPra1*及*fPra2*分别表示随机值的期望与标准差；正态分布时，如果产生的随机数小于0，强制等于0。

（3）如果分布模式为"weibull"，*fPra1*及*fPra2*分别表示威布尔分布的$k$及$\lambda$值，weibull分布概率密度函数为

$f(x) = \left\{ \begin{array}{l}
\frac{k}{\lambda }{(\frac{x}{\lambda })^{k - 1}}{e^{ - {{(x/\lambda )}^k}}}\begin{array}{*{20}{c}}
{}&{x \ge 0}
\end{array}\\
0\begin{array}{*{20}{c}}
{}&{}&{}&{}&{}&{x < 0}
\end{array}
\end{array} \right.，$概率为 $F(x) = 1 - {e^{ - {{(x/\lambda )}^k}}}，$$x$为随机变量，$\lambda$>0为比例因子，$k$>0为形状参数（$k$=1为指数分布，$k$=2为瑞利分布），（数值实现时，随机数公式$x = \lambda {( - \ln (u))^{1/k}}\\$  ，其中u为0-1的均匀分布值）。

#### 范例

```python
#产生一个满足均匀分布的，下限值为1e4、上限值为1e5的随机值。
dyna.GenRandomValue("uniform", 1e4, 1e5)
```

<!--HJS_dyna_GenRandomLines-->

### GenRandomLines方法

#### 说明

在设定的空间中随机生成满足某种设定分布的线段。

#### 格式定义

dyna.GenRandomLines(TotalNo, x0, x1, y0, y1, z0, z1, RandomTypeL, LPram1, LPram2, RandomTypeA, APram1, APram2)

#### 参数

*TotalNo*（`int`）：随机生成的线段的总数。

*x0*、*x1*、*y0*、*y1*、*z0*、*z1*（均为`float`）：对应坐标轴方向的范围下限及上限。**必须拆成独立标量参数传入，不能把坐标范围写成列表 `[下限, 上限]` 传入。**

*RandomTypeL*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 之一）：线段长度的随机类型。

*LPram1*（`float`）：线段长度的随机参数。

*LPram2*（`float`）：线段长度的随机参数。

*RandomTypeA*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 之一）：线段角度的随机类型。

*APram1*（`float`）：线段角度的随机参数。

*APram2*（`float`）：线段角度的随机参数。

#### 备注

（1）如果分布模式为"uniform"，*fPra1*及*fPra2*分别表示随机参数的下限及上限。

（2）如果分布模式为"normal"（随机公式$y=\mu+\sigma x$ $x=\sum_{n=1}^{12}r_n -6$，$ \mu $期望，$\sigma$标准差，$r_n$为0-1之间均匀分布随机数），*fPra1*及*fPra2*分别表示随机值的期望与标准差；正态分布时，如果产生的随机数小于0，强制等于0。

（3）如果分布模式为"weibull"，*fPra1*及*fPra2*分别表示威布尔分布的$k$及$\lambda$值，weibull分布概率密度函数为$f(x) = \left\{ \begin{array}{l}
\frac{k}{\lambda }{(\frac{x}{\lambda })^{k - 1}}{e^{ - {{(x/\lambda )}^k}}}\begin{array}{*{20}{c}}
{}&{x \ge 0}
\end{array}\\
0\begin{array}{*{20}{c}}
{}&{}&{}&{}&{}&{x < 0}
\end{array}
\end{array} \right.，$概率为 $F(x) = 1 - {e^{ - {{(x/\lambda )}^k}}}，$$x$为随机变量，$\lambda$>0为比例因子，$k$>0为形状参数（$k$=1为指数分布，$k$=2为瑞利分布），（数值实现时，随机数公式$x = \lambda {( - \ln (u))^{1/k}}\\$  ，其中u为0-1的均匀分布值）。

#### 范例

```python
dyna.GenRandomLines(500, 0, 1, 0, 1, 0, 0, "uniform", 0.1, 0.1, "uniform", 0, 360)
```

<!--HJS_dyna_GenRandomJoints2D-->

### GenRandomJoints2D方法

#### 说明

在设定的二维空间中随机生成满足某种设定分布的节理线段。

#### 格式定义

dyna.GenRandomJoints2D(x0, x1, y0, y1, RandomTypeTrace, TraceV0, TraceV1, RandomTypeGap, GapV0, GapV1, RandomTypeAngle, AngleV0, AngleV1, RandomTypeSpace, SpaceV0, SpaceV1, OriginCoord0, OriginCoord1)

#### 参数

*x0*、*x1*、*y0*、*y1*（均为`float`）：对应坐标轴方向的范围下限及上限。**必须拆成独立标量参数传入，不能把坐标范围写成列表 `[下限, 上限]` 传入。**

*RandomTypeTrace*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 之一）：迹长的随机类型。

*TraceV0*、*TraceV1*（均为`float`）：迹长的随机参数。**必须拆成2个独立标量参数传入，不能把随机参数写成列表 `[p0, p1]` 传入。**

*RandomTypeGap*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 之一）：空隙的随机类型。

*GapV0*、*GapV1*（均为`float`）：空隙的随机参数。**必须拆成2个独立标量参数传入，不能把随机参数写成列表 `[p0, p1]` 传入。**

*RandomTypeAngle*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 之一）：角度的随机类型。

*AngleV0*、*AngleV1*（均为`float`）：角度的随机参数。**必须拆成2个独立标量参数传入，不能把随机参数写成列表 `[p0, p1]` 传入。**

*RandomTypeSpace*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"` 之一）：间距的随机类型。

*SpaceV0*、*SpaceV1*（均为`float`）：间距的随机参数。**必须拆成2个独立标量参数传入，不能把随机参数写成列表 `[p0, p1]` 传入。**

*OriginCoord0*、*OriginCoord1*（均为`float`）：节理起算点坐标。**必须拆成2个独立标量参数传入，不能把起算点写成列表 `[x, y]` 传入。**

#### 备注

（1）如果分布模式为"uniform"，*fPra1*及*fPra2*分别表示随机参数的下限及上限。

（2）如果分布模式为"normal"（随机公式$y=\mu+\sigma x$ $x=\sum_{n=1}^{12}r_n -6$，$ \mu $期望，$\sigma$标准差，$r_n$为0-1之间均匀分布随机数），*fPra1*及*fPra2*分别表示随机值的期望与标准差；正态分布时，如果产生的随机数小于0，强制等于0。

（3）如果分布模式为"weibull"，*fPra1*及*fPra2*分别表示威布尔分布的$k$及$\lambda$值，weibull分布概率密度函数为$f(x) = \left\{ \begin{array}{l}
\frac{k}{\lambda }{(\frac{x}{\lambda })^{k - 1}}{e^{ - {{(x/\lambda )}^k}}}\begin{array}{*{20}{c}}
{}&{x \ge 0}
\end{array}\\
0\begin{array}{*{20}{c}}
{}&{}&{}&{}&{}&{x < 0}
\end{array}
\end{array} \right.，$概率为 $F(x) = 1 - {e^{ - {{(x/\lambda )}^k}}}，$$x$为随机变量，$\lambda$>0为比例因子，$k$>0为形状参数（$k$=1为指数分布，$k$=2为瑞利分布），（数值实现时，随机数公式$x = \lambda {( - \ln (u))^{1/k}}\\$  ，其中u为0-1的均匀分布值）。

（4）该接口函数执行完毕后，将在工程文件工作路径下产生名为"RandomJoints2D.dat"的文本文件及AnsysDyna格式的文本文件"Joints2D DynaType.dat"。

（5）生成2D节理时，从OriginCoord点开始，沿着X轴负方向，从右向左绘制。

#### 范例

```python
#施加节理
dyna.GenRandomJoints2D(0, 100, 0, 100, "uniform", 10, 10, "uniform", 5, 5, "uniform", 45, 45, "uniform", 10, 10, 100, 0)
```

<!--HJS_dyna_ExportSystemEnergy-->

### ExportSystemEnergy方法

#### 说明

将系统（单元、接触面、颗粒等）的重力势能、应变能、动能等输出至对应文件。

#### 格式定义

dyna.ExportSystemEnergy(initial_step, interval, number)

#### 参数

*initial_step*（`int`）：初始时步（第一个Save文件的文件名，不含扩展名）。

*interval*（`int`）：间隔时步。

*number*（`int`）：读入文件数量。

#### 备注

执行该函数后，首先按照设置调入Result文件夹下自动创建的Save文件，对相应的能量进行统计，最后在当前文件夹下产生"系统能量.dat"的文本文件。

#### 范例

```python
#调入100.sav，并间隔200步调入后续save文件（如300.sav、500.sav），共调入10次，统计分析后输出"系统能量.dat"
dyna.ExportSystemEnergy(100,200,10)
```

<!--HJS_dyna_ExportMoitorFilePost-->

### ExportMoitorFilePost方法

#### 说明

对计算过程中未来得及进行时程监测的内容，通过批处理调入Result文件夹下的save文件，进行计算后监测信息的提取。

#### 格式定义

dyna.ExportMoitorFilePost(initial_step, interval, number)

#### 参数

*initial_step*（`int`）：初始时步（第一个Save文件的文件名，不含扩展名）。

*interval*（`int`）：间隔时步。

*number*（`int`）：读入文件数量。

#### 备注

执行函数前，首先需要通过dyna.Monitor设置需要监测的内容，然后执行本函数。

执行本函数后，首先按照设置调入Result文件夹下自动创建的Save文件，然后根据监测内容的设置提取相应的信息，并在当前文件夹下输出文件名为" PostMonitor.dat"的文本文件。

#### 范例

```python
#监测单元Y向应力，每个5000步进行信息提取，共提取10步。
dyna.Monitor("block", "syy", 0.5, 0.5, 0.5)
dyna.ExportMoitorFilePost(5000,5000,10)
```

<!--HJS_dyna_ExportSortedDataByGroup-->

### ExportSortedDataByGroup方法

#### 说明

通过批处理调入Result文件夹下的save文件，并对save文件中的相应数据进行拣选输出。

#### 格式定义

dyna.ExportSortedDataByGroup(ExportType, IfAverage, initial_step, interval, number, GroupLow, GroupUP)

#### 参数

*ExportType*（`str`，取值 `"element"` / `"spring"` / `"particle"` 之一）：输出类型。

*IfAverage*（`bool`）：是否对当前时步的信息进行平均化输出。

*initial_step*（`int`）：初始时步（第一个Save文件的文件名，不含扩展名）。

*interval*（`int`）：间隔时步。

*number*（`int`）：读入文件数量。

*GroupLow*、*GroupUP*（均为`int`）：组号的下限及上限。

#### 备注

执行本函数后，首先按照设置调入Result文件夹下自动创建的Save文件，然后对位于组号下限及上限的信息进行处理，并在当前文件夹下输出文件名为" SortResult.txt"的文本文件。该文本文件中的信息包括：坐标信息、位移信息、应力信息、损伤信息等；如果*IfAverage*为true，则对所有单元（弹簧、颗粒）进行信息平均后输出，每个时步一个值；如果*IfAverage*为false，则每个单元单独输出。

该函数可用于室内岩石力学实验时，统计模型的平均应力应变曲线时用。

#### 范例

```python
#对组号1-10的单元信息进行拣选输出。
dyna.ExportSortedDataByGroup("element", True, 5000,5000,10, 1, 10)
```

<!--HJS_dyna_ExportSortedDataByCoord-->

### ExportSortedDataByCoord方法

#### 说明

通过批处理调入Result文件夹下的save文件，并对save文件中的相应数据进行拣选输出。

#### 格式定义

dyna.ExportSortedDataByCoord(ExportType, IfAverage, initial_step, interval, number, x0, x1, y0, y1, z0, z1)

#### 参数

*ExportType*（`str`，取值 `"element"` / `"spring"` / `"particle"` 之一）：输出类型。

*IfAverage*（`bool`）：是否对当前时步的信息进行平均化输出。

*initial_step*（`int`）：初始时步（第一个Save文件的文件名，不含扩展名）。

*interval*（`int`）：间隔时步。

*number*（`int`）：读入文件数量。

*x0*、*x1*、*y0*、*y1*、*z0*、*z1*（均为`float`）：对应坐标轴方向的范围下限及上限。**必须拆成独立标量参数传入，不能把坐标范围写成列表 `[下限, 上限]` 传入。**

#### 备注

执行本函数后，首先按照设置调入Result文件夹下自动创建的Save文件，然后对坐标范围内的信息进行处理，并在当前文件夹下输出文件名为" SortResult.txt"的文本文件。该文本文件中的信息包括：坐标信息、位移信息、应力信息、损伤信息等；如果*IfAverage*为true，则对所有单元（弹簧、颗粒）进行信息平均后输出，每个时步一个值；如果*IfAverage*为false，则每个单元单独输出。

该函数可用于室内岩石力学实验时，统计模型的平均应力应变曲线时用。

#### 范例

```python
#对坐标范围内的单元信息进行拣选输出。
dyna.ExportSortedDataByCoord("spring", True, 5000, 5000, 10, -10, 10, -10, 10, -10, 10)
```
