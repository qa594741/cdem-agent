# dyna common API 索引
本索引用于定位 dyna 通用 API 章节、接口、变量和字段；不展开问题理解、模块选择、脚本工作步、案例做法或完整建模流程。

本文件只用于定位 `dyna` 通用 API 章节。脚本交付规则看 [CDEM-Script-Generation-and-Delivery-Specification.md](../../Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md)，具体参数顺序、格式定义、备注和范例以具体函数条目为准。

如果已经知道函数名，优先直接在 [api-dyna-common/](./) 中用 `Grep` 检索函数名或 `HJS_` 锚点。

---

## 1. 章节路由

| 功能分类 | 章节文件 | 什么时候进入 |
| --- | --- | --- |
| 全局量设置及获取 | [api-dyna-common-Set-Get-GlobalVal.md](api-dyna-common-Set-Get-GlobalVal.md) | 查 `dyna.Set()`、`dyna.GetValue()` 等全局量接口时 |
| 求解过程设置 | [api-dyna-common-Solve-Set.md](api-dyna-common-Solve-Set.md) | 查求解过程、时间步或循环控制相关接口时 |
| 结果查看设置 | [api-dyna-common-Result-Set.md](api-dyna-common-Result-Set.md) | 查结果查看、显示或输出控制相关接口时 |
| 通用信息输出设置 | [api-dyna-common-GenDataExport-Set.md](api-dyna-common-GenDataExport-Set.md) | 查通用信息导出接口时 |
| 二次开发接口 | [api-dyna-common-SecDevelop-Function.md](api-dyna-common-SecDevelop-Function.md) | 查 UDF、二次开发或扩展接口时 |

---

## 2. 检索示例

```text
Grep pattern="HJS_dyna_|dyna." path="references/api/api-dyna-common"
Grep pattern="dyna.Set|dyna.GetValue" path="references/api/api-dyna-common"
```

---

## 3. 注意边界

- 本索引不维护完整脚本顺序。
- 具体全局变量名和参数优先查 [../api-global-variables/](../api-global-variables/)。
- 节点、单元、颗粒等结果字段查 [../api-appendix-full/api-appendix-table-index.md](../api-appendix-full/api-appendix-table-index.md)。

