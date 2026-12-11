# CDEM 技能结构说明

> 来源：`D:\File\CDEM\agent\cdem技能`
>
> 说明：本文记录该技能包的目录结构、职责分层、资料路由和主要工作流程，便于后续维护或迁移。

## 1. 总体定位

该技能面向 CDEM（连续-非连续单元法）及 CDyna 软件体系，主要支持：

- CDEM 方法、软件体系、模块和应用场景的知识问答；
- CDEM JavaScript 脚本生成、补全和前处理建模；
- API、变量、字段、本构模型和接口调用的核对；
- 脚本报错、异常结果和数值合理性诊断；
- 相近案例检索，以及仿真结果报告的生成与验证。

技能入口是根目录的 `SKILL.md`。入口文件负责能力边界、阅读顺序、核心约束和资料索引，不承载具体 API 或专项建模细节。

## 2. 目录树

```text
cdem技能/
├── SKILL.md                              # 技能入口、能力边界、核心规则和任务总流程
├── CDEM技能结构说明.md                    # 本文件
├── 块体模块API接口摘录.md                  # blkdyn 模块 16 个常用接口的快速摘录
└── references/                           # 具体知识和事实资料
    ├── Knowledge-Documentation/          # 方法、理论、软件体系和能力背景（3 个文件）
    ├── Modeling-Guide/                   # 工作模式、建模指南、脚本工作流（26 个文件）
    │   └── CDEM-Script-Workflow/         # 通用工作流、典型问题和 13 个工作步
    ├── api/                              # API 总索引及分模块接口文档（69 个文件）
    │   ├── api-dyna-common/
    │   ├── api-global-variables/
    │   ├── api-appendix-full/
    │   ├── api-blkdyn/
    │   ├── api-pdyna/
    │   ├── api-skwave/
    │   ├── api-rdface/
    │   ├── api-structural/
    │   ├── api-coupled/
    │   ├── api-preprocessing/
    │   ├── api-advanced/
    │   └── api-genvi/
    ├── Case-Library/                      # 案例检索和案例正文（27 个文件）
    │   ├── Module-Classification-Case-Library/
    │   │   ├── Case-Library-Script/       # 9 个案例正文文件
    │   │   └── Case-Library-Classification-Table/ # 9 个模块浏览表
    │   └── Problem-Classification-Case-Library/
    │       └── Case-Library-Classification-Table/ # 8 个问题分类入口
    └── Operation-and-Verification/        # 脚本模板、报告规范、示例和图片（24 个文件）
        ├── Shallow-Buried-Blast-Report-Example/
        └── Shallow-Buried-Blast-Report-Example-3D/
```

## 3. 五个资料域的职责

| 资料域 | 主要职责 | 使用时机 |
| --- | --- | --- |
| `Knowledge-Documentation/` | 解释 CDEM 方法、CDyna 软件体系、理论基础、模块层级和能力边界 | 第一次接触 CDEM，或需要解释方法/软件/模块时 |
| `Modeling-Guide/` | 识别用户意图、选择工作模式和模块、组织脚本工作步、处理前处理和调试 | 需要建模、写脚本、改脚本或排查问题时 |
| `api/` | 核对真实接口函数、参数顺序、变量、对象字段和平台调用约定 | 写代码或解释接口时，作为事实依据 |
| `Case-Library/` | 提供按模块和按问题分类的案例检索入口及案例正文 | 需要寻找相近建模组织方式时 |
| `Operation-and-Verification/` | 规定脚本样式、交付格式、浅埋爆炸报告规范，并提供可运行示例和图片 | 输出脚本、报告或做运行验证时 |

## 4. 入口阅读顺序

收到 CDEM/CDyna 请求后，入口规则规定先建立基础认识，再进入专项资料：

1. 阅读 `references/Knowledge-Documentation/CDEM-Basic-Introduction.md`，了解 CDEM 方法、CDyna 和软件体系。
2. 阅读 `references/Modeling-Guide/CDEM-Working-Mode.md`，根据用户请求选择后续资料路径。
3. 按具体任务进入 API、建模指南、案例库或运行验证文档，不一次性加载全部资料。

`SKILL.md` 明确要求：具体任务必须以专项文档为准，不能用入口文件的概括替代 API、参数或物理建模细节。

## 5. 主要任务流程

### 5.1 通用任务

```text
用户意图识别
    ↓
工作模式选择
    ↓
关键信息提取
    ↓
读取对应专项文档
    ↓
交付回答
```

### 5.2 完整物理脚本生成

```text
问题理解
  → 关键信息确认与提取
  → CDEM 模块判别
  → 脚本组织顺序（工作步）
  → API 核对与案例参考
  → 交付前检查
  → 输出 CDEM JavaScript 脚本
```

建模指南中的 `CDEM-Script-Workflow/` 提供通用入口、典型问题工作流、非固定工作流方向和 13 个分步文档，覆盖从工作目录与全局开关到结果输出和后处理的完整链路。

## 6. API 结构

API 总索引位于 `references/api/api-index.md`。当前接口资料按以下对象或能力分组：

| API 目录 | 主要内容 |
| --- | --- |
| `api-dyna-common/` | 通用控制、求解、结果、扩展和公共接口 |
| `api-global-variables/` | 全局变量、计算开关和全局状态 |
| `api-appendix-full/` | 单元、节点、接触、颗粒和多场对象级字段 |
| `api-blkdyn/` | 块体动力学 |
| `api-pdyna/` | 颗粒动力学 |
| `api-skwave/` | 冲击波 |
| `api-rdface/` | 刚性面、刚体边界和接触 |
| `api-structural/` | `bar`、`link`、`trff` 等结构单元和支护 |
| `api-coupled/` | `poresp`、`fracsp`、`heatcd` 等渗流/热耦合 |
| `api-preprocessing/` | 几何、网格、颗粒生成和导入前处理 |
| `api-advanced/` | `pcmm`、`mpm`、`pfly` 等扩展接口 |
| `api-genvi/` | Genvi 平台级 JavaScript 调用 |

接口核对原则是“API 文档优先”：不得凭记忆捏造函数名、参数数量、输入类型或字段名；案例只能作为组织方式参考，不能替代 API 事实。

## 7. 案例库结构

案例库分成两个互补的库：

### 7.1 模块分类库

位置：`references/Case-Library/Module-Classification-Case-Library/`

- `Case-Library-Script/`：9 个案例正文文件，包含元数据和源脚本，是案例正文的唯一存放位置。
- `Case-Library-Classification-Table/`：9 个对应的浏览总表，用于按模块快速查看案例定位和简介。

### 7.2 问题分类库

位置：`references/Case-Library/Problem-Classification-Case-Library/Case-Library-Classification-Table/`

共 8 个问题分类入口，覆盖冲击损伤、岩土稳定与开挖、颗粒与散体、多场耦合、气相冲击波与流固加载、结构单元与多体接触、材料本构验证、平台工具与二次开发。

检索时先按问题分类库找候选，再根据跳转锚回到模块分类库阅读案例正文；案例不替代 API 文档。

## 8. 建模与交付支撑

`Modeling-Guide/` 主要负责“怎么组织问题和脚本”，包括：

- 意图识别和关键信息提取；
- 主模块/辅助模块判定；
- 几何、网格和复杂拓扑前处理；
- 13 个脚本工作步；
- 脚本生成与交付规范；
- 数值合理性检查；
- 运行时报错和异常结果诊断。

`Operation-and-Verification/` 主要负责“怎么写得规范、怎么验证”，包括：

- `CDEM-Script-Style-Template.md`：JavaScript 脚本骨架、分节和注释样式；
- `shallow_blast_report.py`、`shallow_blast_report_3d.py`：浅埋爆炸二维/三维后处理脚本；
- 浅埋爆炸仿真报告规范；
- 二维和三维完整报告示例及配套图片。

## 9. 文件统计（按当前目录实际扫描）

| 范围 | 数量 |
| --- | ---: |
| 根目录文件 | 3（`SKILL.md` + 2 个说明/摘录文件） |
| `references/` 文件 | 149 |
| 全部文件 | 152（加入本结构说明和接口摘录后） |
| Markdown 文件 | 134 |
| Python 文件 | 3 |
| PNG 图片 | 15 |

> `references/` 的 149 个文件为本次整理前扫描结果；根目录新增的两个 Markdown 文件分别是本结构说明和块体模块 API 接口摘录。

## 10. 维护要点

1. `SKILL.md` 保持为入口和路由，不把专项 API 或大段知识复制进去。
2. 新增接口时，先更新对应 `api-*` 文档和 `api-index.md` 的路由。
3. 新增案例时，正文放入模块分类库，问题分类库只增加定位和跳转信息。
4. 生成 CDEM JavaScript 前，先读取脚本样式模板、生成与交付规范，并逐项核对 API。
5. 输出结论时区分“文档明确事实”“案例中的做法”和“需要进一步验证的判断”。
