# API appendix 附表索引
本索引用于定位原手册附表 2–19 的对象级字段与属性；附表 1.1–1.11 的全局变量请查 [`../api-global-variables/api-global-variables-index.md`](../api-global-variables/api-global-variables-index.md)。

附表 2–19 描述挂在具体单元、节点、半弹簧、单元面、渗流对象、热对象、杆件、颗粒、接触或冲击波节点上的字段与属性。调用通常需要对象 ID、字段名和可选分量 ID；部分字段可以设置，具体以各表“是否可设置”为准。

| 附表 | Anchor | 模块/字段类型 | 文件 |
| --- | --- | --- | --- |
| 附表 2 | `HJS_append_table_2_blkdyn_Elem` | blkdyn 单元字段 | [api-appendix-tables-blkdyn.md](api-appendix-tables-blkdyn.md) |
| 附表 3 | `HJS_append_table_3_blkdyn_Node` | blkdyn 节点字段 | [api-appendix-tables-blkdyn.md](api-appendix-tables-blkdyn.md) |
| 附表 4 | `HJS_append_table_4_blkdyn_SemiSpring` | 半弹簧字段 | [api-appendix-tables-contact.md](api-appendix-tables-contact.md) |
| 附表 5 | `HJS_append_table_5_blkdyn_ElemFace` | 单元面字段 | [api-appendix-tables-contact.md](api-appendix-tables-contact.md) |
| 附表 6 | `HJS_append_table_6_poresp_Node` | poresp 节点字段 | [api-appendix-tables-seepage.md](api-appendix-tables-seepage.md) |
| 附表 7 | `HJS_append_table_7_fracsp_ElemNode` | fracsp 单元/节点字段 | [api-appendix-tables-seepage.md](api-appendix-tables-seepage.md) |
| 附表 8 | `HJS_append_table_8_heat_Node` | heat 节点字段 | [api-appendix-tables-heat.md](api-appendix-tables-heat.md) |
| 附表 9 | `HJS_append_table_9_Bar` | bar 字段 | [api-appendix-tables-support.md](api-appendix-tables-support.md) |
| 附表 10 | `HJS_append_table_10_BarElem` | bar 单元字段 | [api-appendix-tables-support.md](api-appendix-tables-support.md) |
| 附表 11 | `HJS_append_table_11_BarNode` | bar 节点字段 | [api-appendix-tables-support.md](api-appendix-tables-support.md) |
| 附表 12 | `HJS_append_table_12_LinkElem` | link 单元字段 | [api-appendix-tables-support.md](api-appendix-tables-support.md) |
| 附表 13 | `HJS_append_table_13_RdFace` | rdface 字段 | [api-appendix-tables-rdface.md](api-appendix-tables-rdface.md) |
| 附表 14 | `HJS_append_table_14_TransFace` | 耦合面字段 | [api-appendix-tables-support.md](api-appendix-tables-support.md) |
| 附表 15 | `HJS_append_table_15_Particle` | 颗粒字段 | [api-appendix-tables-particle.md](api-appendix-tables-particle.md) |
| 附表 16 | `HJS_append_table_16_PPContact` | 颗粒-颗粒接触字段 | [api-appendix-tables-particle.md](api-appendix-tables-particle.md) |
| 附表 17 | `HJS_append_table_17_PFContact` | 颗粒-刚性面接触字段 | [api-appendix-tables-particle.md](api-appendix-tables-particle.md) |
| 附表 18 | `HJS_append_table_18_PBContact` | 颗粒-块体接触字段 | [api-appendix-tables-particle.md](api-appendix-tables-particle.md) |
| 附表 19 | `HJS_append_table_19_SkWaveNode` | skwave 节点字段 | [api-appendix-tables-skwave.md](api-appendix-tables-skwave.md) |

## 使用边界

- 查求解时步、模块开关、输出控制或全局统计量：转到附表 1.1–1.11。
- 查某个对象的坐标、位移、速度、应力、损伤、材料号或接触状态：在本索引中按模块定位。
- 对象字段允许设置，不代表它是全局变量；是否可写以对应附表的标记和对象 API 为准。
- 不确定某个建模动作要读写哪些对象字段、这些字段配哪个接口对象存取时，先按相关工作步文件确定作用对象，再查 [`../api-index.md`](../api-index.md) 区分对象字段、全局变量和模块函数；确定对象字段后，再回到本索引查字段名、对象类型、分量编号和是否可设置。

