# CDEM 前处理拓扑模式

本文是 [`CDEM-Preprocessing-Guide.md`](CDEM-Preprocessing-Guide.md) 的复杂拓扑展开文件，只在 CDEM 内部使用 `igeo` 构造含孔洞、保留子域或硬特征的二维/三维几何时读取。本文表达拓扑关系、适用边界和事实依据，不维护可直接照抄的 API 签名。

## 1. 共用符号

| 符号 | 含义 |
| --- | --- |
| `outerLoop` / `outerShell` | 父域外边界 |
| `holeLoop` / `cavityShell` | 只扣除、不生成材料区的孔洞/空腔边界 |
| `retainedLoop` / `retainedShell` | 从父域扣除后还要单独生成的保留子域边界 |
| `hardLine` / `hardSurface` | 只控制网格、不改变材料区的硬特征 |
| `parentSurface` / `parentVolume` | 扣除内部边界后的父域 |
| `retainedSurface` / `retainedVolume` | 独立保留子域 |

下列片段是**拓扑伪代码**。函数是否接受数组、对象类型、组号和可选参数，必须查 [`api-preprocessing`](../api/api-preprocessing/api-preprocessing-index.md)。

---

## 2. 二维模式：`LineLoop → Surface`

### 2.1 单一父面

```text
parentSurface = Surface([outerLoop])
```

适用于没有内部孔洞、保留区或硬特征的单一封闭域。

### 2.2 父面内有孔洞

```text
parentSurface = Surface([outerLoop, holeLoop])
```

- `holeLoop` 只进入父面边界列表；
- 不再从 `holeLoop` 生成材料面；
- 典型场景：巷道空洞、炮孔空腔、被挖去区域。

### 2.3 父面内有保留子域

```text
parentSurface   = Surface([outerLoop, retainedLoop])
retainedSurface = Surface([retainedLoop])
```

父面先扣除，子面再单独生成，避免空间重叠。典型场景：装药区、夹杂体、不同材料区。

### 2.4 同时存在孔洞和保留子域

```text
parentSurface   = Surface([outerLoop, holeLoop, retainedLoop])
retainedSurface = Surface([retainedLoop])
```

- `holeLoop`：只扣除；
- `retainedLoop`：扣除后保留；
- 二者不能因为都位于父域内部而采用相同处理。

案例 `Block-Module-Extended-Case-Library·034`（爆炸与网格）可作为这一二维模式的组织方式参考：地下矩形域是父面，巷道矩形是孔洞，圆形装药区是保留子域。

### 2.5 父面内有硬线

```text
parentSurface = Surface([outerLoop])
Embed(hardLine, parentSurface)
```

硬线只要求网格沿其经过：

- 不进入扣除边界列表；
- 不生成材料面；
- 不把 `LineLoop ID` 当成 `Line ID`。

节理/裂缝只有在明确表示张开空腔且不参与计算时才按孔洞处理；若只是控制网格走向，按硬特征处理。

---

## 3. 二维组合示例的建模写法

用户要求“矩形岩体内有巷道空洞和圆形装药区”时，先输出拓扑计划：

```text
outer：岩体外矩形
hole：巷道边界，只扣除
retained region：装药圆边界，父域扣除后单独生成
parent：outer - hole - retained
child：retained
```

然后说明：

1. 用边界对象构造外矩形、巷道和装药区；
2. 用三条边界生成岩体父面；
3. 用装药边界单独生成装药面；
4. 由 `imeshing` 剖分；
5. 交给 `blkdyn` 后返回爆炸/爆破脚本组织方案继续材料、爆源和求解。

具体函数调用以 `Block-Module-Extended-Case-Library·034` 与 API 为准，不在本附录复制第二份完整脚本。

---

## 4. 三维模式：`Surface → SurfaceLoop → Volume`

当前案例库没有干净的三维复杂父子拓扑案例。以下内容是拓扑组织方式，不是案例实测模板；对象生成、面壳闭合、方向和 `genVolume` 参数必须逐项查 API。

### 4.1 单一父体

```text
parentVolume = Volume([outerShell])
```

适用于封闭、无内部对象的单一体。

### 4.2 父体内有空腔

```text
parentVolume = Volume([outerShell, cavityShell])
```

`cavityShell` 只作为内部空腔边界，不再生成材料体。

### 4.3 父体内有保留子体

```text
parentVolume   = Volume([outerShell, retainedShell])
retainedVolume = Volume([retainedShell])
```

父体扣除后再生成独立子体，用于不同组号、材料或装药区域。

### 4.4 同时存在空腔和保留子体

```text
parentVolume   = Volume([outerShell, cavityShell, retainedShell])
retainedVolume = Volume([retainedShell])
```

典型抽象场景：长方体岩体 + 贯通巷道空腔 + 球形装药保留体。

### 4.5 父体内有硬面

```text
parentVolume = Volume([outerShell])
Embed(hardSurface, parentVolume)
```

硬面只控制网格，不是空腔，也不是独立材料体。

---

## 5. 快捷几何函数的边界

### 5.1 可以考虑快捷面/体的情况

- 单独规整对象；
- 内部没有孔洞、保留区或硬特征；
- 多个对象彼此独立、不相交、不相切；
- API 明确支持所需对象和返回类型。

### 5.2 不应依赖快捷函数的情况

- 父面内部再生成子面，期待自动挖空；
- 父体内部再生成子体，期待自动相减；
- 用快捷面/体绕过父域内部边界列表；
- 把空间位置上的包含关系误当成拓扑关系已经建立。

应将规则限定在 CDEM 内部 `igeo` 路径。若外部 CAD/网格工具已经完成布尔、分区和组号，则直接进入外部网格导入，不必在 CDEM 内重构。

---

## 6. 错误与正确模式对照

### 6.1 错误：父面和保留子面直接叠加

```text
错误：parent = DirectSurface(outer)
      child  = DirectSurface(inner)
```

这只生成两个空间重叠的面，不表示“父面减去子面”。

```text
正确：parent = Surface([outerLoop, retainedLoop])
      child  = Surface([retainedLoop])
```

### 6.2 错误：把孔洞也生成材料面

```text
错误：parent = Surface([outerLoop, holeLoop])
      hole   = Surface([holeLoop])
```

若用户明确说孔洞不参与计算，第二行会把空域重新变成材料区。

```text
正确：parent = Surface([outerLoop, holeLoop])
```

### 6.3 错误：保留子域只扣除、不生成

```text
错误：parent = Surface([outerLoop, retainedLoop])
```

如果内部区域本应作为装药或不同材料保留，它会从计算域消失。

```text
正确：parent = Surface([outerLoop, retainedLoop])
      child  = Surface([retainedLoop])
```

### 6.4 错误：把硬特征当孔洞

```text
错误：parent = Surface([outerLoop, hardLine])
```

硬线不是封闭孔洞边界。应先生成父面，再用文档化硬特征接口压入。

### 6.5 错误：混淆对象 ID

不能仅凭数值 ID 相似就互换：

- `Line ID`；
- `LineLoop ID`；
- `Surface ID`；
- `SurfaceLoop ID`；
- `Volume ID`。

具体接口接受哪种对象，以 API 参数说明为准。

---

## 7. 拓扑依据与事实边界

| 内容 | 权威位置 |
| --- | --- |
| 对象分类和拓扑决策 | 本附录与 [`CDEM-Preprocessing-Guide.md`](CDEM-Preprocessing-Guide.md) |
| 二维组织方式参考 | 爆炸/爆破类块体案例，见 [`模块分类库`](../Case-Library/Module-Classification-Case-Library/Case-Library-Script/) 块体模块各文件 |
| 三维接口、对象类型和返回值 | [`api-preprocessing-igeo.md`](../api/api-preprocessing/api-preprocessing-igeo.md) |
| 剖分与网格对象 | [`api-preprocessing-imeshing.md`](../api/api-preprocessing/api-preprocessing-imeshing.md) |
| 外部网格读取/装配（`imeshing.Import`/`imeshing.Export`） | [`api-preprocessing-imesh.md`](../api/api-preprocessing/api-preprocessing-imeshing.md) |
| 通用错误与结果风险 | [`CDEM-Runtime-Error-Handling.md`](CDEM-Runtime-Error-Handling.md) |

如果 API 文档内部对返回对象或名称存在冲突，不在本文自行裁决为确定事实；应提示冲突并以运行环境或维护后的 API 文档核实。

---

## 8. 复杂拓扑自检

- [ ] 所有内部对象都已分类？
- [ ] 孔洞/空腔只扣除、不生成材料区？
- [ ] 保留子域先扣除、再单独生成？
- [ ] 硬特征只控制网格？
- [ ] 独立对象确实互不包含、相交或相切？
- [ ] 二维对象类型是否区分线与线环？
- [ ] 三维面壳是否闭合，面方向是否经 API/软件检查？
- [ ] 父子面/体是否无空间重叠？
- [ ] 三维模式是否明确标注为拓扑规则与 API 能力组合得到，而非案例实测模板？
- [ ] 网格完成后是否返回目标模块继续物理设置？
