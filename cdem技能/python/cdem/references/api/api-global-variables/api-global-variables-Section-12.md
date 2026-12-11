# 附表 2–19 导航说明

本文件不是原手册的“附表 1.12”，也不属于附表 1.1–1.11 的全局变量正文。它只为保留原文件名和兼容旧链接，提供附表 2–19 的对象级字段与属性入口。

附表 2–19 包含单元、节点、半弹簧、单元面、渗流对象、热对象、杆件、颗粒、接触和冲击波节点等具体对象的字段与属性。调用通常需要对象 ID，部分字段允许设置，具体以对应附表“是否可设置”和对象 API 为准。

入口：[`../api-appendix-full/api-appendix-table-index.md`](../api-appendix-full/api-appendix-table-index.md)

```text
# 先定位附表编号、HJS 标识、模块和分片文件
Grep pattern="HJS_append_table_15_Particle" path="references/api/api-appendix-full/api-appendix-table-index.md"

# 查找特定对象字段
Grep pattern="Stress|Damage" path="references/api/api-appendix-full/api-appendix-tables-blkdyn.md"

# 查看特定附表
Grep pattern="HJS_append_table_2_blkdyn_Elem" path="references/api/api-appendix-full/api-appendix-tables-blkdyn.md"
Grep pattern="HJS_append_table_15_Particle" path="references/api/api-appendix-full/api-appendix-tables-particle.md"
Grep pattern="HJS_append_table_19_SkWaveNode" path="references/api/api-appendix-full/api-appendix-tables-skwave.md"
```
