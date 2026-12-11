# rdface API 索引
本索引用于定位 rdface 刚性面、柔性面和刚体相关 API 章节、接口、变量和字段；不展开问题理解、模块选择、脚本工作步、案例做法或完整建模流程。

本文件只用于定位 `rdface` 刚性面/刚体相关 API 章节。脚本生成时，应先按 [CDEM-Working-Mode.md](../../Modeling-Guide/CDEM-Working-Mode.md) 完成问题拆解、建模思路、模块裁决、工作步文件或按需的前处理脚本组织方案，再按 [CDEM-Script-Generation-and-Delivery-Specification.md](../../Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md) 的逐接口验证要求进入本 API 文件核对接口、参数顺序、变量和字段。单接口/变量查询可直接进入 API，但不得凭记忆推断。

如果已经知道函数名，优先直接在 [api-rdface/](./) 中用 `Grep` 检索函数名或 `HJS_rdface_` 锚点；参数顺序、格式定义、备注和范例以具体函数条目为准。

---

## 1. 章节路由

| 功能分类 | 章节文件 | 什么时候进入 |
| --- | --- | --- |
| 刚性面/刚体接口 | [api-rdface-Interfacefun.md](api-rdface-Interfacefun.md) | 查 `rdface` 创建、运动、接触或刚体边界相关接口时 |

---

## 2. 本轮补入的待核实接口

以下接口已按 `api-rdface汇总.md` 补入正文，可在 `api-rdface-Interfacefun.md` 中继续核实参数签名：

- `ApplyPartMomentById`
- `ApplyPartMomentByName`
- `GetNodeValue`
- `SetNodeValue`

---

## 3. 检索示例

```text
Grep pattern="HJS_rdface_|rdface.|ApplyPartMomentById|ApplyPartMomentByName|GetNodeValue|SetNodeValue" path="references/api/api-rdface"
```

---

## 4. 注意边界

- 本索引不判断用户问题是否应该使用 `rdface`。
- 本索引不维护完整建模流程或脚本顺序。
- 接触相关全局开关和结果字段去 [../api-global-variables/](../api-global-variables/) 或 [../api-appendix-full/api-appendix-table-index.md](../api-appendix-full/api-appendix-table-index.md) 查。


