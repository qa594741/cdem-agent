# preprocessing API 索引
本索引用于定位前处理 API 章节、接口、变量和字段；不展开问题理解、模块选择、脚本工作步、案例做法或完整建模流程。

本文件只用于定位前处理 API。前处理真实存在的 Python 类是 `igeo`、`imeshing`、`pargen` 三个；具体函数事实以本 `api-preprocessing/` 拆分文件为准，来源手册仅作维护溯源，不作为普通路由入口。

如果已经知道函数名，优先直接在 [api-preprocessing/](./) 中用 `Grep` 检索函数名或 `HJS_` 锚点；参数顺序、格式定义、备注和范例以具体函数条目为准。

---

## 1. 核心模块入口

| 模块 | 主文档 | 什么时候进入 |
| --- | --- | --- |
| `igeo` | [api-preprocessing-igeo.md](api-preprocessing-igeo.md) | 生成或处理点、线、面、体等几何对象，设置几何分组、尺寸、硬点硬线，导入或绘制几何时 |
| `imeshing` | [api-preprocessing-imeshing.md](api-preprocessing-imeshing.md) | 对几何剖分网格，参数化生成颗粒、杆件、二维/三维单元，移动、复制、细化、合并或提交网格时；网格导入导出（`Import`/`Export`）也在此文档 |
| `pargen` | [api-preprocessing-pargen.md](api-preprocessing-pargen.md) | 导入颗粒填充边界、设置填充参数、生成贴体颗粒或查询颗粒填充控制参数时 |

---

## 2. 检索示例

```text
Grep pattern="HJS_igeo_genPoint|igeo.genPoint" path="references/api/api-preprocessing"
Grep pattern="HJS_imeshing_genMesh|imeshing.genMesh" path="references/api/api-preprocessing"
Grep pattern="HJS_pargen_gen|pargen.gen" path="references/api/api-preprocessing"
Grep pattern="HJS_imesh_importAnsys" path="references/api/api-preprocessing"   # 按 JS 旧方法名查 Python 等价写法
```

---

## 3. 注意边界

- 本索引不判断用户问题是否只需要前处理，还是还需要后续物理求解。
- 本索引不维护完整建模流程或脚本顺序。
- 几何、网格或颗粒生成完成后，是否进入 `blkdyn`、`pdyna` 或其他模块，需要回到问题目标和模块选择判断。

