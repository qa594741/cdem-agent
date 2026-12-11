# 问题分类-一 冲击动力学毁伤

> 问题分类库（入口）。共 38 案；每行第二列指回模块分类库详情。

## 1.1 浅埋爆炸/爆破毁伤（14）

| 序号·案例名称 | 所属案例库·模块库序号 | 主/辅模块 | 简介 |
|---|---|---|---|
| 1 RockBlast | Block-Module-Basic-Case-Library·002 | blkdyn | 圆形岩体内部装药起爆，JWL 状态方程爆源驱动应力波传播，FracE 断裂能模型刻画界面开裂损伤。 |
| 2 TCK及KUS模型模拟柱状药包起爆 | Block-Module-Extended-Case-Library·003 | blkdyn | 柱状药包起爆，朗道爆源驱动岩体应力波传播，TCK/KUS 损伤模型刻画破坏。 |
| 3 Young模型柱状药包起爆 | Block-Module-Extended-Case-Library·004 | blkdyn | 柱状药包起爆，朗道爆源驱动岩体应力波传播，Young 软化模型刻画岩体损伤演化。 |
| 4 三维露天矿爆破对边坡稳定性的影响 | Block-Module-Extended-Case-Library·006 | blkdyn/bar | 露天矿边坡内多炮孔延时起爆，朗道爆源驱动爆破扰动，评估对边坡稳定性的影响。 |
| 5 三维露天矿爆破开采-21个炮孔起爆 | Block-Module-Extended-Case-Library·007 | blkdyn/bar,rdface | 露天矿台阶21个炮孔精细延时序列起爆，朗道爆源驱动大规模爆破开采过程模拟。 |
| 6 二维边坡与杆件爆源模型 | Block-Module-Extended-Case-Library·008 | blkdyn/bar | 二维边坡内双炮孔延时起爆，朗道爆源驱动边坡爆破破坏度与裂纹扩展的简化模拟。 |
| 7 加冲击载荷方式计算爆破漏斗 | Block-Module-Extended-Case-Library·011 | blkdyn | 以冲击载荷时程代替爆炸荷载，模拟岩体爆破漏斗抛掷破坏及碎块粒径级配。 |
| 8 围压作用下爆炸诱发裂缝的扩展过程模拟 | Block-Module-Extended-Case-Library·013 | blkdyn | 中心孔内朗道爆源起爆，在预先施加的围压地应力约束下驱动周围岩体裂缝扩展，考察围压对裂缝路径的影响。 |
| 9 土中爆炸过程模拟 | Block-Module-Extended-Case-Library·014 | blkdyn | 二维土体中心装药孔朗道爆源起爆，MC本构与brittleMC接触驱动土体应力波传播及界面开裂破坏。 |
| 10 多点起爆过程模拟 | Block-Module-Extended-Case-Library·016 | blkdyn | 方形区域内设置4个Landau起爆点同步起爆同一装药组，验证多点起爆的加载方式。 |
| 11 柱状药包爆破破岩 | Block-Module-Extended-Case-Library·022 | blkdyn | 柱状药包Landau起爆驱动岩体应力波传播损伤，脚本自定义函数按距离分段统计损伤半径与理论对比。 |
| 12 爆炸载荷下饱和岩体模型的动力响应 | Block-Module-Extended-Case-Library·024 | blkdyn | JWL炸药在球形无反射边界的饱和岩体中起爆，SatRock本构描述爆炸载荷下饱和岩体的孔隙耦合动力响应。 |
| 13 露天矿二维平面爆破 | Block-Module-Extended-Case-Library·031 | blkdyn | 多个装药组按延时序列起爆朗道爆源，FracE 断裂能界面承受岩体损伤扩展，模拟露天矿平面爆破。 |
| 14 爆炸与网格 | Block-Module-Extended-Case-Library·034 | blkdyn | 二维隧道旁圆形装药区经“父域扣洞 + 保留装药面”拓扑组织几何，LeeTarver 与 JWL 双爆源绑定装药组驱动应力波传播与围岩界面开裂。 |
| 15 地下直墙拱形隧道上方浅埋爆炸 | Block-Module-Extended-Case-Library·035 | blkdyn | 隧道顶拱上方浅埋装药Landau爆源起爆，装药区软材料+低接触刚度+严格时步控制驱动围岩应力波传播与界面开裂破坏。 |
| 16 地下浅埋爆炸2D | Block-Module-Extended-Case-Library·036 | blkdyn | 土体表面浅埋装药Landau爆源起爆，FracE断裂能接触模型驱动土体应力波传播与爆炸漏斗形成。 |
| 17 地下浅埋爆炸3D | Block-Module-Extended-Case-Library·037 | blkdyn | 土体表面浅埋装药Landau爆源起爆，FracE断裂能接触模型驱动土体应力波传播与爆炸漏斗形成。 |

## 1.2 弹体侵彻打靶（6）

| 序号·案例名称 | 所属案例库·模块库序号 | 主/辅模块 | 简介 |
|---|---|---|---|
| 1 FEP模型-钨球冲击铝板 | Block-Module-Extended-Case-Library·001 | blkdyn | 钨球高速撞击铝板，FEP+JC+MG 本构描述流体弹塑性侵彻破坏，考察贯穿与靶体损伤。 |
| 2 JH2模型-弹头冲击岩石模拟 | Block-Module-Extended-Case-Library·002 | blkdyn | 弹头高速冲击岩石靶体，JH2 本构刻画岩石侵彻破坏与裂化过程。 |
| 3 侵彻过程中不同组号单元设置不同溶蚀应变 | Block-Module-Extended-Case-Library·009 | blkdyn | 圆形弹体高速侵彻多层靶体，各层设置不同溶蚀应变阈值，考察分层侵彻破坏效果差异。 |
| 4 子弹侵彻-单元删除后接触自动生成 | Block-Module-Extended-Case-Library·017 | blkdyn | 子弹高速侵彻靶板，JH2与MC两种本构分别用于对比靶板侵彻破坏响应。 |
| 5 弹丸冲击夹层蜂窝芯结构 | Block-Module-Extended-Case-Library·020 | blkdyn | 弹丸高速冲击铝合金面板夹蜂窝芯夹层结构，FEP+JC+MG本构组合描述高速冲击损伤过程。 |
| 6 弹体冲击3层玻璃板 | Block-Module-Extended-Case-Library·021 | blkdyn | 弹体高速冲击三层玻璃板，界面软化与脆性断裂模型驱动层间开裂与击穿破坏。 |

## 1.3 冲击致裂与层裂（16）

| 序号·案例名称 | 所属案例库·模块库序号 | 主/辅模块 | 简介 |
|---|---|---|---|
| 1 BridgeQuake | Block-Module-Basic-Case-Library·001 | blkdyn | 桥梁与地基体系在正弦地震面力激励下的动力响应，关注位移、速度与应力时程。 |
| 2 WavePropagation | Block-Module-Basic-Case-Library·003 | blkdyn | 二维长条固体介质左端施加正弦脉冲面力，考察一维应力波传播及瑞利阻尼下的衰减规律。 |
| 3 三维自由场 | Block-Module-Extended-Case-Library·005 | blkdyn | 三维地层模型验证自由场与无反射边界组合下水平地震波的无失真传播。 |
| 4 含切槽半圆盘冲击劈裂过程模拟 | Block-Module-Extended-Case-Library·012 | blkdyn | 含切槽半圆盘试样分段动态速度冲击加载，FracE 断裂能接触本构刻画切槎裂纹起裂扩展劈裂破坏（SCB冲击劈裂）。 |
| 5 地冲击模拟 | Block-Module-Extended-Case-Library·015 | blkdyn | 初始应力岩体在无反射边界下受正弦面力扰动，模拟地冲击致裂响应。 |
| 6 岩石卸荷弹射过程模拟 | Block-Module-Extended-Case-Library·019 | blkdyn | 高初始应力岩石试样卸荷后解除约束改无反射边界，释放弹性能驱动裂纹扩展与岩块弹射运动。 |
| 7 梯形脉冲载荷冲加载及试样破裂 | Block-Module-Extended-Case-Library·023 | blkdyn | 顶部施加梯形脉冲速度边界对试样加载，FracE断裂能接触模型驱动应力波下的界面动态破裂。 |
| 8 矿石冲击破坏过程模拟 | Block-Module-Extended-Case-Library·025 | blkdyn/rdface | 冲击块体以初速度下落撞击底部刚性面支撑的矿石试样，靠界面断裂能模型控制矿石冲击破裂程度。 |
| 9 矿石在高压卸荷及孔隙高压气体双重作用下的破裂过程 | Block-Module-Extended-Case-Library·026 | blkdyn | 含高压气体孔隙的矿石在高初始应力卸荷释放后，气体压力与应力释放双重作用驱动裂隙扩展破碎，导出破碎级配曲线。 |
| 10 空心圆盘在内压作用下的破裂过程模拟 | Block-Module-Extended-Case-Library·027 | blkdyn | 空心圆盘内孔直接加压驱动径向开裂破碎，SSMC 软化本构承载破裂并导出块度曲线。 |
| 11 落锤冲击模拟 | Block-Module-Extended-Case-Library·028 | blkdyn | 落锤以初速度撞击靶体，brittleMC 预切割接触面在冲击下开裂破坏。 |
| 12 钢筋混凝土楼板冲击破裂过程模拟 | Block-Module-Extended-Case-Library·029 | blkdyn/bar | 冲击球以初速度撞击钢筋混凝土楼板，钢筋与混凝土耦合共同承受冲击开裂破坏。 |
| 13 霍普金森杆撞击诱发岩体层裂破坏 | Block-Module-Extended-Case-Library·030 | blkdyn | 入射杆以初速度撞击透射杆-岩样系统，应力波在预切割接触面反射诱发岩样拉伸层裂。 |
| 14 含结构面岩体中爆破对应力波的衰减作用 | Block-Module-Extended-Case-Library·033 | blkdyn | 单点朗道爆源起爆，对比有无结构面隔离切割对应力波衰减的影响。 |
| 15 杆件中波的传播及无反射边界 | Particle-Module-Extended-Case-Library·001 | pdyna | 用颗粒链近似一维杆件，两端分别施加正弦速度激振与无反射边界，验证波传播不受端部反射影响。 |
| 16 颗粒高围压局部卸载破裂运动过程模拟 | Particle-Module-Extended-Case-Library·007 | pdyna | 高围压平衡后局部释放约束卸荷，颗粒试样切换脆性本构进入动力破裂，考察局部卸荷引发的动态破裂运动过程。 |

## 1.4 侵爆复合毁伤（2）

| 序号·案例名称 | 所属案例库·模块库序号 | 主/辅模块 | 简介 |
|---|---|---|---|
| 1 子弹侵彻爆炸连续过程模拟 | Block-Module-Extended-Case-Library·018 | blkdyn | 弹体先高速侵彻混凝土/岩石靶体，随后装药JWL起爆，实现侵彻-爆炸复合毁伤过程。 |
| 2 冲击起爆模拟 | Block-Module-Extended-Case-Library·032 | blkdyn | 炸药组绑定 LeeTarver 与 JWL 双重爆源，叠加动态冲击面力验证冲击起爆接口。 |
