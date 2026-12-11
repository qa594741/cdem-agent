<!--HJS_blkdyn_Call_Solver-->

## 核心求解函数调用

核心求解模块包括单元变形力计算、接触力计算、节点运动计算、阻尼力计算及动态条件施加等，具体如表3.16所示。

<center>表3.16核心求解函数对应的接口</center>

| **序号** | **方法**                  | **说明**                                               |
| -------- | ------------------------- | ------------------------------------------------------ |
| 1        | CalBlockForce             | 计算单元变形力                                         |
| 2        | CalContactForce           | 寻找接触，计算接触力                                   |
| 3        | CalDynaBound              | 计算动态边界                                           |
| 4        | CalSpringBound            | 计算弹簧边界                                           |
| 5        | CalRayleighDamp           | 计算瑞利阻尼力                                         |
| 6        | CalQuietBound             | 计算静态边界条件（无反射）                             |
| 7        | CalFreeFieldBound         | 计算自由场边界（无反射）                               |
| 8        | CalShockWaveBound         | 计算冲击波边界                                         |
| 9        | CalNodeMovement           | 计算节点运动                                           |
| 10       | Solver                    | 块体模块核心求解器                                     |
| 11       | StopCal                   | 停止计算                                               |
| 12       | CalElemForce              | 根据软件内置的有限体积法计算指定单元的单元变形力。     |
| 13       | CalElemForceByStiffMatrix | 根据单元刚度矩阵法计算一个单元的节点力。               |
| 14       | CalElemForceByFVM         | 采用FVM计算一个单元的节点力。                          |
| 15       | RenewNodalSS              | 根据单元的应变、应力，更新节点的应变及应力，便于显示。 |

<!--HJS_blkdyn_CalBlockForce-->

### CalBlockForce方法

#### 说明

计算块体的变形力。

#### 格式定义

blkdyn.CalBlockForce()

#### 参数

无。

#### 备注

用户自定义求解过程时，调用该接口函数可实现单元变形力的求解。

#### 范例

```python
blkdyn.CalBlockForce()
```

<!--HJS_blkdyn_CalContactForce-->

### CalContactForce方法

#### 说明

寻找接触，计算接触力。

#### 格式定义

blkdyn.CalContactForce()

#### 参数

无。

#### 备注

用户自定义求解过程时，调用该接口函数可实现接触寻找及接触力的求解。

#### 范例

```python
blkdyn.CalContactForce()
```

<!--HJS_blkdyn_CalDynaBound-->

### CalDynaBound方法

#### 说明

计算动态边界。

#### 格式定义

blkdyn.CalDynaBound()

#### 参数

无。

#### 备注

用户自定义求解过程时，调用该接口函数可实现动态边界的施加。动态边界可通过3.6节ApplyDyna相关接口函数设置。

#### 范例

```python
blkdyn.CalDynaBound()
```

<!--HJS_blkdyn_CalSpringBound-->

### CalSpringBound方法

#### 说明

计算弹簧边界条件。

#### 格式定义

blkdyn.CalSpringBound()

#### 参数

无。

#### 备注

用户自定义求解过程时，调用该接口函数可实现弹簧边界的求解。弹簧边界的施加可通过3.5节SetSpringBound相关接口函数设置。

#### 范例

```python
blkdyn.CalSpringBound()
```

<!--HJS_blkdyn_CalRayleighDamp-->

### CalRayleighDamp方法

#### 说明

计算瑞利阻尼。

#### 格式定义

blkdyn.CalRayleighDamp()

#### 参数

无。

#### 备注

用户自定义求解过程时，调用该接口函数可实现瑞利阻尼力的计算。

#### 范例

```python
blkdyn.CalRayleighDamp()
```

<!--HJS_blkdyn_CalQuietBound-->

### CalQuietBound方法

#### 说明

计算静态边界条件，实现无反射功能。

#### 格式定义

blkdyn.CalQuietBound()

#### 参数

无。

#### 备注

用户自定义求解过程时，调用该接口函数可实现静态边界的计算，静态边界可通过3.6节SetQuietBound实现。

#### 范例

```python
blkdyn.CalQuietBound()
```

<!--HJS_blkdyn_CalFreeFieldBound-->

### CalFreeFieldBound方法

#### 说明

自由场边界计算，实现无反射功能。

#### 格式定义

blkdyn.CalFreeFieldBound()

#### 参数

无。

#### 备注

用户自定义求解过程时，调用该接口函数可实现自由场边界的计算，自由场边界可通过3.6节SetFreeField实现。

#### 范例

```python
blkdyn.CalFreeFieldBound()
```

<!--HJS_blkdyn_CalShockWaveBound-->

### CalShockWaveBound方法

#### 说明

计算冲击波边界。

#### 格式定义

blkdyn.CalShockWaveBound()

#### 参数

无。

#### 备注

（1）用户自定义求解过程时，可调用该接口函数执行冲击波边界的计算步骤。

（2）2026-08-28 在 CDEM473 1.0.473 环境的最小可运行模型中，实测可无参调用并返回 `int`（本次测试返回 `0`）。

#### 范例

```python
blkdyn.CalShockWaveBound()
```

<!--HJS_blkdyn_CalNodeMovement-->

### CalNodeMovement方法

#### 说明

计算节点运动。

#### 格式定义

blkdyn.CalNodeMovement(fUnbalRatio)

#### 参数

*fUnbalRatio*（`float`）：系统不平衡率阈值。

#### 备注

（1）用户自定义求解过程时，调用该接口函数可实现节点运动过程的计算。

（2）2026-08-28 在 CDEM473 1.0.473 环境中实测，**必须传入 1 个数值参数**；无参调用会触发 `TypeError`。

（3）该接口的 Python 绑定返回类型为 `int`；本次最小模型测试返回 `0`。

#### 范例

```python
iret = blkdyn.CalNodeMovement(1e-5)
```

<!--HJS_blkdyn_Solver-->

### Solver方法

#### 说明

块体模块核心求解器。

#### 格式定义

blkdyn.Solver(fUnbalRatio)

#### 参数

*fUnbalRatio*（`float`）：系统不平衡率阈值。

#### 备注

（1）用户自定义求解过程时，调用该接口函数可实现块体模块的核心求解功能。

（2）2026-08-28 在 CDEM473 1.0.473 环境中实测，**必须传入 1 个数值参数**；无参调用会触发 `TypeError`。

（3）该接口的 Python 绑定返回类型为 `int`；本次最小模型测试返回 `0`。

#### 范例

```python
iret = blkdyn.Solver(1e-5)
```

<!--HJS_blkdyn_StopCal-->

### StopCal方法

#### 说明

停止计算。

#### 格式定义

blkdyn.StopCal()

#### 参数

无。

#### 备注

2026-08-28 在 CDEM473 1.0.473 环境的最小可运行模型中，实测可无参调用并返回 `int`（本次测试返回 `0`）。

#### 范例

```python
blkdyn.StopCal()
```

<!--HJS_blkdyn_CalElemForce-->

### CalElemForce方法

#### 说明

根据软件内置的有限体积法，计算某一个指定单元的变形力。

#### 格式定义

blkdyn.CalElemForce(ElemID)

#### 参数

*ElemID*（`int`）：单元ID（从1开始）。

#### 备注

（1）该接口用于某一特定单元的变形力计算，用户可通过blkdyn.SetModel、blkdyn.SetMat系列函数进行计算模型及计算参数的指定。

#### 范例

```python
# 计算第10号单元的单元变形力
blkdyn.CalElemForce(10)
```

<!--HJS_blkdyn_CalElemForceByStiffMatrix-->

### CalElemForceByStiffMatrix方法

#### 说明

采用单元刚度矩阵法，根据单元的节点位移计算单元的节点力（全量法）。

#### 格式定义

blkdyn.CalElemForceByStiffMatrix(ElemID, fDisplace)

#### 参数

*ElemID*（`int`）：单元ID（从1开始）。

*fDisplace*（`list[list[float]]`）：节点位移列表，每个节点为一个三元组 `[ux, uy, uz]`。

#### 备注

（1）该接口函数用于用户借助刚度矩阵法进行单元力的求解，内置的本构为线弹性本构，并指定采用全量法计算。用户可通过 blkdyn.SetMat 系列函数设置单元的密度、弹性模量及泊松比。

（2）计算前，用户需先调用 `blkdyn.CalElemStiffMatrix()` 进行单元刚度矩阵的求解。

（3）2026-08-28 在 CDEM473 1.0.473 环境中实测，原文档中的三节点示例会报错：`fDisplace必须包含8个节点的位移`。

（4）当前最小模型下，传入 8 组零位移时该接口未稳定返回；8 节点位移列表的节点排序、适用单元类型及稳定调用条件仍需进一步核实。

#### 范例

> 实测：原“三角形单元 3 节点”示例不成立；在 8 节点位移列表的节点顺序与适用单元类型未进一步核实前，暂不提供调用示例。

<!--HJS_blkdyn_CalElemForceByFVM-->

### CalElemForceByFVM方法

#### 说明

采用有限体积法，根据单元的节点位移计算单元的节点力（全量法）。

#### 格式定义

blkdyn.CalElemForceByFVM(ElemID, fDisplace)

#### 参数

*ElemID*（`int`）：单元ID（从1开始）。

*fDisplace*（`list[list[float]]`）：节点位移列表，每个节点为一个三元组 `[ux, uy, uz]`。

#### 备注

（1）该接口函数用于用户借助有限体积法进行单元力的求解，内置的本构为线弹性本构，并指定采用全量法计算。用户可通过 blkdyn.SetMat 系列函数设置单元的密度、弹性模量及泊松比。

（2）用户可通过 `dyna.Set(...)` 设置 `Solid_Cal_Mode`，告知软件核心采用混合离散有限体积法还是简单有限体积法进行节点力的求解。

（3）2026-08-28 在 CDEM473 1.0.473 环境中实测，原文档中的三节点示例会报错：`fDisplace必须包含8个节点的位移`。

（4）同一最小模型下，`blkdyn.CalElemForceByFVM(1, [[0, 0, 0]] * 8)` 可成功调用并返回 `0`。

#### 范例

```python
afDisp = [[0, 0, 0]] * 8
blkdyn.CalElemForceByFVM(1, afDisp)
```

<!--HJS_blkdyn_RenewNodalSS-->


### RenewNodalSS方法

#### 说明

根据单元的应变、应力，更新节点的应变应力。

#### 格式定义

blkdyn.RenewNodalSS()

#### 参数

无。

#### 备注

（1）该函数主要用于blkdyn.CalElemForce(ElemID)及blkdyn.CalElemForceByStiffMatrix(ElemID, fDisplace)函数，计算单元变形力后，将单元上的应力插值至节点，便于云图显示。

#### 范例

```python
# 更新节点应力、应变
blkdyn.RenewNodalSS()
```
