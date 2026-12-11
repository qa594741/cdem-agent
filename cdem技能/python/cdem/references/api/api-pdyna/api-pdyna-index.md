本索引用于定位 pdyna 颗粒动力学 API 章节、接口、变量和字段；不展开问题理解、模块选择、脚本工作步、案例做法或完整建模流程。
<!--HJS_pdyna_basic_modules-->

# pdyna API 索引

本文件只用于定位 `pdyna` 颗粒动力学 API 章节。脚本生成时，应先按 [CDEM-Working-Mode.md](../../Modeling-Guide/CDEM-Working-Mode.md) 完成问题拆解、建模思路、模块裁决、工作步文件或按需的前处理脚本组织方案，再按 [CDEM-Script-Generation-and-Delivery-Specification.md](../../Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md) 的逐接口验证要求进入本 API 文件核对接口、参数顺序、变量和字段。单接口/变量查询可直接进入 API，但不得凭记忆推断。

如果已经知道函数名，优先直接在 [api-pdyna/](./) 中用 `Grep` 检索函数名或 `HJS_pdyna_` 锚点；参数顺序、格式定义、备注和范例以具体函数条目为准。

---

## 1. 章节路由

| 功能分类 | 章节文件 | 什么时候进入 |
| --- | --- | --- |
| 颗粒生成及调整 | [api-pdyna-Par-Generation.md](api-pdyna-Par-Generation.md) | 创建、导入、填充、调整颗粒时 |
| 颗粒本构及参数设置 | [api-pdyna-Constitutive.md](api-pdyna-Constitutive.md) | 设置颗粒本构模型和材料参数时 |
| 颗粒初边值条件设置 | [api-pdyna-BoundCond.md](api-pdyna-BoundCond.md) | 设置颗粒边界、初始状态或外部作用时 |
| 全局材料参数设置及关联 | [api-pdyna-Glob-Mat-Set-Bind.md](api-pdyna-Glob-Mat-Set-Bind.md) | 设置全局材料参数、接触参数或关联关系时 |
| 非球形颗粒接口 | [api-pdyna-NoSpherical-Particle.md](api-pdyna-NoSpherical-Particle.md) | 使用非球形颗粒或形状相关接口时 |
| 二次开发专用接口 | [api-pdyna-SecDev-Interface.md](api-pdyna-SecDev-Interface.md) | 查颗粒二次开发或扩展接口时 |

---

## 2. 检索示例

```text
Grep pattern="HJS_pdyna_CreateByCoord|pdyna.CreateByCoord" path="references/api/api-pdyna"
Grep pattern="HJS_pdyna_SetMat|pdyna.SetMat" path="references/api/api-pdyna"
Grep pattern="HJS_pdyna_" path="references/api/api-pdyna"
```

---

## 3. 注意边界

- 本索引不判断用户问题是否应该使用 `pdyna`。
- 本索引不维护完整建模流程或脚本顺序。
- 颗粒相关全局开关和结果字段去 [../api-global-variables/](../api-global-variables/) 或 [../api-appendix-full/api-appendix-table-index.md](../api-appendix-full/api-appendix-table-index.md) 查。


