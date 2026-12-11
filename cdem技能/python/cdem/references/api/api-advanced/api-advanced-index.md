# pcmm / mpm / pfly API 索引
本索引用于定位 `pcmm`、`mpm`、`pfly` 三类接口对象的 API 章节、接口、变量和字段；不展开问题理解、模块选择、脚本工作步、案例做法或完整建模流程。

本目录为 `pcmm`、`mpm`、`pfly` 相关扩展接口资料的归档入口。`api-advanced` 是 API 目录名，不是脚本中的函数前缀；脚本查证时应按真实接口对象 `pcmm`、`mpm`、`pfly` 定位。模块判定与主辅判定看 [CDEM-Module-Select.md](../../Modeling-Guide/CDEM-Module-Select.md)，脚本交付规则看 [CDEM-Script-Generation-and-Delivery-Specification.md](../../Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md)。

如果已经知道函数名，优先直接在 [api-advanced/](./) 中用 `Grep` 检索函数名或 `HJS_` 锚点；参数顺序、格式定义、备注和范例以具体函数条目为准。

---

## 1. 章节路由

| 功能分类 | 章节文件 | 什么时候进入 |
| --- | --- | --- |
| `pcmm` 接口 | [api-advanced-Pcmm-InterfaceFun.md](api-advanced-Pcmm-InterfaceFun.md) | 查 PCMM 相关接口时 |
| `mpm` 接口 | [api-advanced-Mpm-Interfacefun.md](api-advanced-Mpm-Interfacefun.md) | 查 MPM 相关接口时 |
| `pfly` 接口 | [api-advanced-Pfly-Interfacefun.md](api-advanced-Pfly-Interfacefun.md) | 查破片飞行、飞散参数或 `pfly` 相关接口时 |

---

## 2. 检索示例

```text
Grep pattern="HJS_pfly_SetFlyPara|pfly.SetFlyPara" path="references/api/api-advanced"
Grep pattern="HJS_pcmm_|pcmm." path="references/api/api-advanced"
Grep pattern="HJS_mpm_|mpm." path="references/api/api-advanced"
```

---

## 3. 查证边界

- 本索引不判断用户问题是否应该使用 `pcmm`、`mpm` 或 `pfly`。
- 本索引不维护完整建模流程或脚本顺序。
- 全局开关和结果字段去 [../api-global-variables/](../api-global-variables/) 或 [../api-appendix-full/api-appendix-table-index.md](../api-appendix-full/api-appendix-table-index.md) 查。



