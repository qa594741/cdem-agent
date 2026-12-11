<!--HJS_pdyna_glob_mat_set_bind-->

## 全局材料参数设置及关联

本节主要介绍一些与Pdyna软件相关的全局材料设置及关联的接口脚本，主要服务于MPM模块、PCMM模块中一些特殊材料参数的设置及关联。具体的接口函数如表3.5所示。

<div align = "center">表3.5全局材料参数设置及关联相关函数</div>

| 序号 | 函数名              | 说明                           |
| ---- | ------------------- | ------------------------------ |
| 1    | SetJWLSource        | 全局JWL爆炸模型参数设置。      |
| 2    | SetJWLGasLeakMat    | 设置JWL爆源模型气体逸散参数。  |
| 3    | BindJWLSource       | 关联全局JWL爆炸模型号。        |
| 4    | SetLandauSource     | 全局朗道爆炸模型参数设置。     |
| 5    | SetLandauGasLeakMat | 设置朗道爆源模型气体逸散参数。 |
| 6    | BindLandauSource    | 关联全局朗道爆炸模型号。       |
| 7    | SetAirMat           | 全局的空气参数设置。           |
| 8    | BindAirMat          | 将全局空气参数与单元进行关联。 |
| 9    | SetJCMat            | 全局JohnsonCook材料参数设置。  |
| 10   | BindJCMat           | 关联JohnsonCook全局材料号。    |
| 11   | SetMGMat            | 全局MieGrueisen材料参数设置。  |
| 12   | BindMGMat           | 关联MieGrueisen全局材料号。    |
| 13   | BindJH2Mat          | 将全局JH2参数与单元进行关联。  |
| 14   | BindHJCMat          | 将全局HJC参数与单元进行关联。  |
| 15   | BindTCKUSMat        | 将全局TCKUS参数与单元关联。    |
| 16   | BindHJCKUSMat       | 关联HJC/KUS全局材料号。        |

<!--HJS_pdyna_glob_mat_SetJWLSource-->

### SetJWLSource方法

#### 说明

设置全局的JWL爆源模型参数。

#### 格式定义

pdyna.SetJWLSource(iNumber, fdensity, fE0, fA, fB, fR1, fR2, fOmiga, fP_CJ, fD, fArrayFirePos, fBeginTime, fLastTime)

#### 参数

*iNumber*（`int`）：JWL爆源参数的序号，从1开始。

*fdensity*（`float`）：炸药的装药密度（单位：kg/m<sup>3</sup>）。

*fE0*（`float`）：爆轰产物的初始比内能（单位：J/m<sup>3</sup>）。

*fA*（`float`）：材料参数（单位：Pa）。

*fB*（`float`）：材料参数（单位：Pa）。

*fR1*（`float`）：材料参数（无单位）。

*fR2*（`float`）：材料参数（无单位）。

*fOmiga*（`float`）：材料参数（无单位）。

*fP_CJ*（`float`）：爆轰波阵面上的压力（CJ压力）（单位：Pa）。

*fD*（`float`）：炸药爆速（m/s）。

*fArrayFirePos*（`list[[float, float, float], ...]`，二维列表，每个起爆点为一个三元组 `[x, y, z]`；**即使只有一个起爆点，也必须写成两层列表 `[[x, y, z]]`，不能写单层 `[x, y, z]`**）：点火点的位置，可设置多个点火点，每个起爆点包含3个分量（单位：m）。注意必须传二维嵌套 list，传一维 list 会报 TypeError。

*fBeginTime*（`float`）：点火时间（单位：s）。

*fLastTime*（`float`）：炸药单元加载持续时间（单位：s）。

#### 备注

（1）当mpm或pcmm的本构模型为"JWL"时起作用。

（2）当当前时间位于起爆时间*fBeginTime*之前时，若该颗粒不指定其它类型的本构模型，则执行Mohr-Coulomb理想弹塑性计算，计算参数采用初始输入的材料参数；当当前时间大于（*fBeginTime*+ *fLastTime*）时，该单元自动设置为空模型（"null"）。

（3）典型炸药的JWL参数为见表3.8.

<center>表3.8 典型炸药的JWL参数</center>

| **炸药名** | ***fdensity*** | ***fE0*** | ***fA*** | ***fB*** | ***fR1*** | ***fR2*** | ***fOmiga*** | ***fP_CJ*** | ***fD*** |
| :--------- | -------------- | --------- | -------- | -------- | --------- | --------- | ------------ | ----------- | -------- |
| TNT        | 1630           | 7.0e9     | 371.2e9  | 3.2e9    | 4.2       | 0.95      | 0.3          | 20e9        | 6930     |

####  范例

```python
# 设定起爆点位置
# pos = [0.0, 0.0, 0.0]
# 设置多个起爆点
pos = [[0,0,0],[1,0,0],[2,0,0]]
# 设定TNT爆源参数
pdyna.SetJWLSource(1, 1630, 7.0e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.30, 21e9, 6930, pos, 0.0, 15e-3 )
```

<!--HJS_pdyna_glob_mat_SetJWLGasLeakMat-->

### SetJWLGasLeakMat方法

#### 说明

将JWL爆源的气体逸散参数（将会引起炸药压力的衰减）。

#### 格式定义

pdyna.SetJWLGasLeakMat(fCharTime, fCharIndex, iIDLow, iIDUp)

#### 参数

*fCharTime*（`float`）：特征时间（单位：s），大于0。

*fCharIndex*（`float`）：特征指数（单位：s），大于0。

*iIDLow*（`int`）：选择爆源ID号的下限。

*iIDUp*（`int`）：选择爆源ID号的上限。

#### 备注

考虑到爆生气体将在爆炸发生后出现逸散现象，可借助指数衰减型函数刻画爆生气体压力由于逸散引起的衰减。其计算公式为：

p<sub>r</sub>=p*e<sup>-(t/t<sub>c</sub>)<sup>n</sup> </sup>

其中，*p*为根据爆源公式计算的爆炸压力，t<sub>c</sub>为特征时间（当*t*=时t<sub>c</sub>，表示压力变为了原有压力的36.8%），*n*为特征指数。

#### 范例

```python
# 设置ID号为1-10的JWL爆源的气体逸散参数。
pdyna.SetJWLGasLeakMat( 5e-4, 1.2, 1, 10)
```

<!--HJS_pdyna_glob_mat_BindJWLSource-->

### BindJWLSource方法

#### 说明

将全局JWL材料库中特定的JWL材料号与颗粒的JWL材料号进行关联。

#### 格式定义

pdyna.BindJWLSource(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局JWL材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2及3的颗粒的JWL爆源模型序号设置为1。
pdyna.BindJWLSource(1, 2, 3)
```

<!--HJS_pdyna_glob_mat_SetLandauSource-->

### SetLandauSource方法

#### 说明

设置全局的朗道爆源模型参数。

#### 格式定义

pdyna.SetLandauSource(iNumber, fdensity, fD, fQ, fGama1, fGama2, fP_CJ, fArrayFirePos, fBeginTime, fLastTime)

#### 参数

*iNumber*（`int`）：朗道爆源参数的序号，从1开始。

*fdensity*（`float`）：炸药的装药密度（单位：kg/m<sup>3</sup>）。

*fD*（`float`）：炸药爆速（m/s）。

*fQ*（`float`）：单位质量下炸药的爆热（单位：J/kg）。

*fGama1*（`float`）：爆生气体初始段的绝热指数（一般取3.0）。

*fGama2*（`float`）：爆生气体第二段的绝热指数（一般取1.3333）。

*fP_CJ*（`float`）：爆轰波阵面上的压力（CJ压力）（单位：Pa）。

*fArrayFirePos*（`list[[float, float, float], ...]`，二维列表，每个起爆点为一个三元组 `[x, y, z]`；**即使只有一个起爆点，也必须写成两层列表 `[[x, y, z]]`，不能写单层 `[x, y, z]`**）：点火点的位置，可设置多个点火点，每个起爆点包含3个分量（单位：m）。注意必须传二维嵌套 list，传一维 list 会报 TypeError。

*fBeginTime*（`float`）：点火时间（单位：s）。

*fLastTime*（`float`）：炸药单元加载持续时间（单位：s）。

#### 备注

（1）当mpm本构模型为"Landau"时起作用。

（2）当当前时间位于起爆时间*fBeginTime*之前时，若该单元不指定其它类型的本构模型，则执行Mohr-Coulomb理想弹塑性计算，计算参数采用初始输入的材料参数；当当前时间大于（*fBeginTime*+ *fLastTime*）时，该单元自动设置为空模型（"null"）。

（3）典型炸药的朗道参数为见表3.7.

<center>表3.7典型炸药的朗道参数</center>

| **炸药名**           | ***fdensity*** | ***fD*** | ***fQ*** | ***fGama1*** | ***fGama2*** | ***fP_CJ*** |
| -------------------- | -------------- | -------- | -------- | ------------ | ------------ | ----------- |
| 黑索金（RDX）        | 1820           | 8350     | 5.4e6    | 3.0          | 1.33333      | 32e9        |
| 梯恩梯（TNT）        | 1630           | 6930     | 4.5e6    | 3.0          | 1.33333      | 20e9        |
| 乳化炸药（emulsion） | 1150           | 5600     | 3.4e6    | 3.0          | 1.33333      | 9e9         |

#### 范例

```python
# 设置起爆点位置
# pos = [0.0, 0.0, 0.0]
# 设置多个起爆点
pos = [[0,0,0],[1,0,0],[2,0,0]]
# 设置序号为1的朗道参数
pdyna.SetLandauSource(1, 1150, 5600, 3.4e6, 3.0, 1.3333, 9e9, pos, 0.0, 1e-2)
```

<!--HJS_pdyna_glob_mat_SetLandauGasLeakMat-->

### SetLandauGasLeakMat方法

#### 说明

将朗道爆源的气体逸散参数（将会引起炸药压力的衰减）。

#### 格式定义

pdyna.SetLandauGasLeakMat(fCharTime, fCharIndex, iIDLow, iIDUp)

####  参数

*fCharTime*（`float`）：特征时间（单位：s），大于0。

*fCharIndex*（`float`）：特征指数（单位：s），大于0。

*iIDLow*（`int`）：选择爆源ID号的下限。

*iIDUp*（`int`）：选择爆源ID号的上限。

#### 备注

考虑到爆生气体将在爆炸发生后出现逸散现象，可借助指数衰减型函数刻画爆生气体压力由于逸散引起的衰减。其计算公式为：

p<sub>r</sub>=p*e<sup>-(t/t<sub>c</sub>)<sup>n</sup> </sup>

其中，*p*为根据爆源公式计算的爆炸压力，t<sub>c</sub>为特征时间（当*t*=时t<sub>c</sub>，表示压力变为了原有压力的36.8%），*n*为特征指数。

#### 范例

```python
# 设置ID号为1-10的朗道爆源的气体逸散参数。
pdyna.SetLandauGasLeakMat( 5e-4, 1.2, 1, 10)
```

<!--HJS_pdyna_glob_mat_BindLandauSource-->

### BindLandauSource方法

#### 说明

将全局朗道材料库中特定的朗道材料号与颗粒中朗道材料号进行关联。

#### 格式定义

pdyna.BindLandauSource(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局Landau材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2及3的颗粒的Landau爆源模型序号设置为1。
pdyna.BindLandauSource(1, 2, 3)
```

<!--HJS_pdyna_glob_mat_SetAirMat-->

### SetAirMat方法

#### 说明

设置全局的空气绝热膨胀方程参数。

#### 格式定义

pdyna.SetAirMat(iNumber, fdensity, fP0, fGama)

#### 参数

*iNumber*（`int`）：空气参数的序号，从1开始。

*fdensity*（`float`）：空气的密度（单位：kg/m<sup>3</sup>）。

*fP0*（`float`）：空气的初始压力（单位：Pa）。

*fGama*（`float`）：绝热膨胀指数（一般取1.333）。

#### 备注

当MPM或PCMM的本构模型为"Air"时起作用。

#### 范例

```python
# 编号为1，空气密度为2kg/m3，初始气压1MPa，绝热指数1.333

pdyna.SetAirMat(1, 2.0, 1e6, 1.333 )
```

<!--HJS_pdyna_glob_mat_BindAirMat-->

### BindAirMat方法

#### 说明

将全局空气材料库中特定的材料号与颗粒的空气材料号进行关联。

#### 格式定义

pdyna.BindAirMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局空气材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2及3的颗粒的空气模型序号设置为1。
pdyna.BindAirMat(1, 2, 3)
```

<!--HJS_pdyna_glob_mat_SetJCMat-->

### SetJCMat方法

#### 说明

设置全局的JohnsonCook材料参数。

#### 格式定义

pdyna.SetJCMat(iNumber, fA, fB, fn, fC, fm, fTb, fTm, fHc, fChr, bIfChangeTemp)

#### 参数

*iNumber*（`int`）：JohnsonCook材料序号，从1开始。

*fA*（`float`）：JohnsonCook材料参数，屈服应力（单位：Pa）。

*fB*（`float`）：JohnsonCook材料参数，应变硬化系数（单位：Pa）。

*fn*（`float`）：JohnsonCook材料参数，应变硬化指数。

*fC*（`float`）：JohnsonCook材料参数，应变率相关系数。

*fm*（`float`）：JohnsonCook材料参数，温度相关系数。

*fTb*（`float`）：数值计算开始时材料所处的温度（大于等于室温，单位：K）。

*fTm*（`float`）：材料的融化温度（单位：K）。

*fHc*（`float`）：材料的热容（单位：J/kg/K）。

*fChr*（`float`）：功热转化率（0.0-1.0，1.0表示塑性功完全转化为热，材料温度将升高）。

*bIfChangeTemp*（`bool`）：是否在计算中根据热改变温度，如果为`True`，则塑性功导致温度升高，材料的强度将降低。

#### 备注

（1）  当MPM或PCMM模型为"JC"时起作用；

（2）  典型的JohnsonCook参数如表3.5所示。

<center>表3.5 典型的JohnsonCook材料参数</center>

| **材料名** | ***fA*** | ***fB*** | ***fn*** | ***fC*** | ***fm*** | ***fTm*** | ***fHc*** |
| ---------- | -------- | -------- | -------- | -------- | -------- | --------- | --------- |
| 铝         | 324e6    | 114e6    | 0.42     | 0.016    | 1.34     | 877       | 875       |
| 铜         | 107e6    | 213e6    | 0.26     | 0.024    | 1.09     | 1189      | 385       |
| 钨         | 1200e6   | 1030e6   | 0.019    | 0.034    | 0.4      | 1723      | 134       |

#### 范例

```python
# 设置全局的JohnsonCook参数
pdyna.SetJCMat(1, 324e6, 114e6, 0.42, 0.016, 1.34, 298, 877, 875, 1.0 , True)
```

<!--HJS_pdyna_glob_mat_BindJCMat-->

### BindJCMat方法

#### 说明

将全局的JohnsonCook材料号与颗粒进行关联。

#### 格式定义

pdyna.BindJCMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局JohnsonCook材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为1-10的颗粒的JohnsonCook材料设置为全局材料中的1号材料
pdyna.BindJCMat(1, 1, 10)
```

<!--HJS_pdyna_glob_mat_SetMGMat-->

### SetMGMat方法

#### 说明

设置全局的MieGrueisen材料。

#### 格式定义

pdyna.SetMGMat(iNumber, fdensity, fC, fLamuda, fGama, fa)

#### 参数

*iNumber*（`int`）：全局MieGrueisen材料序号，从1开始。

*fdensity*（`float`）：材料的初始密度（单位：kg/m<sup>3</sup>）。

*fC*（`float`）：材料的纵波波速（单位：m/s）。

*fLamuda*（`float`）：MieGrueisen模型无量纲参数。

*fGama*（`float`）：MieGrueisen模型无量纲参数。

*fa*（`float`）：MieGrueisen模型无量纲参数。

#### 备注

（1） 当MPM或PCMM模型为"JC"时起作用；

（2）  典型的MieGrueisen参数如表3.6所示。

<center>表3.6 典型的MieGrueisen材料参数</center>

| **材料名** | *fdensity* | *fC* | *fLamuda* | *fGama* | *fa* |
| ---------- | ---------- | ---- | --------- | ------- | ---- |
| 铝         | 2703       | 5350 | 1.34      | 1.97    | 1.5  |
| 铜         | 8930       | 3940 | 1.49      | 2.02    | 1.5  |
| 钨         | 19220      | 4020 | 1.24      | 1.67    | 1.3  |

#### 范例

```python
# 设置序号为1的全局的MieGrueisen参数
pdyna.SetMGMat(1, 2703, 5350, 1.34, 1.97, 1.5)
```

<!--HJS_pdyna_glob_mat_BindMGMat-->

### BindMGMat方法

#### 说明

将全局的MieGrueisen材料号与颗粒关联。

#### 格式定义

pdyna.BindMGMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局MieGrueisen材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2-10的颗粒的MieGrueisen材料设置为全局材料库中的5号材料。
pdyna.BindMGMat(5, 2, 10)
```

<!--HJS_pdyna_glob_mat_BindHJCMat-->

### BindHJCMat方法

#### 说明

将全局HJC材料库中特定的材料号与颗粒中HJC的材料号进行关联。

#### 格式定义

pdyna.BindHJCMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局HJC材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2及3的颗粒的HJC模型序号设置为1。
pdyna.BindHJCMat(1, 2, 3)
```

<!--HJS_pdyna_glob_mat_BindJH2Mat-->

### BindJH2Mat方法

#### 说明

将全局JH2材料库中特定的材料号与颗粒中JH2的材料号进行关联。

#### 格式定义

pdyna.BindJH2Mat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局JH2材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2及3的颗粒的JH2模型序号设置为1。
pdyna.BindJH2Mat(1, 2, 3)
```

<!--HJS_pdyna_glob_mat_BindTCKUSMat-->

### BindTCKUSMat方法

#### 说明

将全局TCKUS材料库中特定的材料号与颗粒中TCK模型或KUS模型的材料号进行关联。

#### 格式定义

pdyna.BindTCKUSMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局TCK或KUS材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

#### 范例

```python
# 将组号为2及3的颗粒单元的模型序号设置为1。
pdyna.BindTCKUSMat(1, 2, 3)
```

<!--HJS_pdyna_glob_mat_BindHJCKUSMat-->

### BindHJCKUSMat方法

#### 说明

将全局HJC/KUS材料库中特定的材料号与颗粒进行关联。

#### 格式定义

pdyna.BindHJCKUSMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局HJC/KUS材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2及3的颗粒的HJC/KUS模型序号设置为1。
pdyna.BindHJCKUSMat(1, 2, 3)
```
