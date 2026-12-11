# 颗粒模块案例-扩展案例库

> 模块分类库·正文（元数据 + 源脚本）。共 7 案，序号从 001 起。
> 分类表（浏览总表）见 ../Case-Library-Classification-Table/Particle-Module-Extended-Case-Library-Classification-Table.md。

## 案例正文

### 001. 杆件中波的传播及无反射边界

> - 主/辅模块：pdyna
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：颗粒化杆件（一维颗粒链模拟杆件），波输入端与远端无反射边界
> - 载荷源/触发源/边界：正弦速度边界(ApplyDynaCondSinByCoord)输入端，ApplyQuietBoundByCoord 无反射边界
> - 做法要点：边界吸波（无反射边界）——远端设 pdyna.ApplyQuietBoundByCoord 吸收，配合近端正弦速度边界持续激振，验证波传播不受端部反射污染；未使用瑞利阻尼
> - 关注结果：沿链各点速度(pa_xvel)与应力(pa_sxx)监测，验证波形传播与吸收效果
> - 一句话定性：用颗粒链近似一维杆件，两端分别施加正弦速度激振与无反射边界，验证波传播不受端部反射影响。

```python
#子文件夹名称：杆件中波的传播及无反射边界 （子文件夹下的js文件名称：BarQuietBound.js）
#<<杆件中波的传播及无反射边界>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, PDyna
dyna = Dyna()
pdyna = PDyna()

#设置输出的间隔为500步
dyna.Set("Output_Interval 500")

#关闭虚质量计算开关
dyna.Set("If_Virtural_Mass 0")

#设置三个方向的全局重力加速度为0
dyna.Set("Gravity 0.0 0.0 0.0")

#打开单元大变形计算开关
dyna.Set("Large_Displace 1")

#打开单元接触更新开关
dyna.Set("If_Renew_Contact 1")

#设置接触容差为1cm
dyna.Set("Contact_Detect_Tol 1e-2")

#设置计算时步为5e-5
dyna.Set("Time_Step 1e-6")

#从GiD导入颗粒
pdyna.Import("gid","20m1m-bar.msh")

#设置颗粒模型为脆性断裂模型
pdyna.SetModel("linear")

#设置颗粒材料参数，依次为密度、弹性模量、泊松比、抗拉强度、粘聚力、内摩擦角、局部阻尼、粘性阻尼系数（临界阻尼比）
pdyna.SetMat(2500, 3e10, 0.2, 3e7, 6e7, 36, 0.0, 0.01)

fvalue = [0.0, -10, 0.0]

#设定三个方向载荷系数
coeff = [10,0.0,0.0]
#x方向下限及上限
x = [-0.2,0.2]
#y方向下限及上限
y = [-10.0,10.0]
#z方向下限及上限
z = [-10.0,10.0]
#设定动态速度边界
pdyna.ApplyDynaCondSinByCoord("velocity", coeff[0], coeff[1], coeff[2], 0.0, 1, 2e-3, 0.0, 0.0, 1e-3, x[0], x[1], y[0], y[1], z[0], z[1])

pdyna.ApplyQuietBoundByCoord(19.8,21,-1000,1000,-1,1)

dyna.Monitor("particle","pa_xvel",0,0.5,0)
dyna.Monitor("particle","pa_xvel",5,0.5,0)
dyna.Monitor("particle","pa_xvel",10,0.5,0)
dyna.Monitor("particle","pa_xvel",15,0.5,0)
dyna.Monitor("particle","pa_xvel",20,0.5,0)

dyna.Monitor("particle","pa_sxx",0,0.5,0)
dyna.Monitor("particle","pa_sxx",5,0.5,0)
dyna.Monitor("particle","pa_sxx",10,0.5,0)
dyna.Monitor("particle","pa_sxx",15,0.5,0)
dyna.Monitor("particle","pa_sxx",20,0.5,0)

#求解2万步
dyna.DynaCycle(0.015)

#打印信息
print("Solution is ok!")
```

### 002. 破片飞散碰到飞机

> - 主/辅模块：pdyna/blkdyn,pfly,rdface
> - 问题大类/子类：3.2 爆生破片飞散
> - 工程对象/场景：爆炸壳体(WH.msh)，破片颗粒(Particles.dat)，飞机目标刚性面(SinglePlaneBound.msh)
> - 载荷源/触发源/边界：blkdyn.SetLandauSource+BindLandauSource(朗道爆源)，600m/s初速度沿60°方向(InitConditionByGroup)
> - 做法要点：多阶段衔接+块体转颗粒——阶段1：blkdyn SoftenMC+Landau起爆(pdyna模型设 none)，Solve(5000)存盘 blast.sav；阶段2：blkdyn 设 none，pdyna.InheritInfoFromBlock 继承块体速度转为破片颗粒，pfly.SetFlyPara 设带阻力飞行(Particle_Cal_Type 3)，Solve(5000)存盘 Fly.sav
> - 关注结果：破片飞散轨迹、命中飞机目标的穿透/接触结果
> - 一句话定性：朗道爆源起爆壳体产生破片，破片继承壳体速度后带阻力飞行撞击飞机刚性目标面，考察破片飞散轨迹与命中结果。

```python
#子文件夹名称：破片飞散碰到飞机 （子文件夹下的js文件名称：颗粒飞散击中目标.js）
#<<破片飞散碰到飞机>>
import os
import math
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, PDyna, PFly, RdFace
dyna = Dyna()
blkdyn = BlkDyn()
pdyna = PDyna()
pfly = PFly()
rdface = RdFace()

##################################################网格导入
#重力方向必须Y轴负半轴，Y方向为重力方向
dyna.Set("Gravity 0 -9.8 0")

dyna.Set("Large_Displace 1")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Contact_Detect_Tol 2.0e-3")

dyna.Set("Output_Interval 500")

dyna.Set("Block_Soften_Value 0.2 0.2")

dyna.Set("If_Cal_Particle 0")

rdface.Import(2, "SinglePlaneBound.msh")

blkdyn.ImportGrid("gid", "WH.msh")

##################################################################块体、界面信息栏
#设置单元本构模型为线弹性模型
blkdyn.SetModel("linear")
#设置炸药参数density young poisson cohesion tension friction dilation
blkdyn.SetMat(1800, 3e9, 0.24, 3e5, 1e5, 0, 0, 2)
#设置侧壁破片参数（钢）-等效层
blkdyn.SetMat(9000, 4e11, 0.3, 800e5, 800e5, 0, 0, 1)

####600m/s初速度
#定义三个方向基础值

Vel = 600.0
sita = 60.0 / 180.0 * 3.1415926

VelX = Vel * math.cos(sita)
VelY = -Vel * math.sin(sita)

values = [VelX , VelY, 0]
#定义变化梯度
gradient = [0, 0, 0, 0, 0, 0, 0, 0, 0]
#将组号1到3范围内的节点速度初始化为设定值
blkdyn.InitConditionByGroup("velocity", values[0], values[1], values[2], gradient, 1, 3)

#设置阻尼为0
blkdyn.SetLocalDamp(0.01)

#施加重力
blkdyn.ApplyGravity()

#设置炸药参数
blkdyn.SetLandauSource(1, 1800, 8070, 5.67e6, 3.0, 1.3333, 36.7e9, [[5,20,-7.5]], 0.0, 100)
#将各组号单元与对应的的Landau爆源模型序号绑定
blkdyn.BindLandauSource(1, 2, 2)

###############################################################颗粒(破片)网格导入
pdyna.Import("pdyna", "Particles.dat")

###############################################################颗粒信息栏
#脆断模型
pdyna.SetModel("brittleMC")
#密度 弹模 泊松比 抗拉强度 粘聚力 内摩擦角 局部阻尼系数 粘性阻尼系数
pdyna.SetMat(16930, 4.1e11, 0.2, 0, 0, 30, 0.0, 0.0)

##################################################
#######################起爆计算，速度进入平台期
dyna.Set("Time_Step 1e-7")

blkdyn.SetModel("SoftenMC")
blkdyn.SetModel("Landau", 2)
pdyna.SetModel("none")

dyna.Solve(5000)

dyna.Save("blast.sav")

##############################################
#飞行计算
dyna.Set("Output_Interval 100")
pdyna.InheritInfoFromBlock(1,15)

blkdyn.SetModel("none")
pdyna.SetModel("brittleMC")

dyna.Set("Mechanic_Cal 0")

dyna.Set("If_Cal_Particle 1")
###############################################
#1-传统颗粒流； 2-PCMM 颗粒； 3-带阻力的飞行颗粒（不进行接触更新计算）
dyna.Set("Particle_Cal_Type 3")

#设置飞行参数，空气密度，地面高程，空气阻力模式（1-常阻力，2-马赫阻力，3-雷诺阻力），阻力参数（1时为阻力系数，2为声速，3为动力粘度）
pfly.SetFlyPara( 1.069, 0.0, 2, 340.0)

dyna.Set("Time_Step 1e-5")

dyna.Solve(5000)

dyna.Save("Fly.sav")
```

### 003. 自然破片单发起爆飞散过程模拟

> - 主/辅模块：pdyna/blkdyn,pfly
> - 问题大类/子类：3.2 爆生破片飞散
> - 工程对象/场景：装药壳体(block.dat)，自然破片(Mott分布生成)，(draw 绘图靶板圆盘为可视化非物理)
> - 载荷源/触发源/边界：blkdyn.SetLandauSource+BindLandauSource(朗道爆源)
> - 做法要点：炸药起爆分三步+多阶段衔接+FEM-DEM转化——朗道源定义→BindLandauSource绑定装药组→默认起爆时序；阶段1 blkdyn起爆(pdyna none)Solve(10000)存 blast.sav；阶段2 pdyna.InheritInfoFromBlock速度继承+pfly带阻力飞行，其中破片群由 pfly.CalShellMass/CalChargeRatio 结合格尼公式与 Mott 分布手工计算后 pfly.GenFragments 生成
> - 关注结果：破片数量、平均初速误差、靶板穿透统计
> - 一句话定性：基于格尼公式与Mott分布生成自然破片群，朗道爆源起爆装药壳体后破片继承速度带阻力飞行，统计破片数量、初速误差与靶板穿透。

```python
#子文件夹名称：自然破片单发起爆飞散过程模拟 （子文件夹下的js文件名称：ziran.js）
#<<自然破片单发起爆飞散过程模拟>>
import os
import math
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, PDyna, PFly
dyna = Dyna()
blkdyn = BlkDyn()
pdyna = PDyna()
pfly = PFly()

#################################################公共接口设置
#重力方向必须Y轴负半轴，Y方向为重力方向
dyna.Set("Gravity 0 -9.8 0")

dyna.Set("Large_Displace 1")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 0")

dyna.Set("Renew_Interval 100")

dyna.Set("Contact_Detect_Tol 2.0e-3")

dyna.Set("Block_Soften_Value 0.2 0.2")

dyna.Set("If_Cal_Particle 0")

#导入ANSYS类型的块体网格
blkdyn.ImportGrid("ansys", "block.dat")

#########################################################块体信息栏
#设置单元本构模型为线弹性模型
blkdyn.SetModel("linear")
#设置炸药参数density young poisson cohesion tension friction dilation
blkdyn.SetMat(1700, 3e9, 0.24, 3e5, 3e5, 0, 0, 1)
#设置侧壁破片参数（钢）-等效层
blkdyn.SetMat(7800, 2e11, 0.3, 10e6, 10e6, 0, 0, 2)

#设置阻尼为0
blkdyn.SetLocalDamp(0.0)

#施加重力
#blkdyn.ApplyGravity()

#############################################################爆炸载荷设定
#设置全局的朗道爆源模型：序号、装药密度、爆速、爆热、初始段绝热指数、第二段绝热指数、波阵面上的压力、点火点位置、点火时间、持续时间
pos = [4.06192, 0, 0]
blkdyn.SetLandauSource(1, 1700, 7104, 4.6e6, 3.0, 1.3333, 21.4e9, [pos], 0.0, 100)
#将各组号单元与对应的的Landau爆源模型序号绑定
blkdyn.BindLandauSource(1, 1, 1)

#########################################################颗粒(破片)网格生成及导入
#############################################需要输入的参数
#炸药组号
iChargeGrp = 1

#壳体组号
iShellGrpL    = 2
iShellGrpU    = 2

#全弹一段，只能为1及0。如果为1，表示一段，如果为0，表示多段
#如果1段，不需要输入轴线坐标
OneSegOption = 0

#全弹所分段数
nSegs = 2

#轴线第一点坐标
afEnd1 = []
afEnd1.append([3.15315,0,0])
afEnd1.append([3.36297,0,0])
#轴线第二点坐标
afEnd2 = []
afEnd2.append([3.36297,0,0])
afEnd2.append([4.06192,0,0])

#壳体初始半径，外径（单位：cm）
a0 = []
a0.append(10)
a0.append(20)

#初始壳体厚度（单位：cm）
delta0 = []
delta0.append(3)
delta0.append(3)

#壳体内径（单位：cm）
d0 = []
d0.append(6)
d0.append(17)

#炸药爆速（单位：km/s）
De = 7.104

#炸药密度（单位：kg/m3）
chargDens = 1700.0

#壳体密度（单位：kg/m3）
ShellDens = 7800.0

#炸药参数A，对CompB炸药，取0.32
Ap  = 0.32

#断裂应变（比例系数，通常1.5-2）（无单位）
epslon = 1.5

#破碎比能，钢14.7（无单位）
W = 14.7
#############################################需要输入的参数

for iseg in range(nSegs):
    #该段壳体总质量
    M = 0.0
    #装药比（药比壳体）
    beta = 0.0
    if OneSegOption == 1:
        M = pfly.CalShellMass( ShellDens, iShellGrpL, iShellGrpU)
        beta = pfly.CalChargeRatio( chargDens / ShellDens, iChargeGrp)
    else:
        M = pfly.CalShellMass( ShellDens, iShellGrpL, iShellGrpU, afEnd1[iseg],afEnd2[iseg])
        beta = pfly.CalChargeRatio( chargDens / ShellDens, iChargeGrp, afEnd1[iseg], afEnd2[iseg])

    print("该段壳体总质量为： " + str(M) + "(kg)")
    print("该段壳体装药比为： " + str(beta))

    #格尼系数，格尼比能
    sqrt_2E = 0.52 + 0.28 * De
    #初速度 (m/s)
    v0 = sqrt_2E * math.sqrt(beta / (1.0 + 0.5 * beta)) * 1000.0
    #壳体破碎时半径
    af = a0[iseg] * epslon
    #壳体破碎时厚度
    delta = delta0[iseg] / epslon
    #破片平均质量
    averM = 82.2 * math.pow(ShellDens / 1000.0, 1.0 / 3.0) * math.pow(af, 4.0/3.0) * math.pow(W, 2.0 / 3.0) * delta / math.pow(v0, 4.0 / 3.0)
    #破片总数量
    TotalNo = round(M * 1000.0 / averM)

    #mott分布u值
    mut = Ap * (  delta0[iseg] * math.pow((d0[iseg] + delta0[iseg]), 3.0 / 2.0 ) / d0[iseg] ) * math.sqrt(1.0 + 0.5 * beta)
    #乘以1e-3，单位kg
    mu = mut * mut * 1e-3

    print("总破片数为： " + str(TotalNo))
    print("mu为： " + str(mu)  + "  kg")

    pfly.GenFragments(ShellDens, TotalNo, mu, 1e-8, 1e-8, iShellGrpL, iShellGrpU, afEnd1[iseg], afEnd2[iseg])

pdyna.Export("par.dat")
#########################################################颗粒(破片)网格生成及导入

#########################################################颗粒信息栏
#脆断模型
pdyna.SetModel("brittleMC")
#密度 弹模 泊松比 抗拉强度 粘聚力 内摩擦角 局部阻尼系数 粘性阻尼系数
pdyna.SetMat(7800, 2.06e11, 0.3, 0, 0, 30, 0.0, 0.0)

#########################################################设置监测点
dyna.Monitor("block", "magvel", 3.12315, 0, 0)
dyna.Monitor("block", "magvel", 3.22453, 0.106093, 0)
dyna.Monitor("block", "magvel", 3.34251, 0.198309, 0)
dyna.Monitor("block", "magvel", 3.50034, 0.2, 0)
dyna.Monitor("block", "magvel", 3.64823, 0.2, 0)
dyna.Monitor("block", "magvel", 3.79613, 0.2, 0)
dyna.Monitor("block", "magvel", 3.94402, 0.2, 0)
dyna.Monitor("block", "magvel", 4.09192, 0.2, 0)

################################################
########################起爆计算，速度进入平台期
dyna.Set("Time_Step 5e-8")

blkdyn.SetModel("softenMC")
blkdyn.SetModel("Landau", 1)

dyna.Set("Output_Interval 500")
dyna.Solve(10000)
dyna.Save("blast.sav")
#dyna.Restore("blast.sav")

################################################
################################################
###########飞行计算
dyna.Set("Output_Interval 1000")
pdyna.InheritInfoFromBlock(1,15,0)

#blkdyn.SetModel("none")
pdyna.SetModel("brittleMC")

dyna.Set("Mechanic_Cal 0")

dyna.Set("If_Cal_Particle 1")
#1-传统颗粒流； 2-PCMM 颗粒； 3-带阻力的飞行颗粒（不进行接触更新计算）
dyna.Set("Particle_Cal_Type 3")

#设置飞行参数，空气密度，地面高程，空气阻力模式（1-常阻力，2-马赫阻力，3-雷诺阻力），阻力参数（1时为阻力系数，2为声速，3为动力粘度）
pfly.SetFlyPara( 1.069, -2, 2, 340.0)

#根据尺寸比例，对自然破片的迎风面积及阻力系数取值进行修正
pfly.FragShapeCorrect (5.0,3.0,1.0)

pfly.CrtPeneTarget( 3.61, 0, 0, 5 , -2, 0)
pfly.CrtPeneTarget( 3.61, 0, 0, 10, -2, 0)
pfly.CrtPeneTarget( 3.61, 0, 0, 15, -2, 0)
pfly.CrtPeneTarget( 3.61, 0, 0, 20, -2, 0)
pfly.CrtPeneTarget( 3.61, 0, 0, 25, -2, 0)
#设置可穿透靶板，靶板中心坐标，靶板半径，靶板高度下限及上限
for i in range(20):
   pfly.CrtPeneTarget( 3.61, 0, 0, 30 + i * 20, -2, 0)

dyna.Set("Time_Step 1e-4")

dyna.Solve(10000)

dyna.Save("Fly.sav")
#dyna.Restore("Fly.sav")

#可穿透靶板信息输出:飞散角、临界能量、每平方米上的颗粒数、导出文件
pfly.ExportPeneTargetInfo( 129, 78, 1.0 / 56.0 ,1 )

#设置圆盘信息

x0 = 3.61
z0 = 0

Length = 600

cita = 0
while cita < 180:
    x1 = x0 + Length * math.cos(cita / 180 * math.pi)
    x2 = x0 - Length * math.cos(cita / 180 * math.pi)

    z1 = z0 + Length * math.sin(cita / 180 * math.pi)
    z2 = z0 - Length * math.sin(cita / 180 * math.pi)


    cita += 30

ilength = 50
while ilength <= Length:
    cita1 = 0
    while cita1 < 360:
        cita2 = cita1 + 5

        x1 = x0 + ilength * math.cos(cita1 / 180 * math.pi)
        z1 = z0 + ilength * math.sin(cita1 / 180 * math.pi)

        x2 = x0 + ilength * math.cos(cita2 / 180 * math.pi)
        z2 = z0 + ilength * math.sin(cita2 / 180 * math.pi)


        cita1 += 5

    ilength += 100

```

### 004. 预制+自然共同计算

> - 主/辅模块：pdyna/blkdyn,pfly
> - 问题大类/子类：3.2 爆生破片飞散
> - 工程对象/场景：装药套筒(model.dat)，预制破片(par_yuzhi.dat导入)，自然破片(GenFragments生成)
> - 载荷源/触发源/边界：blkdyn.SetLandauSource+BindLandauSource(朗道爆源，套筒组绑定)
> - 做法要点：炸药起爆分三步+多阶段衔接+FEM-DEM转化——朗道源定义→绑定装药组→默认起爆时序；阶段1起爆(pdyna none)Solve(10000)存 blast.sav；阶段2 InheritInfoFromBlock速度继承(叠加已导入的预制破片)+pfly飞行统计，其中手动 for 循环 GetParticleValue 统计破片平均初速并与理论值比对误差
> - 关注结果：破片平均初速及误差、飞行统计、靶板命中
> - 一句话定性：预制破片与自然生成破片共同参与装药套筒起爆后的飞行统计，校验破片平均初速与理论值的误差。

```python
#子文件夹名称：预制+自然共同计算 （子文件夹下的js文件名称：预制+自然.js）
#<<预制+自然共同计算>>
import os
import math
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, PDyna, PFly
dyna = Dyna()
blkdyn = BlkDyn()
pdyna = PDyna()
pfly = PFly()

##################################################公共接口设置
dyna.Clear()


dyna.Set("Mechanic_Cal 1")

#重力方向必须Y轴负半轴，Y方向为重力方向
dyna.Set("Gravity 0 -9.8 0")

dyna.Set("Large_Displace 1")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Renew_Interval 100")

dyna.Set("Contact_Detect_Tol 2.0e-3")
######################################
#dyna.Set("Particle_Renew_Interval 100")
######################################

dyna.Set("Output_Interval 500")

dyna.Set("Block_Soften_Value 0.2 0.2")

dyna.Set("If_Cal_Particle 0")

#块体网格导入
blkdyn.ImportGrid("ansys", "model.dat")

#将设定坐标范围内的自由表面设置为接触面
blkdyn.CrtBoundIFaceByCoord(-1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
#更新接触面网格
blkdyn.UpdateIFaceMesh()

#块体、界面信息栏
#设置单元本构模型为线弹性模型
blkdyn.SetModel("linear")
#设置套筒参数 套筒为30CrMnSiA，950mpa
blkdyn.SetMat(7850, 1e11, 0.3, 950e6, 950e6, 0, 0, 1)
#设置预制破片等效层参数 钨破片
blkdyn.SetMat(18100, 1e11, 0.3, 1100e6, 1100e6, 0, 0, 2)
#设置自然破片等效层参数 50SiMnVB，1300mpa
blkdyn.SetMat(10000, 1e11, 0.3, 1300e6, 1300e6, 0, 0, 3)
#设置引信室材料参数
blkdyn.SetMat(5000, 1e10, 0.3, 100e6, 100e6, 0, 0, 4)
#设置炸药参数density young poisson cohesion tension friction dilation
blkdyn.SetMat(1750, 1e9, 0.3, 800e6, 800e6, 0, 0, 5)

#设置接触面模型
#设置接触面参数
blkdyn.SetIStrengthByElem()
blkdyn.SetIStiffByElem(10)

#设置阻尼为0
blkdyn.SetLocalDamp(0.0)

#施加重力

#爆炸载荷设定
#设置全局的朗道爆源模型
pos1 = [0, 0.361, 0]
blkdyn.SetLandauSource(1, 1750, 7120, 6.276e6, 3.0, 1.3333, 31e9, [pos1], 0.0, 1)
#将各组号单元与对应的的Landau爆源模型序号绑定
blkdyn.BindLandauSource(1, 5, 5)

############################################################颗粒(破片)网格导入
#################################################颗粒(破片)网格生成及导入
#############################################需要输入的参数
#炸药组号
iChargeGrp = 5

#壳体组号
iShellGrpL    = 3
iShellGrpU    = 3

#全弹一段
OneSegOption = 0
#如果1段，不需要输入轴线坐标

#全弹所分段数
nSegs = 4

#轴线第一点坐标
afEnd1 = []
afEnd1.append([0.000000, 0.018, 0])
afEnd1.append([0.000000, 0.133, 0])
afEnd1.append([0.000000, 0.216, 0])
afEnd1.append([0.000000, 0.303, 0])
#轴线第二点坐标
afEnd2 = []
afEnd2.append([0.000000, 0.133, 0])
afEnd2.append([0.000000, 0.216, 0])
afEnd2.append([0.000000, 0.303, 0])
afEnd2.append([0.000000, 0.371, 0])

#各个分段端点处的内外半径
#壳体初始半径，外径（单位：cm）
a0_nSegs = [5.00, 5.00, 4.60, 4.60, 3.45]

#壳体内径（单位：cm）
d0_nSegs = [3.75, 3.75, 3.75, 3.75, 2.65]

#########################各个分段端点处的内外半径
#壳体初始平均半径，外径（单位：cm）
a0 = []
a0.append((a0_nSegs[0] + a0_nSegs[1]) / 2.0)
a0.append((a0_nSegs[1] + a0_nSegs[2]) / 2.0)
a0.append((a0_nSegs[2] + a0_nSegs[3]) / 2.0)
a0.append((a0_nSegs[3] + a0_nSegs[4]) / 2.0)

#壳体初始平均内径（单位：cm）
d0 = []
d0.append((d0_nSegs[0] + d0_nSegs[1]) / 2.0)
d0.append((d0_nSegs[1] + d0_nSegs[2]) / 2.0)
d0.append((d0_nSegs[2] + d0_nSegs[3]) / 2.0)
d0.append((d0_nSegs[3] + d0_nSegs[4]) / 2.0)

#初始壳体厚度（单位：cm）
delta0 = []
delta0.append((a0[0] - d0[0])*0.75)
delta0.append((a0[1] - d0[1]))
delta0.append((a0[2] - d0[2]))
delta0.append((a0[3] - d0[3]))

#炸药爆速（单位：km/s）
De = 7.084

#炸药密度（单位：kg/m3）
chargDens = 1630

#壳体密度（单位：kg/m3）
ShellDens = 7850.0

#炸药参数A，对CompB炸药，取0.32
Ap  = 0.32

#断裂应变
epslon = 1.5

#破碎比能，钢14.7
W = 14.7

#############################################需要输入的参数
for iseg in range(nSegs):
    #该段壳体总质量
    #装药比（药比壳体）
    M = 0.0
    beta = 0.0
    if OneSegOption == 1:
        M = pfly.CalShellMass( ShellDens, iShellGrpL, iShellGrpU)
        beta = pfly.CalChargeRatio( chargDens / ShellDens, iChargeGrp)
    else:
        M = pfly.CalShellMass( ShellDens, iShellGrpL, iShellGrpU, afEnd1[iseg],afEnd2[iseg])
        beta = pfly.CalChargeRatio( chargDens / ShellDens, iChargeGrp, afEnd1[iseg], afEnd2[iseg])

    print("该段壳体总质量为： " + str(M) + "(kg)")
    print("该段壳体装药比为： " + str(beta))

    #格尼系数，格尼比能
    sqrt_2E = 0.52 + 0.28 * De
    #初速度 (m/s)
    v0 = sqrt_2E * math.sqrt(beta / (1.0 + 0.5 * beta)) * 1000.0
    #壳体破碎时半径
    af = a0[iseg] * epslon
    #壳体破碎时厚度
    delta = delta0[iseg] / epslon
    #破片平均质量
    averM = 82.2 * math.pow(ShellDens / 1000.0, 1.0 / 3.0) * math.pow(af, 4.0/3.0) * math.pow(W, 2.0 / 3.0) * delta / math.pow(v0, 4.0 / 3.0)
    #破片总数量
    TotalNo = round(M * 1000.0 / averM)

    #mott分布u值
    mut = Ap * (  delta0[iseg] * math.pow((d0[iseg] + delta0[iseg]), 3.0 / 2.0 ) / d0[iseg] ) * math.sqrt(1.0 + 0.5 * beta)
    #乘以1e-3，单位kg
    mu = mut * mut * 1e-3
    # print("v0： " + v0);
    # print("af： " + af);
    # print("averM： " + averM);
    # print("delta： " + delta);

    print("总破片数为： " + str(TotalNo))
    print("mu为： " + str(mu)  + "  kg")
    print("破片总质量为： " + str(mu * TotalNo))

    pfly.GenFragments(ShellDens, TotalNo, mu, 1e-11, 1e-11, iShellGrpL, iShellGrpU, afEnd1[iseg], afEnd2[iseg])

pdyna.Export("par_ziran.dat")

pdyna.Import("pdyna", "par_yuzhi.dat")

############################################################颗粒(破片)网格生成及导入
#颗粒信息栏
#脆断模型
pdyna.SetModel("brittleMC")
#密度 弹模 泊松比 抗拉强度 粘聚力 内摩擦角 局部阻尼系数 粘性阻尼系数
pdyna.SetMat(18100, 3e11, 0.3, 0, 0, 30, 0.0, 0.0)

#设置监测点
dyna.Monitor("block", "magvel", 0.0500000, 0.036000, 0)
dyna.Monitor("block", "magvel", 0.0500000, 0.151000, 0)
dyna.Monitor("block", "magvel", 0.0495917, 0.258300, 0)
dyna.Monitor("block", "magvel", 0.0387153, 0.351147, 0)

##################################################
#起爆计算，速度进入平台期
dyna.Set("Time_Step 3e-8")

blkdyn.SetModel("softenMC")
blkdyn.SetModel("Landau", 5)
pdyna.SetModel("none")

dyna.Solve(10000)
dyna.Save("blast.sav")
# dyna.Restore("blast.sav")

##############################################
###############################################

#飞行计算
dyna.Set("Output_Interval 50")
pdyna.InheritInfoFromBlock(1,11)

#统计破片平均初速
nPars = round(dyna.GetValue("Total_Particle_Num"))

fAveVel = 0.0
iIndex = 0

for ip in range(1, nPars + 1):
    vx = pdyna.GetParticleValue(ip, "Velocity", 1)
    vy = pdyna.GetParticleValue(ip, "Velocity", 2)
    vz = pdyna.GetParticleValue(ip, "Velocity", 3)
    fMagVel = math.sqrt(vx * vx + vy * vy + vz * vz)

    fAveVel += fMagVel

fAveVel = fAveVel / nPars

#####################################################统计破片平均初速

blkdyn.SetModel("none")
pdyna.SetModel("brittleMC")

dyna.Set("Mechanic_Cal 0")

dyna.Set("If_Cal_Particle 1")
#1-传统颗粒流； 2-PCMM 颗粒； 3-带阻力的飞行颗粒（不进行接触更新计算）
dyna.Set("Particle_Cal_Type 3")

#设置飞行参数
pfly.SetFlyPara( 1.069, -20, 2, 340.0)

#设置预制破片
pfly.SetShapePara(2, 2.48e-3, 1.158e-3, 24.94e-6, 1, 1)

#自然破片的等效半径、等效质量在生成阶段已经存到了内存当中

#根据尺寸比例修正
pfly.FragShapeCorrect(5.0, 3.0, 1.0, 4, 3, 3)
#前三个为尺寸比例、破片形状（菱形）、组号上下限

#设置可穿透靶板
half_val = 0.371/2.0
pfly.CrtPeneTarget(0, half_val, 0, 3, half_val-10, half_val+10)
pfly.CrtPeneTarget(0, half_val, 0, 5, half_val-10, half_val+10)
pfly.CrtPeneTarget(0, half_val, 0, 8, half_val-10, half_val+10)
pfly.CrtPeneTarget(0, half_val, 0, 10, half_val-10, half_val+10)
pfly.CrtPeneTarget(0, half_val, 0, 12, half_val-10, half_val+10)
pfly.CrtPeneTarget(0, half_val, 0, 15, half_val-10, half_val+10)

dyna.Set("Time_Step 5e-5")

dyna.Solve()

dyna.Save("Fly.sav")
#dyna.Restore("Fly.sav")

#可穿透靶板信息输出
pfly.ExportPeneTargetInfo( 0.1, 78, 1.0 / 56.0, 1)

#打印平均初速
fE1 = abs(fAveVel - 1470) / 1470
print("The average velocity is: " + str(fAveVel) + ", the error is: " + str(fE1))

#设置圆盘信息

x0 = 0.0
z0 = 0.0

Length = 40

cita = 0
while cita < 180:
    x1 = x0 + Length * math.cos(cita / 180 * math.pi)
    x2 = x0 - Length * math.cos(cita / 180 * math.pi)

    z1 = z0 + Length * math.sin(cita / 180 * math.pi)
    z2 = z0 - Length * math.sin(cita / 180 * math.pi)


    cita += 30

ilength = 10
while ilength <= Length:
    cita1 = 0
    while cita1 < 360:
        cita2 = cita1 + 5

        x1 = x0 + ilength * math.cos(cita1 / 180 * math.pi)
        z1 = z0 + ilength * math.sin(cita1 / 180 * math.pi)

        x2 = x0 + ilength * math.cos(cita2 / 180 * math.pi)
        z2 = z0 + ilength * math.sin(cita2 / 180 * math.pi)


        cita1 += 5

    ilength += 10

```

### 005. 预制破片双发起爆飞散过程模拟

> - 主/辅模块：pdyna/blkdyn,pfly
> - 问题大类/子类：3.2 爆生破片飞散
> - 工程对象/场景：双发装药(2_0.01.dat)，预制破片(Ball_2_0.01.dat导入)
> - 载荷源/触发源/边界：双点位置 blkdyn.SetLandauSource(pos数组两点)+BindLandauSource
> - 做法要点：炸药起爆分三步(双点朗道源)+多阶段衔接+FEM-DEM转化——双点源定义→绑定装药组→默认起爆时序，Solve(10000)存 blast.sav；InheritInfoFromBlock速度继承+pfly.SetShapePara设破片形状参数+多组CrtPeneTarget靶板+飞行Solve()存 Fly.sav
> - 关注结果：预制破片飞散、靶板命中统计
> - 一句话定性：双点朗道源同时起爆装药驱动预制破片飞散，统计多层靶板的命中情况。

```python
#子文件夹名称：预制破片双发起爆飞散过程模拟 （子文件夹下的js文件名称：yuzhi2.js）
#<<预制破片双发起爆飞散过程模拟>>
import os
import math
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, PDyna, PFly, RdFace
dyna = Dyna()
blkdyn = BlkDyn()
pdyna = PDyna()
pfly = PFly()
rdface = RdFace()

#网格导入
#重力方向必须Y轴负半轴，Y方向为重力方向
dyna.Set("Gravity 0 -9.8 0")

dyna.Set("Large_Displace 1")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Contact_Detect_Tol 2.0e-3")

dyna.Set("Output_Interval 500")

dyna.Set("Block_Soften_Value 0.2 0.2")

dyna.Set("If_Cal_Particle 0")

blkdyn.ImportGrid("ansys", "2_0.01.dat")

#将设定坐标范围内的自由表面设置为接触面
blkdyn.CrtBoundIFaceByCoord(-1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
#更新接触面网格
blkdyn.UpdateIFaceMesh()

#块体、界面信息栏
#设置单元本构模型为线弹性模型
blkdyn.SetModel("linear")
#设置炸药参数density young poisson cohesion tension friction dilation
blkdyn.SetMat(1800, 3e9, 0.24, 3e5, 1e5, 0, 0, 2)
#设置侧壁破片参数（钢）-等效层
blkdyn.SetMat(9000, 4e11, 0.3, 800e5, 800e5, 0, 0, 1)

#设置接触面模型
blkdyn.SetIModel("brittleMC")
#设置接触面参数
blkdyn.SetIMat(5e11, 5e11, 0.01, 0, 0)
blkdyn.SetIStiffByElem(100)
blkdyn.SetIStrengthByElem()

#设置阻尼为0
blkdyn.SetLocalDamp(0.1)

#施加重力
blkdyn.ApplyGravity()

#爆炸载荷设定
#设置全局的朗道爆源模型
pos = []
for i in range(2):
    pos.append([i * 0.31, 0.0, 0])
blkdyn.SetLandauSource(1, 1800, 8070, 5.67e6, 3.0, 1.3333, 36.7e9, pos, 0.0, 100)
#将各组号单元与对应的的Landau爆源模型序号绑定
blkdyn.BindLandauSource(1, 2, 2)

#颗粒(破片)网格导入
pdyna.Import("pdyna", "Ball_2_0.01.dat")

#颗粒信息栏
#脆断模型
pdyna.SetModel("brittleMC")
#密度 弹模 泊松比 抗拉强度 粘聚力 内摩擦角 局部阻尼系数 粘性阻尼系数
pdyna.SetMat(16930, 4.1e11, 0.2, 0, 0, 30, 0.0, 0.0)

##################################################
#起爆计算，速度进入平台期
dyna.Set("Time_Step 1e-8")

blkdyn.SetModel("SoftenMC")
blkdyn.SetModel("Landau", 2)
#pdyna.SetModel("none")

dyna.Solve(10000)

dyna.Save("blast.sav")
#dyna.Restore("blast.sav")

##############################################
###############################################

#飞行计算
dyna.Set("Output_Interval 1000")
pdyna.InheritInfoFromBlock(1,15)

blkdyn.SetModel("none")
pdyna.SetModel("brittleMC")

dyna.Set("Mechanic_Cal 0")

dyna.Set("If_Cal_Particle 1")
#1-传统颗粒流； 2-PCMM 颗粒； 3-带阻力的飞行颗粒（不进行接触更新计算）
dyna.Set("Particle_Cal_Type 3")

#设置飞行参数
pfly.SetFlyPara( 1.069, -2, 2, 340.0)

#设置颗粒形状
pfly.SetShapePara(2, 4.390e-3, 4e-3, 5.024e-5, 1,1000)

#设置可穿透靶板
pfly.CrtPeneTarget(0.5772, 0, 0, 7.62, -2, 0)
pfly.CrtPeneTarget(0.5772, 0, 0, 30  , -2, 0)
for i in range(10):
   pfly.CrtPeneTarget( 0.5772, 0, 0, 100 + i * 10, -2, 0)

dyna.Set("Time_Step 1e-3")

dyna.Solve()

dyna.Save("Fly.sav")

#可穿透靶板信息输出
pfly.ExportPeneTargetInfo( 113, 78, 1.0 / 56.0 ,1 )

#设置圆盘信息

x0 = 0.15
z0 = 0

Length = 600

cita = 0
while cita < 180:
    x1 = x0 + Length * math.cos(cita / 180 * math.pi)
    x2 = x0 - Length * math.cos(cita / 180 * math.pi)

    z1 = z0 + Length * math.sin(cita / 180 * math.pi)
    z2 = z0 - Length * math.sin(cita / 180 * math.pi)


    cita += 30

ilength = 100
while ilength <= Length:
    cita1 = 0
    while cita1 < 360:
        cita2 = cita1 + 5

        x1 = x0 + ilength * math.cos(cita1 / 180 * math.pi)
        z1 = z0 + ilength * math.sin(cita1 / 180 * math.pi)

        x2 = x0 + ilength * math.cos(cita2 / 180 * math.pi)
        z2 = z0 + ilength * math.sin(cita2 / 180 * math.pi)


        cita1 += 5

    ilength += 100

```

### 006. 颗粒飞散计算1

> - 主/辅模块：pdyna/blkdyn,pfly,prepost
> - 问题大类/子类：3.2 爆生破片飞散
> - 工程对象/场景：炸药柱体(GDEM.msh)，侧壁破片等效层，环形排列预制破片颗粒(Ball.dat)
> - 载荷源/触发源/边界：blkdyn.SetLandauSource+BindLandauSource(朗道爆源)
> - 做法要点：炸药起爆分三步+多阶段衔接+FEM-DEM转化——工况1(igeo.GenCylinder几何+GenMeshByGmsh网格+imesh.genParCircle环形排列破片生成+exportPDyna导出)为纯前处理；工况2朗道源定义→绑定装药组→起爆Solve(10000)存 blast.sav，InheritInfoFromBlock速度继承+pfly飞行(SetFlyPara/SetShapePara/CrtPeneTarget)，输出靶板/地面统计信息
> - 关注结果：飞散轨迹、靶板命中统计、地面落点统计
> - 一句话定性：柱状装药起爆后，环形排列的预制破片继承速度带阻力飞行，统计靶板与地面落点命中情况。

**案例工况1**

```python
#子文件夹名称：颗粒飞散计算1 （子文件夹下的js文件名称：GenGeo.js）
#<<颗粒飞散计算1>>
import os
import math
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import igeo, imeshing
igeo = igeo()
imeshing = imeshing()

###################################################几何及网格
##########################################################
height = 2.0
length = 0.8
dout = 0.15
din  = 0.14
thick = dout - din

sizeout = 0.05
sizein  = 0.05

sloop1 = igeo.GenCylinder(-0.5 * length, height,0,0.5 * length, height,0, 0.0, dout, sizeout, sizeout, 1)

sloop2 = igeo.GenCylinder(-0.5 * length + thick, height,0,0.5 * length - thick, height,0, 0.0, din, sizein,sizein, 2)

id1 = igeo.GenVolume([sloop1, sloop2], 1)

id2 = igeo.GenVolume([sloop2], 2)

imeshing.GenMeshByGmsh(3)

#颗粒创建
#颗粒半径
prad = 0.004

#颗粒排数
rowsum = math.floor( (length - 2.0 * thick) / (prad * 2.0) )

#每排颗粒数
colsum = math.floor( 2.0 * math.pi * (din + 0.5 * thick) / (prad * 2.0) )

for i in range(rowsum):
    xcoord = -0.5 * length + thick + prad + i * 2.0 * prad

    #imeshing.GenParCircle(<iType, sGroup, TotalNo, BallRad, CircleRad, CenterX,CenterY, CenterZ, NormalX, NormalY, NormalZ >)
    igroup = i + 1

    qq = str(igroup)
    imeshing.GenParCircle(3, qq, colsum, prad, din + 0.5 * thick, xcoord, height, 0, 1, 0, 0)

imeshing.Export("pdyna","Ball.dat")
```

**案例工况2**

```python
#子文件夹名称：颗粒飞散计算1 （子文件夹下的js文件名称：颗粒飞散.js）
#<<颗粒飞散计算1>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, PDyna, PFly
dyna = Dyna()
blkdyn = BlkDyn()
pdyna = PDyna()
pfly = PFly()

height = 2.0
length = 0.8

#################################################网格导入
#重力方向必须Y轴负半轴，Y方向为重力方向
dyna.Set("Gravity 0 -9.8 0")

dyna.Set("Large_Displace 1")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Contact_Detect_Tol 2.0e-3")

dyna.Set("Output_Interval 500")

dyna.Set("Block_Soften_Value 0.2 0.2")

dyna.Set("If_Cal_Particle 0")

blkdyn.ImportGrid("gmsh", "GDEM.msh")

#侧壁破片等效层
blkdyn.SetMat(13000, 2e11, 0.3, 50e6, 50e6, 0, 0, 1)

#炸药单元
blkdyn.SetMat(1700, 1e9, 0.3, 800e6, 800e6, 0, 0, 2)

#炸药，参数
apos = [-0.5 * length, height,0]
blkdyn.SetLandauSource(1, 1700, 7957, 7e6, 3.0, 1.3333, 26e9, [apos], 0.0, 10)
blkdyn.BindLandauSource(1, 2, 2)

blkdyn.SetModel("SoftenMC", 1)
blkdyn.SetModel("Landau", 2)

pdyna.Import("pdyna","Ball.dat")
pdyna.SetModel("brittleMC")
pdyna.SetMat(17936, 4e11,  0.2,  0, 0,  30, 0.0, 0.0)

#设置监测点
for i in range(11):
    dyna.Monitor("block","yvel", -0.5 * length + i * 0.1  * length , height,0)

#################################################
########################起爆计算，速度进入平台期
#设置阻尼为0
blkdyn.SetLocalDamp(0.0)

dyna.Set("Time_Step 5e-8")

pdyna.SetModel("none")

dyna.Solve(10000)

dyna.Save("blast.sav")

###############################################
################################################
############飞行计算

pdyna.InheritInfoFromBlock(1,11)

pdyna.SetModel("brittleMC")

dyna.Set("Mechanic_Cal 0")

dyna.Set("If_Cal_Particle 1")

dyna.Set("Particle_Cal_Type 3")

#设置飞行参数，空气密度，地面高程，空气阻力模式（1-常阻力，2-马赫阻力，3-雷诺阻力），阻力参数（1时为阻力系数，2为声速，3为动力粘度）
pfly.SetFlyPara( 1.069, 0.0, 2, 340.0)

#设置颗粒形状，立方体、等效半径、等效质量、迎风面积，组号下限及上限
pfly.SetShapePara(2, 3.05e-3, 0.004380733, 37.21e-6, 1,100000)

#设置可穿透靶板，靶板中心坐标，靶板半径，靶板高度下限及上限
for i in range(10):
   pfly.CrtPeneTarget( 0, 0, 0, 200.0 + 50.0 * i, 0.0, 2.0)

dyna.Set("Time_Step 5e-4")

dyna.Solve()

dyna.Save("Fly.sav")

#可穿透靶板信息输出
pfly.ExportPeneTargetInfo( 23.0, 78, 1.0 / 56.0 ,1 )

#颗粒地面统计输出
pfly.ExportGroundStatiInfo(0.0, 0.0, 0.0, 5.0, 5.0, 20,1,10000)

#颗粒地面靶板信息输出
fx = [-100, 100]
fz = [-100, 100]
divno = [100,100]
fTargetB = [0.0, 2.0]
pfly.ExportGroundTargetInfo(78.0, fx, fz, divno, fTargetB, 1, 200000, 1)
```

### 007. 颗粒高围压局部卸载破裂运动过程模拟

> - 主/辅模块：pdyna
> - 问题大类/子类：1.3 冲击致裂与层裂
> - 工程对象/场景：高围压颗粒试样(Pdyna.dat)，四周边界，局部卸载窄条区域
> - 载荷源/触发源/边界：四面 ApplyFaceForce 高围压(50MPa)，局部 FreeVByCoord 释放约束
> - 做法要点：两阶段之间重置状态(围压加载变体)——阶段1施加四面高围压力 Solve() 存 Stage1.sav；阶段2撤销围压力改为 FixVByCoord 位移约束消除扰动 Solve() 存 Stage2.sav；阶段3 FreeVByCoord 局部释放约束+重设材料参数(降低强度/增阻尼)+切换 brittleMC 本构，dyna.DynaCycle 进入动力破裂阶段
> - 关注结果：局部卸荷后的动态破裂运动过程
> - 一句话定性：高围压平衡后局部释放约束卸荷，颗粒试样切换脆性本构进入动力破裂，考察局部卸荷引发的动态破裂运动过程。

```python
#子文件夹名称：颗粒高围压局部卸载破裂运动过程模拟 （子文件夹下的js文件名称：颗粒高围压局部卸载破裂运动过程模拟.js）
#<<颗粒高围压局部卸载破裂运动过程模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, PDyna
dyna = Dyna()
pdyna = PDyna()

dyna.Set("Mechanic_Cal 1")

dyna.Set("UnBalance_Ratio 1e-3")

dyna.Set("Gravity 0 0 0")

dyna.Set("Large_Displace 1")

dyna.Set("If_Renew_Contact 1")

dyna.Set("Renew_Interval  100")

dyna.Set("Contact_Detect_Tol  1e-5")

dyna.Set("Output_Interval 2000")

dyna.Set("Moniter_Iter 100")

dyna.Set("If_Virtural_Mass 1")

dyna.Set("SaveFile_Out  0")

dyna.Set("Virtural_Step 0.5")

pdyna.Import("pdyna","Pdyna.dat")

pdyna.SetModel("linear")

#施加颗粒与颗粒接触的材料参，依次为密度、弹性模量、泊松比、抗拉强度、粘聚力、内摩擦角、局部阻尼、粘性阻尼系数（临界阻尼比）
pdyna.SetMat(2500, 3e10, 0.25, 10e6, 20e6, 30, 0.8, 0.0)

#四周施加高围压
Face_Force1 = [50e6, 0.0, 0.0]
pdyna.ApplyFaceForce(Face_Force1[0], Face_Force1[1], Face_Force1[2], -100, 1.5e-4, -100, 100, -100, 100)

Face_Force2 = [-50e6, 0.0, 0.0]
pdyna.ApplyFaceForce(Face_Force2[0], Face_Force2[1], Face_Force2[2], 0.00985, 100, -100, 100, -100, 100)

Face_Force3 = [0.0, 50e6, 0.0]
pdyna.ApplyFaceForce(Face_Force3[0], Face_Force3[1], Face_Force3[2], -100, 100, -100, 1.5e-4, -100, 100)

Face_Force4 = [0.0, -50e6, 0.0]
pdyna.ApplyFaceForce(Face_Force4[0], Face_Force4[1], Face_Force4[2], -100, 100, 0.00985, 100, -100, 100)

dyna.Solve()
dyna.Save("Stage1.sav")

#反向加力，撤掉载荷
Face_Force1 = [-50e6, 0.0, 0.0]
pdyna.ApplyFaceForce(Face_Force1[0], Face_Force1[1], Face_Force1[2], -100, 1.5e-4, -100, 100, -100, 100)

Face_Force2 = [50e6, 0.0, 0.0]
pdyna.ApplyFaceForce(Face_Force2[0], Face_Force2[1], Face_Force2[2], 0.00985, 100, -100, 100, -100, 100)

Face_Force3 = [0.0, -50e6, 0.0]
pdyna.ApplyFaceForce(Face_Force3[0], Face_Force3[1], Face_Force3[2], -100, 100, -100, 1.5e-4, -100, 100)

Face_Force4 = [0.0, 50e6, 0.0]
pdyna.ApplyFaceForce(Face_Force4[0], Face_Force4[1], Face_Force4[2], -100, 100, 0.00985, 100, -100, 100)

#撤掉载荷后加上约束
pdyna.FixVByCoord("x", 0.0, -100, 1.5e-4, -100, 100, -100, 100)
pdyna.FixVByCoord("x", 0.0, 0.00985, 100, -100, 100, -100, 100)
pdyna.FixVByCoord("y", 0.0, -100, 100, -100, 1.5e-4, -100, 100)
pdyna.FixVByCoord("y", 0.0, -100, 100, 0.00985, 100, -100, 100)

dyna.Solve()
dyna.Save("Stage2.sav")

#局部卸载
pdyna.FreeVByCoord("x", -100, 1.5e-4, 3.5e-3, 6.5e-3, -100, 100)

#重新设置阻尼
pdyna.SetMat(2500, 3e10, 0.25, 1e6, 1e6, 30, 0.0, 0.1)

pdyna.SetModel("brittleMC")

dyna.Set("If_Virtural_Mass 0")

dyna.Set("Time_Now  0")

dyna.Set("Time_Step  1e-6")

dyna.TimeStepCorrect()

dyna.DynaCycle(1e-4)

print("Completed!")
```

