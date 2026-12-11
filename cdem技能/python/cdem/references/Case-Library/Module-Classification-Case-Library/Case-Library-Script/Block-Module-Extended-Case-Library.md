# 块体模块案例-扩展案例库

> 模块分类库·正文（元数据 + 源脚本）。共 34 案，序号从 001 起。
> 分类表（浏览总表）见 ../Case-Library-Classification-Table/Block-Module-Extended-Case-Library-Classification-Table.md。

## 案例正文

### 001. FEP模型-钨球冲击铝板

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.2 弹体侵彻打靶
> - 工程对象/场景：钨球冲击铝板靶体
> - 载荷源/触发源/边界：钨球初速度1000m/s，自动接触，单元溶蚀
> - 做法要点：侵彻三项配置(Elem_Kill_Option单元溶蚀 + If_Auto_Create_Contact自动接触 + If_Virtural_Mass=0关虚质量)，FEP流体弹塑性本构配合JC/MG状态方程
> - 关注结果：侵彻变形、溶蚀破坏、靶体响应
> - 一句话定性：钨球高速撞击铝板，FEP+JC+MG 本构描述流体弹塑性侵彻破坏，考察贯穿与靶体损伤。

```python
#子文件夹名称：FEP模型-钨球冲击铝板 （子文件夹下的js文件名称：BallImpact.js）
#<<FEP模型-钨球冲击铝板>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

dyna.Set("Large_Displace 1")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Contact_Detect_Tol 0.0")

dyna.Set("Output_Interval 500")

#设置单元溶蚀，溶蚀提应变为1，溶蚀剪应变为1，开启溶蚀的组号为1
dyna.Set("Elem_Kill_Option 1 0.6 0.6 1 1")

#开启自动创建接触开关
dyna.Set("If_Auto_Create_Contact 1 1")

#导入 gid格式的网格文件
blkdyn.ImportGrid("gid","BallImpactTarget.msh")

#设置模型为流体弹塑性模型
blkdyn.SetModel("FEP")

#设置铝基础参数，仅密度、弹模、泊松比起作用。
blkdyn.SetMat(2703, 3e9,0.25, 3e6, 1e6, 35, 15, 1)

#设置钨基础参数，仅密度、弹模、泊松比起作用。
blkdyn.SetMat(15630, 344.7e9,0.28, 3e6, 1e6, 35, 15, 2)

#铝板，JC参数
blkdyn.SetJCMat(1, 324e6, 114e6, 0.42, 0.016, 1.34, 298, 877, 875, 1.0 , True)
blkdyn.BindJCMat(1, 1, 1)

#钨球，JC参数
blkdyn.SetJCMat(2, 1200e6, 1030e6, 0.019, 0.034, 0.4, 298, 1723, 134, 1.0 , True)
blkdyn.BindJCMat(2, 2, 2)

#铝板，MG参数
blkdyn.SetMGMat(1, 2703, 5350, 1.34, 1.97, 1.5)
blkdyn.BindMGMat(1, 1, 1)

#钨球，MG参数
blkdyn.SetMGMat(2, 19220, 4020, 1.24, 1.67, 1.3)
blkdyn.BindMGMat(2, 2, 2)

blkdyn.SetLocalDamp(0.01)

#对铝板施加为位移约束
blkdyn.FixV("xy", 0.0, "y", -0.001, 0.001)
blkdyn.FixV("xy", 0, "y", 0.0999, 0.11)

#对钨球施加初速度
#定义三个方向基础值
values = [1000.0,0.0, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将组号1到3范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", values[0], values[1], values[2], gradient, 2, 2)

#自动计算时步
dyna.TimeStepCorrect(0.05)

dyna.DynaCycle(2e-5)
```

### 002. JH2模型-弹头冲击岩石模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.2 弹体侵彻打靶
> - 工程对象/场景：弹头冲击岩石靶体
> - 载荷源/触发源/边界：弹头初速度(-200 y方向)，自动接触面(CrtBoundIFaceByGroup+CrtIFaceByCylinder)，单元溶蚀
> - 做法要点：侵彻三项配置(Elem_Kill_Option溶蚀+If_Renew_Contact接触更新+If_Virtural_Mass=0关虚质量)，JH2本构描述岩石破坏，接触面brittleMC
> - 关注结果：岩石裂化、侵彻破坏、接触响应
> - 一句话定性：弹头高速冲击岩石靶体，JH2 本构刻画岩石侵彻破坏与裂化过程。

```python
#子文件夹名称：JH2模型-弹头冲击岩石模拟 （子文件夹下的js文件名称：弹头冲击岩石模拟.js）
#<<JH2模型-弹头冲击岩石模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
imeshing = imeshing()

dyna.Clear()

dyna.Set("Gravity 0 0 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Contact_Detect_Tol 1e-4")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Output_Interval 200")
dyna.Set("Elem_Kill_Option 1 0.5 0.5 2 2")

blkdyn.ImportGrid("gid", "impact.msh")

blkdyn.CrtBoundIFaceByGroup(1)
blkdyn.CrtIFaceByCylinder(0,-1, 0, 0, 0.205, 0, 0, 0.3)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("JH2")
blkdyn.SetMat(2500,8e10,0.3,20e6,20e6,45,10,2)
JH2Mat = [8e10, 0.3, -1.5e11, 2.0e11, 5e9, 1e10, 1.01, 0.83, 0.68, 0.76, 0.005, 3.5e7, 0.01, 0.9, 1.0, 7.0 , 1.0]
blkdyn.SetJH2Mat(1, JH2Mat)
blkdyn.BindJH2Mat(1, 2, 2)

blkdyn.SetModel("linear", 1)
blkdyn.SetMat(7800,2.1e11,0.3,8e8,8e8,0,0,1)

blkdyn.SetIModel("brittleMC")
blkdyn.SetIStrengthByElem()
blkdyn.SetIStiffByElem(1.0)

#定义三个方向基础值
values = [0.0,-200, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将组号1到3范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", values, gradient, 1, 1)

blkdyn.FixV("x", 0, "x", -0.001, 0.001)
blkdyn.FixV("z", 0, "z", -0.001, 0.001)

blkdyn.SetLocalDamp(0.01)

dyna.TimeStepCorrect(0.5)

dyna.Solve(10000)
```

### 003. TCK及KUS模型模拟柱状药包起爆

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：柱状药包，岩体网格(Gmsh导入)
> - 载荷源/触发源/边界：Landau爆源，动力时步瑞利阻尼
> - 做法要点：炸药起爆分三步(Landau状态方程本构→SetLandauSource绑定装药组2→BindLandauSource时序，起爆时刻0.0)，TCK/KUS材料损伤本构承载岩体响应
> - 关注结果：sxx应力多点监测，爆破应力波传播，岩体损伤响应
> - 一句话定性：柱状药包起爆，朗道爆源驱动岩体应力波传播，TCK/KUS 损伤模型刻画破坏。

```python
#子文件夹名称：TCK及KUS模型模拟柱状药包起爆 （子文件夹下的js文件名称：TCK模型及KUS模型柱状炸药爆破.js）
#<<TCK及KUS模型模拟柱状药包起爆>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

dyna.Set("Mechanic_Cal 1")

dyna.Set("UnBalance_Ratio 1e-5")

dyna.Set("Gravity 0.0 0.0 0.0")

dyna.Set("Large_Displace 1")

dyna.Set("Output_Interval 100")

dyna.Set("GiD_Out 0")

dyna.Set("Msr_Out 0")

dyna.Set("Moniter_Iter 10")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Virtural_Step 0.6")

dyna.Set("If_Cal_Rayleigh 1")

blkdyn.ImportGrid("gmsh", "boreblast.msh")

#材料模型为TCK模型
blkdyn.SetModel("TCK", 1)

#材料模型为KUS模型
#blkdyn.SetModel("KUS", 1)

blkdyn.SetMat(2500, 8e10, 0.3, 3.7e7, 1e7, 35.0, 15.0, 1)

blkdyn.SetTCKUSMat(1,  2e5, 100.0, 2.3e25, 5.0, 1.0)
blkdyn.BindTCKUSMat(1,1,1)

blkdyn.SetModel("Landau", 2)
blkdyn.SetMat(1150, 8e10, 0.3, 3.7e7, 1e7, 35.0, 15.0, 2)
apos = [[10.0, 10.0, 0.0]]
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 10)
blkdyn.BindLandauSource(1, 2, 2)

dyna.Monitor("block", "sxx", 11, 10, 0)
dyna.Monitor("block", "sxx", 13, 10, 0)
dyna.Monitor("block", "sxx", 16, 10, 0)

blkdyn.SetLocalDamp(0.0)
blkdyn.SetRayleighDamp(1e-6, 0.0)

dyna.Set("Time_Step 2e-6")

dyna.DynaCycle(4e-3)

print("Solution Finished")
```

### 004. Young模型柱状药包起爆

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：柱状药包，Young模型岩体
> - 载荷源/触发源/边界：Landau爆源，Block_Soften_Value(Young模型Alpha/Beta软化参数)
> - 做法要点：炸药起爆分三步(Landau本构→SetLandauSource绑定装药组2→起爆时序0.0)，Young软化模型承载岩体损伤演化
> - 关注结果：sxx应力监测，起爆响应，材料破坏演化
> - 一句话定性：柱状药包起爆，朗道爆源驱动岩体应力波传播，Young 软化模型刻画岩体损伤演化。

```python
#子文件夹名称：Young模型柱状药包起爆 （子文件夹下的js文件名称：Young模型柱状炸药爆破.js）
#<<Young模型柱状药包起爆>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

dyna.Set("Mechanic_Cal 1")

dyna.Set("UnBalance_Ratio 1e-5")

dyna.Set("Gravity 0.0 0.0 0.0")

dyna.Set("Large_Displace 1")

dyna.Set("Output_Interval 100")

dyna.Set("GiD_Out 0")

dyna.Set("Msr_Out 0")

dyna.Set("Moniter_Iter 10")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Virtural_Step 0.6")

#设置Young模型的Alpha值及Beta值
dyna.Set("Block_Soften_Value 3.15e6 2")

dyna.Set("If_Cal_Rayleigh 1")

blkdyn.ImportGrid("gmsh", "boreblast.msh")

#材料模型为Young模型
blkdyn.SetModel("Young", 1)
blkdyn.SetMat(2500, 8e10, 0.3, 3.7e7, 1e7, 35.0, 15.0, 1)

blkdyn.SetModel("Landau", 2)
blkdyn.SetMat(1150, 8e10, 0.3, 3.7e7, 1e7, 35.0, 15.0, 2)
apos = [[10.0, 10.0, 0.0]]
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 10)
blkdyn.BindLandauSource(1, 2, 2)

dyna.Monitor("block", "sxx", 11, 10, 0)
dyna.Monitor("block", "sxx", 13, 10, 0)
dyna.Monitor("block", "sxx", 16, 10, 0)

blkdyn.SetLocalDamp(0.0)
blkdyn.SetRayleighDamp(1e-6, 0.0)

dyna.Set("Time_Step 2e-6")

dyna.DynaCycle(4e-3)

print("Solution Finished")
```

### 005. 三维自由场

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：三维方体地层（flac3d网格导入）
> - 载荷源/触发源/边界：无反射边界(SetQuietBoundByCoord)，水平正弦面力激励
> - 做法要点：边界吸波(SetFreeFieldBound自由场边界+SetFreeFieldBound3DColumn+SetQuietBoundByCoord无反射边界配合瑞利阻尼)，纯边界法验证无正式静力平衡阶段
> - 关注结果：sxx应力多点监测，边界条件验证，波动传播响应
> - 一句话定性：三维地层模型验证自由场与无反射边界组合下水平地震波的无失真传播。

```python
#子文件夹名称：三维自由场 （子文件夹下的js文件名称：FreeField3D.js）
#<<三维自由场>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

dyna.Set("Mechanic_Cal 1")

dyna.Set("UnBalance_Ratio 1e-5")

dyna.Set("Gravity 0.0 0.0 0.0")

dyna.Set("Large_Displace 0")

dyna.Set("Output_Interval 100")

dyna.Set("GiD_Out 0")

dyna.Set("Msr_Out 0")

dyna.Set("Moniter_Iter 10")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Virtural_Step 0.6")

dyna.Set("If_Cal_Rayleigh 1")

blkdyn.ImportGrid("flac3d", "cubic.flac3d")

blkdyn.SetMatByGroupRange(2500, 3e10, 0.25, 3e6, 1e6, 40.0, 10.0, 1, 2)
blkdyn.SetModel("linear", 1)

blkdyn.SetLocalDamp(0.0)
blkdyn.SetRayleighDamp(5e-7, 0.0)

fValue1 = [-0.01,  0.01]
fValue2 = [ 9.99, 10.01]

blkdyn.SetFreeFieldBound("x",-0.01,0.01)
blkdyn.SetFreeFieldBound("x", 9.99, 10.01)
blkdyn.SetFreeFieldBound("z", -0.01, 0.01)
blkdyn.SetFreeFieldBound("z", 9.99, 10.01)
blkdyn.SetFreeFieldBound3DColumn()

dyna.Monitor("block", "sxx", 0.1, 0, 0)
dyna.Monitor("block", "sxx", 0.2, 0, 0)
dyna.Monitor("block", "sxx", 0.3, 0, 0)
dyna.Monitor("block", "sxx", 0.4, 0, 0)

dyna.Set("Time_Step 1e-5")

coeff = [1.0, 0.0, 0.0]
range1 = [-2000.0,2000.0]
range2 = [-0.01,0.01]
blkdyn.SetQuietBoundByCoord(-2000,2000,-0.01,0.01,-2000,2000)
blkdyn.ApplyDynaSinVarByCoord("face_force", False, coeff[0], coeff[1], coeff[2], 0.0, 1e6, 0.01, 0.0, 0.0, 1.0, range1[0], range1[1], range2[0], range2[1], range1[0], range1[1])

dyna.DynaCycle(0.1)

print("Solution Finished")
```

### 006. 三维露天矿爆破对边坡稳定性的影响

> - 主/辅模块：blkdyn/bar
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：露天矿边坡，5个炮孔(bar杆件建模)，岩体网格(gid导入)
> - 载荷源/触发源/边界：多炮孔Landau爆源(延时起爆0/25/50/75/100ms)，重力，无反射边界
> - 做法要点：炸药起爆分三步(Landau本构→SetLandauSource绑定杆件炮孔→bar.BindLandauSource延时起爆序列) + 两阶段之间重置状态(静力平衡Solve→InitConditionByCoord清零位移→动力DynaCycle) + 边界吸波(SetQuietBoundByCoord无反射边界配合瑞利阻尼)
> - 关注结果：yvel速度监测，gv_block_broken_ratio/gv_block_crack_ratio破坏/裂纹比例
> - 一句话定性：露天矿边坡内多炮孔延时起爆，朗道爆源驱动爆破扰动，评估对边坡稳定性的影响。

```python
#子文件夹名称：三维露天矿爆破对边坡稳定性的影响 （子文件夹下的js文件名称：3DSlopePileBlast.js）
#<<三维露天矿爆破对边坡稳定性的影响>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, Bar
dyna = Dyna()
blkdyn = BlkDyn()
bar = Bar()

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置三个方向的重力加速度均为0
dyna.Set("Gravity 0.0 -9.8 0.0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

#设置计算结果的输出间隔为100步
dyna.Set("Output_Interval 500")

#设置监测信息输出时步为10步
dyna.Set("Moniter_Iter 10")

dyna.Set("If_Cal_Bar 0")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 1")

#从当前文件夹导入Gmsh格式的网格
blkdyn.ImportGrid("gid", "SlopeBlast.msh")

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear", 1)

#指定组1-2的材料参数
blkdyn.SetMat(2500, 5e10, 0.25, 15e6, 10e6, 40.0, 10.0)

#固定模型四周及底部的法向速度
blkdyn.FixV("x",0.0,"x", -0.001,0.001)
blkdyn.FixV("x",0.0,"x", 79.99,80.01)

blkdyn.FixV("z",0.0,"z", -0.001,0.001)
blkdyn.FixV("z",0.0,"z", 39.99,40.01)

blkdyn.FixV("y",0.0,"y", -21, -19.99)

#创建第1个炮孔
fArrayCoord1 = [17, 5, 10.0]
fArrayCoord2 = [17, -3, 10.0]
bar.CreateByCoord("BlastHole1", fArrayCoord1, fArrayCoord2, 10)

#创建第2个炮孔
fArrayCoord1 = [17, 5, 15.0]
fArrayCoord2 = [17, -3, 15.0]
bar.CreateByCoord("BlastHole1", fArrayCoord1, fArrayCoord2, 10)

#创建第3个炮孔
fArrayCoord1 = [17, 5, 20.0]
fArrayCoord2 = [17, -3, 20.0]
bar.CreateByCoord("BlastHole1", fArrayCoord1, fArrayCoord2, 10)

#创建第4个炮孔
fArrayCoord1 = [17, 5, 25.0]
fArrayCoord2 = [17, -3, 25.0]
bar.CreateByCoord("BlastHole1", fArrayCoord1, fArrayCoord2, 10)

#创建第5个炮孔
fArrayCoord1 = [17, 5, 30.0]
fArrayCoord2 = [17, -3, 30.0]
bar.CreateByCoord("BlastHole1", fArrayCoord1, fArrayCoord2, 10)

BarProp1 = [0.25, 7800.0, 1e10, 0.25, 235e6, 235e6, 1e6, 35, 1e9, 0.8, 0.0]

#指定自由段的锚索材料
bar.SetPropByID(BarProp1, [1, 10], [1, 15])

dyna.Solve()

blkdyn.SetModel("MC", 1)

dyna.Solve()

dyna.Save("initial.sav")

blkdyn.FreeV("x","x", -0.001,0.001)
blkdyn.FreeV("x","x", 79.99,80.01)

blkdyn.FreeV("z","z", -0.001,0.001)
blkdyn.FreeV("z","z", 39.99,40.01)

blkdyn.FreeV("y","y", -21, -19.99)

#模型的外边界设定为无反射边界（粘性边界）
blkdyn.SetQuietBoundByCoord(-0.001,0.001,-100,100,-100,100)
blkdyn.SetQuietBoundByCoord(79.99,80.01,-100,100,-100,100)

blkdyn.SetQuietBoundByCoord(-100,100,-100,100, -0.001,0.001)
blkdyn.SetQuietBoundByCoord(-100,100,-100,100, 39.99,40.01)

blkdyn.SetQuietBoundByCoord(-100,100,-21, -19.99,-100,100)

apos = [[17, -3, 10.0]]
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 15e-3)

apos = [[17, -3, 15.0]]
blkdyn.SetLandauSource(2, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 25e-3, 15e-3)

apos = [[17, -3, 20.0]]
blkdyn.SetLandauSource(3, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 50e-3, 15e-3)

apos = [[17, -3, 25.0]]
blkdyn.SetLandauSource(4, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 75e-3, 15e-3)

apos = [[17, -3, 30.0]]
blkdyn.SetLandauSource(5, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 100e-3, 15e-3)

bar.BindLandauSource(1, 1, 1)
bar.BindLandauSource(2, 2, 2)
bar.BindLandauSource(3, 3, 3)
bar.BindLandauSource(4, 4, 4)
bar.BindLandauSource(5, 5, 5)

dyna.Monitor("block","yvel", 32,12,0)

dyna.Monitor("block","yvel", 34,24,0)

dyna.Monitor("block","yvel", 46,36,0)

dyna.Monitor("block","yvel", 58,48,0)

dyna.Monitor("gvalue","gv_block_broken_ratio")
dyna.Monitor("gvalue","gv_block_crack_ratio")

#将局部阻尼设置为0.0
blkdyn.SetLocalDamp(0.00)

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")

#将刚度阻尼系数设置为5e-6，质量阻尼系数设置为20.0
blkdyn.SetRayleighDamp(5e-6, 20.0)

BaseValue = [0,0,0]
Grad      = [0, 0, 0, 0, 0, 0, 0, 0, 0]

#对模型所有单元初始化地应力
blkdyn.InitConditionByCoord("displace", BaseValue, Grad,  -1e3,1e3, -1e3,1e3, -1e3,1e3)

#设置全局计算时步
dyna.Set("If_Virtural_Mass 0")

dyna.Set("Time_Step 1e-5")
dyna.Set("Time_Now 0.0")

dyna.Set("If_Cal_Bar 1")

#动力计算1ms
dyna.DynaCycle(0.2)

#打印提示信息
print("Solution Finished")
```

### 007. 三维露天矿爆破开采-21个炮孔起爆

> - 主/辅模块：blkdyn/bar,rdface
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：露天矿台阶，21个炮孔(bar建模)，3个刚性面边界(rdface)
> - 载荷源/触发源/边界：21组Landau爆源按精细延时序列起爆(0~0.382s)，重力，无反射边界，刚性面约束
> - 做法要点：炸药起爆分三步(21组Landau本构→SetLandauSource绑定各炮孔杆件→bar.BindLandauSource逐一延时起爆) + 两阶段之间重置状态(Elastic/Plastic两次Solve并存档→InitConditionByCoord清零位移→动力DynaCycle) + 边界吸波(五面无反射边界)
> - 关注结果：magvel速度，average_normal_stress应力，gv_spring_broken_ratio/gv_spring_crack_ratio/gv_block_broken_ratio破坏指标
> - 一句话定性：露天矿台阶21个炮孔精细延时序列起爆，朗道爆源驱动大规模爆破开采过程模拟。

```python
#子文件夹名称：三维露天矿爆破开采-21个炮孔起爆 （子文件夹下的js文件名称：SlopeBlast.js）
#<<三维露天矿爆破开采-21个炮孔起爆>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, Bar, RdFace
dyna = Dyna()
blkdyn = BlkDyn()
bar = Bar()
rdface = RdFace()

dyna.Set("Mechanic_Cal 1")

dyna.Set("UnBalance_Ratio 1e-2")

dyna.Set("Gravity 0.0 -9.8 0.0")

dyna.Set("Large_Displace 1")

dyna.Set("If_Renew_Contact 1")

dyna.Set("If_Cal_EE_Contact 1")

dyna.Set("Output_Interval 5000")

dyna.Set("Moniter_Iter 100")

dyna.Set("Contact_Detect_Tol 5.0e-3")

dyna.Set("Renew_Interval 100")

dyna.Set("If_Virtural_Mass 1")

dyna.Set("Virtural_Step 0.5")

dyna.Set("If_Cal_Bar 0")

###########创建刚性面#####################################

fCoord = [[-40, 8, 0], [-40, 8, 69], [-0.2, 8, 69], [-0.2, 8, 0]]
rdface.Create(2, 1, 4, fCoord)

fCoord = [[43, 8, -0.2], [43, 8, -40], [-40, 8, -40], [-40, 8, -0.2]]
rdface.Create(2, 1, 4, fCoord)

fCoord = [[-40, 8, 69.2], [-40, 8, 109], [43, 8, 109], [43, 8, 69.2]]
rdface.Create(2, 1, 4, fCoord)

###########导入模型#####################################

blkdyn.ImportGrid("ansys", "Model.dat")

blkdyn.CrtIFace(1, 1)
blkdyn.CrtIFace(-1, -1)

blkdyn.CrtBoundIFaceByCoord(0.001, 42.99, 7.999, 10000, 0.001, 68.999)

blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")

blkdyn.SetMat(3200, 6.0e10, 0.25, 36e6, 12e6, 40, 10)

blkdyn.SetIModel("linear")

blkdyn.SetIStrengthByElem()
blkdyn.SetIStiffByElem(1)

blkdyn.SetLocalDamp(0.8)

blkdyn.FixVByCoord("y", 0.0, -1e4, 1e4, -0.001, 0.001, -1e4, 1e4)
blkdyn.FixVByCoord("x", 0.0, -0.001, 0.001, -1e4, 1e4, -1e4, 1e4)
blkdyn.FixVByCoord("x", 0.0, 42.9, 43.1, -1e4, 1e4, -1e4, 1e4)
blkdyn.FixVByCoord("z", 0.0, -1e4, 1e4, -1e4, 1e4, -0.01, 0.01)
blkdyn.FixVByCoord("z", 0.0, -1e4, 1e4, -1e4, 1e4, 68.9, 71)

###########创建杆件#####################################

bar.CreateByCoord("BlastHole1", 14.5, 5, 15, 14.5, 13.5, 15, 30)
bar.CreateByCoord("BlastHole1", 14.5, 5, 21.5, 14.5, 13.5, 21.5, 30)
bar.CreateByCoord("BlastHole1", 14.5, 5, 28, 14.5, 13.5, 28, 30)
bar.CreateByCoord("BlastHole1", 14.5, 5, 34.5, 14.5, 13.5, 34.5, 30)
bar.CreateByCoord("BlastHole1", 14.5, 5, 41, 14.5, 13.5, 41, 30)
bar.CreateByCoord("BlastHole1", 14.5, 5, 47.5, 14.5, 13.5, 47.5, 30)
bar.CreateByCoord("BlastHole1", 14.5, 5, 54, 14.5, 13.5, 54, 30)

bar.CreateByCoord("BlastHole1", 21, 5, 15, 21, 13.5, 15, 30)
bar.CreateByCoord("BlastHole1", 21, 5, 21.5, 21, 13.5, 21.5, 30)
bar.CreateByCoord("BlastHole1", 21, 5, 28, 21, 13.5, 28, 30)
bar.CreateByCoord("BlastHole1", 21, 5, 34.5, 21, 13.5, 34.5, 30)
bar.CreateByCoord("BlastHole1", 21, 5, 41, 21, 13.5, 41, 30)
bar.CreateByCoord("BlastHole1", 21, 5, 47.5, 21, 13.5, 47.5, 30)
bar.CreateByCoord("BlastHole1", 21, 5, 54, 21, 13.5, 54, 30)

bar.CreateByCoord("BlastHole1", 27.5, 5, 15, 27.5, 13.5, 15, 30)
bar.CreateByCoord("BlastHole1", 27.5, 5, 21.5, 27.5, 13.5, 21.5, 30)
bar.CreateByCoord("BlastHole1", 27.5, 5, 28, 27.5, 13.5, 28, 30)
bar.CreateByCoord("BlastHole1", 27.5, 5, 34.5, 27.5, 13.5, 34.5, 30)
bar.CreateByCoord("BlastHole1", 27.5, 5, 41, 27.5, 13.5, 41, 30)
bar.CreateByCoord("BlastHole1", 27.5, 5, 47.5, 27.5, 13.5, 47.5, 30)

bar.CreateByCoord("BlastHole1", 27.5, 5, 54, 27.5, 13.5, 54, 30)

value1 = [0.25, 1150, 1.0e10, 0.3, 235e1, 235e1, 3e6, 35, 1e9, 0.8, 0]
bar.SetPropByID(value1, 1, 20000, 1, 150)

apos = [[14.5, 5, 15]]
blkdyn.SetLandauSource(1, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0, 1.5e-2)

apos = [[14.5, 5, 21.5]]
blkdyn.SetLandauSource(2, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 4.2e-2, 1.5e-2)

apos = [[14.5, 5, 28]]
blkdyn.SetLandauSource(3, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.084, 1.5e-2)

apos = [[14.5, 5, 34.5]]
blkdyn.SetLandauSource(4, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 1.26e-1, 1.5e-2)

apos = [[14.5, 5, 41]]
blkdyn.SetLandauSource(5, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.168, 1.5e-2)

apos = [[14.5, 5, 47.5]]
blkdyn.SetLandauSource(6, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.21, 1.5e-2)

apos = [[14.5, 5, 54]]
blkdyn.SetLandauSource(7, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.252, 1.5e-2)

apos = [[21, 5, 15]]
blkdyn.SetLandauSource(8, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 6.5e-2, 1.5e-2)

apos = [[21, 5, 21.5]]
blkdyn.SetLandauSource(9, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.107, 1.5e-2)

apos = [[21, 5, 28]]
blkdyn.SetLandauSource(10, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.149, 1.5e-2)

apos = [[21, 5, 34.5]]
blkdyn.SetLandauSource(11, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.191, 1.5e-2)

apos = [[21, 5, 41]]
blkdyn.SetLandauSource(12, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.233, 1.5e-2)

apos = [[21, 5, 47.5]]
blkdyn.SetLandauSource(13, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.275, 1.5e-2)

apos = [[21, 5, 54]]
blkdyn.SetLandauSource(14, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.317, 1.5e-2)

apos = [[27.5, 5, 15]]
blkdyn.SetLandauSource(15, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.13, 1.5e-2)

apos = [[27.5, 5, 21.5]]
blkdyn.SetLandauSource(16, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.172, 1.5e-2)

apos = [[27.5, 5, 28]]
blkdyn.SetLandauSource(17, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.214, 1.5e-2)

apos = [[27.5, 5, 34.5]]
blkdyn.SetLandauSource(18, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.256, 1.5e-2)

apos = [[27.5, 5, 41]]
blkdyn.SetLandauSource(19, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.298, 1.5e-2)

apos = [[27.5, 5, 47.5]]
blkdyn.SetLandauSource(20, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.340, 1.5e-2)

apos = [[27.5, 5, 54]]
blkdyn.SetLandauSource(21, 1150, 5600, 3.4e6, 3, 1.3333, 2.95e10, apos, 0.382, 1.5e-2)

for i in range(1, 22):
    bar.BindLandauSource(i, i, i)

dyna.Monitor("block", "magvel", 7.8, 30, 0)
dyna.Monitor("block", "magvel", 83, 42, 0)

dyna.Monitor("block", "average_normal_stress", 11.69, 17.09, 0)
dyna.Monitor("block", "average_normal_stress", 81.3, 20.3, 0)

dyna.Monitor("gvalue", "gv_spring_broken_ratio")
dyna.Monitor("gvalue", "gv_spring_crack_ratio")
dyna.Monitor("gvalue", "gv_block_broken_ratio")

###########静态计算#####################################

dyna.Solve()

dyna.Save("Elastic.sav")

blkdyn.SetModel("MC")

blkdyn.SetIModel("brittleMC")

dyna.Solve()

dyna.Save("Plastic.sav")

blkdyn.FreeVByCoord("y", -1e4, 1e4, -0.001, 0.001, -1e4, 1e4)
blkdyn.FreeVByCoord("x", -0.001, 0.001, -1e4, 1e4, -1e4, 1e4)
blkdyn.FreeVByCoord("x", 42.9, 43.1, -1e4, 1e4, -1e4, 1e4)
blkdyn.FreeVByCoord("z", -1e4, 1e4, -1e4, 1e4, -0.001, 0.001)
blkdyn.FreeVByCoord("z", -1e4, 1e4, -1e4, 1e4, 68.9, 71)

blkdyn.SetQuietBoundByCoord(-1e4, 1e4, -0.001, 0.001, -1e4, 1e4)
blkdyn.SetQuietBoundByCoord(-0.001, 0.001, -1e4, 1e4, -1e4, 1e4)
blkdyn.SetQuietBoundByCoord(42.9, 43.1, -1e4, 1e4, -1e4, 1e4)
blkdyn.SetQuietBoundByCoord(-1e4, 1e4, -1e4, 1e4, -0.001, 0.001)
blkdyn.SetQuietBoundByCoord(-1e4, 1e4, -1e4, 1e4, 68.9, 71)

value1 = [0.0, 0.0, 0.0]
gradient1 = [0, 0, 0, 0, 0, 0, 0, 0, 0]
blkdyn.InitConditionByCoord("displace", value1, gradient1, -10000, 10000, -10000, 10000, -10000, 10000)

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Time_Now 0")

blkdyn.SetLocalDamp(0.01)

dyna.Set("Time_Step 1e-6")

dyna.Set("If_Cal_Bar 1")

bar.SetModelByID("linear", 1, 21)

dyna.DynaCycle(10)
```

### 008. 二维边坡与杆件爆源模型

> - 主/辅模块：blkdyn/bar
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：二维边坡，2个杆件炮孔(bar)
> - 载荷源/触发源/边界：2组Landau爆源延时起爆(0/25ms)，重力，无反射边界
> - 做法要点：炸药起爆分三步(Landau本构→SetLandauSource绑定炮孔杆件→bar.BindLandauSource延时起爆) + 两阶段之间重置状态(静力平衡→清零位移→动力) + 边界吸波(无反射边界配合瑞利阻尼)
> - 关注结果：gv_block_broken_ratio/gv_block_crack_ratio破坏度/裂纹比例
> - 一句话定性：二维边坡内双炮孔延时起爆，朗道爆源驱动边坡爆破破坏度与裂纹扩展的简化模拟。

```python
#子文件夹名称：二维边坡与杆件爆源模型 （子文件夹下的js文件名称：SlopePileBlast.js）
#<<二维边坡与杆件爆源模型>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, Bar
dyna = Dyna()
blkdyn = BlkDyn()
bar = Bar()

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置三个方向的重力加速度均为0
dyna.Set("Gravity 0.0 -9.8 0.0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

#打开接触更新计算开关
dyna.Set("If_Renew_Contact 1")

#设置计算结果的输出间隔为100步
dyna.Set("Output_Interval 500")

#设置监测信息输出时步为10步
dyna.Set("Moniter_Iter 10")

dyna.Set("If_Cal_Bar 0")

#打开杆件输入开关
dyna.Set("Bar_Out 1")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 1")

#从当前文件夹导入Gmsh格式的网格
blkdyn.ImportGrid("gid", "2dslope.msh")

#所有单元边界创建接触面
blkdyn.CrtIFace()

#接触面生成后，更新网格
blkdyn.UpdateIFaceMesh()

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear", 1)

#指定组1-2的材料参数
blkdyn.SetMat(2500, 5e10, 0.25, 15e6, 10e6, 40.0, 10.0)

#设置接触面为线弹性模量
blkdyn.SetIModel("linear")

#设置接触面的刚度从单元中获得
blkdyn.SetIStiffByElem(1.0)

#设置接触面的强度从单元中获得
blkdyn.SetIStrengthByElem()

#固定左右两侧及底部的法向速度
blkdyn.FixV("x", 0.0, "x", -0.001, 0.001)
blkdyn.FixV("x", 0.0, "x", 19.99, 20.01)
blkdyn.FixV("y", 0.0, "y", -0.001, 0.001)

#求解
dyna.Solve()

#设置单元为Mohr-Coulomb理想弹塑性模型
blkdyn.SetModel("MC", 1)

#设置接触面为脆性断裂模型
blkdyn.SetIModel("brittleMC")

#求解至稳定
dyna.Solve()

#存储save文件
dyna.Save("initial.sav")

#解除模型左右两侧及底部法向速度约束
blkdyn.FreeV("x", "x", -0.001, 0.001)
blkdyn.FreeV("x", "x", 19.99, 20.01)
blkdyn.FreeV("y", "y", -0.001, 0.001)

#模型的左右两侧及底部设定为无反射边界（粘性边界）
blkdyn.SetQuietBoundByCoord(-0.001, 0.001, -100, 100, -100, 100)
blkdyn.SetQuietBoundByCoord(19.99, 20.01, -100, 100, -100, 100)
blkdyn.SetQuietBoundByCoord(-100, 100, -0.01, 0.001, -100, 100)

#创建第1个炮孔
fArrayCoord1 = [10, 12, 0.0]
fArrayCoord2 = [10, 6, 0.0]
bar.CreateByCoord("BlastHole1", fArrayCoord1, fArrayCoord2, 10)

#创建第2个炮孔
fArrayCoord1 = [14, 12, 0.0]
fArrayCoord2 = [14, 6, 0.0]
bar.CreateByCoord("BlastHole1", fArrayCoord1, fArrayCoord2, 10)

#设置杆件参数，如果炮孔模型，仅第一个参数起作用，即炮孔直径0.05m
BarProp1 = [0.05, 7800.0, 1e10, 0.25, 235e6, 235e6, 1e6, 35, 1e9, 0.8, 0.0]

#指定自由段的锚索材料
bar.SetPropByID(BarProp1, 1, 10, 1, 15)

#定义第一组全局朗道参数
apos = [[10, 6, 0.0]]
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 15e-3)

#定义第二组全局朗道参数
apos = [[14, 6, 0.0]]
blkdyn.SetLandauSource(2, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 25e-3, 15e-3)

#将朗道爆源参数与杆件ID号关联
bar.BindLandauSource(1, 1, 1)
bar.BindLandauSource(2, 2, 2)

#监测块体破坏度及破裂度
dyna.Monitor("gvalue", "gv_block_broken_ratio")
dyna.Monitor("gvalue", "gv_block_crack_ratio")

#将局部阻尼设置为0.0
blkdyn.SetLocalDamp(0.00)

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")

#将刚度阻尼系数设置为5e-6，质量阻尼系数设置为20.0
blkdyn.SetRayleighDamp(5e-6, 20.0)

BaseValue = [0, 0, 0]
Grad = [0, 0, 0, 0, 0, 0, 0, 0, 0]

#对模型所有单元初始化地应力
blkdyn.InitConditionByCoord("displace", BaseValue, Grad, -1e3, 1e3, -1e3, 1e3, -1e3, 1e3)

#设置全局计算时步
dyna.Set("If_Virtural_Mass 0")

#设置计算时步
dyna.Set("Time_Step 1e-5")

#将当前时间设为0
dyna.Set("Time_Now 0.0")

#打开杆件计算开关
dyna.Set("If_Cal_Bar 1")

#动力计算1ms
dyna.DynaCycle(0.1)

#打印提示信息
print("Solution Finished")
```

### 009. 侵彻过程中不同组号单元设置不同溶蚀应变

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.2 弹体侵彻打靶
> - 工程对象/场景：多层靶体（4层分组），圆形弹体
> - 载荷源/触发源/边界：弹体初速度(-1000)，自动接触(CrtBoundIFaceByGroup)，分组不同溶蚀应变(SetErosionPara按层递减)
> - 做法要点：侵彻三项配置(Elem_Kill_Option溶蚀+If_Renew_Contact接触更新+If_Virtural_Mass=0关虚质量)，逐层设置递减的溶蚀应变(SetErosionPara按组号区分)
> - 关注结果：ErosionPara溶蚀参数云图，分层侵彻破坏响应
> - 一句话定性：圆形弹体高速侵彻多层靶体，各层设置不同溶蚀应变阈值，考察分层侵彻破坏效果差异。

```python
#子文件夹名称：侵彻过程中不同组号单元设置不同溶蚀应变 （子文件夹下的js文件名称：单元溶蚀应变设置及计算.js）
#<<侵彻过程中不同组号单元设置不同溶蚀应变>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()

##############################
#####创建网格
#层数
nLayerNo = 4

#每一层的长度
fLength = 2.0

#每一层的高度
fHeight = 0.15

#圆半径
fRad = 0.05

# 层网格尺寸
fLayerSize = fHeight / 10.0
fRadSize = fRad / 5.0

fTol = fHeight * 0.01

for i in range(nLayerNo):
    igeo.GenRectS(0.0, i * fHeight, 0.0, fLength, (i + 1) * fHeight, 0.0, fLayerSize, i + 1)

#fcx , fcy , fcz , frad , fsize, iGroup >)
igeo.GenCircleS(0.5 * fLength, nLayerNo * fHeight + fRad + fTol, 0.0, fRad, fRadSize, nLayerNo + 1)

blkdyn.ImportGrid("gmsh", "CDEM.msh")

##########网格创建完毕
##################################

##############################
####开始计算
dyna.Set("Gravity 0 0 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Contact_Detect_Tol 1e-4")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Output_Interval 100")
dyna.Set("If_Auto_Create_Contact 1 0")
dyna.Set("Elem_Kill_Option 1 -1 -1 1 100")

blkdyn.CrtBoundIFaceByGroup(nLayerNo + 1)
blkdyn.CrtBoundIFaceByCoord(-1e5, 1e5, fHeight * nLayerNo - fTol, fHeight * nLayerNo + fTol, -1e5, 1e5)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("MC")
blkdyn.SetMat(2500, 3e10, 0.25, 20e6, 20e6, 35, 10, 1, nLayerNo)

blkdyn.SetModel("linear", nLayerNo + 1)
blkdyn.SetMat(7800, 2.1e11, 0.3, 8e8, 8e8, 0, 0, nLayerNo + 1)

blkdyn.SetIModel("brittleMC")
blkdyn.SetIMat(1e11, 1e11, 0, 0, 0)
blkdyn.SetIStiffByElem(10.0)

#设置单元溶蚀应变
TotalStrain = 0.2
DivV = TotalStrain / nLayerNo
for i in range(nLayerNo):
    blkdyn.SetErosionPara(TotalStrain - i * DivV, TotalStrain - i * DivV, i + 1, i + 1)

blkdyn.FixV("x", 0, "x", -1e-4, 1e-4)
blkdyn.FixV("x", 0, "x", fLength - 1e-4, fLength + 1e-4)
blkdyn.FixV("y", 0, "y", -1e-4, 1e-4)

#定义三个方向基础值
values = [0.0, -1000, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将组号1到3范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", values[0], values[1], values[2], gradient, nLayerNo + 1, nLayerNo + 1)

blkdyn.SetLocalDamp(0.01)

dyna.TimeStepCorrect(0.2)

dyna.Solve(5000)

```

### 010. 冲击波载荷作用下砌体墙的破裂过程模拟

> - 主/辅模块：blkdyn/skwave
> - 问题大类/子类：5.2 结构受爆流固加载
> - 工程对象/场景：砌体墙，接触界面（Ansys网格导入）
> - 载荷源/触发源/边界：冲击波动态边界(ApplyShockWaveByCoord)，墙体四周固定约束
> - 做法要点：两阶段之间重置状态(弹性Solve→接触面切FracE再Solve→InitialBlockState清塑性指示器→InitConditionByCoord清位移→动力DynaCycle) + 边界吸波(瑞利阻尼) + 冲击波边界(ApplyShockWaveByCoord施加冲击波压力时程，属于skwave辅助的动态边界载荷)
> - 关注结果：ydis/zdis位移多点监测，界面拉剪开裂，墙体破坏过程
> - 一句话定性：砌体墙在冲击波荷载作用下的界面拉剪开裂破坏过程模拟。

（原为两步 imeshing.Import+GetMesh 会崩溃，已改为 blkdyn.ImportGrid 一步导入，已实测通过）

```python
#子文件夹名称：冲击波载荷作用下砌体墙的破裂过程模拟 （子文件夹下的js文件名称：command.js）
#<<冲击波载荷作用下砌体墙的破裂过程模拟>>
#设置当前工作路径为脚本文件所在路径
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, imeshing, igeo
dyna = Dyna()
blkdyn = BlkDyn()
imeshing = imeshing()
igeo = igeo()

#清除Mesh模块几何数据
igeo.Clear()

#清除Mesh模块网格数据
imeshing.Clear()

#清除BlockDyna模型数据
dyna.Clear()

#清除Genvi平台数据

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置三个方向的重力加速度
dyna.Set("Gravity 0.0 -9.8 0.0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

#设置计算结果的输出间隔
dyna.Set("Output_Interval 500")

#设置监测信息输出时步为10步
dyna.Set("Monitor_Iter 10")

#自动存储.sav文件，供后续恢复计算及数据处理使用
dyna.Set("SaveFile_Out 1")

#打开虚质量计算开关
dyna.Set("If_Virtural_Mass 1")

#打开接触更新开关
dyna.Set("If_Renew_Contact 1")

#设置接触容差为0
dyna.Set("Contact_Detect_Tol 0.0")

#导入计算网格
blkdyn.ImportGrid("ansys", "bricks.dat")

#将所有的单元面都切割为接触面
blkdyn.CrtIFace()

#更新网格的拓扑信息
blkdyn.UpdateIFaceMesh()

#设置单元的本构模型
blkdyn.SetModel("linear")

#指定单元的材料参数
blkdyn.SetMat(2500, 5e10, 0.25, 1e6, 1e6, 25.0, 10.0, 1, 10)

#设置接触面的本构模型
blkdyn.SetIModel("linear")

#接触面刚度及强度从单元中自动获取
blkdyn.SetIStiffByElem(1)
blkdyn.SetIStrengthByElem()

#指定接触面的断裂能，拉伸断裂能100Pa.m，剪切断裂能1000Pa.m
blkdyn.SetIFracEnergyByCoord(100, 1000, -1E5, 1E5, -1E5, 1E5, -1E5, 1E5)

#固体底面位移
blkdyn.FixV("xyz", 0.0, "y", -1e-2, 1e-2)
blkdyn.FixV("xyz", 0.0, "y", 2.11, 2.13)
blkdyn.FixV("xyz", 0.0, "x", -1e-2, 1e-2)
blkdyn.FixV("xyz", 0.0, "x", 2.51, 2.53)

######设置监测信息
dyna.Monitor("block", "ydis", 0.64, 1.007, 0)
dyna.Monitor("block", "ydis", 1.14, 1.007, 0)
dyna.Monitor("block", "ydis", 1.64, 1.007, 0)
dyna.Monitor("block", "zdis", 0.64, 1.007, 0)
dyna.Monitor("block", "zdis", 1.14, 1.007, 0)
dyna.Monitor("block", "zdis", 1.64, 1.007, 0)

#将局部阻尼设置为0.8
blkdyn.SetLocalDamp(0.8)

dyna.Solve()
dyna.Save("elastic.sav")

#设置接触面的本构模型
blkdyn.SetIModel("FracE")

dyna.Solve()
dyna.Save("plastic.sav")

#清除单元及界面上的塑性指示器
blkdyn.InitialBlockState()

#定义三个方向基础值
values = [0, 0, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将控制范围内的位移清零
blkdyn.InitConditionByCoord("displace", values[0], values[1], values[2], gradient, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)

#关闭虚拟质量开关
dyna.Set("If_Virtural_Mass 0")

#设置当前时间为0
dyna.Set("Time_Now 0")

#设置局部阻尼为0.0
blkdyn.SetLocalDamp(0.0)

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")
blkdyn.SetRayleighDamp(2e-7, 0.0)

#设置计算时步为1e-6
dyna.Set("Time_Step 1e-6")

#计算最大时间步长
#dyna.TimeStepCorrect(0.6)

######*******************************施加冲击波——方案一***********************************###########
####设置三个方向载荷系数
#coeff = [0, 0, -1]

####x方向下限及上限
#x = [0.64, 1.64]

####y方向下限及上限
#y = [0.607, 1.407]

####z方向下限及上限
#z = [0.1, 0.2]

#blkdyn.ApplyDynaSinVarByCoord("face_force", False, coeff, 0.0, 5e7, 0.01, 0.0, 0, 0.005, x, y, z)

######*******************************施加冲击波——方案二***********************************###########
#施加冲击波动态边界条件
blkdyn.ApplyShockWaveByCoord(100.0, [1.14, 1.0, 2], 0, 340, 1.0, -0.1, 3.0, -0.1, 3.0, -0.1, 0.2)

#动态计算
dyna.DynaCycle(0.05)
dyna.Save("dyna.sav")

#求解结束
print("Solution Finished")
```

### 011. 加冲击载荷方式计算爆破漏斗

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：岩体自由面(igeo矩形+圆形几何)，爆破漏斗
> - 载荷源/触发源/边界：冲击载荷文件(ApplyDynaVarFromFileByCylinder圆柱面加载)，无反射边界
> - 做法要点：切割即更新(CrtIFace几何切割后立即UpdateIFaceMesh) + 两阶段之间重置状态(Stage1线弹性Solve→Stage2切brittleMC再Solve→InitConditionByCoord清位移+InitialBlockState清状态→动力DynaCycle) + 边界吸波(三面无反射边界配合瑞利阻尼)
> - 关注结果：gv_block_broken_ratio/crack_ratio破坏裂纹比例，漏斗抛掷形态，ExportGradationCurveByGroup粒径级配
> - 一句话定性：以冲击载荷时程代替爆炸荷载，模拟岩体爆破漏斗抛掷破坏及碎块粒径级配。

```python
#子文件夹名称：加冲击载荷方式计算爆破漏斗 （子文件夹下的js文件名称：爆破漏斗抛掷过程计算（加载荷方式）.js）
#<<加冲击载荷方式计算爆破漏斗>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()

Length = 15
Height = 5
CenterX = Length / 2.0
CenterY = 3.0
Rad = 0.75
Size1 = 0.4
Size2 = 0.2

igeo.GenRect(0, 0, 0, Length, Height, 0, Size1)

igeo.GenCircle(CenterX, CenterY, 0.0, Rad, Size2)

igeo.GenSurface([1, 2], 1)

imeshing.GenMeshByGmsh(2)

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置三个方向的重力加速度均为0
dyna.Set("Gravity 0.0 -9.8 0.0")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Contact_Detect_Tol 1e-3")

#设置计算结果的输出间隔为100步
dyna.Set("Output_Interval 2000")

#设置监测信息输出时步为10步
dyna.Set("Moniter_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 1")

dyna.Set("Elem_Kill_Option 1 1 1 1 1")

dyna.Set("If_ContFrac_Reduced_Mat 1 1.0 1.0 0.57")

dyna.Set("SaveFile_Out 1")

blkdyn.ImportGrid("gmsh", "CDEM.msh")

blkdyn.CrtIFace(1, 1)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
blkdyn.SetMat(2000, 1e10, 0.28, 8.19e6, 8.11e6, 56.2, 15)

blkdyn.SetIModel("linear")
blkdyn.SetIStiffByElem(1.0)
blkdyn.SetIStrengthByElem()
blkdyn.SetIMat(3e12, 3e12, 0, 0, 0, 1, 2)

blkdyn.FixV("x", 0, "x", -0.0001, 0.0001)
blkdyn.FixV("x", 0, "x", Length - 0.0001, Length + 0.0001)
blkdyn.FixV("y", 0, "y", -0.0001, 0.0001)

#监测块体破坏度及破裂度
dyna.Monitor("gvalue", "gv_block_broken_ratio")
dyna.Monitor("gvalue", "gv_block_crack_ratio")

dyna.Monitor("gvalue", "gv_spring_broken_ratio")
dyna.Monitor("gvalue", "gv_spring_crack_ratio")

dyna.Solve()
dyna.Save("Stage1.sav")

blkdyn.SetModel("linear")
blkdyn.SetIModel("brittleMC")
dyna.Set("Interface_Soften_Value 1e-5 1e-4")
dyna.Solve()
dyna.Save("Stage2.sav")

#初始化位移
value = [0.0, 0.0, 0.0]
gradient = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
blkdyn.InitConditionByCoord("displace", value[0], value[1], value[2], gradient, -1000, 1000, -1000, 1000, -1000, 1000)

blkdyn.InitialBlockState()

#打开大变形计算开关
dyna.Set("Large_Displace 1")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Time_Now 0.0")

#将局部阻尼设置为0.0
blkdyn.SetLocalDamp(0.00)

dyna.Set("If_Cal_Rayleigh 1")

#将刚度阻尼系数设置为5e-7，质量阻尼系数设置为0.0
blkdyn.SetRayleighDamp(5e-7, 0.0)

dyna.TimeStepCorrect(0.8)

blkdyn.FreeV("x", "x", -0.0001, 0.0001)
blkdyn.FreeV("x", "x", Length - 0.0001, Length + 0.0001)
blkdyn.FreeV("y", "y", -0.0001, 0.0001)

blkdyn.SetQuietBoundByCoord(-0.0001, 0.0001, -1e5, 1e5, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(Length - 0.0001, Length + 0.0001, -1e5, 1e5, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(-1e5, 1e5, -0.0001, 0.0001, -1e5, 1e5)

#设定三个方向载荷系数
coeff = [0.0, 0.0, -1.0]
#定义圆柱端点1的坐标
end1 = [CenterX, CenterY, -0.1]
#定义圆柱端点2的坐标
end2 = [CenterX, CenterY, 0.1]
#在半径为1m的圆柱面上施加动态法向面力边界
blkdyn.ApplyDynaVarFromFileByCylinder("face_force", True, coeff, "appliedData.txt", end1, end2, Rad - 8e-3, Rad + 8e-3)

dyna.DynaCycle(3)
dyna.Save("Stage3.sav")

blkdyn.ExportGradationCurveByGroup(1, 1)

#打印提示信息
print("Solution Finished")
```

### 012. 含切槽半圆盘冲击劈裂过程模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：含切槽半圆盘试样(Gmsh网格)，预设弱界面(20段线性拟合SetIMatByLineFit2)
> - 载荷源/触发源/边界：动态线速度分段加载(ApplyDynaLineVarByCoord三段速度时程)，两侧支承约束，界面断裂能(SetIFracEnergyByGroupInterface)
> - 做法要点：FracE断裂能接触本构+分段动态线速度冲击加载，驱动半圆盘内预制切槽尖端起裂扩展
> - 关注结果：ydis位移，syy/sxx应力，yforce力监测，gv_spring_crack_ratio裂纹比例，冲击劈裂裂纹演化过程
> - 一句话定性：含切槽半圆盘试样分段动态速度冲击加载，FracE 断裂能接触本构刻画切槎裂纹起裂扩展劈裂破坏（SCB冲击劈裂）。

```python
#子文件夹名称：含切槽半圆盘冲击劈裂过程模拟 （子文件夹下的js文件名称：SemiCircleImpact.js）
#<<含切槽半圆盘冲击劈裂过程模拟>>
#设置当前工作路径为脚本文件所在路径
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置系统不平衡率
dyna.Set("UnBalance_Ratio 1e-5")

#设置3个方向的重力加速度为0
dyna.Set("Gravity 0 0.0 0")

#关闭大变形计算开关
dyna.Set("Large_Displace 0")

#计算结果输出间隔为2000步
dyna.Set("Output_Interval 200")

#关闭GiD结果输出开关
dyna.Set("GiD_Out 0")

#将监测间隔为100步
dyna.Set("Monitor_Iter 100")

#打开虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

#将虚拟时步设定为0.5
dyna.Set("Virtural_Step 0.5")

dyna.Set("If_Find_Contact_OBT 1")

#设定接触容差为0.0
dyna.Set("Contact_Detect_Tol 0.00")

dyna.Set("Block_Soften_Value 1e-5 3e-5")

#关闭接触更新开关
dyna.Set("If_Renew_Contact 0")

#关闭Save自动存储开关
dyna.Set("SaveFile_Out 1")

#创建半径为2cm的圆盘
#blkdyn.GenCircle(0.0, 0.02, 20, 60, 1)

blkdyn.ImportGrid("gmsh", "171107-circle.msh")

#blkdyn.ImportGrid("ansys","2D_Extrude_AnsysCDEM.dat")

#将组号为1的单元交界面进行切割
blkdyn.CrtIFace()

#更新交界面网格信息
blkdyn.UpdateIFaceMesh()

#设置单元模型为线弹性模量
blkdyn.SetModel("linear")

#设置单元的材料参数
blkdyn.SetMatByGroup(1301, 5.41e9, 0.24, 7.85e6, 1.75e6, 32.64, 15.0, 1)

#设置交界面的模型为断裂模型
blkdyn.SetIModel("FracE")

#设置交界面的一般材料参数，法向刚度、切向刚度、内摩擦角、粘聚力、抗拉强度
#blkdyn.SetIMat(1e14, 1e14, 32.64, 7.85e6, 1.75e6)

blkdyn.SetIMat(1e14, 1e14, 40, 10e6, 5e6)

for i in range(20):

    #指定线段某一点的坐标
    coord1 = [-0.033 + i * 0.005, -0.001, 0]
    #指定线段另一点的坐标
    coord2 = [-0.033 + i * 0.005 + 0.03, -0.001 + 0.03, 0]

    #blkdyn.SetIMatByLineFit2(1e14, 1e14, 30, 4e6, 1e6, coord1[0], coord1[1], coord1[2], coord2[0], coord2[1], coord2[2])

    blkdyn.SetIMatByLineFit2(1e14, 1e14, 37, 8e6, 4e6, coord1[0], coord1[1], coord1[2], coord2[0], coord2[1], coord2[2])

#指定组1的断裂能参数，拉伸断裂能为10，剪切断裂能为50
blkdyn.SetIFracEnergyByGroupInterface(10, 100, 1, 1)

#左侧节点法向约束
blkdyn.FixVByCoord("y", 0.0, -0.0149, -0.0147, -1e-5, 1e-5, -1e10, 1e10)

#右侧节点
blkdyn.FixVByCoord("y", 0.0, 0.0147, 0.0149, -1e-5, 1e-5, -1e10, 1e10)

#blkdyn.FixVByCoord("y", -4.0, -1e-5, 1e-5, 0.0249, 0.0251, -1e10, 1e10)

coeff = [0.0, 1.0, 0.0]

x = [-1e-6, 1e-6]

y = [0.0249, 0.0251]

z = [-1e10, 1e10]

blkdyn.ApplyDynaLineVarByCoord("velocity", False, coeff[0], coeff[1], coeff[2], 0.0, 0.0, 50e-6, -4.0, x[0], x[1], y[0], y[1], z[0], z[1])
blkdyn.ApplyDynaLineVarByCoord("velocity", False, coeff[0], coeff[1], coeff[2], 50e-6, -4.0, 200e-6, -4.0, x[0], x[1], y[0], y[1], z[0], z[1])
blkdyn.ApplyDynaLineVarByCoord("velocity", False, coeff[0], coeff[1], coeff[2], 200e-6, -4.0, 250e-6, 0.0, x[0], x[1], y[0], y[1], z[0], z[1])

dyna.Set("Time_Step 1e-8")

blkdyn.SetLocalDamp(0.1)

dyna.Monitor("block", "ydis", 0, 0.025, 0)

dyna.Monitor("block", "syy", 0, 0.025, 0)

dyna.Monitor("block", "sxx", 0, 0.025, 0)

dyna.Monitor("block", "yforce", 0, 0.025, 0)

dyna.Monitor("block", "yforce", -0.02, 0, 0)

dyna.Monitor("block", "yforce", 0.02, 0, 0)

dyna.Monitor("gvalue", "gv_spring_crack_ratio")

#计算10万步
dyna.DynaCycle(2e-4)

#打印提示信息
print("Solution Finished")

#dyna. ExportSortedDataByGroup("element", true, 200,200,89, 1, 10)
```

### 013. 围压作用下爆炸诱发裂缝的扩展过程模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：含中心爆源孔的二维岩体试样(igeo矩形+圆孔几何)
> - 载荷源/触发源/边界：Landau爆源，围压初始应力(InitConditionByGroup stress)，上下约束，界面断裂能
> - 做法要点：切割即更新(CrtIFace切割组1内部及组1-2交界面后UpdateIFaceMesh) + 炸药起爆分三步(Landau本构→SetLandauSource绑定组2爆源孔→BindLandauSource起爆时序0.0) + 围压地应力初始化驱动裂纹在围压约束下扩展
> - 关注结果：sxx/syy多方向多点应力监测，爆炸诱发裂缝扩展形态，围压对裂缝扩展的抑制/引导作用
> - 一句话定性：中心孔内朗道爆源起爆，在预先施加的围压地应力约束下驱动周围岩体裂缝扩展，考察围压对裂缝路径的影响。

```python
#子文件夹名称：围压作用下爆炸诱发裂缝的扩展过程模拟 （子文件夹下的js文件名称：BlastCrack.js）
#<<围压作用下爆炸诱发裂缝的扩展过程模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()

length = 0.315
height = 0.285
radius = 0.003
id1 = igeo.GenRect(0, 0, 0, length, height, 0, 0.005)

id2 = igeo.GenCircle(length * 0.5, height * 0.5, 0, 0.003, 0.001)

loop1 = [id1, id2]

igeo.GenSurface(loop1, 1)

loop2 = [id2]

igeo.GenSurface(loop2, 2)

imeshing.GenMeshByGmsh(2)

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置三个方向的重力加速度均为0
dyna.Set("Gravity 0.0 0.0 0.0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Contact_Detect_Tol 0")

#设置计算结果的输出间隔为100步
dyna.Set("Output_Interval 1000")

#设置监测信息输出时步为10步
dyna.Set("Moniter_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")

#从当前文件夹导入Gmsh格式的网格
blkdyn.ImportGrid("gmsh", "CDEM.msh")

#对两侧单元均为组1的公共面进行切割，设置为接触面
blkdyn.CrtIFace(1, 1)

#对一侧单元是组1、另一侧单元是组2的公共面进行切割，设置为接触面
blkdyn.CrtIFace(1, 2)

#设置接触后，更新网格信息
blkdyn.UpdateIFaceMesh()

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear", 1)

#指定组2的单元本构为JWL爆源模型本构
blkdyn.SetModel("landau", 2)

#指定组1-2的材料参数
blkdyn.SetMatByGroupRange(1466, 6.1e9, 0.31, 3e6, 1e6, 40.0, 10.0, 1, 2)

#将接触面模型设定为断裂能模型
blkdyn.SetIModel("brittleMC")

#指定所有接触面的基础材料参数
blkdyn.SetIMat(5e14, 5e14, 40.0, 20000e6, 10e6)

#指定组1与组2交界面的材料参数，摩擦角、粘聚力及抗拉强度均为0.0
blkdyn.SetIMatByGroupInterface(5e15, 5e15, 0.0, 0.0, 0.0, 1, 2)

#指定组1与组2交界面上的断裂能，均为0
blkdyn.SetIFracEnergyByGroupInterface(0.0, 0.0, 1, 2)

#指定组1内部交界面的断裂能，拉伸断裂能100Pa.m，剪切断裂能1000Pa.m
blkdyn.SetIFracEnergyByGroupInterface(10, 1000, 1, 1)

#设置全局的朗道材料参数
apos = [[length * 0.5, height * 0.5, 0.0]]

#blkdyn.SetJWLSource(1, 1630, 7e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.3, 21e9, 6930.0, apos, 0.0, 1000)

blkdyn.SetLandauSource(1, 50, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 1000)

#将1号JWL炸药参数的序号与组2的单元关联
blkdyn.BindLandauSource(1, 2, 2)

#设置典型的测点
dyna.Monitor("block", "sxx", length * 0.5, height * 0.5, 0)
dyna.Monitor("block", "sxx", length * 0.6, height * 0.5, 0)
dyna.Monitor("block", "sxx", length * 0.7, height * 0.5, 0)
dyna.Monitor("block", "sxx", length * 0.8, height * 0.5, 0)
dyna.Monitor("block", "sxx", length * 0.9, height * 0.5, 0)
dyna.Monitor("block", "sxx", length * 1.0, height * 0.5, 0)

dyna.Monitor("block", "syy", length * 0.5, height * 0.5, 0)
dyna.Monitor("block", "syy", length * 0.5, height * 0.6, 0)
dyna.Monitor("block", "syy", length * 0.5, height * 0.7, 0)
dyna.Monitor("block", "syy", length * 0.5, height * 0.8, 0)
dyna.Monitor("block", "syy", length * 0.5, height * 0.9, 0)
dyna.Monitor("block", "syy", length * 0.5, height * 1.0, 0)

#blkdyn.FixV("x",0,"x",-1e-6, 1e-6)
blkdyn.FixV("y", 0, "y", -1e-6, 1e-6)
#blkdyn.FixV("x",0,"x",length -1e-6, 100)
blkdyn.FixV("y", 0, "y", height - 1e-6, 100)

#定义三个方向基础值
#将组号1到3范围内的节点应力初始化为设定值
blkdyn.InitConditionByGroup("stress", 0.0, -8e6, 0.0, [0, 0, 0, 0, 0, 0, 0, 0, 0], 1, 3)

#将局部阻尼设置为0.0
blkdyn.SetLocalDamp(0.0)

#将刚度阻尼系数设置为5e-7，质量阻尼系数设置为0.0
blkdyn.SetRayleighDamp(5e-7, 0.0)

#设置全局计算时步
#dyna.Set("Time_Step 2e-8")

dyna.TimeStepCorrect(0.5)

#动力计算0.14ms
dyna.DynaCycle(1.4e-4)

#打印提示信息
print("Solution Finished")
```

### 014. 土中爆炸过程模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：土体介质(igeo矩形+圆孔)，中心装药区域，二维爆炸模型
> - 载荷源/触发源/边界：Landau爆源，底部/侧向固定约束，土体MC本构
> - 做法要点：切割即更新(CrtIFace(1,2)切割组1-2交界面后UpdateIFaceMesh) + 炸药起爆分三步(Landau本构→SetLandauSource绑定组2装药孔→BindLandauSource起爆0.0)，土体brittleMC接触本构承载应力波传播开裂
> - 关注结果：土体爆炸破坏形态，爆源响应，动力裂纹过程
> - 一句话定性：二维土体中心装药孔朗道爆源起爆，MC本构与brittleMC接触驱动土体应力波传播及界面开裂破坏。

```python
#子文件夹名称：土中爆炸过程模拟 （子文件夹下的js文件名称：土中爆炸过程模拟.js）
#<<土中爆炸过程模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()

dyna.Set("Output_Interval 500")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Gravity 0 0 0")

fx = 10
fy = 5
frad = 0.3
size = 0.1

id1 = igeo.GenRect(0, 0, 0, fx, fy, 0, size)
id2 = igeo.GenCircle(fx * 0.5, fy * 0.6, 0, frad, size)

igeo.GenSurface([id1, id2], 1)
igeo.GenSurface([id2], 2)

imeshing.GenMeshByGmsh(2)

blkdyn.ImportGrid("gmsh", "CDEM.msh")

blkdyn.CrtIFace(1, 2)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("MC")
blkdyn.SetMat(2200, 2.1e10, 0.3, 3e5, 1e5, 30, 15)

blkdyn.SetIModel("brittleMC")

blkdyn.SetIMat(1e12, 1e12, 0, 0, 0)

blkdyn.SetModel("Landau", 2)
apos = [[fx * 0.5, fy * 0.6, 0]]
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 15e-3)
blkdyn.BindLandauSource(1, 2, 2)

blkdyn.SetLocalDamp(0.05)

blkdyn.FixV("x", 0, "x", -0.01, 0.001)
blkdyn.FixV("x", 0, "x", fx - 0.001, fx + 0.001)
blkdyn.FixV("y", 0, "y", -0.001, 0.001)

dyna.TimeStepCorrect(0.01)

dyna.DynaCycle(2e-3)
```

### 015. 地冲击模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：受初始应力岩体网格（gmsh导入），四周约束
> - 载荷源/触发源/边界：InitConditionByCoord设初始应力场，四周无反射边界，正弦面力扰动
> - 做法要点：两阶段之间重置状态(静力Solve+Save→InitConditionByCoord displace清零→动力DynaCycle)+边界吸波(FreeV解除固定约束后SetQuietBoundByCoord四面无反射边界配合SetRayleighDamp瑞利阻尼)驱动初始应力岩体扰动破裂
> - 关注结果：gv_spring_crack_ratio裂纹比例，地冲击破坏响应
> - 一句话定性：初始应力岩体在无反射边界下受正弦面力扰动，模拟地冲击致裂响应。

```python
#子文件夹名称：地冲击模拟 （子文件夹下的js文件名称：2-RockBurst.js）
#<<地冲击模拟>>
#设置当前工作路径为Python脚本文件所在路径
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

#设置计算结果的输出间隔为500步
dyna.Set("Output_Interval 500")

#设置监测信息输出时步为10步
dyna.Set("Monitor_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 1")

#打开接触更新开关
dyna.Set("If_Renew_Contact 1")

#设置接触容差为0
dyna.Set("Contact_Detect_Tol 0.0")

blkdyn.ImportGrid("gmsh", "CDEM.msh")

#对两侧单元均为组1的公共面进行切割，设置为接触面
blkdyn.CrtIFace()

#设置接触后，更新网格信息
blkdyn.UpdateIFaceMesh()

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear")

#指定材料参数
blkdyn.SetMat(2300, 1e10, 0.25, 5e6, 5e6, 35.0, 15.0)
blkdyn.SetMat(2300, 5e10, 0.25, 30e6, 15e6, 35.0, 15.0, 2)

#将接触面模型设定为线弹性模型
blkdyn.SetIModel("linear")

#虚拟接触面刚度及强度从单元中自动获取
blkdyn.SetIStiffByElem(1)
blkdyn.SetIStrengthByElem()

#设置初始应力场
#定义三个方向基础值，该这三个值可以改变初始应力场
values = [-5e6, -10e6, -5e6]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将控制范围内的位移清零
blkdyn.InitConditionByCoord("stress", values[0], values[1], values[2], gradient, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)

#固体四周法向位移
blkdyn.FixV("x", 0.0, "x", -1e-3, 1e-3)
blkdyn.FixV("x", 0.0, "x", 19.999, 21)
blkdyn.FixV("y", 0.0, "y", -1e-3, 1e-3)
blkdyn.FixV("y", 0.0, "y", 19.999, 21)

#将局部阻尼设置为0.8
blkdyn.SetLocalDamp(0.8)

#设置监测点
dyna.Monitor("gvalue","gv_spring_crack_ratio")

#设置接触面的拉伸断裂应变及剪切断裂应变
dyna.Set("Interface_Soften_Value 1e-3 5e-3")

#将接触面模型设定为应变软化的mc模型
blkdyn.SetIModel("SSMC")

#求解至稳定
dyna.Solve()
dyna.Save("stage1.sav")
# dyna.Restore("stage1.sav")

#设置接触面的拉伸断裂应变及剪切断裂应变
dyna.Set("Interface_Soften_Value 5e-4 1e-3")
blkdyn.SetMat(2300, 1e10, 0.25, 5e6, 5e6, 35.0, 15.0)
blkdyn.SetMat(2300, 5e10, 0.25, 10e6, 8e6, 35.0, 15.0, 2)
blkdyn.SetIStrengthByElem()

#定义三个方向基础值
values = [0, 0, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将控制范围内的位移清零
blkdyn.InitConditionByCoord("displace", values[0], values[1], values[2], gradient, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)

#解除四周法向位移
blkdyn.FreeV("x", "x", -1e-3, 1e-3)
blkdyn.FreeV("x", "x", 19.999, 21)
blkdyn.FreeV("y", "y", -1e-3, 1e-3)
blkdyn.FreeV("y", "y", 19.999, 21)

#设置静态无反射边界条件
blkdyn.SetQuietBoundByCoord(-1e-3, 1e-3, -1e5, 1e5, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(19.999, 21, -1e5, 1e5, -1e5, 1e5)

blkdyn.SetQuietBoundByCoord(-1e5, 1e5, -1e-3, 1e-3, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(-1e5, 1e5, 19.999, 21, -1e5, 1e5)

#*****************施加动态边界条件，面力边界
coeff = [0, -60e6, 0]
#x方向下限及上限
x = [-1, 21]
#y方向下限及上限
y = [19.99, 21]
#z方向下限及上限
z = [-1.0, 1.0]
#设定动态速度边界
blkdyn.ApplyDynaSinVarByCoord("face_force", False, coeff[0], coeff[1], coeff[2], 0.0, 1.0, 0.01, 0, 0, 0.005, x[0], x[1], y[0], y[1], z[0], z[1])

#关闭虚拟质量开关
dyna.Set("If_Virtural_Mass 0")

#设置当前时间为0
dyna.Set("Time_Now 0")

#设置计算时步为3e-6，小时间步，为了看清楚应力的传播
dyna.Set("Time_Step 3e-6")

#设置局部阻尼为0.0
blkdyn.SetLocalDamp(0.0)

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")
blkdyn.SetRayleighDamp(2e-7, 0.0)

#动力计算20ms
dyna.DynaCycle(2e-2)

#设置大时间步，观察破裂演化
dyna.Set("Time_Step 1e-6")

#计算0.2s
dyna.DynaCycle(2e-1)

#求解结束
print("Solution Finished")
```

### 016. 多点起爆过程模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：二维正方形爆源区域(brick2D网格)
> - 载荷源/触发源/边界：4个Landau起爆点(不同坐标同一装药组)
> - 做法要点：炸药起爆分三步(SetLandauSource定义朗道状态方程源→BindLandauSource绑定装药组1→SetModel Landau设为爆源本构)，4个起爆点同时绑定同一组模拟多点同步起爆
> - 关注结果：多点起爆过程，爆源加载方式验证
> - 一句话定性：方形区域内设置4个Landau起爆点同步起爆同一装药组，验证多点起爆的加载方式。

```python
#子文件夹名称：多点起爆过程模拟 （子文件夹下的js文件名称：多点起爆过程模拟.js）
#<<多点起爆过程模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()
  # 该调用为 Genvi 平台层接口，当前 Python 绑定无等效实现

#igeo.GenRectS(0,0,0,1,1,0,0.025,1)

#imeshing.GenMeshByGmsh(2)

imeshing.GenBrick2D("f1", 1, 1, 50, 50)

dyna.Set("Large_Displace 1")

dyna.Set("Output_Interval 500")

dyna.Set("If_Virtural_Mass 0")

blkdyn.ImportGrid("gmsh", "CDEM.msh")

blkdyn.SetModel("Landau")

blkdyn.SetMat(1150, 3e8, 0.2, 3e5, 3e5, 30, 15)

# SetLandauSource 的 afCoord 在 Python 版中必须为二维嵌套列表
apos = [[0.2, 0.2, 0], [0.8, 0.2, 0], [0.8, 0.8, 0], [0.2, 0.8, 0]]
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 21e9, apos, 0.0, 10)
blkdyn.BindLandauSource(1, 1, 1)
blkdyn.SetModel("Landau", 1)

#blkdyn.SetJWLSource(1, 1630, 7.0e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.30, 21e9, 6930, apos, 0.0, 15e-3)
#blkdyn.BindJWLSource(1, 1, 1)
#blkdyn.SetModel("JWL", 1)

blkdyn.SetLocalDamp(0.01)

dyna.Set("Time_Step 1e-8")

dyna.Solve(10000)
```

### 017. 子弹侵彻-单元删除后接触自动生成

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.2 弹体侵彻打靶
> - 工程对象/场景：子弹(组2)，靶板(组1)
> - 载荷源/触发源/边界：子弹初速度(InitConditionByGroup velocity)，无重力
> - 做法要点：侵彻三项配置(Elem_Kill_Option单元删除+If_Auto_Create_Contact自动接触生成+If_Virtural_Mass 0关虚质量)，工况1靶板用JH2本构+SetJH2Mat/BindJH2Mat，工况2靶板改用MC本构对比
> - 关注结果：侵彻破坏，单元删除后自动接触生成过程
> - 一句话定性：子弹高速侵彻靶板，JH2与MC两种本构分别用于对比靶板侵彻破坏响应。

**案例工况1**
```python
#子文件夹名称：子弹侵彻-单元删除后接触自动生成 （子文件夹下的js文件名称：子弹倾彻-JH2模型.js）
#<<子弹侵彻-单元删除后接触自动生成>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()
  # 该调用为 Genvi 平台层接口，当前 Python 绑定无等效实现

length = 0.2
height = 0.05

deltl = 0.005
size = 0.002

igeo.GenRectS(0, 0, 0, length, height, 0, size, 1)

igeo.GenRectS(0.5 * length - deltl, height + deltl, 0, 0.5 * length + deltl, height + deltl * 4, 0, size, 2)

# GenPloygenS 的 afCoord 在 Python 版中必须为二维嵌套列表
igeo.GenPloygenS([[length * 0.5, height + 0.1 * deltl, 0, size], [0.5 * length - deltl, height + deltl, 0, size], [0.5 * length + deltl, height + deltl, 0, size]], 2)

imeshing.GenMeshByGmsh(2)
dyna.Set("Gravity 0 0 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Contact_Detect_Tol 1e-4")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Output_Interval 100")
dyna.Set("If_Auto_Create_Contact 1 0")

dyna.Set("Elem_Kill_Option 1 0.1 0.1 1 1")

blkdyn.ImportGrid("gmsh", "CDEM.msh")

blkdyn.CrtBoundIFaceByGroup(1)
blkdyn.CrtBoundIFaceByGroup(2)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("JH2")
blkdyn.SetMat(2500, 8e10, 0.3, 20e6, 20e6, 45, 10, 1)
JH2Mat = [8e10, 0.3, -1.5e11, 2.0e11, 5e9, 1e10, 1.01, 0.83, 0.68, 0.76, 0.005, 3.5e7, 0.01, 0.9, 1.0, 7.0, 1.0]
blkdyn.SetJH2Mat(1, JH2Mat)
blkdyn.BindJH2Mat(1, 1, 1)

blkdyn.SetModel("linear", 2)
blkdyn.SetMat(7800, 2.1e11, 0.3, 8e8, 8e8, 0, 0, 2)

blkdyn.SetIModel("brittleMC")
blkdyn.SetIMat(1e11, 1e11, 0, 0, 0)
blkdyn.SetIStiffByElem(10.0)

#将组号2范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", 0.0, -1000.0, 0.0, [0, 0, 0, 0, 0, 0, 0, 0, 0], 2, 2)

blkdyn.SetLocalDamp(0.01)

dyna.TimeStepCorrect(0.2)

dyna.Solve(10000)
```

**案例工况2**

```python
#子文件夹名称：子弹侵彻-单元删除后接触自动生成 （子文件夹下的js文件名称：子弹倾彻.js）
#<<子弹侵彻-单元删除后接触自动生成>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()
  # 该调用为 Genvi 平台层接口，当前 Python 绑定无等效实现

length = 0.2
height = 0.05

deltl = 0.005
size = 0.002

igeo.GenRectS(0, 0, 0, length, height, 0, size, 1)

igeo.GenRectS(0.5 * length - deltl, height + deltl, 0, 0.5 * length + deltl, height + deltl * 4, 0, size, 2)

# GenPloygenS 的 afCoord 在 Python 版中必须为二维嵌套列表
igeo.GenPloygenS([[length * 0.5, height + 0.1 * deltl, 0, size], [0.5 * length - deltl, height + deltl, 0, size], [0.5 * length + deltl, height + deltl, 0, size]], 2)

imeshing.GenMeshByGmsh(2)
dyna.Set("Gravity 0 0 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Contact_Detect_Tol 1e-4")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Output_Interval 100")
dyna.Set("If_Auto_Create_Contact 1 0")
dyna.Set("Elem_Kill_Option 1 0.1 0.1 1 1")

blkdyn.ImportGrid("gmsh", "CDEM.msh")

blkdyn.CrtBoundIFaceByGroup(1)
blkdyn.CrtBoundIFaceByGroup(2)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("MC")
blkdyn.SetMat(2500, 3e10, 0.25, 20e6, 20e6, 45, 10, 1)

blkdyn.SetModel("linear", 2)
blkdyn.SetMat(7800, 2.1e11, 0.3, 8e8, 8e8, 0, 0, 2)

blkdyn.SetIModel("brittleMC")
blkdyn.SetIMat(1e11, 1e11, 0, 0, 0)
blkdyn.SetIStiffByElem(10.0)

#将组号2范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", 0.0, -1000.0, 0.0, [0, 0, 0, 0, 0, 0, 0, 0, 0], 2, 2)

blkdyn.SetLocalDamp(0.01)

dyna.TimeStepCorrect(0.2)

dyna.Solve(10000)
```

### 018. 子弹侵彻爆炸连续过程模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.4 侵爆复合毁伤
> - 工程对象/场景：弹体(组4)，装药(组3)，混凝土/岩石靶体(组1/2，Ansys导入)
> - 载荷源/触发源/边界：弹体初速度(700m/s)，JWL爆源绑定装药组，四周无反射边界
> - 做法要点：多阶段衔接(弹性Solve→MC/SSMC塑性Solve→InitConditionByCoord清零位移→解除固定改无反射边界)+侵彻三项配置(Elem_Kill_Option+If_Renew_Contact+关虚质量)驱动弹体侵彻，随后炸药起爆分三步(SetJWLSource+BindJWLSource绑定装药组3+SetModel JWL)使装药起爆，实现侵彻-爆炸复合毁伤
> - 关注结果：位移/速度多点监测，弹簧破坏/裂纹/块体破坏比例，复合毁伤过程
> - 一句话定性：弹体先高速侵彻混凝土/岩石靶体，随后装药JWL起爆，实现侵彻-爆炸复合毁伤过程。

```python
#子文件夹名称：子弹侵彻爆炸连续过程模拟 （子文件夹下的js文件名称：command.js）
#<<子弹侵彻爆炸连续过程模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

# 设置固体计算开关,默认打开
dyna.Set("Mechanic_Cal 1")

# 设置Solve求解时的不平衡率
dyna.Set("UnBalance_Ratio 2e-2")

# 设置重力加速度
dyna.Set("Gravity 0.0 -9.8 0.0")

# 大变形、大位移设置
dyna.Set("Large_Displace 1")

# 接触更新项设置
dyna.Set("If_Renew_Contact 1")

# 输出云图的时间
dyna.Set("Output_Interval 1000")

# 计算时步设置
dyna.Set("Time_Step 1.0e-4")

# 监测时步设置，每个多少步监测一次
dyna.Set("Moniter_Iter 100")

# 设置找到接触的容许距离
dyna.Set("Contact_Detect_Tol 1.0e-4")

# 接触更新的时步间隔，用于更换与弹簧距离最近的块体信息
dyna.Set("Renew_Interval 100")

# 是否采用虚拟质量进行计算
dyna.Set("If_Virtural_Mass 1")
# 设置虚质量计算时步
dyna.Set("Virtural_Step 0.5")

# 当剪应变/体应变超过设定值，把块体去掉
dyna.Set("Elem_Kill_Option 1 0.03 0.03 1 1")

# 导入网格
blkdyn.ImportGrid("ansys", "Ansys-Penetrate.dat")

blkdyn.CrtIFace(1, 1)
blkdyn.CrtIFace(2, 2)
blkdyn.CrtIFace(1, 2)
blkdyn.CrtBoundIFaceByGroup(4)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
blkdyn.SetMat(7800, 207e9, 0.3, 1.72e9, 1.72e9, 0, 0, 4)
blkdyn.SetMat(1650, 1.27e9, 0.35, 1.72e9, 1.72e9, 0, 0, 3)  # Charge
blkdyn.SetMat(2520, 26.8e9, 0.2, 32.2e6, 20e6, 40, 15, 2)  # concrete
blkdyn.SetMat(2500, 30e9, 0.25, 10e6, 5e6, 40, 15, 1)  # rock

blkdyn.SetIModel("linear")
blkdyn.SetIMat(1e13, 1e13, 15, 1.2332e7, 2.2442e6)

# 接触面强度特性自己算
blkdyn.SetIStrengthByElem()

blkdyn.SetLocalDamp(0.8)

#一般初、边值条件设定
blkdyn.FixVByCoord("y", 0, -1000, 1000, -0.001, 0.001, -1000, 1000)
blkdyn.FixVByCoord("x", 0, -0.001, 0.001, -1000, 1000, -1000, 1000)
blkdyn.FixVByCoord("x", 0, 22.999, 24, -1000, 1000, -1000, 1000)

dyna.Monitor("block", "xdis", 7.244, 13.63, 0)
dyna.Monitor("block", "ydis", 7.244, 13.63, 0)
dyna.Monitor("block", "xdis", 7.864, 12.57, 0)
dyna.Monitor("block", "ydis", 7.864, 12.57, 0)

dyna.Monitor("block", "xvel", 11.8, 5.95, 0)
dyna.Monitor("block", "yvel", 11.8, 5.95, 0)
dyna.Monitor("block", "xvel", 15.8, 2.95, 0)
dyna.Monitor("block", "yvel", 15.8, 2.95, 0)

dyna.Monitor("block", "xdis", 11.8, 5.95, 0)
dyna.Monitor("block", "ydis", 11.8, 5.95, 0)
dyna.Monitor("block", "xdis", 15.8, 2.95, 0)
dyna.Monitor("block", "ydis", 15.8, 2.95, 0)

dyna.Monitor("gvalue", "gv_spring_broken_ratio")
dyna.Monitor("gvalue", "gv_spring_crack_ratio")
dyna.Monitor("gvalue", "gv_block_broken_ratio")

blkdyn.SetModel("none", 3, 4)

dyna.Solve()
dyna.Save("Elastic.sav")

blkdyn.SetModel("MC", 1, 2)
blkdyn.SetIModel("SSMC")

dyna.Solve()
dyna.Save("Plastic.sav")
# dyna.Restore("Plastic.sav")

#定义三个方向基础值
values = [0.0, 0.0, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将控制范围内的位移清零
blkdyn.InitConditionByCoord("displace", values[0], values[1], values[2], gradient, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)

blkdyn.FreeVByCoord("y", -1000, 1000, -0.001, 0.001, -1000, 1000)
blkdyn.FreeVByCoord("x", -0.001, 0.001, -1000, 1000, -1000, 1000)
blkdyn.FreeVByCoord("x", 22.999, 24, -1000, 1000, -1000, 1000)

blkdyn.SetQuietBoundByCoord(-1000, 1000, -0.001, 0.001, -1000, 1000)
blkdyn.SetQuietBoundByCoord(-0.001, 0.001, -1000, 1000, -1000, 1000)
blkdyn.SetQuietBoundByCoord(22.999, 24, -1000, 1000, -1000, 1000)

dyna.Set("If_Virtural_Mass 0")
dyna.Set("Time_Now 0")

dyna.Set("Time_Step 5e-7")

blkdyn.SetModel("linear", 3)
blkdyn.SetModel("DP", 4)

# 700m/s
#定义三个方向基础值
values = [350, -606.2177826, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
blkdyn.InitConditionByCoord("velocity", values[0], values[1], values[2], gradient, -100, 100, 12.5001, 100, -100, 100)

blkdyn.SetLocalDamp(0.01)

blkdyn.SetModel("JWL", 3)
pos = [[8.85, 10.03, 0]]
blkdyn.SetJWLSource(1, 1650, 7.0e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.30, 21e9, 7980, pos, 1.65e-2, 1e-1)
blkdyn.BindJWLSource(1, 3, 3)

dyna.Set("Elem_Kill_Option 0 0.03 0.03 1 1")

dyna.DynaCycle(1)
```

### 019. 岩石卸荷弹射过程模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：高初始应力岩石试样(gmsh导入)，接触界面
> - 载荷源/触发源/边界：InitConditionByCoord设三向初始应力，四周法向约束
> - 做法要点：两阶段之间重置状态(linear接触面弹性Solve→切brittleMC断裂Solve→InitConditionByCoord displace清零)+边界吸波(FreeV解除固定约束改SetQuietBoundByCoord四面无反射边界配合SetRayleighDamp瑞利阻尼)驱动高应力卸荷后弹性能释放弹射
> - 关注结果：gv_spring_crack_ratio裂纹比例，xvel多点速度监测，卸荷弹射响应
> - 一句话定性：高初始应力岩石试样卸荷后解除约束改无反射边界，释放弹性能驱动裂纹扩展与岩块弹射运动。

```python
#子文件夹名称：岩石卸荷弹射过程模拟 （子文件夹下的js文件名称：RockBurst.js）
#<<岩石卸荷弹射过程模拟>>
#设置当前工作路径为Python脚本文件所在路径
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
dyna.Set("Output_Interval 500")

#设置监测信息输出时步为10步
dyna.Set("Monitor_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 1")

#打开接触更新开关
dyna.Set("If_Renew_Contact 1")

#设置接触容差为0
dyna.Set("Contact_Detect_Tol 0.0")

#从当前文件夹导入Gmsh格式的网格
blkdyn.ImportGrid("gmsh", "10cm20cm.msh")

#对两侧单元均为组1的公共面进行切割，设置为接触面
blkdyn.CrtIFace()

#设置接触后，更新网格信息
blkdyn.UpdateIFaceMesh()

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear", 1)

#指定材料参数
blkdyn.SetMat(2800, 6e10, 0.25, 10e6, 10e6, 35.0, 15.0)

#将接触面模型设定为线弹性模型
blkdyn.SetIModel("linear")

#指定所有接触面的基础材料参数
#blkdyn.SetIMat(1e13, 1e13, 40.0, 15e6, 10e6)

#虚拟接触面刚度及强度从单元中自动获取
blkdyn.SetIStiffByElem(1)
blkdyn.SetIStrengthByElem()

#设置初始应力场
#定义三个方向基础值，该这三个值可以改变初始应力场
values = [-5e6, -10e6, -5e6]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将控制范围内的位移清零
blkdyn.InitConditionByCoord("stress", values[0], values[1], values[2], gradient, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)

#固体四周法向位移
blkdyn.FixV("x", 0.0, "x", -1e-5, 1e-5)
blkdyn.FixV("x", 0.0, "x", 0.09999, 1)
blkdyn.FixV("y", 0.0, "y", -1e-5, 1e-5)
blkdyn.FixV("y", 0.0, "y", 0.19999, 1)

#将局部阻尼设置为0.8
blkdyn.SetLocalDamp(0.8)

#设置监测点
dyna.Monitor("gvalue", "gv_spring_crack_ratio")

dyna.Monitor("block", "xvel", 0.00, 0.10, 0.0)
dyna.Monitor("block", "xvel", 0.02, 0.10, 0.0)
dyna.Monitor("block", "xvel", 0.04, 0.10, 0.0)
dyna.Monitor("block", "xvel", 0.06, 0.10, 0.0)
dyna.Monitor("block", "xvel", 0.08, 0.10, 0.0)
dyna.Monitor("block", "xvel", 0.10, 0.10, 0.0)

dyna.Monitor("block", "xvel", 0.05, 0.09, 0.0)
dyna.Monitor("block", "xvel", 0.05, 0.10, 0.0)
dyna.Monitor("block", "xvel", 0.05, 0.11, 0.0)
dyna.Monitor("block", "xvel", 0.05, 0.12, 0.0)

#求解至稳定
dyna.Solve()

#将接触面模型设定为断裂能模型
blkdyn.SetIModel("brittleMC")

#求解至稳定
dyna.Solve()

#初始化位移场

#定义三个方向基础值
values = [0, 0, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将控制范围内的位移清零
blkdyn.InitConditionByCoord("displace", values[0], values[1], values[2], gradient, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)

#解除四周法向位移
blkdyn.FreeV("x", "x", -1e-5, 1e-5)
blkdyn.FreeV("x", "x", 0.09999, 1)
blkdyn.FreeV("y", "y", -1e-5, 1e-5)
blkdyn.FreeV("y", "y", 0.19999, 1)

#设置静态无反射边界条件
blkdyn.SetQuietBoundByCoord(-1e-5, 1e-5, -1e5, 1e5, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(0.09999, 1, -0.1, 0.07, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(0.09999, 1, 0.13, 0.21, -1e5, 1e5)

blkdyn.SetQuietBoundByCoord(-1e5, 1e5, -1e-5, 1e-5, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(-1e5, 1e5, 0.19999, 2, -1e5, 1e5)

#关闭虚拟质量开关
dyna.Set("If_Virtural_Mass 0")

#设置当前时间为0
dyna.Set("Time_Now 0")

#设置计算时步为1e-7
dyna.Set("Time_Step 1e-7")

#设置局部阻尼为0.0
blkdyn.SetLocalDamp(0.0)

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")
blkdyn.SetRayleighDamp(2e-8, 0.0)

#动力计算1ms
dyna.DynaCycle(0.1)

print("Solution Finished")
```

### 020. 弹丸冲击夹层蜂窝芯结构

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.2 弹体侵彻打靶
> - 工程对象/场景：弹丸(组4)，铝合金面板+蜂窝芯夹层结构(Ansys导入)
> - 载荷源/触发源/边界：弹丸初速度1000m/s(InitConditionByGroup velocity)，四周底部FixV约束
> - 做法要点：侵彻三项配置(Elem_Kill_Option单元溶蚀+If_Auto_Create_Contact自动接触+If_Virtural_Mass 0关虚质量)，配合FEP+JohnsonCook(SetJCMat/BindJCMat)+MieGrüneisen(SetMGMat/BindMGMat)本构组合描述高速冲击塑性流动破坏
> - 关注结果：应力/位移/弹丸速度多点及区域监测，夹层结构冲击损伤
> - 一句话定性：弹丸高速冲击铝合金面板夹蜂窝芯夹层结构，FEP+JC+MG本构组合描述高速冲击损伤过程。

```python
#子文件夹名称：弹丸冲击夹层蜂窝芯结构 （子文件夹下的js文件名称：穿铝板计算.js）
#<<弹丸冲击夹层蜂窝芯结构>>
#设置工作路径为脚本文件所在路径
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

#设置输出间隔为200步
dyna.Set("Output_Interval 2000")

#设置重力方向
dyna.Set("Gravity 0 -9.8 0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

dyna.Set("If_Renew_Contact 1")
dyna.Set("Renew_Interval 100")
dyna.Set("Contact_Detect_Tol 1e-6")

#关闭虚拟质量开关
dyna.Set("If_Virtural_Mass 0")

#设置计算时步为1e-5
dyna.Set("Time_Step 5e-6")

#设置不平衡率为1e-3
dyna.Set("UnBalance_Ratio 1e-3")

#设置单元溶蚀
dyna.Set("Elem_Kill_Option 1 0.8 0.8 1 3")

#开启自动创建接触开关
dyna.Set("If_Auto_Create_Contact 1 1")

blkdyn.ImportGrid("ansys", "model-1.dat")

blkdyn.SetModel("FEP")

#设置前后蒙皮参数ALCLAD2024-T3 / QQ-A-250
blkdyn.SetMat(2730, 72e9, 0.33, 400e6, 400e6, 0.0, 5, 1)
blkdyn.SetMat(2730, 72e9, 0.33, 400e6, 400e6, 0.0, 5, 3)

#设置蜂窝芯参数LF2Y
blkdyn.SetMat(2730, 76e9, 0.33, 220e6, 220e6, 0.0, 5, 1, 10)

#金属铝
#设置全局的JohnsonCook参数
blkdyn.SetJCMat(1, 324e6, 114e6, 0.42, 0.016, 1.34, 298, 877, 875, 1.0, True)
#将组号为1-10的单元的JohnsonCook材料设置为全局材料中的1号材料
blkdyn.BindJCMat(1, 1, 10)
#设置序号为1的全局的MieGrueisen参数
blkdyn.SetMGMat(1, 2730, 5350, 1.34, 1.97, 1.5)
#将组号为1-10的单元的MieGrueisen材料设置为全局材料库中的5号材料
blkdyn.BindMGMat(1, 1, 10)

# blkdyn.SetIStiffByElem(10)
# blkdyn.SetIStrengthByElem()

#初始化球体运动速度为1000m/s
#定义三个方向基础值
values = [0, 0, 1000]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
blkdyn.InitConditionByGroup("velocity", values, gradient, 4, 4)

#固定底部mpm颗粒三个方向的速度
blkdyn.FixV("xyz", 0.0, "x", -1e5, 0.002)
blkdyn.FixV("xyz", 0.0, "x", 0.2 - 0.002, 1e5)
blkdyn.FixV("xyz", 0.0, "y", -1e5, 0.002)
blkdyn.FixV("xyz", 0.0, "y", 0.2 - 0.002, 1e5)

dyna.Monitor("block", "szz", 0.03, 0.17, -0.0005)
dyna.Monitor("block", "szz", 0.03, 0.10, -0.0005)
dyna.Monitor("block", "szz", 0.03, 0.03, -0.0005)
dyna.Monitor("block", "szz", 0.17, 0.17, -0.0005)
dyna.Monitor("block", "szz", 0.17, 0.10, -0.0005)
dyna.Monitor("block", "szz", 0.17, 0.03, -0.0005)

dyna.Monitor("block", "average_shear_stress", 0.03, 0.17, -0.0005)
dyna.Monitor("block", "average_shear_stress", 0.03, 0.10, -0.0005)
dyna.Monitor("block", "average_shear_stress", 0.03, 0.03, -0.0005)
dyna.Monitor("block", "average_shear_stress", 0.17, 0.17, -0.0005)
dyna.Monitor("block", "average_shear_stress", 0.17, 0.10, -0.0005)
dyna.Monitor("block", "average_shear_stress", 0.17, 0.03, -0.0005)

dyna.Monitor("block", "sozz", 0.03, 0.17, -0.0005)
dyna.Monitor("block", "sozz", 0.03, 0.10, -0.0005)
dyna.Monitor("block", "sozz", 0.03, 0.03, -0.0005)
dyna.Monitor("block", "sozz", 0.17, 0.17, -0.0005)
dyna.Monitor("block", "sozz", 0.17, 0.10, -0.0005)
dyna.Monitor("block", "sozz", 0.17, 0.03, -0.0005)

dyna.Monitor("block", "zdis", 0.03, 0.17, -0.0005)
dyna.Monitor("block", "zdis", 0.03, 0.10, -0.0005)
dyna.Monitor("block", "zdis", 0.03, 0.03, -0.0005)
dyna.Monitor("block", "zdis", 0.17, 0.17, -0.0005)
dyna.Monitor("block", "zdis", 0.17, 0.10, -0.0005)
dyna.Monitor("block", "zdis", 0.17, 0.03, -0.0005)

dyna.RegionMonitor("block", "xvel", 1, 1, 3, [4, 4])
dyna.RegionMonitor("block", "yvel", 1, 1, 3, [4, 4])
dyna.RegionMonitor("block", "zvel", 1, 1, 3, [4, 4])
dyna.RegionMonitor("block", "magvel", 1, 1, 3, [4, 4])

blkdyn.SetLocalDamp(0.0)

#dyna.TimeStepCorrect(0.9)
dyna.Set("Time_Step 5e-10")
dyna.ScaleTimeStep(1e-9, 1.5, 1)

#求解1000步
dyna.DynaCycle(4e-5)
```

### 021. 弹体冲击3层玻璃板

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.2 弹体侵彻打靶
> - 工程对象/场景：弹体(组4)，三层玻璃板(组1-3，Ansys导入)
> - 载荷源/触发源/边界：弹体初速度900m/s(InitConditionByGroup velocity)，四周FixV约束
> - 做法要点：侵彻三项配置变体(If_Renew_Contact+If_Find_Contact_OBT自动接触查找+If_Virtural_Mass 0关虚质量，无单元删除)+Interface_Soften_Value接触软化配合brittleMC，驱动层间界面开裂穿透
> - 关注结果：磁位移/速度多点监测，gv_spring_crack_ratio弹簧裂纹比例，击穿破坏过程
> - 一句话定性：弹体高速冲击三层玻璃板，界面软化与脆性断裂模型驱动层间开裂与击穿破坏。

（原为两步 imeshing.Import+GetMesh 会崩溃，已改为 blkdyn.ImportGrid 一步导入，已实测通过）

```python
#子文件夹名称：弹体冲击3层玻璃板 （子文件夹下的js文件名称：子弹击穿玻璃.js）
#<<弹体冲击3层玻璃板>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
imeshing = imeshing()

dyna.Set("Mechanic_Cal 1")
dyna.Set("Gravity 0 0 -9.8")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Contact_Detect_Tol 1e-4")
dyna.Set("Renew_Interval 100")
dyna.Set("Output_Interval 500")
dyna.Set("If_Find_Contact_OBT 1")
dyna.Set("Interface_Soften_Value 0.003 0.006")

#dyna.Set("Contact_Search_Method 2")
#dyna.Set("Min_Cell_Length 0.1")
#dyna.Set("If_Opti_Cell_Length 1")

dyna.Set("If_Virtural_Mass 0")
dyna.Set("Large_Displace 1")
dyna.Set("Config_Crack_Show 1")

blkdyn.ImportGrid("ansys", "3ceng.dat")

blkdyn.CrtIFace(1)
blkdyn.CrtIFace(2)
blkdyn.CrtIFace(3)
blkdyn.CrtBoundIFaceByCoord(-1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
#玻璃1材料参数
blkdyn.SetMat(1200, 2.5e9, 0.25, 60e6, 40e6, 10, 5, 1)
#玻璃2材料参数
blkdyn.SetMat(2230, 67e9, 0.25, 150e6, 100e6, 30, 5, 2)
#玻璃3材料参数
blkdyn.SetMat(3970, 344e9, 0.29, 1000e6, 742e6, 30, 5, 3)
#弹的材料参数
blkdyn.SetMat(15600, 450e9, 0.3, 900e6, 600e6, 30, 5, 4)

blkdyn.SetIModel("brittleMC")
blkdyn.SetIModel("linear", 4)
blkdyn.SetIStrengthByElem()
blkdyn.SetIMat(1e11, 1e11, 35, 5e6, 2e6, 1, 2)
blkdyn.SetIMat(1e11, 1e11, 35, 5e6, 2e6, 2, 3)
blkdyn.SetIMat(1e11, 1e11, 0, 0, 0, 4)
blkdyn.SetIStiffByElem(10.0)

blkdyn.FixV("xyz", 0, "y", -0.0001, 0.0001)
blkdyn.FixV("xyz", 0, "y", 299e-3, 301e-3)
blkdyn.FixV("xyz", 0, "x", -0.0001, 0.0001)
blkdyn.FixV("xyz", 0, "x", 299e-3, 301e-3)

dyna.Monitor("block", "magdis", 0.15, 0.15, 0.10825)
dyna.Monitor("block", "magvel", 0.15, 0.15, 0.10825)
dyna.Monitor("block", "magdis", 0.15, 0.15, 0.0)
dyna.Monitor("block", "magvel", 0.15, 0.15, 0.0)
dyna.Monitor("gvalue", "gv_spring_crack_ratio")

#初始化子弹速度900m/s
blkdyn.InitConditionByGroup("velocity", 0, 0, -900, [0, 0, 0, 0, 0, 0, 0, 0, 0], 4, 4)

blkdyn.SetLocalDamp(0.0)

dyna.TimeStepCorrect(0.6)

dyna.DynaCycle(1e-3)
dyna.Save("Final.sav")
```

### 022. 柱状药包爆破破岩

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：岩体网格(gmsh导入)，柱状药包区域(组2)
> - 载荷源/触发源/边界：Landau爆源绑定药包组，四周无反射边界
> - 做法要点：炸药起爆分三步(SetLandauSource定义→BindLandauSource绑定组2→SetModel Landau)+边界吸波(四面SetQuietBoundByCoord+SetRayleighDamp瑞利阻尼)，配合SoftenMC应变软化岩体本构，末尾自定义StatisticDamage函数按距离分段统计损伤半径
> - 关注结果：sxx应力监测，损伤半径分段统计，爆破破岩响应
> - 一句话定性：柱状药包Landau起爆驱动岩体应力波传播损伤，脚本自定义函数按距离分段统计损伤半径与理论对比。

```python
#子文件夹名称：柱状药包爆破破岩 （子文件夹下的js文件名称：HoleBlastSoft.js）
#<<柱状药包爆破破岩>>
import os
import math
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

dyna.Set("Mechanic_Cal 1")

dyna.Set("UnBalance_Ratio 1e-5")

dyna.Set("Gravity 0.0 0.0 0.0")

dyna.Set("Large_Displace 1")

dyna.Set("Output_Interval 100")

dyna.Set("GiD_Out 0")

dyna.Set("Msr_Out 0")

dyna.Set("Moniter_Iter 10")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Virtural_Step 0.6")

dyna.Set("Block_Soften_Value 5e-3 3e-2")

dyna.Set("If_Cal_Rayleigh 1")
blkdyn.ImportGrid("gmsh", "boreblast.msh")

blkdyn.SetMatByGroupRange(1221, 2.65e9, 0.23, 3.8e6, 0.64e6, 34.0, 15.0, 1, 2)
blkdyn.SetModel("SoftenMC", 1)

apos = [[10.0, 10.0, 0.0]]
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 10)
blkdyn.BindLandauSource(1, 2, 2)
blkdyn.SetModel("Landau", 2)

blkdyn.SetQuietBoundByCoord(-0.001, 0.001, -100, 100, -100, 100)
blkdyn.SetQuietBoundByCoord(19.999, 31, -100, 100, -100, 100)
blkdyn.SetQuietBoundByCoord(-100, 100, -0.001, 0.001, -100, 100)
blkdyn.SetQuietBoundByCoord(-100, 100, 19.999, 31, -100, 100)

dyna.Monitor("block", "sxx", 11, 10, 0)
dyna.Monitor("block", "sxx", 13, 10, 0)
dyna.Monitor("block", "sxx", 16, 10, 0)

blkdyn.SetLocalDamp(0.0)
blkdyn.SetRayleighDamp(5e-6, 0.0)

dyna.Set("Time_Step 2e-6")

dyna.DynaCycle(5e-3)

def StatisticDamage(fCenterX, fCenterY, fCenterZ, fStatisRad, iTotalSeg):

    #获得总单元数
    TotalBlock = round(dyna.GetValue("Total_Block_Num"))

    StaticR = fStatisRad
    TotalSeg = iTotalSeg
    aDist = [0.0] * TotalSeg
    aDamage = [0.0] * TotalSeg
    aBlkNo = [0.0] * TotalSeg

    #循环所有单元
    for ib in range(1, TotalBlock + 1):
        #获取每个单元的力学本构模型编号
        imodel = round(blkdyn.GetElemValue(ib, "Model", 1))
        #如果编号为4，应变软化模型
        if imodel == 4:
            #获取单元的体心坐标
            xc = blkdyn.GetElemValue(ib, "Centroid", 1)
            yc = blkdyn.GetElemValue(ib, "Centroid", 2)
            zc = blkdyn.GetElemValue(ib, "Centroid", 3)

            #计算单元体心到输入体心的距离
            dist = math.sqrt((xc - fCenterX) * (xc - fCenterX) +
            (yc - fCenterY) * (yc - fCenterY) + (zc - fCenterZ) * (zc - fCenterZ))

            #如果距离小于统计半径
            if dist < StaticR:
                #计算每一段的长度
                SegL = StaticR / TotalSeg

                #计算每一段的编号
                iseg = math.floor(dist / SegL)

                ####体积加权损伤
                aDamage[iseg] += blkdyn.GetElemValue(ib, "Damage", 3) * blkdyn.GetElemValue(ib, "Volume")

                #加权距离累积
                aDist[iseg] += dist * blkdyn.GetElemValue(ib, "Volume")

                #####体积求和
                aBlkNo[iseg] += blkdyn.GetElemValue(ib, "Volume")

    #打印统计结果
    for iseg in range(TotalSeg):
        print(aDist[iseg] / aBlkNo[iseg], aDamage[iseg] / aBlkNo[iseg])

StatisticDamage(10, 10, 0, 5, 25)

print("Solution Finished")
```

### 023. 梯形脉冲载荷冲加载及试样破裂

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：二维试样网格(gmsh导入)，切割接触界面
> - 载荷源/触发源/边界：顶部梯形脉冲速度(ApplyDynaLineVarByCoord分段线性)，底部FixV约束
> - 做法要点：FracE断裂能接触模型(SetIFracEnergyByCoord)配合顶部梯形脉冲速度边界(4段线性变化模拟加载-保载-卸载)驱动试样应力波传播与界面开裂，能量监测(gv_block_strain_energy等)
> - 关注结果：syy应力/位移监测，裂纹比例，能量响应
> - 一句话定性：顶部施加梯形脉冲速度边界对试样加载，FracE断裂能接触模型驱动应力波下的界面动态破裂。

```python
#子文件夹名称：梯形脉冲载荷冲加载及试样破裂 （子文件夹下的js文件名称：SampleImpact.js）
#<<梯形脉冲载荷冲加载及试样破裂>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()

dyna.Set("Mechanic_Cal 1")

dyna.Set("UnBalance_Ratio 1e-5")
dyna.Set("Gravity 0 0.0 0")

dyna.Set("Large_Displace 1")

dyna.Set("Output_Interval 500")

dyna.Set("Moniter_Iter 100")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Renew_Interval 100")

dyna.Set("Contact_Detect_Tol 1e-3")

dyna.Set("If_Renew_Contact 1")

dyna.Set("If_Cal_EE_Contact 1")

dyna.Set("Config_Crack_Show 1")

blkdyn.ImportGrid("gmsh", "GDEMNew.msh")

blkdyn.CrtIFace()
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")

blkdyn.SetMat(3300, 6e10, 0.25, 36e6, 12e6, 40.0, 10.0)

blkdyn.SetIModel("FracE")

blkdyn.SetIStiffByElem(50.0)
blkdyn.SetIStrengthByElem()
blkdyn.SetIFracEnergyByCoord(200, 2000, -10, 10, -10, 10, -10, 10)

dyna.Monitor("block", "syy", 0.000, 0.025, 0)
dyna.Monitor("block", "syy", 0.005, 0.025, 0)
dyna.Monitor("block", "syy", 0.010, 0.025, 0)
dyna.Monitor("block", "syy", 0.015, 0.025, 0)
dyna.Monitor("block", "syy", 0.020, 0.025, 0)
dyna.Monitor("block", "syy", 0.025, 0.025, 0)

dyna.Monitor("gvalue", "gv_spring_broken_ratio")
dyna.Monitor("gvalue", "gv_spring_crack_ratio")
dyna.Monitor("gvalue", "gv_block_strain_energy")
dyna.Monitor("gvalue", "gv_block_kinetic_energy")
dyna.Monitor("gvalue", "gv_contact_strain_energy")

#设置三个方向载荷系数
coeff = [0.0, 1.0, 0.0]
#x方向下限及上限
x = [-10, 10]
#y方向下限及上限
y = [0.02499, 0.251]
#z方向下限及上限
z = [-10, 10.0]

blkdyn.ApplyDynaLineVarByCoord("velocity", False, coeff[0], coeff[1], coeff[2], 0.0, 0.0, 30e-6, -5.0, x[0], x[1], y[0], y[1], z[0], z[1])
blkdyn.ApplyDynaLineVarByCoord("velocity", False, coeff[0], coeff[1], coeff[2], 30e-6, -5.0, 220e-6, -5.0, x[0], x[1], y[0], y[1], z[0], z[1])
blkdyn.ApplyDynaLineVarByCoord("velocity", False, coeff[0], coeff[1], coeff[2], 220e-6, -5.0, 250e-6, 0.0, x[0], x[1], y[0], y[1], z[0], z[1])
blkdyn.ApplyDynaLineVarByCoord("velocity", False, coeff[0], coeff[1], coeff[2], 250e-6, 0.0, 300e-6, 0.0, x[0], x[1], y[0], y[1], z[0], z[1])

blkdyn.FixV("y", 0.0, "y", -1e-5, 1e-5)

blkdyn.SetLocalDamp(0.02)

dyna.Monitor("block", "xdis", 0, 10, 0)
dyna.Monitor("block", "xdis", 12.5, 15, 0)
dyna.Monitor("block", "xdis", 15, 20, 0)
dyna.Monitor("gvalue", "gv_spring_crack_ratio")

dyna.TimeStepCorrect(0.5)

dyna.DynaCycle(300e-6)

print("Solution Finished")
```

### 024. 爆炸载荷下饱和岩体模型的动力响应

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：饱和岩体(gmsh导入)，JWL爆源区(组1)，球形无反射边界
> - 载荷源/触发源/边界：JWL爆源绑定组1，球形SetQuietBoundBySel无反射边界
> - 做法要点：炸药起爆分三步(SetJWLSource定义→BindJWLSource绑定组1→SetModel JWL)+SatRock饱和岩体本构(SetSatRockMat 25参数+BindSatRockMat)+边界吸波(球形选择集SetQuietBoundBySel+SetRayleighDamp瑞利阻尼)，爆炸载荷在饱和岩体中传播驱动孔隙相关动力响应
> - 关注结果：sxx/syy/szz应力、xvel速度、General_P5孔隙相关量多点监测
> - 一句话定性：JWL炸药在球形无反射边界的饱和岩体中起爆，SatRock本构描述爆炸载荷下饱和岩体的孔隙耦合动力响应。

```python
#子文件夹名称：爆炸载荷下饱和岩体模型的动力响应 （子文件夹下的js文件名称：SatRock模型.js）
#<<爆炸载荷下饱和岩体模型的动力响应>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()
  # 该调用为 Genvi 平台层接口，当前 Python 绑定无等效实现

dyna.Set("If_Virtural_Mass 0")
dyna.Set("Output_Interval 1000")
dyna.Set("Gravity 0 0 0")
dyna.Set("Large_Displace 1")

imeshing.Import("gmsh", "GDEM--quan.msh")

blkdyn.ImportGrid("gmsh", "CDEM.msh")

blkdyn.SetModel("JWL", 1)
blkdyn.SetModel("SatRock", 2)

#blkdyn.SetModel("MC", 2)

blkdyn.SetMat(2009, 8e9, 0.307, 3e6, 1e6, 35, 15, 2)

blkdyn.SetMat(1680, 8e9, 0.307, 3e6, 1e6, 35, 15, 1)

afPara = [0.0] * 25

afPara[0] = 3.13e9  #表观剪切模量   (Pa)

####计算实体压力相关参数
afPara[1] = 25.91e9  #Beta_s1   (Pa) ，为实体体模量
afPara[2] = 32.65e9  #Beta_s2   (Pa)
afPara[3] = 8.05e9  #Beta_s3   (Pa)

####计算水压力相关参数
afPara[4] = 3.61e9  #Beta_f1   (Pa) ，为水体模量
afPara[5] = 7.80e9  #Beta_f2   (Pa)
afPara[6] = 7.83e9  #Beta_f3  (Pa)

#材料泊松比，fPoisson
afPara[7] = 0.307

#####初始孔隙率，fPorosity0
afPara[8] = 0.0

#####水初始体积分数，fWaterFai0
afPara[9] = 0.34

#####比奥系数，fBiot
afPara[10] = 1.0

#####用于计算孔隙率，体积变形耗散率与偏应变耗散率的比值，0-1之间，取1，fmd
afPara[11] = 0.0

######与初始体积分数有关的拟合系数，用于计算当前体积分数
afPara[12] = -0.20289    #faf
afPara[13] = 0.14657    #ftf

#####拟合初始屈服面的拟合系数
afPara[14] = 0.711e9    #faq
afPara[15] = 0.56e-9    #fbq
afPara[16] = 0.685e9    #fcq

#####拟合破坏面的拟合系数
afPara[17] = 1.92e9    #fap
afPara[18] = 0.335e-9    #fbp
afPara[19] = 1.89e9    #fcp

####应变硬化系数（控制应变硬化速度）, fk
afPara[20] = 2300.0

######计算损伤因子相关材料参数
afPara[21] = 784  #系数，n1  (1/s)
afPara[22] = 0.07  #指数，n2
afPara[23] = 0.56  #临界损伤因子，Dc
afPara[24] = 0.005  #临界塑性应变，CriPlaStrain

blkdyn.SetSatRockMat(1, afPara)
blkdyn.BindSatRockMat(1, 2, 2)

blkdyn.SetJWLSource(1, 1680, 7.0e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.30, 21e9, 7830, [[0, 0, 0]], 0.0, 1)
blkdyn.BindJWLSource(1, 1, 1)

blkdyn.SetLocalDamp(0.0)

#这样是可以的 但是采用blkdyn对象访问显示非法网格
# SelElemBounds 和 vMesh 为 Genvi 平台层接口，当前 Python 绑定无等效实现
# var sel1 = new SelElemBounds(vMesh["Dyna_BlkDyn"])
# sel1.sphere(0,0,0,9.99,10.01)
# blkdyn.SetQuietBoundBySel(sel1)

dyna.Monitor("block", "sxx", 1.70, 0, 0)    ####1YFC
dyna.Monitor("block", "sxx", 2.03, 0, 0)   ####2YFC
dyna.Monitor("block", "sxx", 2.51, 0, 0)   ####4YFC
dyna.Monitor("block", "sxx", 3.72, 0, 0)   ####5YFC
dyna.Monitor("block", "sxx", 5.27, 0, 0)   ####8YFC
dyna.Monitor("block", "sxx", 5.16, 0, 0)   ####9TS1
dyna.Monitor("block", "sxx", 7.45, 0, 0)   ####9TS2
dyna.Monitor("block", "sxx", 7.63, 0, 0)   ####12YFC

dyna.Monitor("block", "syy", 5.32, 0, 0)   ####9PC1
dyna.Monitor("block", "syy", 7.60, 0, 0)   ####9PC2
dyna.Monitor("block", "szz", 5.32, 0, 0)   ####9PC1
dyna.Monitor("block", "szz", 7.60, 0, 0)   ####9PC2

dyna.Monitor("block", "xvel", 3.72, 0, 0)   ####5AC
dyna.Monitor("block", "xvel", 5.27, 0, 0)   ####8AC
dyna.Monitor("block", "xvel", 7.63, 0, 0)   ####12AC

dyna.Monitor("block", "General_P5", 1.70, 0, 0)   ####1YFC
dyna.Monitor("block", "General_P5", 2.03, 0, 0)  ####2YFC
dyna.Monitor("block", "General_P5", 2.51, 0, 0)  ####4YFC
dyna.Monitor("block", "General_P5", 3.72, 0, 0)  ####5YFC

#dyna.TimeStepCorrect(0.5)

dyna.Set("Time_Step 5.0e-7")

dyna.Set("If_Cal_Rayleigh 1")
blkdyn.SetRayleighDamp(1e-5, 0)

dyna.DynaCycle(20e-3)
```

### 025. 矿石冲击破坏过程模拟

> - 主/辅模块：blkdyn/rdface
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：矿石试样(组2，GiD导入ore.msh)，冲击块体(组1)，底部刚性面(rdface.Create)
> - 载荷源/触发源/边界：冲击块体初始下落速度(InitConditionByGroup velocity -5)，底部rdface刚性面支撑
> - 做法要点：接触驱动+断裂能——If_Renew_Contact接触更新配合FracE断裂能接触模型(SetIFracEnergyByGroupInterface)，冲击块体以初速度下落撞击矿石试样，矿石底部由rdface刚性面支撑，界面断裂能控制矿石破裂
> - 关注结果：gv_spring_broken_ratio/crack_ratio弹簧破坏与裂纹比例，矿石冲击破坏过程
> - 一句话定性：冲击块体以初速度下落撞击底部刚性面支撑的矿石试样，靠界面断裂能模型控制矿石冲击破裂程度。

```python
#子文件夹名称：矿石冲击破坏过程模拟 （子文件夹下的js文件名称：RockCompressure.js）
#<<矿石冲击破坏过程模拟>>
#设置当前工作路径为Python脚本文件所在路径
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, RdFace
dyna = Dyna()
blkdyn = BlkDyn()
rdface = RdFace()

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置三个方向的重力加速度均为0
dyna.Set("Gravity 0.0 -9.8 0.0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

#设置计算结果的输出间隔为100步
dyna.Set("Output_Interval 200")

#设置监测信息输出时步为10步
dyna.Set("Moniter_Iter 10")

dyna.Set("Contact_Detect_Tol 1e-5")

dyna.Set("If_Contact_Use_FaceMat 1")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 1")

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 0")

dyna.Set("Contact_Search_Method 2")

#从当前文件夹导入Gmsh格式的网格
blkdyn.ImportGrid("gid", "ore.msh")

#对两侧单元均为组2的公共面进行切割，设置为接触面
blkdyn.CrtIFace(2, 2)

blkdyn.CrtBoundIFaceByCoord(-1e5, 1e5, 0.0479, 0.0501, -1e5, 1e5)

#设置接触后，更新网格信息
blkdyn.UpdateIFaceMesh()

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear")

#指定组1-2的材料参数
blkdyn.SetMatByGroupRange(2500, 5e10, 0.25, 15e6, 10e6, 40.0, 10.0, 2, 2)

blkdyn.SetMatByGroupRange(7800, 2.1e11, 0.25, 15e6, 10e6, 40.0, 10.0, 1, 1)

#将接触面模型设定为断裂能模型
blkdyn.SetIModel("FracE")

blkdyn.SetIModelByCoord("brittleMC", -1e5, 1e5, 0.0499, 0.0501, -1e5, 1e5)

#指定所有接触面的基础材料参数
blkdyn.SetIMat(1e13, 1e13, 40.0, 15e6, 10e6)

blkdyn.SetIMatByCoord(1e13, 1e13, 5.0, 0.0, 0.0, -1e5, 1e5, 0.0499, 0.0501, -1e5, 1e5)

#指定组1内部交界面的断裂能，拉伸断裂能100Pa.m，剪切断裂能1000Pa.m
blkdyn.SetIFracEnergyByGroupInterface(10, 10, 1, 1)

#监测接触面的破坏度及破裂度
dyna.Monitor("gvalue", "gv_spring_broken_ratio")
dyna.Monitor("gvalue", "gv_spring_crack_ratio")

#将局部阻尼设置为0.0
blkdyn.SetLocalDamp(0.05)

#将刚度阻尼系数设置为5e-7，质量阻尼系数设置为0.0
#blkdyn.SetRayleighDamp(5e-7, 0.0)

#设置全局计算时步
dyna.Set("Time_Step 5e-8")

#定义三个方向基础值
values = [0.0, -5.0, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将组号1到3范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", values[0], values[1], values[2], gradient, 1, 1)

#blkdyn.FixV("y",0.0,"y", -1, 0.005)

#blkdyn.FixV("y",-5.0,"y", 0.045, 10)

#创建底部刚性面支撑
#刚性面的类型（1，线段  2，平面），组号， 刚性面上的总节点数，每个节点的坐标
# rdface.Create 的 fCoord 在 Python 版中必须为二维嵌套列表
fCoord = []
fCoord.append([-0.01, 0.00, -0.01])
fCoord.append([0.06, 0.00, -0.01])
fCoord.append([0.06, 0.00, 0.06])
fCoord.append([-0.01, 0.00, 0.06])
rdface.Create(2, 1, 4, fCoord)

#设置底部刚性面参数
rdface.SetPropByGroup(1e10, 1e10, 0.0, 0.0, 5.0, 1, 10)

#动力计算1ms
dyna.DynaCycle(1e-3)

#打印提示信息
print("Solution Finished")
```

### 026. 矿石在高压卸荷及孔隙高压气体双重作用下的破裂过程

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：含高压气体孔隙的矿石模型(Ansys导入model.dat)，岩体单元(组2)，气体孔隙(组3)
> - 载荷源/触发源/边界：InitConditionByCoord设三向初始高压应力(-50MPa)，无边界约束(自由卸荷)
> - 做法要点：高压气体Air模型(SetAirMat+BindAirMat组3)配合brittleMC接触+SetIFracEnergyByCoord断裂能，高初始应力与孔隙高压气体共同作用，卸荷(无约束自由释放)后驱动矿石裂隙扩展破碎，末尾ExportGradationCurveByGroup导出破碎级配
> - 关注结果：gv_spring_crack_ratio裂纹比例，破碎级配曲线导出
> - 一句话定性：含高压气体孔隙的矿石在高初始应力卸荷释放后，气体压力与应力释放双重作用驱动裂隙扩展破碎，导出破碎级配曲线。

```python
#子文件夹名称：矿石在高压卸荷及孔隙高压气体双重作用下的破裂过程 （子文件夹下的js文件名称：RockFail.js）
#<<矿石在高压卸荷及孔隙高压气体双重作用下的破裂过程>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

InitPP = 50e6

dyna.Set("Mechanic_Cal 1")

dyna.Set("UnBalance_Ratio 1e-2")

dyna.Set("Gravity 0.0 0.0 0.0")

dyna.Set("Large_Displace 1")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Output_Interval 100")

dyna.Set("Moniter_Iter 100")

dyna.Set("Contact_Detect_Tol 0.0")

dyna.Set("Renew_Interval 100")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Contact_Search_Method 2")

blkdyn.ImportGrid("ansys", "model.dat")

blkdyn.CrtIFace()

blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear", 2)
blkdyn.SetModel("Air", 3)
blkdyn.SetMat(3200, 6.0e10, 0.25, 36e6, 12e6, 40, 10, 2)
blkdyn.SetMat(900, 1.0e9, 0.25, 36e6, 12e6, 40, 10, 3)

blkdyn.SetAirMat(1, 2.0, InitPP, 1.333)
blkdyn.BindAirMat(1, 3, 3)

blkdyn.SetIModel("brittleMC")
#blkdyn.SetIModel("FracE", 2, 2)

blkdyn.SetIMat(1e15, 1e15, 40, 36e6, 12e6)
blkdyn.SetIMat(1e15, 1e15, 0, 1, 1, 2, 3)
blkdyn.SetIMat(1e15, 1e15, 0, 1, 1, 3, 3)

blkdyn.SetIFracEnergyByCoord(10, 1000, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)

blkdyn.SetLocalDamp(0.0)

dyna.Set("If_Cal_Rayleigh 1")

blkdyn.SetRayleighDamp(1e-8, 0.0)

#定义三个方向基础值
values = [-InitPP, -InitPP, -InitPP]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将控制范围内的位移清零
blkdyn.InitConditionByCoord("stress", values[0], values[1], values[2], gradient, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)

dyna.TimeStepCorrect(0.5)

dyna.Monitor("gvalue", "gv_spring_crack_ratio")

dyna.Solve(10000)
dyna.Save("50mpa.sav")
blkdyn.ExportGradationCurveByGroup(2, 2)
```

### 027. 空心圆盘在内压作用下的破裂过程模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：空心圆盘试样(igeo.GenCircle内外圆+GenSurface)，接触切割界面(CrtIFace)
> - 载荷源/触发源/边界：内孔柱面压力(ApplyConditionByCylinder face_force径向加载)，SSMC接触模型(强度/刚度按单元继承)
> - 做法要点：无预平衡，直接在内孔施加向外的柱面压力驱动径向开裂，靠SSMC应变软化接触本构承载破裂扩展
> - 关注结果：空心圆盘破裂过程，破裂块度信息导出(ExportGradationCurveByGroup)
> - 一句话定性：空心圆盘内孔直接加压驱动径向开裂破碎，SSMC 软化本构承载破裂并导出块度曲线。

```python
#子文件夹名称：空心圆盘在内压作用下的破裂过程模拟 （子文件夹下的js文件名称：FragTest.js）
#<<空心圆盘在内压作用下的破裂过程模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

igeo.Clear()
imeshing.Clear()
dyna.Clear()
  # 该调用为 Genvi 平台层接口，当前 Python 绑定无等效实现

id1 = igeo.GenCircle(0, 0, 0, 1, 0.05)
id2 = igeo.GenCircle(0, 0, 0, 0.2, 0.02)

id = igeo.GenSurface([id1, id2], 1)

imeshing.GenMeshByGmsh(2)

dyna.Set("If_Virtural_Mass 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Interface_Soften_Value 1e-3 1e-3")
dyna.Set("Output_Interval 500")

blkdyn.ImportGrid("gmsh", "GDEM.msh")

blkdyn.CrtIFace()
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
blkdyn.SetMat(2500, 3e10, 0.25, 1e7, 1e7, 35, 15)

blkdyn.SetIModel("SSMC")
blkdyn.SetIStiffByElem(1)
blkdyn.SetIStrengthByElem()

blkdyn.SetLocalDamp(0.01)

dyna.TimeStepCorrect(0.5)

blkdyn.ApplyConditionByCylinder("face_force", 0, 0, -1e8, 0, 0, -1, 0, 0, 1, 0.19, 0.21, [0, 0, 0, 0, 0, 0, 0, 0, 0], True)

dyna.Solve(3000)

#输出破裂块度信息
blkdyn.ExportGradationCurveByGroup(1, 1)
```

### 028. 落锤冲击模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：落锤(组2)，靶体(组1)，接触界面(CrtIFace+CrtBoundIFaceByGroup)
> - 载荷源/触发源/边界：初始速度(InitConditionByGroup velocity -50)，底部固定(FixV)，接触更新
> - 做法要点：冲击驱动变体——关虚质量(If_Virtural_Mass 0)+落锤初速度+brittleMC接触断裂+接触更新容差(Contact_Detect_Tol)配合Config_Crack_Show裂纹显示，无单元溶蚀/自动接触溶蚀开关（靠预切割接触面承受冲击破裂）
> - 关注结果：裂纹显示，冲击破坏，接触响应
> - 一句话定性：落锤以初速度撞击靶体，brittleMC 预切割接触面在冲击下开裂破坏。

```python
#子文件夹名称：落锤冲击模拟 （子文件夹下的js文件名称：shock.js）
#<<落锤冲击模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn
dyna = Dyna()
blkdyn = BlkDyn()

dyna.Set("Gravity 0 0 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Contact_Detect_Tol 8e-4")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Output_Interval 200")
dyna.Set("Config_Crack_Show 1")

blkdyn.ImportGrid("gmsh","CDEM.msh")

blkdyn.CrtIFace(1)
blkdyn.CrtBoundIFaceByGroup(2)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
blkdyn.SetMat(7800,2.1e11,0.3,8e8,8e8,0,0,2)
blkdyn.SetMat(2500,8e10,0.3,10e6,8e6,45,10,1)

blkdyn.SetIModel("brittleMC")
blkdyn.SetIStrengthByElem()
blkdyn.SetIStiffByElem(10.0)

#定义三个方向基础值
values = [0.0, 0, -50]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将组号1到3范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", values, gradient, 2, 2)

blkdyn.FixV("z", 0, "z", -0.001, 0.001)

blkdyn.SetLocalDamp(0.01)

dyna.TimeStepCorrect(0.8)

dyna.DynaCycle(0.005)
```

### 029. 钢筋混凝土楼板冲击破裂过程模拟

> - 主/辅模块：blkdyn/bar
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：钢筋混凝土楼板(Ansys网格)，冲击球(组2)，钢筋杆件(bar.Import)
> - 载荷源/触发源/边界：初速度(InitConditionByGroup velocity -100)，板边约束(FixV)，杆件耦合(Bar_Couple_Type 3+Bar_Kill_Option)
> - 做法要点：冲击驱动变体——冲击球初速度撞击+接触更新+SSMC接触断裂，配合钢筋与混凝土的杆件耦合方式(Bar_Couple_Type)使二者共同承受冲击破坏
> - 关注结果：冲击力(yforce)，syy应力监测，楼板破裂
> - 一句话定性：冲击球以初速度撞击钢筋混凝土楼板，钢筋与混凝土耦合共同承受冲击开裂破坏。

```python
#子文件夹名称：钢筋混凝土楼板冲击破裂过程模拟 （子文件夹下的js文件名称：钢筋混凝土楼冲击破裂.js）
#<<钢筋混凝土楼板冲击破裂过程模拟>>
#设置当前工作路径为Python脚本文件所在路径
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, Bar
dyna = Dyna()
blkdyn = BlkDyn()
bar = Bar()

dyna.Clear()
  # 平台层清除结果接口，当前 Python 绑定无等效实现

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#打开杆件计算开关
dyna.Set("If_Cal_Bar 1")

#设置不平衡率为1e-5
dyna.Set("UnBalance_Ratio 1e-5")

#设置3个方向的重力加速度均为0.0
dyna.Set("Gravity 0 0.0 0")

#关闭大变形计算开关
dyna.Set("Large_Displace 1")

dyna.Set("If_Renew_Contact 1")

#设置结果输出时步为500步
dyna.Set("Output_Interval 500")

#监测信息的输出时步为100步
dyna.Set("Moniter_Iter 100")

#打开虚拟质量计算开关
dyna.Set("If_Virtural_Mass 0")

#设置虚拟时步为0.5
dyna.Set("Virtural_Step 0.5")

dyna.Set("Contact_Detect_Tol 0.0")

dyna.Set("BB_Contact_GroupLU 2 2")

dyna.Set("Bar_Kill_Option 1 0.5 0.5")

dyna.Set("Bar_Couple_Type 3")

blkdyn.ImportGrid("ansys","ansys-mesh.dat")

blkdyn.CrtIFace(1)
blkdyn.CrtBoundIFaceByGroup(2)

blkdyn.UpdateIFaceMesh()

#设置实体单元为线弹性模型
blkdyn.SetModel("linear")

#设置楼板参数
blkdyn.SetMat(2500, 3e10, 0.25, 3e6, 1e6, 30.0, 10.0, 1)

#设置冲击球参数
blkdyn.SetMat(12800, 5e11, 0.27, 1e9, 1e9, 0.0, 0.0, 2)

#左右两侧全约束
blkdyn.FixV("xy", 0.0, "x", -0.001, 0.001)
blkdyn.FixV("xy", 0.0, "x", 2.0-0.001, 2.0 + 0.001)

#设定所有接触面的本构为脆性断裂的Mohr-Coulomb本构
blkdyn.SetIModel("SSMC")

#设定接触面上的材料，依次为单位面积法向刚度、单位面积切向刚度、内摩擦角、粘聚力、抗拉强度
blkdyn.SetIStiffByElem(10.0)

blkdyn.SetIStrengthByElem()

#设置局部阻尼为0.2
blkdyn.SetLocalDamp(0.01)

#blkdyn.InitConditionByCoord(strCondition,fArrayVar[3], fArrayGrad[9], x0, x1, y0, y1, z0, z1)

blkdyn.InitConditionByGroup("velocity", 0, -100, 0, [0,0,0,0,0,0,0,0,0], 2, 2)

bar.Import("ansys", "blot", "bar.dat")

#设置所有锚索的力学模型为可破坏模型
bar.SetModelByID("failure", 1, 10000)

#定义两种锚索材料
BarProp1 = [0.02, 7800.0, 1e11, 0.25, 235e6, 235e6, 1e6, 35, 1e11, 0.2, 0.0]

bar.SetPropByID(BarProp1, [1, 1000000], [1, 20])

dyna.Monitor("block", "yforce", 1.0, 0.3, 0.0)
dyna.Monitor("block", "syy", 1.0, 0.25, 0.0)

dyna.TimeStepCorrect(0.8)

#求解1.5万步
dyna.DynaCycle(1)
```

### 030. 霍普金森杆撞击诱发岩体层裂破坏

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：入射杆，透射杆(genBrick2D三段拼接)，岩石试样
> - 载荷源/触发源/边界：入射杆初速度(InitConditionByGroup velocity)，杆-岩预切割接触(CrtIFace)，显式动力时步
> - 做法要点：冲击驱动变体——入射杆初速度撞击预切割接触面，brittleMC接触断裂+瑞利阻尼(SetRayleighDamp)承载应力波在杆间传播、反射产生拉伸层裂，无自动接触/溶蚀（固定预切割界面）
> - 关注结果：速度监测(xvel)，sxx应力，层裂破坏
> - 一句话定性：入射杆以初速度撞击透射杆-岩样系统，应力波在预切割接触面反射诱发岩样拉伸层裂。

```python
#子文件夹名称：霍普金森杆撞击诱发岩体层裂破坏 （子文件夹下的js文件名称：杆件撞击破坏.js）
#<<霍普金森杆撞击诱发岩体层裂破坏>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, imeshing, igeo
dyna = Dyna()
blkdyn = BlkDyn()
imeshing = imeshing()
igeo = igeo()

  # 平台层清除结果接口，当前 Python 绑定无等效实现

dyna.Clear()

igeo.Clear()

imeshing.Clear()

dyna.Set("Gravity 0.0 0.0 0.0")

dyna.Set("Large_Displace 1")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Contact_Detect_Tol 0.0")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Output_Interval 500")

shortL = 0.2
longL  = 2.0
rockL    = 0.1

width = 0.03

shortNo = 40

longNo = 400

rockNo = 40

blkdyn.GenBrick2D(shortL, width, shortNo, 1, 1)
blkdyn.GenBrick2D(longL, width, longNo, 1, 2)
blkdyn.MoveGrid([shortL, 0, 0], 2, 2)
blkdyn.GenBrick2D(rockL, width, rockNo, 1, 3)
blkdyn.MoveGrid([shortL + longL, 0, 0], 3, 3)

blkdyn. CrtIFace (  -1, -1  )

blkdyn. CrtIFace ( 3, 3 )

blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")

blkdyn.SetMat(7800, 2.1e11, 0.25, 235e6, 235e6 , 0, 0 , 1, 2)

blkdyn.SetMat(250, 3e10, 0.25, 3e6, 1e6 , 30, 15 , 3)

blkdyn.SetIModel("brittleMC")

blkdyn.SetIMat(1e14, 1e14, 0.0, 0.0 ,0.0)

blkdyn.SetIMat(1e14, 1e14, 30, 3e6, 1e6, 3, 3)

#blkdyn.SetIModel("FracE", 3, 3)
#blkdyn.SetIFracEnergyByGroupInterface(0.3, 1, 3, 3)

blkdyn.FixV("y",0,"y", -1,1)

dyna.Monitor("block","xvel", shortL * 0.5, 0, 0)
dyna.Monitor("block","xvel", shortL + longL * 0.5, 0, 0)
dyna.Monitor("block","xvel", shortL + longL +rockL * 0.5 , 0, 0)

dyna.Monitor("block","sxx", shortL * 0.5, 0, 0)
dyna.Monitor("block","sxx", shortL + longL * 0.5, 0, 0)
dyna.Monitor("block","sxx", shortL + longL +rockL * 0.5 , 0, 0)

#定义三个方向基础值
values = [2.0, 0.0, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将组号1到3范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", values[0], values[1], values[2], gradient, 1, 1)

dyna.TimeStepCorrect(0.5)

blkdyn.SetLocalDamp(0.0)

dyna.Set("If_Cal_Rayleigh 1")

blkdyn.SetRayleighDamp(1.0e-7, 0.0)

dyna.DynaCycle(1.2e-3)
```

### 031. 露天矿二维平面爆破

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：二维露天矿岩体(gid网格)，多个爆源组(组2/3/4)，无反射边界
> - 载荷源/触发源/边界：延时Landau爆源，断裂能界面(FracE)，静默边界(SetQuietBoundByCoord)
> - 做法要点：炸药起爆分三步(Landau状态方程本构 → SetLandauSource绑定各装药组坐标/参数 → BindLandauSource按组设0/25/50ms延时起爆序列)+断裂能界面模型(FracE配合SetIFracEnergyByGroupInterface区分组内/组间断裂能)+静默边界吸波
> - 关注结果：弹簧破裂比例(gv_spring_broken_ratio)，裂纹比例，平面爆破响应
> - 一句话定性：多个装药组按延时序列起爆朗道爆源，FracE 断裂能界面承受岩体损伤扩展，模拟露天矿平面爆破。

```python
#子文件夹名称：露天矿二维平面爆破 （子文件夹下的js文件名称：SurfaceBlast.js）
#<<露天矿二维平面爆破>>
#设置当前工作路径为Python脚本文件所在路径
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
dyna.Set("Monitor_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 1")

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 0")

#从当前文件夹导入Gmsh格式的网格
blkdyn.ImportGrid("gid", "surface.msh")

#对两侧单元均为组1的公共面进行切割，设置为接触面
blkdyn.CrtIFace(1, 1)

#不同组间离散
blkdyn.CrtIFace(-1, -1)

#设置接触后，更新网格信息
blkdyn.UpdateIFaceMesh()

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear", 1)

#指定组2的单元本构为JWL爆源模型本构
blkdyn.SetModel("Landau", 2, 100)

#指定组1-2的材料参数
blkdyn.SetMatByGroupRange(2500, 5e10, 0.25, 15e6, 10e6, 40.0, 10.0, 1, 100)

#将接触面模型设定为断裂能模型
blkdyn.SetIModel("FracE")

#指定所有接触面的基础材料参数
blkdyn.SetIMat(1e13, 1e13, 40.0, 15e6, 10e6)

#指定组1与组2交界面的材料参数，摩擦角、粘聚力及抗拉强度均为0.0
blkdyn.SetIMatByGroupInterface(1e13, 1e13, 0.0, 0.0, 0.0, -1, -1)

#指定组1与组2交界面上的断裂能，均为0
blkdyn.SetIFracEnergyByGroupInterface(0.0, 0.0, -1, -1)

#指定组1内部交界面的断裂能，拉伸断裂能100Pa.m，剪切断裂能1000Pa.m
blkdyn.SetIFracEnergyByGroupInterface(100, 1000, 1, 1)

#设置全局的JWL炸药参数，为TNT，材料序号1
apos = [5.0, 5.0, 0.0]
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 15e-3)

apos = [10.0, 5.0, 0.0]
blkdyn.SetLandauSource(2, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 25e-3, 15e-3)

apos = [15.0, 5.0, 0.0]
blkdyn.SetLandauSource(3, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 50e-3, 15e-3)

blkdyn.BindLandauSource(1, 2, 2)
blkdyn.BindLandauSource(2, 3, 3)
blkdyn.BindLandauSource(3, 4, 4)

dyna.Monitor("gvalue","gv_spring_broken_ratio")
dyna.Monitor("gvalue","gv_spring_crack_ratio")

#将局部阻尼设置为0.0
blkdyn.SetLocalDamp(0.05)

#将刚度阻尼系数设置为5e-7，质量阻尼系数设置为0.0
#blkdyn.SetRayleighDamp(5e-7, 0.0)

#设置全局计算时步
dyna.Set("Time_Step 2e-6")

#模型的外边界设定为无反射边界（粘性边界）
blkdyn.SetQuietBoundByCoord(19.999, 31,-100,100,-100,100)
blkdyn.SetQuietBoundByCoord(-100,100,-0.001,0.001,-100,100)

#动力计算1ms
dyna.DynaCycle(1)

#打印提示信息
print("Solution Finished")
```

### 032. 冲击起爆模拟

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.4 侵爆复合毁伤
> - 工程对象/场景：岩体，炸药区域(组2)，JWL 爆源起爆模型(gmsh网格)
> - 载荷源/触发源/边界：动态面力冲击(ApplyDynaSinVarByCoord，工况1有/工况2无)，JWL 爆源绑定
> - 做法要点：炸药起爆采用 JWL 状态方程爆源(SetModel + SetJWLSource + BindJWLSource)绑定装药组，工况1额外施加动态正弦面力冲击边界模拟外部冲击触发起爆，工况2无冲击面力，直接对比爆源加载过程
> - 关注结果：起爆过程，syy应力，JWL 爆源接口验证
> - 一句话定性：炸药组绑定 JWL 爆源，叠加动态冲击面力验证冲击起爆过程。

**案例工况1**

```python
#子文件夹名称：冲击起爆模拟 （子文件夹下的js文件名称：cal.js）
#<<冲击起爆模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, imeshing, igeo
dyna = Dyna()
blkdyn = BlkDyn()
imeshing = imeshing()
igeo = igeo()

igeo.Clear()
imeshing.Clear()
dyna.Clear()
  # 平台层清除结果接口，当前 Python 绑定无等效实现

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置三个方向的重力加速度均为0
dyna.Set("Gravity 0.0 0.0 0.0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

#设置计算结果的输出间隔为500步
dyna.Set("Output_Interval 100")

#设置监测信息输出时步为10步
dyna.Set("Monitor_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 1")

#打开接触更新开关
dyna.Set("If_Renew_Contact 1")

#设置接触容差为0
dyna.Set("Contact_Detect_Tol 0.001")

blkdyn.ImportGrid("gmsh", "cal.msh")

blkdyn.CrtIFace(1)
blkdyn.CrtIFace(-1, -1)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
blkdyn.SetModel("JWL", 2)

#岩体参数
blkdyn.SetMat(2009, 8e9, 0.307, 10e7, 6e7, 35, 15)

#炸药参数
blkdyn.SetMat(1680, 8e9, 0.307, 3e6, 1e6, 35, 15, 1)

#序号、装药密度、初始比内能、fA、fB、fR1、fA、fA、fA、爆速、点火坐标、点火时间、持续时间
#JWL 爆源参数：序号、装药密度、初始比内能、fA、fB、fR1、fA、fA、fA、爆速、点火坐标、点火时间、持续时间
blkdyn.SetJWLSource(1, 1680, 7.0e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.30, 21e9, 7830, [5,5+0.5,0], 1e-4, 15e-3)
blkdyn.BindJWLSource(1,2,2)

blkdyn.SetIModel("brittleMC")

blkdyn.SetIStrengthByElem()
blkdyn.SetIMat(0, 0, 0, 0, 0, -1, -1)
blkdyn.SetIStiffByElem(10)

#设置静态无反射边界条件
blkdyn.SetQuietBoundByCoord(-1e-3, 1e-3, -1e5, 1e5, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(9.999, 11, -1e5, 1e5, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(-1e5, 1e5, -1e-3, 1e-3, -1e5, 1e5)

#*****************施加动态边界条件，面力边界
coeff=[0, -30e6, 0]
#x方向下限及上限
x= [-1, 11]
#y方向下限及上限
y= [9.99, 10.1]
#z方向下限及上限
z= [-1.0,1.0]
#设定动态速度边界
blkdyn.ApplyDynaSinVarByCoord("face_force", False, coeff[0], coeff[1], coeff[2], 0.0, 1.0, 0.01 ,0,0,0.005, x[0], x[1], y[0], y[1], z[0], z[1])

blkdyn.SetLocalDamp(0.0)

dyna.Set("Time_Step 1.0e-7")

dyna.Set("If_Cal_Rayleigh 1")
blkdyn.SetRayleighDamp(1e-5, 0)

dyna.Solve(3500)
```

**案例工况2**

```python
#子文件夹名称：冲击起爆模拟 （子文件夹下的js文件名称：cal.js）
#<<冲击起爆模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, imeshing, igeo
dyna = Dyna()
blkdyn = BlkDyn()
imeshing = imeshing()
igeo = igeo()

igeo.Clear()
imeshing.Clear()
dyna.Clear()
  # 平台层清除结果接口，当前 Python 绑定无等效实现

#打开力学计算开关
dyna.Set("Mechanic_Cal 1")

#设置三个方向的重力加速度均为0
dyna.Set("Gravity 0.0 0.0 0.0")

#打开大变形计算开关
dyna.Set("Large_Displace 1")

#设置计算结果的输出间隔为500步
dyna.Set("Output_Interval 100")

#设置监测信息输出时步为10步
dyna.Set("Monitor_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

#打开接触更新开关
dyna.Set("If_Renew_Contact 1")

#设置接触容差为0
dyna.Set("Contact_Detect_Tol 0.001")

blkdyn.ImportGrid("gmsh", "cal.msh")

blkdyn.CrtIFace(1)
blkdyn.CrtIFace(-1, -1)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
 blkdyn.SetModel("JWL", 2)

#岩体参数
blkdyn.SetMat(2009, 8e9, 0.307, 10e7, 6e7, 35, 15)

#炸药参数
blkdyn.SetMat(1680, 8e9, 0.307, 3e6, 1e6, 35, 15, 2)

#序号、装药密度、初始比内能、fA、fB、fR1、fA、fA、fA、爆速、点火坐标、点火时间、持续时间
#JWL 爆源参数：序号、装药密度、初始比内能、fA、fB、fR1、fA、fA、fA、爆速、点火坐标、点火时间、持续时间
blkdyn.SetJWLSource(1, 1680, 7.0e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.30, 21e9, 7830, [5,5,0], 0, 15e-3)
blkdyn.BindJWLSource(1,2,2)

blkdyn.SetIModel("brittleMC")

blkdyn.SetIStrengthByElem()
blkdyn.SetIMat(0, 0, 0, 0, 0, -1, -1)
blkdyn.SetIStiffByElem(10)

#设置静态无反射边界条件
blkdyn.SetQuietBoundByCoord(-1e-3, 1e-3, -1e5, 1e5, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(9.999, 11, -1e5, 1e5, -1e5, 1e5)
blkdyn.SetQuietBoundByCoord(-1e5, 1e5, -1e-3, 1e-3, -1e5, 1e5)

blkdyn.SetLocalDamp(0.0)

dyna.Set("Time_Step 1.0e-6")

dyna.Set("If_Cal_Rayleigh 1")
blkdyn.SetRayleighDamp(1e-5, 0)

dyna.Monitor("block", "syy", 5, 5+0.5, 0)

dyna.Solve(2000)
```

### 033. 含结构面岩体中爆破对应力波的衰减作用

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：含结构面岩体(gid网格)，爆源区(组1)，无反射边界
> - 载荷源/触发源/边界：Landau爆源，爆源绑定(BindLandauSource单点起爆)，结构面弱化参数(SetIMat软弱夹层)
> - 做法要点：炸药起爆分三步(Landau状态方程本构 → SetLandauSource设装药参数 → BindLandauSource单点起爆)，工况1只切割炸药-岩体界面(CrtIFace(1,14))保留结构面弱化参数对比工况2全局离散(CrtIFace(-1,-1))无结构面隔离，配合静默边界与瑞利阻尼观察应力波衰减差异
> - 关注结果：syy应力监测，衰减对比，结构面影响
> - 一句话定性：单点朗道爆源起爆，对比有无结构面隔离切割对应力波衰减的影响。

**案例工况1**

```python
#子文件夹名称：含结构面岩体中爆破对应力波的衰减作用 （子文件夹下的js文件名称：不加结构面爆破-应力波衰减.js）
#<<含结构面岩体中爆破对应力波的衰减作用>>
#设置当前工作路径为Python脚本文件所在路径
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
dyna.Set("Monitor_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 1")

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")

#从当前文件夹导入Gmsh格式的网格
blkdyn.ImportGrid("gid", "surface.msh")

#########################################################################
##############  只切割组1与14之间，即炸药与岩体之间
blkdyn.CrtIFace(1, 14)

#设置接触后，更新网格信息
blkdyn.UpdateIFaceMesh()

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear")

#指定组2的单元本构为JWL爆源模型本构
blkdyn.SetModel("Landau", 1)

#指定组1-2的材料参数
blkdyn.SetMatByGroupRange(2500, 5e10, 0.25, 15e6, 10e6, 40.0, 10.0, 1, 100)

#将接触面模型设定为断裂能模型
blkdyn.SetIModel("brittleMC")

#所有软弱夹层的参数
blkdyn.SetIMat(5e10, 5e10, 20.0, 1e5, 1e5)

####岩块与爆炸气体参数
blkdyn.SetIMat(1e13, 1e13, 0, 0,0, 1, 14)

#设置全局的JWL炸药参数，为TNT，材料序号1，装药密度调小10倍
apos = [5.0, 4.8, 0.0]
blkdyn.SetLandauSource(1, 115, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 15e-3)

blkdyn.BindLandauSource(1, 1,1)

####监测Y方向应力
for i in range(6):
    dyna.Monitor("block","syy", 5, 5.0 + i ,0 )

####监测X方向应力
for i in range(6):
    dyna.Monitor("block","syy", 5.0 + i, 4.8, 0 )

#将局部阻尼设置为0.0
blkdyn.SetLocalDamp(0.0)

#将刚度阻尼系数设置为5e-7，质量阻尼系数设置为0.0
blkdyn.SetRayleighDamp(1e-6, 0.0)

#设置全局计算时步
dyna.TimeStepCorrect(0.8)

#模型的外边界设定为无反射边界（粘性边界）
blkdyn.SetQuietBoundByCoord(-0.001, 0.001,-100,100,-100,100)
blkdyn.SetQuietBoundByCoord(9.999, 10.001,-100,100,-100,100)
blkdyn.SetQuietBoundByCoord(-100,100,-0.001,0.001,-100,100)
blkdyn.SetQuietBoundByCoord(-100,100,9.999, 10.001,-100,100)

#动力计算1ms
dyna.DynaCycle(1e-2)

#打印提示信息
print("Solution Finished")
```

**案例工况2**

```python
#子文件夹名称：含结构面岩体中爆破对应力波的衰减作用 （子文件夹下的js文件名称：结构面爆破-应力波衰减.js）
#<<含结构面岩体中爆破对应力波的衰减作用>>
#设置当前工作路径为Python脚本文件所在路径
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
dyna.Set("Monitor_Iter 10")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 1")

#打开瑞利阻尼计算开关
dyna.Set("If_Cal_Rayleigh 1")

#从当前文件夹导入Gmsh格式的网格
blkdyn.ImportGrid("gid", "surface.msh")

#不同组间离散
blkdyn.CrtIFace(-1, -1)

#设置接触后，更新网格信息
blkdyn.UpdateIFaceMesh()

#指定组1的单元本构为线弹性本构
blkdyn.SetModel("linear")

#指定组2的单元本构为JWL爆源模型本构
blkdyn.SetModel("Landau", 1)

#指定组1-2的材料参数
blkdyn.SetMatByGroupRange(2500, 5e10, 0.25, 15e6, 10e6, 40.0, 10.0, 1, 100)

#将接触面模型设定为断裂能模型
blkdyn.SetIModel("brittleMC")

#所有软弱夹层的参数
blkdyn.SetIMat(5e10, 5e10, 20.0, 1e5, 1e5)

####岩块与爆炸气体参数
blkdyn.SetIMat(1e13, 1e13, 0, 0,0, 1, 14)

#设置全局的JWL炸药参数，为TNT，材料序号1，装药密度调小10倍
apos = [5.0, 4.8, 0.0]
blkdyn.SetLandauSource(1, 115, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 15e-3)

blkdyn.BindLandauSource(1, 1,1)

####监测Y方向应力
for i in range(6):
    dyna.Monitor("block","syy", 5, 5.0 + i ,0 )

####监测X方向应力
for i in range(6):
    dyna.Monitor("block","syy", 5.0 + i, 4.8, 0 )

#将局部阻尼设置为0.0
blkdyn.SetLocalDamp(0.0)

#将刚度阻尼系数设置为5e-7，质量阻尼系数设置为0.0
blkdyn.SetRayleighDamp(1e-6, 0.0)

#设置全局计算时步
dyna.TimeStepCorrect(0.8)

#模型的外边界设定为无反射边界（粘性边界）
blkdyn.SetQuietBoundByCoord(-0.001, 0.001,-100,100,-100,100)
blkdyn.SetQuietBoundByCoord(9.999, 10.001,-100,100,-100,100)
blkdyn.SetQuietBoundByCoord(-100,100,-0.001,0.001,-100,100)
blkdyn.SetQuietBoundByCoord(-100,100,9.999, 10.001,-100,100)

#动力计算1ms
dyna.DynaCycle(1e-2)

#打印提示信息
print("Solution Finished")
```

### 034. 爆炸与网格

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：二维几何域，含隧道空洞与圆形装药区（父域扣洞 + 保留装药面的三 LineLoop 拓扑）
> - 载荷源/触发源/边界：JWL 爆源绑定装药组；左右底三边 FixV 法向约束
> - 做法要点：父域扣洞 + 保留装药面的前处理拓扑——用三个 LineLoop（外域矩形 loopOuter、圆形装药 loopCircle、内矩形空洞 loopInnerRect）经 GenSurface 组织成"装药面（组1）+ 扣除空洞的父域（组2）"，genMeshByGmsh 剖分后 ImportGrid、CrtIFace 建交界面；装药组采用 JWL 爆源，围岩用 brittleMC 接触本构承载爆炸应力波并开裂
> - 关注结果：装药区位置与爆源绑定关系、应力波传播、界面开裂损伤、前处理—爆源输入流程正确性
> - 一句话定性：二维隧道旁圆形装药区经"父域扣洞 + 保留装药面"拓扑组织几何，JWL 爆源绑定装药组驱动应力波传播与围岩界面开裂。

```python
#子文件夹名称：爆炸与网格 （子文件夹下的js文件名称：爆炸与网格.js）
#<<爆炸与网格>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, imeshing, igeo
dyna = Dyna()
blkdyn = BlkDyn()
imeshing = imeshing()
igeo = igeo()

igeo.Clear()
imeshing.Clear()
dyna.Clear()
  # 平台层清除结果接口，当前 Python 绑定无等效实现

dyna.Set("Mechanic_Cal 1")
dyna.Set("Gravity 0 -9.8 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Renew_Interval 100")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Time_Step 1e-7")
dyna.Set("Output_Interval 100")

loopOuter = igeo.GenRect(0.0, 0.0, 0.0, 10.0, 5.0, 0.0, 0.2)
loopCircle = igeo.GenCircle(5.0, 1.5, 0.0, 0.25, 0.05)
loopInnerRect = igeo.GenRect(3.5, 2.5, 0.0, 6.5, 4.5, 0.0, 0.2)
surfCircle = igeo.GenSurface([loopCircle], 1)
surfOuter = igeo.GenSurface([loopOuter, loopCircle, loopInnerRect], 2)
imeshing.GenMeshByGmsh(2, "D4")

blkdyn.ImportGrid("gmsh", "D4.msh")
blkdyn.CrtIFace(1,2)
blkdyn.CrtIFace(2,2)
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("JWL", 1)
blkdyn.SetMat(1680, 8e9, 0.307, 3e6, 1e6, 35, 15)
pos = [5, 3.7, 0.0]
blkdyn.SetJWLSource(1, 1680, 7.0e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.30, 21e9, 6930, pos, 0.0, 15e-3)
blkdyn.BindJWLSource(1, 1, 1)

blkdyn.SetIModel("brittleMC", 2)
blkdyn.SetIStiffByElem(1)
blkdyn.SetIStrengthByElem()

blkdyn.FixV("x",0,"x",-0.001,0.001)
blkdyn.FixV("x",0,"x",10-0.001,10+0.001)
blkdyn.FixV("y",0,"y",-0.001,0.001)

dyna.Solve(40000)
```

### 035. 地下直墙拱形隧道上方浅埋爆炸

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：地下隧道上方浅埋爆炸，直墙拱形隧道，顶拱上方装药区
> - 载荷源/触发源/边界：Landau爆源起爆，四侧固定边界
> - 做法要点：装药区用软材料(E=1e9)避免刚度过大，爆源持续时间1e-3s符合物理尺度，接触刚度降到1e11避免振荡，时步5e-7满足围岩CFL和接触约束，5%局部阻尼增强稳定性
> - 关注结果：围岩破坏度、裂纹扩展、装药区碎块级配曲线、应力波传播
> - 一句话定性：隧道顶拱上方浅埋装药Landau爆源起爆，装药区软材料+低接触刚度+严格时步控制驱动围岩应力波传播与界面开裂破坏。

```python
# 子文件夹名称：地下直墙拱形隧道上方浅埋爆炸 （子文件夹下的py文件名称：tunnel_blast_single.py）
# <<地下直墙拱形隧道上方浅埋爆炸>>
# ======================================================
# 设置工作路径
# ======================================================
import os
from cdem import Dyna, BlkDyn, igeo, imeshing

os.chdir(os.path.dirname(os.path.abspath(__file__)))
igeo   = igeo()
imeshing   = imeshing()
dyna   = Dyna()
blkdyn = BlkDyn()

# ======================================================
# 几何参数
# ======================================================

fDepth      = 1.8    # 炸药距顶拱埋深 (m)
fChargeR    = 0.1    # 装药孔半径 (m)
fModelL     = 14.0   # 计算域宽度 (m)
fModelH     = 12.0   # 计算域高度 (m)
fTunW       =  4.0   # 隧道宽度 (m)
fTunWallH   =  3.0   # 直墙段高度 (m)
fArcH       =  2.0   # 圆拱高度 (m)
fBottomDist =  4.0   # 隧道底部距模型底边 (m)
fSzModel    =  0.15  # 远场网格尺寸 (m)
fSzTunnel   =  0.03  # 隧道周边网格尺寸 (m)
fSzCharge   =  0.03  # 装药区网格尺寸 (m)

# 派生坐标
cx    = fModelL / 2.0
ty0   = fBottomDist
ty1   = ty0 + fTunWallH
ty2   = ty1 + fArcH
hw    = fTunW / 2.0
R     = hw*hw/(2*fArcH) + fArcH/2.0
arcCY = ty1 + (R - fArcH)
fXmin = 0.0; fXmax = fModelL
fYmin = 0.0; fYmax = fModelH

fChargeX = cx
fChargeY = ty2 + fDepth

# ======================================================
# 清理
# ======================================================

igeo.Clear(); imeshing.Clear(); dyna.Clear()

# ======================================================
# 全局计算开关
# ======================================================

dyna.Set("Mechanic_Cal 1");
dyna.Set("Gravity 0 0 0");
dyna.Set("Large_Displace 1");
dyna.Set("Output_Interval 100");
dyna.Set("Monitor_Iter 10");
dyna.Set("If_Virtural_Mass 0");
dyna.Set("If_Cal_Rayleigh 1");
dyna.Set("GiD_Out 0");
dyna.Set("Paraview_Out 1");
dyna.Set("If_Renew_Contact 1");
dyna.Set("Renew_Interval 100");

dyna.Set("Elem_Kill_Option 2 0.3 0.3 1 1");
dyna.Set("If_Auto_Create_Contact 1");

# ======================================================
# 几何建模
# ======================================================

loopCharge = igeo.genCircle(fChargeX, fChargeY, 0.0, fChargeR, fSzCharge);
igeo.genSurface([loopCharge], 1);

loopOuter = igeo.genRect(fXmin, fYmin, 0.0, fXmax, fYmax, 0.0, fSzModel);

p1 = igeo.genPoint(cx-hw, ty0,   0.0, fSzTunnel);
p2 = igeo.genPoint(cx+hw, ty0,   0.0, fSzTunnel);
p3 = igeo.genPoint(cx+hw, ty1,   0.0, fSzTunnel);
p5 = igeo.genPoint(cx-hw, ty1,   0.0, fSzTunnel);
pc = igeo.genPoint(cx,    arcCY, 0.0, fSzTunnel);
p4 = igeo.genPoint(cx,    ty2,   0.0, fSzTunnel);

l1 = igeo.genLine(p1, p2);
l2 = igeo.genLine(p2, p3);
a1 = igeo.genArc(p3, pc, p4);
a2 = igeo.genArc(p4, pc, p5);
l3 = igeo.genLine(p5, p1);

loopTunnel = igeo.genLineLoop([l1, l2, a1, a2, l3]);

igeo.genSurface([loopOuter, loopTunnel, loopCharge], 2);

imeshing.genMeshByGmsh(2, "blast_mesh");

blkdyn.ImportGrid("gmsh", "blast_mesh.msh");

# ======================================================
# 接触面设置
# ======================================================
blkdyn.CrtIFace();
blkdyn.UpdateIFaceMesh();

# ======================================================
# 单元本构与材料
# ======================================================

blkdyn.SetModel("Landau", 1);
blkdyn.SetMat(1150, 1e9, 0.3, 1e6, 5e5, 30.0, 10.0, 1);

fire_pos = [[fChargeX, fChargeY, 0.0]];
blkdyn.SetLandauSource(1, 1150, 7000, 3.1e6, 3.0, 1.3333, 7e9, fire_pos, 0.0, 1e-3);
blkdyn.BindLandauSource(1, 1, 1);

blkdyn.SetModel("linear", 2);
blkdyn.SetMat(1150, 8e10, 0.3, 3.7e7, 1e7, 35.0, 15.0, 2);

# ======================================================
# 接触面模型
# ======================================================

blkdyn.SetIModel("brittleMC");
blkdyn.SetIMat(1e11, 1e11, 35.0, 3.7e7, 1e7);
blkdyn.SetIStrengthByElem();

# ======================================================
# 边界条件
# ======================================================

tol = 1e-3;

blkdyn.FixV("x", 0, "x", fXmin-tol, fXmin+tol);
blkdyn.FixV("x", 0, "x", fXmax-tol, fXmax+tol);
blkdyn.FixV("y", 0, "y", fYmin-tol, fYmin+tol);

blkdyn.SetLocalDamp(0.05);
blkdyn.SetRayleighDamp(1e-6, 0.0);

# ======================================================
# 监测
# ======================================================

dyna.Monitor("gvalue","gv_block_broken_ratio");
dyna.Monitor("gvalue","gv_block_crack_ratio");
dyna.Monitor("gvalue","gv_spring_broken_ratio");
dyna.Monitor("gvalue","gv_spring_crack_ratio");
blkdyn.ExportGradationCurveByGroup(1, 1);

# ======================================================
# 动力求解
# ======================================================

dyna.Set("Time_Step 5e-7");

dyna.DynaCycle(16e-3);
```

### 036. 地下浅埋爆炸2D

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：地下浅埋爆炸，土体表面装药，无反射边界
> - 载荷源/触发源/边界：Landau爆源起爆，三侧无反射边界，顶部自由
> - 做法要点：土体与装药区分组，装药-土体界面零强度，土体内部界面用FracE断裂能模型，局部阻尼5%，时步1e-6
> - 关注结果：土体破坏度、裂纹扩展、装药区碎块级配曲线、爆炸漏斗
> - 一句话定性：土体表面浅埋装药Landau爆源起爆，FracE断裂能接触模型驱动土体应力波传播与爆炸漏斗形成。

```python
# 子文件夹名称：地下浅埋爆炸 （子文件夹下的py文件名称：SurfaceBlast2D.py）
# <<地下浅埋爆炸>>
import os

# 导入需要模块
from cdem import Dyna, BlkDyn, igeo, imeshing

# 设置本脚本的工作历经
os.chdir(os.path.dirname(os.path.abspath(__file__)))

dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

# 开启力学计算开关
dyna.Set("Mechanic_Cal 1");
# 开启重力
dyna.Set("Gravity 0.0 -9.8 0.0");
dyna.Set("Large_Displace 1");
# 输出间隔
dyna.Set("Output_Interval 1000");
# 监测数据间隔
dyna.Set("Monitor_Iter 200");
# 关闭虚质量
dyna.Set("If_Virtural_Mass 0");
# 开启从新接触更新
dyna.Set("If_Renew_Contact 1");
# 关闭瑞利阻尼
dyna.Set("If_Cal_Rayleigh 0")
# 打开paraview输出
dyna.Set("Paraview_Out 1")
dyna.Set("SaveFile_Out 0")

xc = 5.0 # 圆心x
yc = 4.5 # 圆心y
rad = 0.1 # 圆心半径
# 创建矩形土体的圆面
aloopid1 = igeo.GenRect(0.0, 0.0, 0.0, 10, 6, 0.0, 0.15);
# 创建圆形装药区
aloopid2 = igeo.GenCircle(xc, yc, 0.0, rad, 0.04);
# 扣除装药区
igeo.GenSurface([aloopid1, aloopid2], 1);
# 重建装药区
igeo.GenSurface([aloopid2], 2);
# 网格剖分（默认生成名为CDEM的msh网格）
imeshing.GenMeshByGmsh(2);

#导入网格
blkdyn.ImportGrid("gmsh", "CDEM.msh");

# 对组1土体的之间的接触面剖分
blkdyn.CrtIFace(1, 1);
# 对组1与组2土体与炸药区之间的接触面剖分
blkdyn.CrtIFace(-1, -1);
# 打开网格更新
blkdyn.UpdateIFaceMesh();

# 设置组1为土体线弹性
blkdyn.SetModel("linear", 1);
# 组2为朗道本构
blkdyn.SetModel("Landau", 2, 2);
# 设置组1与组2的基本材料参数
blkdyn.SetMatByGroupRange(2500, 5e10, 0.25, 15e6, 10e6, 40.0, 10.0, 1, 2);

# 设置接触面的本构模型
blkdyn.SetIModel("FracE");
# 设置才接触面的材料参数
blkdyn.SetIMat(1e13, 1e13, 40.0, 15e6, 10e6);
# 设置组1与组2之间接触面的材料参数
blkdyn.SetIMatByGroupInterface(1e13, 1e13, 0.0, 0.0, 0.0, -1, -1);
# 接触面之间的断裂能参数
blkdyn.SetIFracEnergyByGroupInterface(0.0, 0.0, -1, -1);
# 组1的断裂能参数
blkdyn.SetIFracEnergyByGroupInterface(100, 1000, 1, 1);

# 起爆点
apos = [[xc, yc, 0.0]];
# 朗道爆源参数
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 10e-3);
# 将朗道爆源参数与网格组合绑定
blkdyn.BindLandauSource(1, 2, 2);

# 监测模型的接触面上弹簧的破裂度（毁伤程度）
dyna.Monitor("gvalue","gv_spring_broken_ratio");
dyna.Monitor("gvalue","gv_spring_crack_ratio");

# 关闭局部阻尼
blkdyn.SetLocalDamp(0.00);

# 设置时步，本案例档当下1e-6会计算法三
dyna.Set("Time_Step 1e-6");

# 设置无反射边界条件
blkdyn.SetQuietBoundByCoord(-0.01,0.01, -100,100, -100,100);
blkdyn.SetQuietBoundByCoord(9.999,10.1, -100,100, -100,100);
blkdyn.SetQuietBoundByCoord(-100,100,-0.001,0.001,-100,100);

# 求解 0.03s
dyna.DynaCycle(0.03);

# 导出颗粒级配
blkdyn.ExportGradationCurveByGroup(1, 1);

print("Solution Finished");
```

### 037. 地下浅埋爆炸3D

> - 主/辅模块：blkdyn
> - 问题大类/子类：1.1 浅埋爆炸/爆破毁伤
> - 工程对象/场景：地下浅埋爆炸，土体表面装药，无反射边界
> - 载荷源/触发源/边界：Landau爆源起爆，三侧无反射边界，顶部自由
> - 做法要点：土体与装药区分组，装药-土体界面零强度，土体内部界面用FracE断裂能模型，局部阻尼5%，时步1e-6
> - 关注结果：土体破坏度、裂纹扩展、装药区碎块级配曲线、爆炸漏斗
> - 一句话定性：土体表面浅埋装药Landau爆源起爆，FracE断裂能接触模型驱动土体应力波传播与爆炸漏斗形成。

```python
# 子文件夹名称：地下浅埋爆炸 （子文件夹下的py文件名称：SurfaceBlast.py）
# <<地下浅埋爆炸>>
import os
from cdem import Dyna, BlkDyn, igeo, imeshing

os.chdir(os.path.dirname(os.path.abspath(__file__)))

dyna = Dyna()
blkdyn = BlkDyn()
igeo = igeo()
imeshing = imeshing()

# 开启力学计算开关
dyna.Set("Mechanic_Cal 1");
# 开启重力
dyna.Set("Gravity 0.0 -9.8 0.0");
# 开启大变形
dyna.Set("Large_Displace 1");
# 输出间隔
dyna.Set("Output_Interval 1000");
# 监测数据间隔
dyna.Set("Monitor_Iter 200");
# 关闭虚质量
dyna.Set("If_Virtural_Mass 0");
# 开启从新接触更新
dyna.Set("If_Renew_Contact 1");
# 关闭瑞利阻尼
dyna.Set("If_Cal_Rayleigh 0")
# 打开paraview输出
dyna.Set("Paraview_Out 1")
# 关闭结果文件保存
dyna.Set("SaveFile_Out 0")

xc = 5.0 # 圆心x
yc = 3.0 # 圆心y
zc = 5.0 # 圆心z
rad = 0.1 # 圆半径

# 三维矩形区域，x=10,y=4,z=10,网格线之村0.3，组号1
aloopid1 = igeo.genBrickV(0.0, 0.0, 0.0, 10, 4, 10, 0.3, 1);
# 三维炸药区，圆心[xc,yc,zc],半径0.1，网格线尺寸0.04，组号2
aloopid2 = igeo.genBallV(xc, yc, zc, 0.1, 0.04, 2);
# 父区域扣除炸药区形成岩土体区域为组号1
igeo.genVolume([aloopid1, aloopid2], 1);
# 炸药区创建为2
igeo.genVolume([aloopid2], 2);
# 三维网格剖分并在当权目录下生成CDEM.msh网格文件
imeshing.genMeshByGmsh(3);

# 导入块体计算模块
blkdyn.ImportGrid("gmsh", "CDEM.msh");

# 对组1土体的之间的接触面剖分
blkdyn.CrtIFace(1, 1);
# 对组1与组2土体与炸药区之间的接触面剖分
blkdyn.CrtIFace(-1, -1);
# 打开网格更新
blkdyn.UpdateIFaceMesh();

# 设置组1为土体线弹性
blkdyn.SetModel("linear", 1);
# 组2为朗道本构
blkdyn.SetModel("Landau", 2, 2);
# 设置组1与组2的基本材料参数
blkdyn.SetMatByGroupRange(2500, 5e10, 0.25, 15e6, 10e6, 40.0, 10.0, 1, 100);

# 设置接触面的本构模型
blkdyn.SetIModel("FracE");
# 设置才接触面的材料参数
blkdyn.SetIMat(1e13, 1e13, 40.0, 15e6, 10e6);
# 设置组1与组2之间接触面的材料参数
blkdyn.SetIMatByGroupInterface(1e13, 1e13, 0.0, 0.0, 0.0, -1, -1);
# 组1与组2接触面之间的断裂能参数
blkdyn.SetIFracEnergyByGroupInterface(0.0, 0.0, -1, -1);
# 组1之间的断裂能参数
blkdyn.SetIFracEnergyByGroupInterface(100, 1000, 1, 1);

# 起爆点
apos = [[5.0, 2.7, 5.0]];
# 朗道爆源参数
blkdyn.SetLandauSource(1, 1150, 5000, 3.1e6, 3.0, 1.3333, 7e9, apos, 0.0, 10e-3);
# 将朗道爆源参数与网格组合绑定
blkdyn.BindLandauSource(1, 2, 2);

# 监测模型的接触面上弹簧的破裂度（毁伤程度）
dyna.Monitor("gvalue","gv_spring_crack_ratio");

# 关闭局部阻尼
blkdyn.SetLocalDamp(0.00);

# 设置时步，本案例档当下1e-6会计算法三
dyna.Set("Time_Step 1e-6");

# 设置侧面与底面无反射边界条件
blkdyn.SetQuietBoundByCoord(-100,100, -100,100, 9.999,10.001);
blkdyn.SetQuietBoundByCoord(-100,100, -100,100, -0.001,0.001);
blkdyn.SetQuietBoundByCoord(-0.001,0.001, -100,100, -100,100);
blkdyn.SetQuietBoundByCoord(9.999,10.001, -100,100, -100,100);
blkdyn.SetQuietBoundByCoord(-100,100,-0.001,0.001,-100,100);

# 求解 0.05s
dyna.DynaCycle(0.05);

# 导出颗粒级配
blkdyn.ExportGradationCurveByGroup(1, 1);
# 求解完成
print("Solution Finished");
```

