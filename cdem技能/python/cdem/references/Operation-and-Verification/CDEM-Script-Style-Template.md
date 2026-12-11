# CDEM Python 脚本撰写模板

---

## 核心要求

本文只管**脚本组织结构样式风格**，不负责：物理设置工况判断、模块选择等问题。

参考**分节顺序、注释密度、调用书写方式**；**不要照抄任何具体数值**。 `<<value>>` 占位符，真实取值应以实际的CDEM的`api-*` 文档为准。

分节编号与 [工作步01-13](../Modeling-Guide/CDEM-Script-Workflow/) 对齐，一个工况用不到的工作步直接跳过，不留空节。


---

## 脚本风格示例

```python
#######################################################
# 工程对象与场景：****
# 载荷源：****
# 作用机制：****
# 建模目标/关注结果：****
#######################################################

##### 工作步01：工作路径与清理 #####
from cdem import Dyna, BlkDyn, igeo, iMeshing
import os

# 实例名沿用 cdem 习惯写小写
dyna = Dyna()
blkdyn = BlkDyn()          
igeo = igeo()
imeshing = iMeshing()

# 设置当前文件目录为工作目录（CDEM 用相对路径找 .msh、写 Result/）
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 清除块体、颗粒等模块中的数据，便于重新开始计算
dyna.Clear()
# 清除几何信息数据
igeo.Clear()
# 清除 imeshing 中的网格及节点数据
imeshing.Clear()


##### 工作步02：全局开关与计算控制 #####
# dyna.Set("<<strName>> <<value>>")，只接受一个字符串字面量，不用 f-string 拼接

# 力学计算开关
dyna.Set("Mechanic_Cal <<value>>")
# 重力（三个方向分量）
dyna.Set("Gravity <<value>>")
# 大变形开关
dyna.Set("Large_Displace <<value>>")
# 是否开启虚质量计算
dyna.Set("If_Virtural_Mass <<value>>")
# 计算时步（直接影响 CDEM 计算是否会发散）
dyna.Set("Time_Step <<value>>")
# 计算结果输出的时步间隔
dyna.Set("Output_Interval <<value>>")
# 监测步长
dyna.Set("Moniter_Iter <<value>>")
# 是否开启接触更新
dyna.Set("If_Renew_Contact <<value>>")
# ..
# 本节写哪些开关、分几层写，由 工作步02 裁决，本文不列清单、不做取舍

##### 工作步03：几何与网格 #####
# 关键节点坐标属于允许参数化的三类之一，控制几何形状与尺寸
x_min, x_max = <<value>>, <<value>>
y_min, y_max = <<value>>, <<value>>

# 建多边形边框（返回 LineLoop 的 ID）
outer_loop = igeo.GenPloygen(<<afCoord>>)
# 由多个 LineLoop 建面并指定组号
rock_surf = igeo.GenSurface([outer_loop], <<iGroup>>)
# 几何族其他成员：GenRect / GenCircle / GenPloygenS / GenBrickV，具体用哪个回 api-preprocessing-igeo.md 查

# 借助 Gmsh 剖分，并在工作目录下生成同名 .msh 文件
imeshing.GenMeshByGmsh(<<iDim>>, <<sFileName>>)
# 将 imeshing 划分的网格传递至 blkdyn 模块
blkdyn.GetMesh(<<arg>>)


##### 工作步04：接触面切割与拓扑更新 #####
# 只要后面要设接触面本构，这一步就必须有

# 将指定范围的单元面切割为接触面
blkdyn.CrtIFace(<<arg>>)
# 更新网格拓扑信息，首次寻找接触对并计算插值系数
blkdyn.UpdateIFaceMesh()


##### 工作步05：单元本构与材料 #####
# 单元本构。不指定组号时作用于全部单元
blkdyn.SetModel(<<strModelName>>)
# 一般单元材料：密度、弹性模量、泊松比、粘聚力、抗拉强度、内摩擦角、剪胀角
blkdyn.SetMat(<<density>>, <<young>>, <<poisson>>, <<cohesion>>, <<tension>>, <<friction>>, <<dilation>>)

# 炸药类工况：爆源起爆位置是允许提前参数化成列表的坐标类数据
fire_pos = [<<x>>, <<y>>, <<z>>]
# 设定爆源参数（此处特殊处理，需多行排列，主上参数与单位）
blkdyn.SetJWLSource(
    <<iNumber>>,      # 参数（单位）
    <<fdensity>>,     # 参数（单位）
    <<fE0>>,          # 参数（单位）
    <<fA>>,           # 参数（单位）
    <<fB>>,           # 参数（单位）
    <<fR1>>,          # 参数（单位）
    <<fR2>>,          # 参数（单位）
    <<fOmiga>>,       # 参数（单位）
    <<fP_CJ>>,        # 参数（单位）
    <<fD>>,           # 参数（单位）
    fire_pos,         # 参数（单位）
    <<fBeginTime>>,   # 参数（单位）
    <<fLastTime>>     # 参数（单位）
)
blkdyn.BindJWLSource(<<iNumber>>, <<iGroupLow>>, <<iGroupUp>>)


##### 工作步06：接触面本构与材料 #####
# 接触面本构名与单元本构名是两套，不通用
blkdyn.SetIModel(<<strModelName>>)
# 设置接触面材料：法向刚度、切向刚度、内摩擦角、粘聚力、抗拉强度
blkdyn.SetIMat(<<normalstiff>>, <<shearstiff>>, <<friction>>, <<cohesion>>, <<tension>>)
# 该族其他成员（继承式、按组/按坐标/按面等）与选用依据见 工作步06


##### 工作步08：初始条件 #####
# 本节写不写、写什么，由 工作步08 裁决


##### 工作步09：边界与载荷 #####
# 无反射（吸波）边界：法向、原点、容差都是坐标/向量类数据，允许列表形式提前参数化
quiet_normal = [<<nx>>, <<ny>>, <<nz>>]
quiet_origin = [<<x0>>, <<y0>>, <<z0>>]
blkdyn.SetQuietBoundByPlane(quiet_normal, quiet_origin, <<fTol>>)

# 固定坐标盒范围内的节点速度
blkdyn.FixVByCoord(<<strDirection>>, <<fValue>>, x_min, x_max, y_min, y_max, <<z0>>, <<z1>>)


##### 工作步10：阻尼与监测 #####
# 局部阻尼
blkdyn.SetLocalDamp(<<value>>)
# 瑞利阻尼，需配合全局开关 If_Cal_Rayleigh、RDamp_Input_Option
# blkdyn.SetRayleighDamp(<<damp_k>>, <<damp_m>>)

# 监测点坐标属于允许参数化的三类之一，后续要二次使用
monitor_pos = [<<x>>, <<y>>, <<z>>]
# 监测某一点的信息
dyna.Monitor(<<strType>>, <<strName>>, monitor_pos[0], monitor_pos[1], monitor_pos[2])


##### 工作步11：求解推进 #####
# 求解推进
dyna.Solve(<<iIter>>)
# 该族其他形式（无参 Solve、DynaCycle 等）与选用依据见 工作步11
```

