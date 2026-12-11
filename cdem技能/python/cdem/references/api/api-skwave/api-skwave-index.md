# skwave API 索引
本索引用于定位 skwave 冲击波 API 章节、接口、变量和字段；不展开问题理解、模块选择、脚本工作步、案例做法或完整建模流程。

本文件只用于定位 `skwave` 冲击波 API 章节。脚本生成时，应先按 [CDEM-Working-Mode.md](../../Modeling-Guide/CDEM-Working-Mode.md) 完成问题拆解、建模思路、模块裁决、工作步文件或按需的前处理脚本组织方案，再按 [CDEM-Script-Generation-and-Delivery-Specification.md](../../Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md) 的逐接口验证要求进入本 API 文件核对接口、参数顺序、变量和字段。单接口/变量查询可直接进入 API，但不得凭记忆推断。

如果已经知道函数名，优先直接在 [api-skwave/](./) 中用 `Grep` 检索函数名或 `HJS_skwave_` 锚点；参数顺序、格式定义、备注和范例以具体函数条目为准。

---

## 1. 章节路由

| 功能分类 | 章节文件 | 什么时候进入 |
| --- | --- | --- |
| 冲击波模块接口 | [api-skwave-Overview.md](api-skwave-Overview.md) | 查 `skwave` 网格、初始场、入流、固体继承或耦合相关接口时 |

---

## 2. 检索示例

```text
Grep pattern="HJS_skwave_DefMesh|skwave.DefMesh" path="references/api/api-skwave"
Grep pattern="HJS_skwave_InheritSolid|skwave.InheritSolid" path="references/api/api-skwave"
```

---

## 3. 注意边界

- 本索引不判断用户问题是否应该使用 `skwave`。
- 本索引不维护完整建模流程或脚本顺序。
- 冲击波相关全局开关和节点字段去 [../api-global-variables/](../api-global-variables/) 或 [../api-appendix-full/api-appendix-table-index.md](../api-appendix-full/api-appendix-table-index.md) 查。


