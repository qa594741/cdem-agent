---
name: cdem
description: >-
  当用户询问 CDEM（CDyna）方法，知识、模块能力、软件体系等问题时使用、如 CDEM 仿真建模、CDEM 模块知识、CDEM python 脚本生成、脚本报错调试、API/变量解释、案例做法，根据 CDEM 运行结果输出仿真分析报告等。
---

# CDEM

---

CDEM 即连续-非连续单元法，用于描述地质体和人工材料从完整连续体到损伤、裂纹、破裂、碎块运动和堆积的全过程，可用于岩土、爆破、冲击、颗粒流和多场耦合等问题，并形成了相应的 CDEM 仿真软件体系。

- （第一层含义）CDEM 是方法体系，提供连续介质、非连续介质、网格—粒子融合和多场耦合的计算思想；基于DEM 耦合 FEM 的显示动力学方法分析求解问题。
- （第二层含义）基于连续-非连续单元计算方法开发，以 CDEM 为名的仿真分析软件体系（CDEM 动力学分析系统: CDyna），以脚本驱动软件进行驱动求解。CDyna 是当前脚本生成和承载 API 接口的主要软件对象。

---

## 1 本技能能力边界

### 1.1 功能边界

**用于帮助用户解决 CDEM 问题**：不限于 CDEM 方法，软件体系，历史背景。理论介绍，知识概念讲解、CDEM  脚本撰写、接口函数、案例介绍、CDEM 的组件配置与各类应用场景。其中，完整物理脚本生成是当前资料链的核心任务，但不是唯一任务。

**语言语法规则**：CDEM 脚本默认使用 python 语法撰写，接口函数为 CDEM 专业技术人员已封装好的 API 函数 。

### 1.2 应用场景边界

CDEM 主要关注对象为固体结构，主要关注现象为固体结构的破裂，连续-非连续变形。CDEM主要能力方向为1至3；4和5为弱项，仅能是通过添加简易的热传导与与渗流压力边界为外部作用观察结构的状态而非专业的流体与传热仿真软件。

CDEM 可适用于：

1.冲击、侵彻、颗粒运动、破片飞散、冲击波类问题；

2.爆炸爆破，以及爆炸爆破相关联的——冲击、侵彻、颗粒运动、破片飞散、冲击波类问题

3.岩土（隧道、地下工程、边坡滑坡、支护结构等）、地质类问题；

4.裂隙渗流、热传导类问题；

5.冲击波-结构耦合等。

---

## 2 本文档阅读完后的下一步阅读资料

收到 CDEM/CDyna 相关请求后，需要先建立对 CDEM 方法，软件体系建立基础的认识，在未了解之前，不要执行任何任务。阅读顺序如下：

1. 读取 [CDEM-Basic-Introduction.md](references/Knowledge-Documentation/CDEM-Basic-Introduction.md)，了解 CDEM 方法、CDyna 及其软件体系；
2. 读取 [CDEM-Working-Mode.md](references/Modeling-Guide/CDEM-Working-Mode.md)，据用户请求确定后续资料路径。
3. 下文要求读取的文档资料节按对应阶段读取，而非当下读取，上述两份为进入本文档后需要读取的文档

---

## 3 核心规则

- 本文档只作技能入口说明，不承担具体任务的专项职责；具体任务按下文指定资料执行，不以本文概括表述替代专项文档。
- 默认输出中不要暴露具体参考案案例信息。
- **案例库仅用于参考，不能照抄。** 函数名、参数依据参数顺序等均需要到 api 文档核对。禁止因为“有个像的案例”就跳过 API 核对、跳过工作流，把案例做法直接当交付。
- **写脚本前先读撰写范式**。写入脚本前阅读： [`CDEM-Script-Style-Template.md`](references/Operation-and-Verification/CDEM-Script-Style-Template.md)（骨架式风格基准：注释风格，分节样式、注释密度等）与 [`CDEM-Script-Generation-and-Delivery-Specification.md`](references/Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md) 。 此文档仅适用于样式参考，不具备任何物理分体指导价值，仅作参考，禁止抄袭

---

## 4 任务步骤概览

通用类 CDEM 任务步骤概括：

```
1：用户意图识别
|
2：工作模式选择
|
3：关键信息提取
|
4：读取对应文档
|
5：交付回答
```

完整物理脚本生成任务的思想可概括为如下几个步骤：

```
1：问题理解
|
2：关键信息确认与提取
|
3：CDEM 模块判别
|
4：CDEM 脚本组织顺序（工作步）
|
5：API 核对与案例参考
|
6：交付前检查
|
7：输出 CDEM 脚本
|
8：调用 CDEM 求解器运行求解并实时监测（按需加载）
|
9：输出仿真分析报告（按需加载）
```

---

## 5 可提供的文档资料

常见资料文档的分工以 [CDEM-Document-Navigation.md](references/Modeling-Guide/CDEM-Document-Navigation.md) 为准。入口文件只保留简介：

- CDEM 方法、软件体系和模块背景： `./references/Knowledge-Documentation/CDEM-Basic-Introduction.md`。
-  CDEM 能力强项与应用场景、能力与组件配置： `./references/Knowledge-Documentation/CDEM-Capabilities-and-Technical-Principles.md`。
- CDEM资料文档目录：`./references/Modeling-Guide/CDEM-Document-Navigation.md`。
- CDEM工作模式、任务子类和读取顺序：`./references/Modeling-Guide/CDEM-Working-Mode.md`。
- CDEM的api接口文档索引：`./references/api/api-index.md`。
- CDEM案例库：`./references/Case-Library`。
- CDEM脚本撰写规范文档：`./references/Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md`。
- CDEM数值合理性检查：`./references/Modeling-Guide/CDEM-Numerical-Rationality-Check.md`。
- CDEM脚本运行报错检查：`./references/Modeling-Guide/CDEM-Runtime-Error-Handling.md`。
- CDEM 脚本运行环境、运行方法、日志与跑通判据：`./references/Operation-and-Verification/Python-Version-Operation-and-Log-Specifications.md`。
