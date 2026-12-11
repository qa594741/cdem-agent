<!--HJS_dyna_SecDevelop_Function-->

## 二次开发的接口函数

二次开发所用到的接口函数如表2.6所示。

<center>表2.6二次开发所用到的接口函数</center>

| 序号 | 函数名       | 说明                                                         |
| ---- | ------------ | ------------------------------------------------------------ |
| 1    | LoadUDF      | 加载动态链接库。                                             |
| 2    | SetUDFValue  | 设置二次开发中需要中JavaScript接口中传入的参数。             |
| 3    | RunUDFCmd    | 运行动态链接库中的命令流。                                   |
| 4    | RunUDFCmdAdv | 运动动态链接库中的命令流，高级方式，包含参数输入、返回。     |
| 5    | FreeUDF      | 释放动态链接库。                                             |
| 6    | BeforeCal    | 核心计算前，进行必要的信息初始化。                           |
| 7    | AfterCal     | 计算结束后的一些信息处理。                                   |
| 8    | Solver       | 单次迭代步求解，包含了块体、颗粒、杆件等所有模块，并包含时间步累加。 |
| 9    | ImportGrid   | 导入网格。                                                   |
| 10   | InitInfoAtBeginning | 初始化信息。                                            |
| 11   | SetMatByFile | 通过文件设置材料。                                           |
| 12   | SetPermitParallelNum | 设置允许并行数。                                      |
| 13   | SetPlatformType | 设置平台类型。                                            |
| 14   | BlockDynaGroupArray | 块体动力组数组。                                       |
| 15   | GeParticle   | 获取颗粒对象。                                               |
| 16   | GetBar       | 获取杆件对象。                                               |
| 17   | GetBlockDynaElem | 获取块体动力单元。                                        |
| 18   | GetBlockDynaNode | 获取块体动力节点。                                        |
| 19   | GetBlockDynaSpring | 获取块体动力弹簧。                                      |
| 20   | GetBlockPropValue | 获取块体属性值。                                         |
| 21   | GetFracSpModel | 获取裂隙渗流模型。                                          |
| 22   | GetHydroSupportPram | 获取液压支架参数。                                     |
| 23   | GetLinkModel | 获取连接杆模型。                                             |
| 24   | GetParticleValue | 获取颗粒值。                                              |
| 25   | GetPointerFracSpModel | 获取裂隙渗流模型指针。                                |
| 26   | GetPointerLinkModel | 获取连接杆模型指针。                                    |
| 27   | GetPointerRdFaceModel | 获取刚性面模型指针。                                  |
| 28   | GetRdFaceArray | 获取刚性面数组。                                            |
| 29   | GetRdFaceModel | 获取刚性面模型。                                            |

工程人员常用：Solver

<!--HJS_dyna_LoadUDF-->

### LoadUDF方法

#### 说明

加载用户自定义的动态链接库文件（文件名为*.dll）。

#### 格式定义

dyna.LoadUDF(dllName)

#### 参数

*dllName*（`str`）：动态链接库的路径及文件名。

#### 备注

#### 范例

```python
dyna.LoadUDF（"CustomModel.dll")
```

<!--HJS_dyna_SetUDFValue-->

### SetUDFValue方法

#### 说明

设置用户自定义本构的材料参数。

#### 格式定义

dyna.SetUDFValue(afValue)

#### 参数

*afValue*（`list[float, ...]`）：用户自定义本构的材料参数，可以包含多个参数。**必须传列表；即使只有一个参数，也要写成 `[value]`，不能直接传单个数值。**

#### 备注

该浮点型数组为软件中的全局变量。用户通过该接口函数设置相应自定义材料参数，然后可在CustomModel二次开发程序样本的自定义单元本构或界面本构中获取该参数数组，从而实现了用户自定义本构参数的输入。

#### 范例

```python
# 设置用户自定义本构模型中所需要的参数
afValue = [3e10,0.25,3e6,1e6,30,5]
dyna.SetUDFValue(afValue)
```

<!--HJS_dyna_RunUDFCmd-->

### RunUDFCmd方法

#### 说明

运行用户自定义的命令流。

#### 格式定义

dyna.RunUDFCmd(sCmd)

#### 参数

*sCmd*（`str`）：用户自定义的命令流。

#### 备注

运行该接口函数后，软件将会自动调用CustomModel二次开发程序样本中的UserDefFunction_Execute函数。用户可在该函数中对输入的字符串进行判断，针对不同的字符串进行不同的操作，从而实现了用户自定义命令流的制作。

#### 范例

```python
#运行用户自定义命令流，调用CustomModel二次开发程序样本中的求两点距离的函数。
dyna.RunUDFCmd("CalDist 0.0 0.0 0.0 10.0 10.0 0.0")
```

<!--HJS_dyna_RunUDFCmdAdv-->

### RunUDFCmdAdv方法

#### 说明

运行用户自定义的命令流，可传入参数。

#### 格式定义

dyna.RunUDFCmdAdv(sCmd, aPara)

#### 参数

*sCmd*（`str`）：用户自定义的命令流。

*aPara*（`list[float, ...]`）：浮点数组，元素个数不限。**必填参数，必须传列表；即使只有一个参数，也要写成 `[value]`，不能直接传单个数值。**

#### 备注

（1）运行该接口函数后，软件将会自动调用CustomModel二次开发程序样本中的UserDefAdvFunction_Execute函数。用户可在该函数中对输入的字符串进行判断，针对不同的字符串进行不同的操作，从而实现了用户自定义命令流的制作。

（2）返回值为浮点型，用户可根据返回的浮点值进行后续的操作。

#### 范例

```python
#运行用户自定义命令流，调用CustomModel二次开发程序样本中的求两点距离的函数。
fdist = dyna.RunUDFCmdAdv("CalDist", [0, 0, 0, 10, 10, 0])
```

<!--HJS_dyna_FreeUDF-->

### FreeUDF方法

#### 说明

卸载已经加载的动态链接库。

#### 格式定义

dyna.FreeUDF(dllName)

#### 参数

*dllName*（`str`）：需要卸载的动态链接库名称，目前只能为`"CustomModel"`或`"CustomModel.dll"`。**必填参数。**

#### 备注

#### 范例

```python
#卸载CustomModel.dll动态链接库
dyna.FreeUDF("CustomModel")
```

<!--HJS_dyna_BeforeCal-->

### BeforeCal方法

#### 说明

计算前信息的初始化。

#### 格式定义

dyna.BeforeCal()

####  参数

无参数。返回值为`int`：返回`0`表示初始化成功；返回`-1`表示初始化失败。

#### 备注

#### 范例

```python
iflag = dyna.BeforeCal()
```

<!--HJS_dyna_AfterCal-->

### AfterCal方法

#### 说明

计算结束后的一些信息处理。

#### 格式定义

dyna.AfterCal()

####  参数

无参数。返回值为`int`：返回`0`表示执行成功；返回`-1`表示执行失败。

#### 备注

#### 范例

```python
iflag = dyna.AfterCal()
```

<!--HJS_dyna_Solver-->

### Solver方法

#### 说明

单一迭代步求解，包括块体、颗粒、杆件、刚性面等多个模块，并包含时步及时间的累加，但不包含云图输出、监测信息输出。

#### 格式定义

dyna.Solver()

#### 参数

无参数。返回值为`float`，为系统最大不平衡率。

#### 备注

（1）单步调用，执行一个迭代步的求解。

（2）返回值为浮点型，为系统最大不平衡率。

#### 范例

```python
fUnBal = dyna.Solver()
```

<!--HJS_dyna_ImportGrid-->

### ImportGrid方法

#### 说明

导入网格。

#### 格式定义

dyna.ImportGrid();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_InitInfoAtBeginning-->

### InitInfoAtBeginning方法

#### 说明

初始化信息。

#### 格式定义

dyna.InitInfoAtBeginning();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_SetMatByFile-->

### SetMatByFile方法

#### 说明

通过文件设置材料。

#### 格式定义

dyna.SetMatByFile();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_SetPermitParallelNum-->

### SetPermitParallelNum方法

#### 说明

设置允许并行数。

#### 格式定义

dyna.SetPermitParallelNum();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_SetPlatformType-->

### SetPlatformType方法

#### 说明

设置平台类型。

#### 格式定义

dyna.SetPlatformType();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_BlockDynaGroupArray-->

### BlockDynaGroupArray方法

#### 说明

块体动力组数组。

#### 格式定义

dyna.BlockDynaGroupArray();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GeParticle-->

### GeParticle方法

#### 说明

获取颗粒对象。

#### 格式定义

dyna.GeParticle();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetBar-->

### GetBar方法

#### 说明

获取杆件对象。

#### 格式定义

dyna.GetBar();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetBlockDynaElem-->

### GetBlockDynaElem方法

#### 说明

获取块体动力单元。

#### 格式定义

dyna.GetBlockDynaElem();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetBlockDynaNode-->

### GetBlockDynaNode方法

#### 说明

获取块体动力节点。

#### 格式定义

dyna.GetBlockDynaNode();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetBlockDynaSpring-->

### GetBlockDynaSpring方法

#### 说明

获取块体动力弹簧。

#### 格式定义

dyna.GetBlockDynaSpring();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetBlockPropValue-->

### GetBlockPropValue方法

#### 说明

获取块体属性值。

#### 格式定义

dyna.GetBlockPropValue();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetFracSpModel-->

### GetFracSpModel方法

#### 说明

获取裂隙渗流模型。

#### 格式定义

dyna.GetFracSpModel();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetHydroSupportPram-->

### GetHydroSupportPram方法

#### 说明

获取液压支架参数。

#### 格式定义

dyna.GetHydroSupportPram();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetLinkModel-->

### GetLinkModel方法

#### 说明

获取连接杆模型。

#### 格式定义

dyna.GetLinkModel();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetParticleValue-->

### GetParticleValue方法

#### 说明

获取颗粒值。

#### 格式定义

dyna.GetParticleValue();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetPointerFracSpModel-->

### GetPointerFracSpModel方法

#### 说明

获取裂隙渗流模型指针。

#### 格式定义

dyna.GetPointerFracSpModel();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetPointerLinkModel-->

### GetPointerLinkModel方法

#### 说明

获取连接杆模型指针。

#### 格式定义

dyna.GetPointerLinkModel();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetPointerRdFaceModel-->

### GetPointerRdFaceModel方法

#### 说明

获取刚性面模型指针。

#### 格式定义

dyna.GetPointerRdFaceModel();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetRdFaceArray-->

### GetRdFaceArray方法

#### 说明

获取刚性面数组。

#### 格式定义

dyna.GetRdFaceArray();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetRdFaceModel-->

### GetRdFaceModel方法

#### 说明

获取刚性面模型。

#### 格式定义

dyna.GetRdFaceModel();

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。
