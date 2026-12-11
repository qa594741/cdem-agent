# bar / link / trff API 索引
本索引用于定位 `bar`、`link`、`trff` 三类接口对象的 API 章节、接口、变量和字段；不展开问题理解、模块选择、脚本工作步、案例做法或完整建模流程。

本目录为结构单元和耦合面接口资料的归档入口。`api-structural` 是 API 目录名，不是脚本中的函数前缀；脚本查证时应按真实接口对象 `bar`、`link`、`trff` 定位。脚本生成时，应先按 [CDEM-Working-Mode.md](../../Modeling-Guide/CDEM-Working-Mode.md) 完成问题拆解、建模思路、模块裁决、工作步文件或按需的前处理脚本组织方案，再按 [CDEM-Script-Generation-and-Delivery-Specification.md](../../Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md) 的逐接口验证要求进入本 API 文件核对接口、参数顺序、变量和字段。单接口/变量查询可直接进入 API，但不得凭记忆推断。

如果已经知道函数名，优先直接在 [api-structural/](./) 中用 `Grep` 检索函数名或 `HJS_` 锚点；参数顺序、格式定义、备注和范例以具体函数条目为准。

---

## 1. 章节路由

| 功能分类 | 章节文件 | 什么时候进入 |
| --- | --- | --- |
| 杆件单元接口 | [api-structural-Bar-Interfacefun.md](api-structural-Bar-Interfacefun.md) | 查 `bar`、锚杆、杆件或梁杆类接口时 |
| Link 单元接口 | [api-structural-Link-Interfacefun.md](api-structural-Link-Interfacefun.md) | 查 `link`、连接件或弹簧连接相关接口时 |
| 耦合面接口 | [api-structural-Trff-Interfacefun.md](api-structural-Trff-Interfacefun.md) | 查 `trff`、耦合面或传力面相关接口时 |

---

## 2. 检索示例

```text
Grep pattern="HJS_bar_|bar." path="references/api/api-structural"
Grep pattern="HJS_link_|link." path="references/api/api-structural"
Grep pattern="HJS_trff_|trff." path="references/api/api-structural"
```

---

## 3. 注意边界

- 本索引不判断用户问题是否应该使用结构单元。
- 本索引不维护完整建模流程或脚本顺序。
- 结构单元相关全局开关和结果字段去 [../api-global-variables/](../api-global-variables/) 或 [../api-appendix-full/api-appendix-table-index.md](../api-appendix-full/api-appendix-table-index.md) 查。


