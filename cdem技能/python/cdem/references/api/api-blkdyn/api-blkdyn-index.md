本索引用于定位 blkdyn 块体动力学 API 章节、接口、变量和字段；不展开问题理解、模块选择、脚本工作步、案例做法或完整建模流程。
<!--HJS_blkdyn_basic_modules_index-->

# blkdyn API 索引

本文件只用于定位 `blkdyn` 块体动力学 API 章节。脚本生成时，应先按 [CDEM-Working-Mode.md](../../Modeling-Guide/CDEM-Working-Mode.md) 完成问题拆解、建模思路、模块裁决、工作步文件或按需的前处理脚本组织方案，再按 [CDEM-Script-Generation-and-Delivery-Specification.md](../../Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md) 的逐接口验证要求进入本 API 文件核对接口、参数顺序、变量和字段。单接口/变量查询可直接进入 API，但不得凭记忆推断。

如果已经知道函数名，优先直接在 [api-blkdyn/](./) 中用 `Grep` 检索函数名或 `HJS_blkdyn_` 锚点；参数顺序、格式定义、备注和范例以具体函数条目为准。

---

## 1. 章节路由

| 功能分类 | 章节文件 | 什么时候进入 |
| --- | --- | --- |
| 计算网格设置 | [api-blkdyn-Mesh-Set.md](api-blkdyn-Mesh-Set.md) | 导入网格、传递网格、设置块体计算网格 |
| 接触面设置 | [api-blkdyn-Interface-Set.md](api-blkdyn-Interface-Set.md) | 创建界面、接触面、潜在裂纹面或接触关系 |
| 单元模型设置 | [api-blkdyn-Model-Set.md](api-blkdyn-Model-Set.md) | 设置单元本构模型和材料参数 |
| 接触面模型设置 | [api-blkdyn-Interface-Model-Set.md](api-blkdyn-Interface-Model-Set.md) | 设置界面模型、界面材料或界面强度参数 |
| 边界条件设置 | [api-blkdyn-Boundary-Set.md](api-blkdyn-Boundary-Set.md) | 固定、速度、力、动态边界等初边值条件 |
| 阻尼设置 | [api-blkdyn-Damp-Set.md](api-blkdyn-Damp-Set.md) | 阻尼相关接口 |
| 信息导出及信息获取 | [api-blkdyn-ExportData-GetData.md](api-blkdyn-ExportData-GetData.md) | 输出、查询、监测和结果获取相关接口 |
| 核心求解函数调用 | [api-blkdyn-Call-Solver.md](api-blkdyn-Call-Solver.md) | 块体模块求解调用相关接口 |

---

## 2. 检索示例

```text
# 查具体函数
Grep pattern="HJS_blkdyn_SetMat|blkdyn.SetMat" path="references/api/api-blkdyn"
Grep pattern="HJS_blkdyn_FixV|blkdyn.FixV" path="references/api/api-blkdyn"

# 查 blkdyn 函数锚点
Grep pattern="HJS_blkdyn_" path="references/api/api-blkdyn"
```

---

## 3. 注意边界

- 全局开关和 `dyna.Set()` 变量优先查 [../api-global-variables/](../api-global-variables/)。
- 节点、单元和结果字段优先查 [../api-appendix-full/api-appendix-table-index.md](../api-appendix-full/api-appendix-table-index.md)。

