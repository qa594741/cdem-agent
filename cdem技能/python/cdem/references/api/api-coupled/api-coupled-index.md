# coupled API 索引
本索引用于定位 coupled 耦合模块 API 章节、接口、变量和字段；不展开问题理解、模块选择、脚本工作步、案例做法或完整建模流程。

本文件只用于定位耦合模块 API 章节，覆盖 `poresp`、`fracsp`、`heatcd` 等模块。脚本生成时，应先按 [CDEM-Working-Mode.md](../../Modeling-Guide/CDEM-Working-Mode.md) 完成问题拆解、建模思路、模块裁决、工作步文件或按需的前处理脚本组织方案，再按 [CDEM-Script-Generation-and-Delivery-Specification.md](../../Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md) 的逐接口验证要求进入本 API 文件核对接口、参数顺序、变量和字段。单接口/变量查询可直接进入 API，但不得凭记忆推断。

如果已经知道函数名，优先直接在 [api-coupled/](./) 中用 `Grep` 检索函数名或 `HJS_` 锚点；参数顺序、格式定义、备注和范例以具体函数条目为准。

---

## 1. 章节路由

| 功能分类 | 章节文件 | 什么时候进入 |
| --- | --- | --- |
| 孔隙渗流接口 | [api-coupled-Poresp-Interfacefun.md](api-coupled-Poresp-Interfacefun.md) | 查 `poresp`、孔隙渗流属性、边界或计算接口时 |
| 裂隙渗流接口 | [api-coupled-Fracsp-Interfacefun.md](api-coupled-Fracsp-Interfacefun.md) | 查 `fracsp`、裂隙渗流或水力压裂相关接口时 |
| 热传导接口 | [api-coupled-Heatcd-Interfacefun.md](api-coupled-Heatcd-Interfacefun.md) | 查 `heatcd`、热传导或热-力耦合相关接口时 |

---

## 2. 检索示例

```text
Grep pattern="HJS_poresp_SetPropByCoord|poresp.SetPropByCoord" path="references/api/api-coupled"
Grep pattern="HJS_fracsp_|fracsp." path="references/api/api-coupled"
Grep pattern="HJS_heatcd_|heatcd." path="references/api/api-coupled"
```

---

## 3. 注意边界

- 本索引不判断用户问题是否应该使用渗流、裂隙渗流或热传导模块。
- 本索引不维护完整建模流程或脚本顺序。
- 全局开关优先查 [../api-global-variables/](../api-global-variables/)，结果字段查 [../api-appendix-full/api-appendix-table-index.md](../api-appendix-full/api-appendix-table-index.md)。


