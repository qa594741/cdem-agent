# 冲击波模块案例库

> 模块分类库·正文（元数据 + 源脚本）。共 10 案，序号从 001 起。
> 分类表（浏览总表）见 ../Case-Library-Classification-Table/Shock-Wave-Module-Case-Library-Classification-Table.md。

## 案例正文

### 001. 三维气罐爆炸

> - 主/辅模块：skwave
> - 问题大类/子类：5.1 冲击波流场传播
> - 工程对象/场景：三维气罐（球形高压气体区+固体壳体+开口通道），三维流场网格
> - 载荷源/触发源/边界：两层球形初始化(InitBySphere)构造固体壳内高压气源与外部常压环境，SetSolidBySphere/SetSolid定义固体壳与通道几何
> - 做法要点：气体爆源直接初始化（只需构造几何+初始化两步，区别于固体炸药的起爆分三步）——通过SetSolid系列直接构造固壁边界几何，再用InitBySphere分层设定高压气体初始状态触发冲击波传播，无需绑定装药组和起爆时序（气体直接初始化，非炸药JWL起爆）
> - 关注结果：压力场、三维波传播过程、流场响应
> - 一句话定性：三维高压气罐经壳体开口通道向外释放，形成冲击波传播的流场模拟。

```python
#子文件夹名称：三维气罐爆炸 （子文件夹下的js文件名称：气罐爆炸.js）
#<<三维气罐爆炸>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Set("Output_Interval 500")
dyna.Set("Time_Step 1e-5")

skwave.DefMesh(3, [10, 10, 10], [50, 50, 50], [0, 0, 0])

skwave.SetSolidBySphere(1, [5,5,5], 2)
skwave.SetSolidBySphere(0, [5,5,5], 1.6)
skwave.SetSolid(0, [4.6, 5.4], [4.6, 5.4], [5, 11])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0, 0], 100.0)

skwave.InitBySphere(1e8, 100, [0,0,0], [5, 5, 5], 1.8)

dyna.DynaCycle(1e-2)

print("求解完成")
```

### 002. 三维流固耦合

> - 主/辅模块：skwave/blkdyn
> - 问题大类/子类：5.2 结构受爆流固加载
> - 工程对象/场景：三维结构（ansys导入网格），冲击波流场，继承固体边界
> - 载荷源/触发源/边界：球形高压源InitBySphere(1e9,1000,...)，blkdyn结构底部FixV约束，skwave.InheritSolid()将blkdyn几何继承为流场固壁边界
> - 做法要点：波场-固体加载桥接（skwave主、blkdyn辅，非真流固耦合主体）——DefMesh后调用InheritSolid()把blkdyn结构外形继承为skwave固壁，再InitBySphere设置爆源触发冲击波对结构加载，配合If_Renew_Contact/Interface_Soften_Value/Solid_Cal_Mode等全局开关支持结构响应
> - 关注结果：结构动力响应、压力场、流固加载效果
> - 一句话定性：冲击波流场继承结构外形为固壁边界，对三维结构施加爆炸冲击加载，考察结构动力响应。

```python
#子文件夹名称：三维流固耦合 （子文件夹下的js文件名称：流固简单耦合.js）
#<<三维流固耦合>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, Skwave
dyna = Dyna()
blkdyn = BlkDyn()
skwave = Skwave()

dyna.Set("Output_Interval 500")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Gravity 0 0 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Interface_Soften_Value 3e-3 3e-3")
dyna.Set("Solid_Cal_Mode 2")

blkdyn.ImportGrid("ansys","Bulid.dat")

blkdyn.SetModel("MC")
blkdyn.SetMat(2500, 3e10, 0.25, 6e6, 5e6, 35, 15)
blkdyn.SetIModel("SSMC")
blkdyn.SetIMat(1e12, 1e12, 35, 6e6, 5e6)

blkdyn.FixV("xyz", 0, "z", -3, -0.299)
blkdyn.SetLocalDamp(0.01)

##### x  -0.2 18.09   y  -0.4  10.39   z:  -0.3  3.5
skwave.DefMesh(3, [19, 11, 4.7 ], [160, 90, 35], [-0.4, -0.5, -0.6])
skwave.InheritSolid()

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0,0], 1000.0)

skwave.InitBySphere(1e9, 1000, [0,0,0], [8.95, 3.3, 2.0], 0.3)

dyna.Set("Time_Step 2e-6")
dyna.DynaCycle(0.1)

print("求解完成")
```

### 003. 二维模拟-冲击波反射

> - 主/辅模块：skwave
> - 问题大类/子类：5.1 冲击波流场传播
> - 工程对象/场景：二维流场，多段固体墙面，压力/密度监测点
> - 载荷源/触发源/边界：三段SetSolid构造反射墙面，球形高压源InitBySphere(1e9,100,...)
> - 做法要点：边界吸波的反向——本案未设吸波边界，而是靠SetSolid固壁边界产生冲击波反射，配合dyna.Monitor在三处布设密度/压力时程监测，不属于常见必配组合典型套用，属固壁反射响应观测
> - 关注结果：反射波密度/压力时程
> - 一句话定性：二维流场中冲击波遇多段固壁墙面产生反射，监测反射波密度、压力时程。

```python
#子文件夹名称：二维模拟-冲击波反射 （子文件夹下的js文件名称：冲击波爆炸在墙面处的反射.js）
#<<二维模拟-冲击波反射>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Set("Time_Step 1e-6")
dyna.Set("Output_Interval 100")

skwave.DefMesh(2, [10, 10, 0], [200, 200, 0], [0, 0, 0])

skwave.SetSolid(1, [8, 9], [2, 8], [-1, 1])
skwave.SetSolid(1, [2, 9], [1, 2], [-1, 1])
skwave.SetSolid(1, [2, 9], [8, 9], [-1, 1])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0, 0], 100.0)

skwave.InitBySphere(1e9, 100, [0,0,0], [5, 5, 0], 0.5)

dyna.Monitor("skwave","sw_dens", 1, 5, 0)
dyna.Monitor("skwave","sw_dens", 2, 5, 0)
dyna.Monitor("skwave","sw_dens", 3, 5, 0)

dyna.Monitor("skwave","sw_pp", 1, 5, 0)
dyna.Monitor("skwave","sw_pp", 2, 5, 0)
dyna.Monitor("skwave","sw_pp", 3, 5, 0)

dyna.DynaCycle(1e-2)

print("求解完成")
```

### 004. 冲击波入流条件设置

> - 主/辅模块：skwave/tools
> - 问题大类/子类：5.1 冲击波流场传播
> - 工程对象/场景：二维/三维冲击波网格，入流边界，固体障碍
> - 载荷源/触发源/边界：skwave.SetInflow在指定边界位置及区域设定密度/速度/压力入流条件，SetSolid构造固体障碍
> - 做法要点：入流边界参数设置——通过SetInflow(nId,iActFlag,iBoundPos,fDens,fVel,fPres,nRegionType,aRegionV)在边界指定区域持续注入高压高速气流，作为流场加载源（非爆源起爆式加载），含2D/3D两个工况对比不同边界位置与区域参数写法
> - 关注结果：入流条件效果、压力/密度监测时程
> - 一句话定性：在2D与3D流场边界上设置持续入流条件（密度、速度、压力），考察流场响应。

**案例工况1**

```python
#子文件夹名称：冲击波入流条件设置 （子文件夹下的js文件名称：冲击波入流条件--2D.js）
#<<冲击波入流条件设置>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Set("Time_Step 1e-5")
dyna.Set("Output_Interval 200")

skwave.DefMesh(2, [10, 10, 0], [100, 100, 0], [0, 0, 0])

skwave.SetSolid(1, [4, 6], [4, 6], [-1, 1])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0, 0], 100.0)

skwave.SetInflow(1, 1, 3, 130, 1000, 1e7, 3, [5,0,0,2])

dyna.Monitor("skwave","sw_dens", 1, 5, 0)
dyna.Monitor("skwave","sw_dens", 2, 5, 0)
dyna.Monitor("skwave","sw_dens", 3, 5, 0)

dyna.Monitor("skwave","sw_pp", 1, 5, 0)
dyna.Monitor("skwave","sw_pp", 2, 5, 0)
dyna.Monitor("skwave","sw_pp", 3, 5, 0)

dyna.DynaCycle(10)

print("求解完成")
```

**案例工况2**

```python
#子文件夹名称：冲击波入流条件设置 （子文件夹下的js文件名称：冲击波入流条件--3D.js）
#<<冲击波入流条件设置>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Clear()

dyna.Set("Time_Step 1e-5")
dyna.Set("Output_Interval 200")

skwave.DefMesh(3, [10, 10, 10], [50, 50, 50], [0, 0, 0])

skwave.SetSolid(1, [4, 6], [4, 6], [4, 6])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0, 0], 100.0)

#skwave.SetInflow(<nId, iActFlag, iBoundPos, fDens, fVel, fPres [,nRegionType, aRegionV]>)
#skwave.SetInflow(1, 1, 1, 130, 1000, 1e7)

#skwave.SetInflow(1, 1, 4, 130, 1000, 1e7, 2, [6,8,9,11,-1,1])

#skwave.SetInflow(1, 1, 3, 130, 1000, 1e7, 3, [5,0,0,2])

skwave.SetInflow(1, 1, 6, 130, 1000, 1e7, 3, [5,5,10,3])

#skwave.SetInflow(1, 1, 4, 130, 1000, 1e7)

dyna.Monitor("skwave","sw_dens", 1, 5, 0)
dyna.Monitor("skwave","sw_dens", 2, 5, 0)
dyna.Monitor("skwave","sw_dens", 3, 5, 0)

dyna.Monitor("skwave","sw_pp", 1, 5, 0)
dyna.Monitor("skwave","sw_pp", 2, 5, 0)
dyna.Monitor("skwave","sw_pp", 3, 5, 0)

dyna.DynaCycle(10)

print("求解完成")
```

### 005. 流固简单耦合

> - 主/辅模块：skwave/blkdyn
> - 问题大类/子类：5.2 结构受爆流固加载
> - 工程对象/场景：二维块体结构（igeo矩形几何+gmsh网格），冲击波流场，固体继承区
> - 载荷源/触发源/边界：blkdyn结构底部FixV约束，skwave.InheritSolid()继承结构几何，球形高压源InitBySphere(1e9,100,...)
> - 做法要点：波场-固体加载桥接（skwave主、blkdyn辅）——igeo/imeshing建模生成结构网格后GetMesh导入blkdyn，CrtIFace/UpdateIFaceMesh建立界面，skwave.InheritSolid()将结构外形继承为流场固壁，冲击波加载驱动结构响应，配合If_Renew_Contact支持大变形接触更新
> - 关注结果：结构受爆响应、压力波场、流固加载效果
> - 一句话定性：二维块体结构继承为流场固壁，冲击波加载驱动结构动力响应。

```python
#子文件夹名称：流固简单耦合 （子文件夹下的js文件名称：流固简单耦合.js）
#<<流固简单耦合>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, Skwave, igeo, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
skwave = Skwave()
igeo = igeo()
imeshing = imeshing()

dyna.Set("Output_Interval 100")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Gravity 0 0 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Interface_Soften_Value 3e-3 3e-3")

igeo.GenRectS(6, 0, 0, 7, 6, 0, 0.2, 1)
imeshing.GenMeshByGmsh(2)

blkdyn.ImportGrid("gmsh", "CDEM.msh")
blkdyn.CrtIFace()
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
blkdyn.SetMat(2500, 3e10, 0.25, 6e6, 5e6, 35, 15)
blkdyn.SetIModel("SSMC")
blkdyn.SetIMat(1e12, 1e12, 35, 6e6, 5e6)

blkdyn.FixV("xyz", 0, "y", -0.01, 0.01)
blkdyn.SetLocalDamp(0.01)

skwave.DefMesh(2, [10, 10, 0], [100, 100, 0], [0, 0, 0])
skwave.InheritSolid()
skwave.SetSolid(1, [-1, 11], [-1, 0.1], [-1, 1])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0, 0], 100.0)

skwave.InitBySphere(1e9, 100, [0,0,0], [3, 5, 0], 0.5)

dyna.Set("Time_Step 2e-6")
dyna.DynaCycle(0.1)

print("求解完成")
```

### 006. 爆炸冲击波-变Gama指数

> - 主/辅模块：skwave
> - 问题大类/子类：5.1 冲击波流场传播
> - 工程对象/场景：球形TNT装药（1/8对称模型），三维空气域，多方向压力监测点
> - 载荷源/触发源/边界：skwave.SetGama(2,...)设置变Gama气体状态方程，球形高压源InitBySphere(9.725e9,1620,...)模拟TNT起爆，SetBound设透射/反射对称边界
> - 做法要点：气体爆源直接初始化+变状态方程——先SetGama定义随密度变化的可变比热比气体模型（替代常规JWL），再InitBySphere直接设定装药区高压高密初始状态触发冲击波，配合TimeStepCorrect自动时步修正
> - 关注结果：三方向爆轰压力时程（多测点0.1~1.0m间隔）
> - 一句话定性：采用变Gama气体状态方程模拟球形TNT起爆冲击波传播，多方向监测爆轰压力时程。

```python
#子文件夹名称：爆炸冲击波-变Gama指数 （子文件夹下的js文件名称：球形TNT起爆.js）
#<<爆炸冲击波-变Gama指数>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Clear()

dyna.Set("Gravity 0 0 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 0")
dyna.Set("Contact_Detect_Tol 1e-4")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Output_Interval 50")
dyna.Set("Monitor_Iter 2")

#####球形tnt，密度1.62，半径100mm，测点100mm至1000mm，网格尺寸5mm。

skwave.DefMesh(3, [1,1,1], [100,100,100], [0, 0, 0])

#设定变gama模型
skwave.SetGama(2, [1620.0, 6930.0, 4.5e6, 3.0, 4.0 / 3.0])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0,0], 1000.0)

skwave.InitBySphere(9.725e9, 1620, [0,0,0], [0,0,0], 0.1)

#设置边界透射、反射条件，1/8模型
skwave.SetBound([1, 0, 1, 0, 1, 0])

dyna.Set("Time_Now 0")
dyna.TimeStepCorrect(0.3)

#爆轰压力,6m
for i in range(10):
    dyna.Monitor("skwave","sw_pp", (i + 1) * 0.1, 0, 0)

for i in range(10):
    dyna.Monitor("skwave","sw_pp",  0, (i + 1) * 0.1, 0)

for i in range(10):
    dyna.Monitor("skwave","sw_pp",  0, 0, (i + 1) * 0.1)

dyna.DynaCycle(4e-4)
```

### 007. 空气冲击波作用下墙体的破裂过程模拟

> - 主/辅模块：blkdyn/skwave
> - 问题大类/子类：5.2 结构受爆流固加载
> - 工程对象/场景：砖墙结构（ansys导入网格），空气冲击波流场，四面约束边界
> - 载荷源/触发源/边界：blkdyn砖墙四面FixV固定，skwave.InheritSolid()继承墙体为固壁，球形高压源InitBySphere(1e9,1000,...)
> - 做法要点：波场-固体加载桥接（skwave主、blkdyn辅其冲击波来源，但本案关注点在墙体破裂，故以blkdyn为承载破坏物理的主模块）——InheritSolid继承墙体几何为流场边界，冲击波加载驱动墙体在SSMC本构下产生界面破裂，Interface_Soften_Value控制破坏软化
> - 关注结果：墙体破裂过程、压力场、结构响应
> - 一句话定性：空气冲击波加载于砖墙结构，SSMC本构下驱动墙体界面破裂损伤过程。

```python
#子文件夹名称：空气冲击波作用下墙体的破裂过程模拟 （子文件夹下的js文件名称：空气冲击波作用下砖墙的破裂过程.js）
#<<空气冲击波作用下墙体的破裂过程模拟>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, Skwave
dyna = Dyna()
blkdyn = BlkDyn()
skwave = Skwave()

dyna.Clear()

dyna.Set("Output_Interval 100")
dyna.Set("If_Virtural_Mass 0")
dyna.Set("Gravity 0 -9.8 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Interface_Soften_Value 3e-3 3e-3")
dyna.Set("Solid_Cal_Mode 2")

blkdyn.ImportGrid("ansys","bricks.dat")
blkdyn.CrtIFace()
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
blkdyn.SetMat(2500, 3e10, 0.25, 6e6, 5e6, 35, 15)
blkdyn.SetIModel("SSMC")
blkdyn.SetIMat(1e12, 1e12, 35, 6e6, 5e6)

blkdyn.FixV("xyz", 0.0, "y", -1e-2, 1e-2)
blkdyn.FixV("xyz", 0.0, "y", 2.01, 2.02)
blkdyn.FixV("xyz", 0.0, "x", -1e-2, 1e-2)
blkdyn.FixV("xyz", 0.0, "x", 2.27, 2.29)

blkdyn.SetLocalDamp(0.01)

skwave.DefMesh(3, [3, 3, 2 ], [50, 60, 50], [-0.2, -0.5, -1])
skwave.InheritSolid()
skwave.SetSolid(1, [-5, 5], [-5, 0.2], [-5, 5])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0,0], 1000.0)

skwave.InitBySphere(1e9, 1000, [0,0,0], [1.14, 1.0, 0.5], 0.3)

dyna.Set("Time_Step 2e-6")
dyna.DynaCycle(0.1)

print("求解完毕")
```

### 008. 透射及固壁边界条件

> - 主/辅模块：skwave/tools
> - 问题大类/子类：5.1 冲击波流场传播
> - 工程对象/场景：二维/三维流场计算域，边界设置，球形爆源区
> - 载荷源/触发源/边界：球形高压源InitBySphere(1e9,100/1,...)，skwave.SetBound逐方向设置0透射/1固壁边界
> - 做法要点：边界吸波的反向对照——本案通过SetBound系统性测试各方向透射(0)与固壁(1)边界组合对波场的影响，非真正吸波（无瑞利阻尼），属边界条件功能验证；含3D与2D两个工况
> - 关注结果：不同边界组合下的密度/压力监测响应对比
> - 一句话定性：测试2D/3D流场计算域边界透射与固壁两种条件组合对冲击波场的影响。

**案例工况1**

```python
#子文件夹名称：透射及固壁边界条件 （子文件夹下的js文件名称：三维边界条件测试.js）
#<<透射及固壁边界条件>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Set("Time_Step 4e-6")
dyna.Set("Output_Interval 100")

skwave.DefMesh(3, [10, 10, 10], [50, 50, 50], [0, 0, 0])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0, 0], 100.0)

skwave.InitBySphere(1e9, 100, [0,0,0], [5, 5, 5], 1)

skwave.SetBound([1,1,1,1,0,0])

dyna.Monitor("skwave","sw_dens", 1, 5, 0)
dyna.Monitor("skwave","sw_dens", 2, 5, 0)
dyna.Monitor("skwave","sw_dens", 3, 5, 0)

dyna.Monitor("skwave","sw_pp", 1, 5, 0)
dyna.Monitor("skwave","sw_pp", 2, 5, 0)
dyna.Monitor("skwave","sw_pp", 3, 5, 0)

dyna.DynaCycle(1e-2)

print("求解完成")
```

**案例工况2**

```python
#子文件夹名称：透射及固壁边界条件 （子文件夹下的js文件名称：二维边界条件测试.js）
#<<透射及固壁边界条件>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Set("Time_Step 1e-6")
dyna.Set("Output_Interval 100")

dyna.Set("Tecplot_Out 1")

skwave.DefMesh(2, [10, 10, 0], [200, 200, 0], [0, 0, 0])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0, 0], 100.0)

skwave.InitBySphere(1e9, 100, [0,0,0], [5, 5, 0], 0.5)

#skwave.SetBound(<iBX1, iBX2, iBY1, iBY2 [,iBZ1, iBZ2]>)
#0 为透射条件，1 为固壁条件；绑定层固定读取6个元素，2D场景Z方向两位填0占位
skwave.SetBound([1,1,1,0,0,0])

dyna.Monitor("skwave","sw_dens", 1, 5, 0)
dyna.Monitor("skwave","sw_dens", 2, 5, 0)
dyna.Monitor("skwave","sw_dens", 3, 5, 0)

dyna.Monitor("skwave","sw_pp", 1, 5, 0)
dyna.Monitor("skwave","sw_pp", 2, 5, 0)
dyna.Monitor("skwave","sw_pp", 3, 5, 0)

dyna.DynaCycle(1e-2)

print("求解完成")
```

### 009. 高压气仓阀门突然打开

> - 主/辅模块：skwave
> - 问题大类/子类：5.1 冲击波流场传播
> - 工程对象/场景：高压气仓，阀门通道，沿程多个监测点
> - 载荷源/触发源/边界：SetSolid构造气仓壁与阀门通道几何，skwave.Init在指定区域局部初始化高压气体(1.01e7,102)模拟阀后气仓高压
> - 做法要点：气体爆源直接初始化的通道释放变体——用多段SetSolid构造气仓与阀门通道壁面几何，再用Init（非InitBySphere）在矩形区域内直接设定高压气体触发经阀门通道释放的压力波传播
> - 关注结果：沿程密度/压力时程（5个监测点）
> - 一句话定性：高压气仓经阀门通道突然释放，形成沿通道传播的压力波，监测沿程密度、压力时程。

```python
#子文件夹名称：高压气仓阀门突然打开 （子文件夹下的js文件名称：高压气仓阀门突然打开.js）
#<<高压气仓阀门突然打开>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

#设置计算时步
dyna.Set("Time_Step 2e-6")
#设置云图输出间隔
dyna.Set("Output_Interval 500")

#定义一个二维的流体域
skwave.DefMesh(2, [3, 3, 0], [300, 300, 0], [0, 0, 0])

skwave.SetSolid(1, [-1e3, 1e3], [-1e3, 1e3], [-1e-3, 1e3])
skwave.SetSolid(0, [0.05, 1.0], [0.05, 2.95], [-1, 1])
skwave.SetSolid(0, [0.9, 2.0], [1.45, 1.55], [-1, 1])
skwave.SetSolid(0, [1.9, 2.9], [1.35, 1.65], [-1, 1])

skwave.InitBySphere(1.01e5, 1.02, [0,0,0], [0,0, 0], 100.0)

skwave.Init(1.01e7, 102, [0, 0, 0], [0.05, 1.5], [0.05, 2.95], [-1, 1])

dyna.Monitor("skwave","sw_dens", 0.5, 1.5, 0)
dyna.Monitor("skwave","sw_dens", 1.0, 1.5, 0)
dyna.Monitor("skwave","sw_dens", 1.5, 1.5, 0)
dyna.Monitor("skwave","sw_dens", 2.0, 1.5, 0)
dyna.Monitor("skwave","sw_dens", 2.5, 1.5, 0)

dyna.Monitor("skwave","sw_pp", 0.5, 1.5, 0)
dyna.Monitor("skwave","sw_pp", 1.0, 1.5, 0)
dyna.Monitor("skwave","sw_pp", 1.5, 1.5, 0)
dyna.Monitor("skwave","sw_pp", 2.0, 1.5, 0)
dyna.Monitor("skwave","sw_pp", 2.5, 1.5, 0)

dyna.DynaCycle(2e-2)

print("求解完毕")
```

### 010. 气云燃爆算例

> - 主/辅模块：skwave/blkdyn
> - 问题大类/子类：5.1 冲击波流场传播
> - 工程对象/场景：可燃气云区域（2D/3D多种布局），固体障碍/结构，点火位置；含5个工况：二维气云爆炸引起固体破裂、二维多气云多固体边界对比、二维气云传播、三维气云触碰固体边界反射、三维全局气云球形起爆
> - 载荷源/触发源/边界：skwave.SetGasCloud(By Sphere/Cylinder)定义可燃气云区域，SetFirePos设定点火位置及热释放参数，部分工况SetSolid/InheritSolid构造固体边界并耦合blkdyn结构（工况1）
> - 做法要点：气云点火燃爆传播——SK_GasModel(2)开启燃爆气体模型，SetGasCloud划定可燃区域，SetFirePos在指定坐标点火触发燃烧放热与压力波传播；工况1额外用InheritSolid将blkdyn砖体结构继承为流场固壁，冲击波致固体界面破裂（波场-固体加载桥接，skwave主blkdyn辅）；其余工况为纯气云燃爆流场传播，无固体求解主体
> - 关注结果：压力场、温度场、气体类型分布，工况1额外含固体破裂响应
> - 一句话定性：可燃气云点火燃爆冲击波传播的多工况整案，含2D/3D布局及一个附带固体结构破裂响应的耦合工况。

#### **案例工况1**

```python
#子文件夹名称：气云燃爆算例/气云爆炸二维模拟案例/气云爆炸引起固体破裂 （子文件夹下的js文件名称：气云传爆引起固体破裂.js）
#<<气云燃爆算例>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, BlkDyn, Skwave, imeshing
dyna = Dyna()
blkdyn = BlkDyn()
skwave = Skwave()
imeshing = imeshing()

dyna.Set("If_Virtural_Mass 0")
dyna.Set("Large_Displace 1")
dyna.Set("If_Renew_Contact 1")
dyna.Set("Interface_Soften_Value 1e-5 1e-5")

dyna.Set("Time_Step 1e-5")
dyna.Set("Output_Interval 100")
dyna.Set("SK_GasModel  2")

blkdyn.GenBrick2D(21, 1, 42, 2, 1)
blkdyn.MoveGrid([-0.51, -0.01, 0], 1, 1)
blkdyn.GenBrick2D(1, 7, 8, 56, 2)
blkdyn.MoveGrid([7.91, 0.99, 0], 2, 2)

blkdyn.CrtIFace()
blkdyn.UpdateIFaceMesh()

blkdyn.SetModel("linear")
blkdyn.SetMat(2500, 3e10, 0.25, 1e6, 1e6, 35, 15)

blkdyn.SetIModel("SSMC")
blkdyn.SetIStiffByElem(1)
blkdyn.SetIStrengthByElem()

blkdyn.SetLocalDamp(0.01)

blkdyn.FixV("xyz", 0,"y", -1, 1.01)

skwave.DefMesh(2, [20, 10, 0], [200, 100, 0], [0, 0, 0])
skwave.InheritSolid()

skwave.SetGasCloud(1, [-1, 8], [-1, 11], [-1, 1])

skwave.InitBySphere(8.321e4, 1.21, [0,0,0], [0,0, 0], 100.0)

skwave.SetFirePos([3, 5, 0], 0.5, [1.945, 4.162E2, 6.27E5, 0, 0, 0])

dyna.Monitor("skwave","sw_dens", 5, 5, 0)
dyna.Monitor("skwave","sw_dens", 10, 5, 0)
dyna.Monitor("skwave","sw_dens", 15, 5, 0)

dyna.Monitor("skwave","sw_pp", 5, 5, 0)
dyna.Monitor("skwave","sw_pp", 10, 5, 0)
dyna.Monitor("skwave","sw_pp", 15, 5, 0)

dyna.Monitor("skwave","sw_temp", 5, 5, 0)
dyna.Monitor("skwave","sw_temp", 10, 5, 0)
dyna.Monitor("skwave","sw_temp", 15, 5, 0)

dyna.Monitor("skwave","sw_gastype", 5, 5, 0)
dyna.Monitor("skwave","sw_gastype", 10, 5, 0)
dyna.Monitor("skwave","sw_gastype", 15, 5, 0)

dyna.DynaCycle(1)

print("求解完成")
```

#### **案例工况2**

```python
#子文件夹名称：气云燃爆算例/气云爆炸二维模拟案例/含多个可燃气云及多个固体边界 （子文件夹下的js文件名称：气云传爆-compare.js）
#<<气云燃爆算例>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Set("Time_Step 3e-4")
dyna.Set("Output_Interval 100")
dyna.Set("SK_GasModel  2")
dyna.Set("SK_ActT 502.0")
dyna.Set("SK_HeatQ 0.5196e6")
dyna.Set("SK_MolMass 36")
dyna.Set("SK_Gama 1.4")

skwave.DefMesh(2, [1000, 500, 0], [500, 250, 0], [0, 0, 0])

skwave.SetSolid(1, [150, 250], [-100, 100], [-1, 1])
skwave.SetSolidBySphere(1, [400, 0, 0], 75)
skwave.SetSolid(1, [540, 660], [-120, 120], [-1, 1])

skwave.SetSolid(0, [130, 170], [-20, 20], [-1, 1])
skwave.SetSolid(0, [285, 365], [35, 115], [-1, 1])

skwave.SetGasCloud(1, [0, 400], [-500, 500], [-1, 1])
skwave.SetGasCloudBySphere(1, [600, 300, 0], 75)
skwave.SetGasCloud(1, [740, 860], [-120, 120], [-1, 1])

skwave.SetGasCloud(0, [0, 400], [200, 500], [-1, 1])
skwave.SetGasCloudBySphere(0, [800, 0, 0], 40)

skwave.InitBySphere(8.321e4, 1.201, [0,0,0], [0,0, 0], 10000.0)
skwave.SetFirePos([300, 0, 0], 20, [1.945, 4.162E2, 6.27E5, 0, 0, 0])

skwave.SetBound([0, 0, 1, 0, 0, 0])

for i in range(1, 10):
    dyna.Monitor("skwave","sw_dens", 100 * i, 250, 0)

for i in range(1, 10):
    dyna.Monitor("skwave","sw_pp", 100 * i, 250, 0)

dyna.DynaCycle(10)

print("求解完成")
```

#### **案例工况3**

```python
#子文件夹名称：气云燃爆算例/气云爆炸二维模拟案例/气云爆炸及在空间中的传播 （子文件夹下的js文件名称：气云传爆.js）
#<<气云燃爆算例>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Set("Time_Step 1e-5")
dyna.Set("Output_Interval 100")
dyna.Set("SK_GasModel  2")

skwave.DefMesh(2, [20, 10, 0], [200, 100, 0], [0, 0, 0])

skwave.SetSolid(1, [-1, 21], [-1, 2], [-1, 1])
skwave.SetSolid(1, [7, 9], [-1, 5], [-1, 1])

skwave.SetGasCloud(1, [-1, 7], [-1, 11], [-1, 1])

skwave.InitBySphere(8.321e4, 1.21, [0,0,0], [0,0, 0], 100.0)

skwave.SetFirePos([3, 5, 0], 0.5, [1.945, 4.162E2, 6.27E5, 0, 0, 0])

dyna.Monitor("skwave","sw_dens", 5, 5, 0)
dyna.Monitor("skwave","sw_dens", 10, 5, 0)
dyna.Monitor("skwave","sw_dens", 15, 5, 0)

dyna.Monitor("skwave","sw_pp", 5, 5, 0)
dyna.Monitor("skwave","sw_pp", 10, 5, 0)
dyna.Monitor("skwave","sw_pp", 15, 5, 0)

dyna.Monitor("skwave","sw_temp", 5, 5, 0)
dyna.Monitor("skwave","sw_temp", 10, 5, 0)
dyna.Monitor("skwave","sw_temp", 15, 5, 0)

dyna.Monitor("skwave","sw_gastype", 5, 5, 0)
dyna.Monitor("skwave","sw_gastype", 10, 5, 0)
dyna.Monitor("skwave","sw_gastype", 15, 5, 0)

dyna.DynaCycle(1e-1)

print("求解完成")
```

#### **案例工况4**

```python
#子文件夹名称：气云燃爆算例/气云爆炸三维模拟案例/气云爆炸及触碰固体边界后反射 （子文件夹下的js文件名称：气云传爆-3d.js）
#<<气云燃爆算例>>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Set("Time_Step 2e-4")
dyna.Set("Output_Interval 100")
dyna.Set("SK_GasModel  2")
dyna.Set("SK_ActT 502.0")
dyna.Set("SK_HeatQ 0.5196e6")
dyna.Set("SK_MolMass 36")
dyna.Set("SK_Gama 1.4")

skwave.DefMesh(3, [1000, 500, 500], [100, 50, 50], [0, 0, 0])

skwave.SetSolid(1, [-1e5, 1e5], [-100, 20], [-1e5, 1e5])
skwave.SetSolid(1, [600, 650], [-1e5, 350], [150, 350])

skwave.SetGasCloudBySphere(1, [400, 250, 250], 200)

skwave.InitBySphere(8.321e4, 1.201, [0,0,0], [0,0, 0], 10000.0)
skwave.SetFirePos([400, 250, 250], 20, [1.945, 4.162E2, 6.27E5, 0, 0, 0])

for i in range(1, 10):
    dyna.Monitor("skwave","sw_dens", 100 * i, 250, 0)

for i in range(1, 10):
    dyna.Monitor("skwave","sw_pp", 100 * i, 250, 0)

dyna.DynaCycle(10)

print("求解完成")
```

**案例工况5**

```python
#子文件夹名称：气云燃爆算例/气云爆炸三维模拟案例/全局可燃气球形起爆 （子文件夹下的js文件名称：全局可燃气球形起爆.js）
#<<气云燃爆算例>>

import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from cdem import Dyna, Skwave
dyna = Dyna()
skwave = Skwave()

dyna.Set("Time_Step 3e-4")
dyna.Set("Output_Interval 100")
dyna.Set("SK_GasModel  2")
dyna.Set("SK_ActT 502.0")
dyna.Set("SK_HeatQ 0.5196e6")
dyna.Set("SK_MolMass 36")
dyna.Set("SK_Gama 1.4")

skwave.DefMesh(3, [1000, 500, 100], [200, 200, 60], [0, 0, 0])

skwave.SetSolid(1, [140, 220], [190, 310], [-50, 50])
skwave.SetSolidByCylinder(1, [800, 250, -30], [800, 250, 30], 0, 30)

skwave.SetSolid(0, [200, 240], [230, 270], [20, 60])

skwave.SetGasCloud(1, [0, 200], [0, 500], [-100, 200])
skwave.SetGasCloudByCylinder(1, [600, 250, -100], [600, 250, 100], 0, 100)
skwave.SetGasCloud(1, [500, 700], [150, 350], [-70, 70])

skwave.SetGasCloud(0, [0, 400], [0, 500], [50, 100])
skwave.SetGasCloudByCylinder(0, [600, 150, -30], [600, 150, 30], 0, 30)

skwave.InitBySphere(8.321e4, 1.201, [0,0,0], [0,0, 0], 10000.0)

skwave.SetFirePos([600, 250, 0], 20, [1.945, 4.162E2, 6.27E5, 0, 0, 0])

skwave.SetBound([0, 0, 0, 0, 1, 0])

for i in range(1, 10):
    dyna.Monitor("skwave","sw_dens", 100 * i, 250, 50)

for i in range(1, 10):
    dyna.Monitor("skwave","sw_pp", 100 * i, 250, 50)

for i in range(1, 10):
    dyna.Monitor("skwave","sw_temp", 100 * i, 250, 50)

dyna.DynaCycle(10)

print("求解完成")
```

