# 块体模块案例-基本案例库

> 模块分类库·正文（元数据 + 源脚本）。共 3 案，序号从 001 起。
> 分类表（浏览总表）见 ../Case-Library-Classification-Table/Block-Module-Basic-Case-Library-Classification-Table.md。

## 案例正文

### 001. BridgeQuake

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：桥梁结构 + 基岩 + 覆盖层（导入 patran 网格）
> - 载荷源/触发源/边界：正弦面力模拟地震剪切波 + 底部无反射边界
> - 做法要点：边界吸波（SetQuietBoundByCoord 底部无反射边界）+ ApplyDynaSinVarByCoord 施加正弦面力模拟地震荷载；无静力平衡阶段直接切入动力求解，仅将虚质量关闭、时间归零后设定动力时步
> - 关注结果：位移、速度、应力时程
> - 一句话定性：桥梁与地基体系在正弦地震面力激励下的动力响应，关注位移、速度与应力时程。

```python
#子文件夹名称：BridgeQuake （子文件夹下的js文件名称：BridgeQuake.js）
#<<BridgeQuake>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置不平衡率为1e-5
dyna.Set("UnBalance_Ratio 1e-5")

#设置三个方向的重力加速度值
dyna.Set("Gravity 0.0 0.0 0.0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

#设置云图输出间隔为5000
dyna.Set("Output_Interval 100")

#设置监测信息提取间隔为10时步
dyna.Set("Moniter_Iter 10")

#打开虚质量计算开关
dyna.Set("If_Virtural_Mass 1")

#设置虚质量计算时步
dyna.Set("Virtural_Step 0.6")

#导入ansys格式的网格
blkdyn.ImportGrid("patran", "bridge.out")

blkdyn.CrtBoundIFaceByCoord(-1e7, 1e7, -1e7, 1e7, -1e7, 1e7)
blkdyn.UpdateIFaceMesh()

#设置单元模型为线弹性模型
blkdyn.SetModel("linear")

#设置组号为1的单元材料，基岩
blkdyn.SetMat(2550, 1e10, 0.22, 1e7, 1e7, 55, 10, 1)

#设置组号为2的单元材料，覆盖层
blkdyn.SetMat(2000, 6e7, 0.25, 6e4, 3e4, 30, 10, 2)

blkdyn.SetIModel("linear")
blkdyn.SetIStrengthByElem()
blkdyn.SetIStiffByElem(10)

###################################以下为动力计算

#设置所有节点的局部阻尼0.0
blkdyn.SetLocalDamp(0.0)

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

#设置当前时间为0
dyna.Set("Time_Now 0")

#设置动力计算时步
dyna.Set("Time_Step 1e-5")

#模型底部施加无反射边界条件
blkdyn.SetQuietBoundByCoord(-2000, 2000, -20-0.001, -20+0.001, -2000, 2000)

#**************************************************施加地震应力
#指定三个方向的载荷系数
coeff1 = [0, 0, 1e5]

#x方向下限及上限
x = [-1000, 1000]

#y方向下限及上限
y = [-20-0.01, 20+0.01]

#z方向下限及上限
z = [-1000, 1000]

#剪切波-面力、载荷系数、衰减指数、振幅、周期、初相位、开始时间、结束时间
blkdyn.ApplyDynaSinVarByCoord("face_force", False, coeff1[0], coeff1[1], coeff1[2], 0, 1, 0.2, 0, 0, 20, x[0], x[1], y[0], y[1], z[0], z[1])

#**************************************************施加地震应力

#动态求解22s
dyna.Solve(30000)

#打印提示信息
print("Solution Finished")
```

### 002. RockBlast

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 钻孔装药爆破致损
> - 工程对象/场景：圆形岩体 + 内部装药组（gmsh 导入）
> - 载荷源/触发源/边界：JWL 状态方程炸药源 + 外边界圆柱形无反射边界
> - 做法要点：炸药起爆分三步——SetModel("JWL",2) 定义装药组本构 + SetJWLSource 定义 TNT 状态方程参数 + BindJWLSource 将炸药源绑定到组2（装药组与被炸岩体组1独立），配合 FracE 断裂能接触面模型；外边界 SetQuietBoundByCylinder 无反射边界吸波，瑞利阻尼辅助
> - 关注结果：应力波传播、裂纹扩展、爆致损伤区
> - 一句话定性：圆形岩体内部装药起爆，JWL 状态方程爆源驱动应力波传播，FracE 断裂能模型刻画界面开裂损伤。

```python
#子文件夹名称：RockBlast （子文件夹下的js文件名称：RockBlast.js）
#<<RockBlast>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置三个方向的重力加速度均为0
dyna.Set("Gravity 0.0 0.0 0.0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

#设置计算结果的输出间隔为100步
dyna.Set("Output_Interval 100")

#设置监测信息输出时步为10步
dyna.Set("Moniter_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")

#从当前文件夹导入Gmsh格式的网格
blkdyn.ImportGrid("gmsh", "circleblast.msh")

#对两侧单元均为组1的公共面进行切割，设置为接触面
blkdyn.CrtIFace(1, 1)

#对一侧单元是组1、另一侧单元是组2的公共面进行切割，设置为接触面
blkdyn.CrtIFace(1, 2)

#设置接触后，更新网格信息
blkdyn.UpdateIFaceMesh()

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear", 1)
#指定组2的单元本构为JWL爆源模型本构
blkdyn.SetModel("JWL", 2)
#指定组1-2的材料参数
blkdyn.SetMatByGroupRange(2500, 5e10, 0.25, 3e6, 1e6, 40.0, 10.0, 1, 2)
#设置全局的JWL炸药参数，为TNT，材料序号1
apos = [0.0, 0.0, 0.0]
blkdyn.SetJWLSource(1, 1630, 7e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.3, 21e9, 6930.0, apos, 0.0, 10.0)
#将1号JWL炸药参数的序号与组2的单元关联
blkdyn.BindJWLSource(1, 2, 2)

#将接触面模型设定为断裂能模型
blkdyn.SetIModel("FracE")
#指定所有接触面的基础材料参数
blkdyn.SetIMat(5e14, 5e14, 40.0, 10e6, 5e6)

#指定组1与组2交界面的材料参数，摩擦角、粘聚力及抗拉强度均为0.0
blkdyn.SetIMatByGroupInterface(5e14, 5e14, 0.0, 0.0, 0.0, 1, 2)
#指定组1与组2交界面上的断裂能，均为0
blkdyn.SetIFracEnergyByGroupInterface(0.0, 0.0, 1, 2)
#指定组1内部交界面的断裂能，拉伸断裂能100Pa.m，剪切断裂能1000Pa.m
blkdyn.SetIFracEnergyByGroupInterface(100, 1000, 1, 1)

#设置典型的测点
dyna.Monitor("block", "sxx", 0.1, 0, 0)
dyna.Monitor("block", "sxx", 0.2, 0, 0)
dyna.Monitor("block", "sxx", 0.3, 0, 0)
dyna.Monitor("block", "sxx", 0.4, 0, 0)

#将局部阻尼设置为0.0
blkdyn.SetLocalDamp(0.0)

#将刚度阻尼系数设置为5e-7，质量阻尼系数设置为0.0
blkdyn.SetRayleighDamp(5e-7, 0.0)

#设置全局计算时步
dyna.Set("Time_Step 5e-8")

#模型的外边界设定为无反射边界（粘性边界）
point1 = [0.0, 0.0, -1.0]
point2 = [0.0, 0.0, 1.0]
blkdyn.SetQuietBoundByCylinder(point1, point2, 0.495, 0.51)

#动力计算0.14ms
dyna.DynaCycle(1.4e-4)

#打印提示信息
print("Solution Finished")
```

### 003. WavePropagation

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：二维长条固体介质（GenBrick2D）
> - 载荷源/触发源/边界：动态正弦面力（左端）+ 右侧法向约束
> - 做法要点：边界吸波（瑞利阻尼配对）——左端施加半周期正弦面力模拟脉冲输入，全场设置瑞利阻尼（SetRayleighDamp）抑制高频振荡，DynaCycle 动力求解跟踪一维应力波传播与衰减
> - 关注结果：速度时程、应力波形、波传播验证
> - 一句话定性：二维长条固体介质左端施加正弦脉冲面力，考察一维应力波传播及瑞利阻尼下的衰减规律。

```python
#子文件夹名称：WavePropagation （子文件夹下的js文件名称：WavePropagation.js）
#<<WavePropagation>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置3个方向的重力加速度值(均为0)
dyna.Set("Gravity 0 0.0 0")

#关闭大变形计算开关
dyna.Set("Large_Displace 0")

#设置计算结果的输出间隔为500步
dyna.Set("Output_Interval 500")

#设置监测结果的输出时步为10步
dyna.Set("Moniter_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

#创建长20m，高0.6m的二维矩形单元
blkdyn.GenBrick2D(20.0, 0.6, 200, 4, 1)

#设置所有单元为线弹性模型
blkdyn.SetModel("linear")

#设置组1的材料参数，分别为密度，弹性模量，泊松比，粘聚力、抗拉强度、内摩擦角、剪胀角、组号
blkdyn.SetMatByGroup(2000, 1e10, 0.2, 3e6, 1e6, 30.0, 10.0, 1)

#X方向右侧法向约束
blkdyn.FixV("x", 0.0, "x", 19.99, 20.01)

#设置全部节点的局部阻尼为0.0
blkdyn.SetLocalDamp(0.0)

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")

#设所有单元的刚度阻尼为1e-5，质量阻尼为0
blkdyn.SetRayleighDamp(1e-5, 0.0)

#监测典型测点的x方向的速度
dyna.Monitor("block", "xvel", 5, 0.3, 0)
dyna.Monitor("block", "xvel", 10, 0.3, 0)
dyna.Monitor("block", "xvel", 15, 0.3, 0)

#监测典型测点的x方向的应力
dyna.Monitor("block", "sxx", 5, 0.3, 0)
dyna.Monitor("block", "sxx", 10, 0.3, 0)
dyna.Monitor("block", "sxx", 15, 0.3, 0)

#********************************************************************
#动态面力施加

#设定三个方向载荷系数
coeff = [1, 0, 0]
#x方向下限及上限
x = [-0.001, 0.001]
#y方向下限及上限
y = [-10.0, 10.0]
#z方向下限及上限
z = [-10.0, 10.0]
#设定动态正弦面力边界（半个周期，幅值1MPa、周期5ms）
blkdyn.ApplyDynaSinVarByCoord("face_force", False, coeff[0], coeff[1], coeff[2], 0.0, 1e6, 0.005, 0, 0, 0.0025, x[0], x[1], y[0], y[1], z[0], z[1])

#********************************************************************

#设置计算时步
dyna.Set("Time_Step 5e-7")

#动力计算0.03秒
dyna.DynaCycle(0.03)
```

