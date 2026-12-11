<!--HJS_blkdyn_Damp_Set-->

## 阻尼设置

阻尼设置中，包含了局部阻尼的设置及瑞利阻尼的设置两个方面，具体接口函数见表3.13。

<center>表3.13 阻尼设置的相关函数</center>

<table>
      <tr>
        <th>序号</th><th>方法</th><th>说明</th>
    </tr>
         <td>1</td><td>SetLocalDamp</td><td rowspan=3>设置局部阻尼</td>
    </tr>
        <td>2</td><td>SetLocalDampByCoord</td>
    </tr>
        <td>3</td><td>SetLocalDampByGroup</td>
    </tr>
        <td>4</td><td>SetRayleighDamp</td><td rowspan=3>设置瑞利阻尼</td>
    </tr>
        <td>5</td><td>SetRayleighDampByCoord</td>
    </tr>
        <td>6</td><td>SetRayleighDampByGroup</td>
    </tr>
</table>


（1）局部阻尼主要用于静态或准静态计算中，模型能量的快速耗散，一般可取0.8，如果利用局部阻尼研究真实动态问题，其与临界阻尼比的关系为$\xi  = \pi {\lambda _L}$，$%
\xi $为临界阻尼比，$
{\lambda _L}$为局部阻尼系数。

（2）瑞利阻尼主要用于真实动态问题中模型能量的耗时；刚度阻尼为变形阻尼（单元内各节点间的速度差异越大，阻尼越大），刚度阻尼对高频振动的耗散有较大作用；质量阻尼为环境阻尼（阻尼大小与节点速度呈正比）。

<!--HJS_blkdyn_SetLocalDamp-->

### SetLocalDamp方法

#### 说明

将数值模型的局部阻尼设定为一个统一的值。

#### 格式定义

blkdyn.SetLocalDamp(value)

#### 参数

*value*（`float`）：局部阻尼值。

#### 备注

工程人员常用接口函数

#### 范例

```python
blkdyn.SetLocalDamp(0.8)
```

<!--HJS_blkdyn_SetLocalDampByCoord-->

### SetLocalDampByCoord方法

#### 说明

如果块体单元的节点坐标位于控制范围之内，将该节点的局部阻尼设定特定的值。

#### 格式定义

blkdyn.SetLocalDampByCoord(value, x0, x1, y0, y1, z0, z1)

#### 参数

*value*（`float`）：局部阻尼值。

*x0*（`float`）、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*（`float`）、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*（`float`）、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

#### 范例

```python
blkdyn.SetLocalDampByCoord(0.8, -10, 10, -10, 10, -10, 10)
```

<!--HJS_blkdyn_SetLocalDampByGroup-->

### SetLocalDampByGroup方法

#### 说明

当单元组号位于组号的下限与上限之间时，将数值模型的局部阻尼设定为一个统一的值。

#### 格式定义

blkdyn.SetLocalDampByGroup(value, iGroupLow, iGroupUp)

#### 参数

*value*（`float`）：局部阻尼值。

*iGroupLow*（`int`）、*iGroupUp*（`int`）：选择组号范围的上下限。

#### 备注

工程人员常用接口函数

#### 范例

```python
blkdyn.SetLocalDampByGroup(0.8, 2, 3)
```

<!--HJS_blkdyn_SetRayleighDamp-->

### SetRayleighDamp方法

#### 说明

将数值模型中所有块体的刚度阻尼系数及质量阻尼系数设定为统一值。

#### 格式定义

blkdyn.SetRayleighDamp(damp_k, damp_m)

#### 参数

*damp_k*（`float`）：刚度阻尼系数。当"RDamp_Input_Option"设置为2时，代表临界阻尼比。

*damp_m*（`float`）：质量阻尼系数。当"RDamp_Input_Option"设置为2时，代表显著频率。

#### 备注

通过函数dyna.Set设置"If_Cal_Rayleigh"，打开或关闭瑞利阻尼计算。

#### 范例

```python
blkdyn.SetRayleighDamp(1e-4, 10)
```

<!--HJS_blkdyn_SetRayleighDampByCoord-->

### SetRayleighDampByCoord方法

#### 说明

如果块体单元体心坐标位于控制范围之内，将该块体的刚度阻尼系数及质量阻尼系数设定为确定值。

#### 格式定义

blkdyn.SetRayleighDampByCoord(damp_k, damp_m, x0, x1, y0, y1, z0, z1)

#### 参数

*damp_k*（`float`）：刚度阻尼系数。当"RDamp_Input_Option"设置为2时，代表临界阻尼比。

*damp_m*（`float`）：质量阻尼系数。当"RDamp_Input_Option"设置为2时，代表显著频率。

*x0*（`float`）、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*（`float`）、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*（`float`）、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

通过函数dyna.Set设置"If_Cal_Rayleigh"，打开或关闭瑞利阻尼计算。

#### 范例

```python
blkdyn.SetRayleighDampByCoord(1e-4, 0.1, -10, 10, -10, 10, -10, 10)
```

<!--HJS_blkdyn_SetRayleighDampByGroup-->

### SetRayleighDampByGroup方法

#### 说明

当单元组号位于组号下限与上限之间时，将该块体单元的刚度阻尼系数及质量阻尼系数设定为确定值。

#### 格式定义

blkdyn.SetRayleighDampByGroup(damp_k, damp_m, iGroupLow, iGroupUp)

#### 参数

*damp_k*（`float`）：刚度阻尼系数。当"RDamp_Input_Option"设置为2时，代表临界阻尼比。

*damp_m*（`float`）：质量阻尼系数。当"RDamp_Input_Option"设置为2时，代表显著频率。

*iGroupLow*（`int`）、*iGroupUp*（`int`）：选择组号范围的上下限。

#### 备注

通过函数dyna.Set设置"If_Cal_Rayleigh"，打开或关闭瑞利阻尼计算。

#### 范例

```python
blkdyn.SetRayleighDampByGroup(1e-4, 10, 3, 4)
```
