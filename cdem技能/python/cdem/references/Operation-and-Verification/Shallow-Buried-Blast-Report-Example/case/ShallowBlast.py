# 子文件夹名称：地下浅埋爆炸 （子文件夹下的py文件名称：SurfaceBlast.py）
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
dyna.Set("Monitor_Iter 10");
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

# 监测模型的接触面上弹簧的破裂度（毁伤成都）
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

# 到处颗粒级配
blkdyn.ExportGradationCurveByGroup(1, 1);

print("Solution Finished");