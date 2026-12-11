<!--HJS_dyna_Set_Get_GlobalVal-->

##  全局量的设置及获取

全局量的设置及获取的接口函数如表2.1所示。

<center>表2.1全局量的设置及获取</center>

| 序号 | 函数名              | 说明                                         |
| ---- | ------------------- | -------------------------------------------- |
| 1    | Set                 | 设置全局变量                                 |
| 2    | GetValue            | 获取全局变量                                 |
| 3    | CreateTable         | 创建全局Table表格                            |
| 4    | CreateLocalCoordSys | 创建局部坐标系。                             |
| 5    | Clear               | 清除块体、颗粒等模块中的内存，重新开始计算。 |

工程人员常用：  Set、  GetValue、  Clear

<!--HJS_dyna_Set-->

### Set方法

#### 说明

设置全局参数数值。

#### 格式定义

dyna.Set(str)

#### 参数

*str*（`str`）：设置参数的表达式字符串。字符串由参数名及参数值两部分组成，参数值只能为整型（I）或浮点数（F），不同的参数名可能具有不同的参数个数及参数类型；同一参数名后面存在多个参数时，各参数的类型也可能不一样。参数名与参数值之间、不同参数值之间用空格分开。

不同的参数名及对应的参数取值见附表1中附1.1-附1.8。

#### 备注

（1）每执行一次命令，对应的全局参数便进行一次重置。

（2）附表1中附1.1-附1.8中的*str*中凡是带"Config_"前缀的，必须在创建或导入网格前进行设置，以便核心模块开辟相应内存。

#### 范例

```python
#打开固体力学计算开关
dyna.Set("Mechanic_Cal 1")
#设置全局坐标系下三个方向的加速度分量
dyna.Set("Gravity 0.0 -9.8 0.0")
```

<!--HJS_dyna_GetValue-->

### GetValue方法

#### 说明

获得全局量，返回值可赋给JavScript变量。

#### 格式定义

dyna.GetValue(strName, iflag)

#### 参数

*strName*（`str`）：获取变量的名称。

*iflag*（`int`）：获取变量的分量ID号。**必填参数**，即使目标变量为标量也必须传入（通常传`1`）。

#### 备注

可供获取的全局变量见附表1。

#### 范例

```python
#获取单元总数
TotalNo = dyna.GetValue("Total_Block_Num", 1)
#获取X方向的重力加速度
xacc = dyna.GetValue("Gravity", 1)
```

<!--HJS_dyna_CreateTable-->

### CreateTable方法

#### 说明

创建一个Table，内含Table数据。

#### 格式定义

dyna.CreateTable(IdNo, sTname, TotalCoordNo, mafCoord)

#### 参数

*IdNo*（`int`）：Table表格的序号，从1开始。

*sTname*（`str`）：Table的名字。

*TotalCoordNo*（`int`）：Table中坐标点个数。

*mafCoord*（`list[[float, float, float], ...]`，**必须为二维列表**，每个坐标点为一个三元组 `[x, y, z]`；**即使只有一个坐标点，也必须写成 `[[x, y, z]]`，不能写成一维列表 `[x, y, z]`**）：Table表格中的坐标，第一维个数为*TotalCoordNo*，第二维的个数为3。

#### 备注

圈闭多边形时，*mafCoord*中的坐标应按顺时针或逆时针排列。

#### 范例

```python
#创建一个包含3个节点坐标的Table表格，表格序号为1，表格名字为"feng1"
coord=[[1.0,0.0,0.0],[0.0,1.0,0.0],[0.0,0.0,1.0]]
dyna.CreateTable(1, "feng1", 3, coord)
```

<!--HJS_dyna_CreateLocalCoordSys-->

### CreateLocalCoordSys方法

#### 说明

创建局部坐标系，该局部坐标系为一个全局变量。

#### 格式定义

dyna.CreateLocalCoordSys(IdNo, OriginCoord, NormDir, TanDir1)

#### 参数

*IdNo*（`int`）：局部坐标系的ID序号，从1开始。

*OriginCoord*（`list[float, float, float]`，**必须为列表**，长度固定为3；**不能传单个数字**）：局部坐标系的原点坐标。

*NormDir*（`list[float, float, float]`，**必须为列表**，长度固定为3；**不能传单个数字**）：局部坐标系的法向单位向量。

*TanDir1*（`list[float, float, float]`，**必须为列表**，长度固定为3；**不能传单个数字**）：局部坐标系的第一个切向单位向量（第二个切向向量通过计算获得）。

#### 备注

#### 范例

```python
#创建原点
origin=[1.0,1.0,1.0]
#创建法向
coord=[0.0,0.0,1.0]
#创建第一个切向
Nomal=[0.0,1.0,0.0]
#创建局部坐标系，序号为1
dyna.CreateLocalCoordSys(1, origin, Nomal, coord)
```

<!--HJS_dyna_Clear-->

### Clear方法

#### 说明

清除块体、颗粒等模块中的数据，便于重新开始计算。

#### 格式定义

dyna.Clear()

#### 参数

#### 备注

在不新建工程的情况下再次求解，需要使用该接口函数清除内存中的数据。

#### 范例

```python
dyna.Clear()
```
