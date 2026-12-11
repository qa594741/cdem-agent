# 问题分类-五 气相冲击波与流固加载

> 问题分类库（入口）。共 11 案；每行第二列指回模块分类库详情。

## 5.1 冲击波流场传播（7）

| 序号·案例名称 | 所属案例库·模块库序号 | 主/辅模块 | 简介 |
|---|---|---|---|
| 1 三维气罐爆炸 | Shock-Wave-Module-Case-Library·001 | skwave | 三维高压气罐经壳体开口通道向外释放，形成冲击波传播的流场模拟。 |
| 2 二维模拟-冲击波反射 | Shock-Wave-Module-Case-Library·003 | skwave | 二维流场中冲击波遇多段固壁墙面产生反射，监测反射波密度、压力时程。 |
| 3 冲击波入流条件设置 | Shock-Wave-Module-Case-Library·004 | skwave/tools | 在2D与3D流场边界上设置持续入流条件（密度、速度、压力），考察流场响应。 |
| 4 爆炸冲击波-变Gama指数 | Shock-Wave-Module-Case-Library·006 | skwave | 采用变Gama气体状态方程模拟球形TNT起爆冲击波传播，多方向监测爆轰压力时程。 |
| 5 透射及固壁边界条件 | Shock-Wave-Module-Case-Library·008 | skwave/tools | 测试2D/3D流场计算域边界透射与固壁两种条件组合对冲击波场的影响。 |
| 6 高压气仓阀门突然打开 | Shock-Wave-Module-Case-Library·009 | skwave | 高压气仓经阀门通道突然释放，形成沿通道传播的压力波，监测沿程密度、压力时程。 |
| 7 气云燃爆算例 | Shock-Wave-Module-Case-Library·010 | skwave/blkdyn | 可燃气云点火燃爆冲击波传播的多工况整案，含2D/3D布局及一个附带固体结构破裂响应的耦合工况。 |

## 5.2 结构受爆流固加载（4）

| 序号·案例名称 | 所属案例库·模块库序号 | 主/辅模块 | 简介 |
|---|---|---|---|
| 1 冲击波载荷作用下砌体墙的破裂过程模拟 | Block-Module-Extended-Case-Library·010 | blkdyn/skwave | 砌体墙在冲击波荷载作用下的界面拉剪开裂破坏过程模拟。 |
| 2 三维流固耦合 | Shock-Wave-Module-Case-Library·002 | skwave/blkdyn | 冲击波流场继承结构外形为固壁边界，对三维结构施加爆炸冲击加载，考察结构动力响应。 |
| 3 流固简单耦合 | Shock-Wave-Module-Case-Library·005 | skwave/blkdyn | 二维块体结构继承为流场固壁，冲击波加载驱动结构动力响应。 |
| 4 空气冲击波作用下墙体的破裂过程模拟 | Shock-Wave-Module-Case-Library·007 | blkdyn/skwave | 空气冲击波加载于砖墙结构，SSMC本构下驱动墙体界面破裂损伤过程。 |
