# dyna.Set() / dyna.GetValue() 全局变量索引
本索引用于定位 CDyna 全局参数、计算开关、输出控制和全局获取量。对应原手册附表 1.1–1.11；附表 2–19 的对象级字段与属性请查 [`../api-appendix-full/api-appendix-table-index.md`](../api-appendix-full/api-appendix-table-index.md)。

附表 1.1–1.10 的变量通常通过 `dyna.Set("变量名 参数1 参数2 ...")` 设置，并通过 `dyna.GetValue("变量名")` 获取；附表 1.11 的变量只能通过 `dyna.GetValue("变量名")` 获取。参数类型：`I` 表示整数，`F` 表示浮点数。

这里的“全局变量”是 CDEM API 的作用域概念，不是 JavaScript 语法中的全局变量；这些变量描述整个求解环境、模型或计算过程，不属于某一个单元、节点或颗粒。

不确定某个建模动作是否属于全局开关时，先按相关工作步文件确定步骤内控制方向，再查 [`../api-index.md`](../api-index.md) 区分全局变量、对象字段和模块函数；确定需要核对全局变量后，再回到本索引查变量名称、参数和读写方式。

---

## 1. 章节路由

| 分类 | 章节文件 | 什么时候进入 |
| --- | --- | --- |
| 计算过程类（附表 1.1） | [Section-01](api-global-variables-Section-01.md) | 查求解、计算过程或时间控制变量时 |
| 输入输出类（附表 1.2） | [Section-02](api-global-variables-Section-02.md) | 查输入输出控制变量时 |
| 固体单元类（附表 1.3） | [Section-03](api-global-variables-Section-03.md) | 查固体计算相关全局变量时 |
| 接触碰撞类（附表 1.4） | [Section-04](api-global-variables-Section-04.md) | 查接触、碰撞或刚体接触相关全局变量时 |
| 渗流计算类（附表 1.5） | [Section-05](api-global-variables-Section-05.md) | 查孔隙渗流、裂隙渗流或流固耦合全局变量时 |
| 热传导计算类（附表 1.6） | [Section-06](api-global-variables-Section-06.md) | 查热传导或热-力相关全局变量时 |
| 杆件计算类（附表 1.7） | [Section-07](api-global-variables-Section-07.md) | 查杆件、支护结构相关全局变量时 |
| 颗粒计算类（附表 1.8） | [Section-08](api-global-variables-Section-08.md) | 查颗粒计算相关全局变量时 |
| 冲击波计算类（附表 1.9） | [Section-09](api-global-variables-Section-09.md) | 查冲击波相关全局变量时 |
| 辅助控制类（附表 1.10） | [Section-10](api-global-variables-Section-10.md) | 查辅助控制变量时 |
| 单元节点数量获取类（附表 1.11） | [Section-11](api-global-variables-Section-11.md) | 查只能获取的全局统计量时 |
| 附表 2–19 导航 | [api-appendix-full](../api-appendix-full/api-appendix-table-index.md) | 查具体对象的字段与属性时 |

---

## 2. 检索示例

```text
Grep pattern="Particle_Out_Kill" path="references/api/api-global-variables"
Grep pattern="Config_PoreSeepage|PoreSeepage_Cal" path="references/api/api-global-variables"
```

