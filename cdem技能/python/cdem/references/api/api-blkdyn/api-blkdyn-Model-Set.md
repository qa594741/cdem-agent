<!--HJS_blkdyn_Model_Set-->

## 单元模型设置

单元模型设置中提供了单元本构模型设定、单元材料参数设定、单元材料参数关联、单元材料随机等多个功能函数，函数列表见表3.3。

<center>表3.3单元模型设置的相关函数</center>

<table>
      <tr>
        <th>序号</th><th>函数名</th><th>说明</th>
    </tr>
         <td>1</td><td>SetModel</td><td rowspan=6>指定单元的本构模型，具体的本构模型描述见表3.4</td>
    </tr>
        <td>2</td><td>SetModelByCoord</td>
    </tr>
        <td>3</td><td>SetModelByCylinder</td>
    </tr>
        <td>4</td><td>SetModelByPlaneAndGroup</td>
    </tr>
        <td>5</td><td>SetModelByTable</td>
    </tr>
        <td>6</td><td>SetModelByGroupAndCoord</td>
    </tr>
        <td>7</td><td>SetMat</td><td rowspan=9>指定固体单元的基础材料参数，包含density，young，poisson，cohesion，tension，friction，dilation等7个，均为国际单位值。</td>
    </tr>
        <td>8</td><td>SetMatByGroup</td>
    </tr>
        <td>9</td><td>SetMatByGroupRange</td>
    </tr>
        <td>10</td><td>SetMatByCoord</td>
    </tr>
        <td>11</td><td>SetMatByCylinder</td>
    </tr>
        <td>12</td><td>SetMatByCoordAndGroup</td>
    </tr>
        <td>13</td><td>SetMatByPorePAndGroup</td>
    </tr>
        <td>14</td><td>SetMatByStratum</td>
    </tr>
        <td>15</td><td>SetMatBySat</td>
    </tr>
        <td>16</td><td>RandomizeMatByGroup</td><td rowspan=2>单元性质随机。</td>
    </tr>
        <td>17</td><td>RandomizeMatByCoord</td>
    </tr>
        <td>18</td><td>AdvRandomizeMatByGroup</td><td rowspan=2>单元性质超级随机。</td>
    </tr>
        <td>19</td><td>AdvRandomizeMatByCoord</td>
    </tr>
        <td>20</td><td>SetKGMat</td><td>单独设置体积模量及剪切模量。</td>
    </tr>
        <td>21</td><td>SetCreepMat</td><td>全局蠕变模型材料参数设置。</td>
    </tr>
        <td>22</td><td>BindCreepMat</td><td>关联蠕变模型材料号。</td>
    </tr>
        <td>23</td><td>SetJCMat</td><td>全局JohnsonCook材料参数设置。</td>
    </tr>
        <td>24</td><td>BindJCMat</td><td>关联JohnsonCook全局材料号。</td>
    </tr>
        <td>25</td><td>SetMGMat</td><td>全局MieGrueisen材料参数设置。</td>
    </tr>
        <td>26</td><td>BindMGMat</td><td>关联MieGrueisen全局材料号。</td>
    </tr>
        <td>27</td><td>SetUbiJointMat</td><td>全局遍布节理模型参数设置。</td>
    </tr>
        <td>28</td><td>BindUbiJointMat</td><td>关联遍布节理模型号。</td>
    </tr>
        <td>29</td><td>SetTransIsoMat</td><td>全局横贯各向同性材料参数设置。</td>
    </tr>
        <td>30</td><td>BindTransIsoMat</td><td>关联横贯各向同性材料号。</td>
    </tr>
        <td>31</td><td>SetLandauSource</td><td>全局朗道爆炸模型参数设置。</td>
    </tr>
        <td>32</td><td>SetLandauGasLeakMat</td><td>设置朗道爆源模型气体逸散参数。</td>
    </tr>
        <td>33</td><td>BindLandauSource</td><td>关联全局朗道爆炸模型号。</td>
    </tr>
        <td>34</td><td>SetJWLSource</td><td>全局JWL爆炸模型参数设置。</td>
    </tr>
        <td>35</td><td>SetJWLGasLeakMat</td><td>设置JWL爆源模型气体逸散参数。</td>
    </tr>
        <td>36</td><td>BindJWLSource</td><td>关联全局JWL爆炸模型号。</td>
    </tr>
        <td>37</td><td>SetAirMat</td><td>全局的空气参数设置。</td>
    </tr>
        <td>38</td><td>BindAirMat</td><td>将全局空气参数与单元进行关联。</td>
    </tr>
        <td>39</td><td>SetHJCMat</td><td>全局HJC材料参数设置。</td>
    </tr>
        <td>40</td><td>BindHJCMat</td><td>将全局HJC参数与单元进行关联。</td>
    </tr>
        <td>41</td><td>SetJH2Mat</td><td>全局JH2材料参数设置。</td>
    </tr>
        <td>42</td><td>BindJH2Mat</td><td>将全局JH2参数与单元进行关联。</td>
    </tr>
        <td>43</td><td>SetTCKUSMat</td><td>全局TCKUS参数设置。</td>
    </tr>
        <td>44</td><td>BindTCKUSMat</td><td>将全局TCKUS参数与单元关联。</td>
    </tr>
        <td>45</td><td>SetMRMat</td><td>全局Mooney Rivlin参数设置。</td>
    </tr>
        <td>46</td><td>BindMRMat</td><td>将全局Mooney Rivlin参数与单元关联。</td>
    </tr>
        <td>47</td><td>SetSJRockMat</td><td>随机节理岩体模型（Wu模型）参数设置。</td>
    </tr>
        <td>48</td><td>SetSatRockMat</td><td>全局SatRock参数设置。</td>
    </tr>
        <td>49</td><td>BindSatRockMat</td><td>将全局SatRock参数与单元关联。</td>
    </tr>
        <td>50</td><td>SetElemJointMat</td><td>设置ElemJoint模型的单元参数。</td>
    </tr>
        <td>51</td><td>SetHJCKUSMat</td><td>设置全局HJCKUS模型参数。</td>
    </tr>
        <td>52</td><td>BindHJCKUSMat</td><td>将全局HJCKUS参数与单元关联。</td>
    </tr>
    </table>




注：固体的材料参数中，密度、弹性模量、泊松比、体积模量、剪切模量、粘聚力、内摩擦角、剪胀角、抗拉强度、刚度阻尼系数、质量阻尼系数等设定于每个单元上，局部阻尼设定于每个节点上，其他材料参数均为全局参数，需要进行参数的关联操作。

在块体模块中，固体单元中可设置线弹性、理想弹塑性、应变软化、蠕变、遍布节理、炸药等多种本构模型，各模型的描述具体见表3.4。

<center>表3.4固体单元对应的本构模型</center>

<table>
      <tr>
        <th>模型名称</th><th>对应字符串</th><th>对应编号</th><th>关联命令及释义</th>
    </tr>
         <td>空模型（开挖模型）</td><td>"none"</td><td>0</td><td>当某单元为空模型时，该单元将不执行应力计算，并在界面展示时不显示该单元。</td>
    </tr>
         <td>线弹性模型</td><td>"linear"</td><td>1</td><td>通过blkdyn.SetMat…系列函数设置材料参数。</td>
    </tr>
         <td>Drucker-Prager模型</td><td>"DP"</td><td>2</td><td>通过blkdyn.SetMat…系列函数设置材料参数。<br>通过dyna.Set函数设置"DP_Model_Option"，可以设置DP模型的三种形式（内部适应、等面积、外部适应）。</td>
    </tr>
         <td>Mohr-Coulomb模型</td><td>"MC"</td><td>3</td><td>通过blkdyn.SetMat…系列函数设置材料参数。</td>
    </tr>
         <td>考虑应变软化效应的Mohr-Coulomb模型</td><td>SoftenMC"</td><td>4</td><td>通过blkdyn.SetMat…系列函数设置材料参数。<br>通过dyna.Set函数设置"Block_Soften_Value"，可以设置体积膨胀极限应变及等效剪切极限应变；达到体积膨胀应变极限，抗拉强度为0；达到等效剪切极限应变，粘聚力为0。<br>通过dyna.Set函数设置"If_Elem_Soften_K_G"，当单元处于软化阶段时，同时软化单元的体积模量及剪切模量</td>
    </tr>
         <td>Burgers粘弹塑性模型</td><td>"burger"</td><td>5</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数。通过blkdyn.SetCreepMat、blkdyn.BindCreepMat设置蠕变参数。
<br>通过dyna.Set函数设置"Creep_Cal"、"Creep_G_Inherit"、"Elem_Plastic_Cal_Creep"、"Auto_Creep_Time"等，对计算过程进行控制。</td>
    </tr>
         <td>流体弹塑性模型</td><td>"FEP"</td><td>6</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数（主要为密度）。<br>通过blkdyn.SetJCMat、blkdyn.BindJCMat、blkdyn.SetMGMat、blkdyn.BindMGMat设置全局的JohnsonCook及MieGrueisen参数，并与单元进行关联。</td>
    </tr>
         <td>遍布节理模型</td><td>"Joint"</td><td>7</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数。<br>通过blkdyn.SetUbiJointMat设置全局的遍布节理参数、通过函数blkdyn.BindUbiJointMat将全局参数与单元关联。</td>
    </tr>
         <td>横观各向同性模型</td><td>"TransIso"</td><td>8</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数。<br>通过blkdyn.SetTransIsoMat设置全局的横观各向同性参数、通过函数blkdyn.BindTransIsoMat将全局参数与单元关联。</td>
    </tr>
         <td>朗道爆源模型</td><td>"Landau"</td><td>9</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数（主要为密度）。<br>通过blkdyn.SetLandauSource设置全局的朗道爆源模型参数、通过函数blkdyn.BindLandauSource将全局参数与单元关联。</td>
    </tr>
         <td>JWL爆源模型</td><td>"JWL"</td><td>10</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数（主要为密度）。<br>通过blkdyn.SetJWLSource设置全局的JWL爆源模型参数、通过函数blkdyn.BindJWLSource将全局参数与单元关联。</td>
    </tr>
         <td>考虑应变率效应的Mohr-Coulomb应变软化模型</td><td>"SRSoftenMC"</td><td>11</td><td>通过blkdyn.SetMat…系列函数设置材料参数。<br>通过dyna.Set函数设置"Block_Soften_Value"，可以设置体积膨胀极限应变及等效剪切极限应变；达到体积膨胀应变极限，抗拉强度为0；达到等效剪切极限应变，粘聚力为0。<br>通过dyna.Set函数设置"If_Elem_Soften_K_G"，当单元处于软化阶段时，同时软化单元的体积模量及剪切模量。<br>通过dyna.Set函数设置"Strain_Ratio_Pram"，确定拉伸强度应变率增强系数，及粘聚力应变率增强系数。</td>
    </tr>
         <td>空气绝热膨胀模型</td><td>"Air"</td><td>12</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数（主要为密度）。<br>通过blkdyn.SetAirMat设置全局的空气模型参数、通过函数blkdyn.BindAirMat将全局参数与单元关联。</td>
    </tr>
         <td>横观各向同性节理</td><td>"TransJoint"</td><td>13</td><td>横观各向同性弹性模型与遍布节理模型的耦合。<br>通过blkdyn.SetMat…系列函数设置基础材料参数。通过blkdyn.SetTransIsoMat设置全局的横观各向同性参数、通过函数blkdyn.BindTransIsoMat将全局参数与单元关联。<br>通过blkdyn.SetUbiJointMat设置全局的遍布节理参数、通过函数blkdyn.BindUbiJointMat将全局参数与单元关联。节理面法向与各向同性面法向应保持一致。</td>
    </tr>
         <td>HJC模型</td><td>"HJC"</td><td>14</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数（主要为密度）。<br>通过blkdyn.SetHJCMat设置全局的HJC模型参数、通过函数blkdyn.BindHJCMat将全局参数与单元关联。</td>
    </tr>
         <td>JH2模型</td><td>"JH2"</td><td>15</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数（主要为密度）。<br>通过blkdyn.SetJH2Mat设置全局的JH2模型参数、通过函数blkdyn.BindJH2Mat将全局参数与单元关联。</td>
    </tr>
         <td>TCK模型</td><td>"TCK"</td><td>16</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数。<br>通过blkdyn.SetTCKUSMat设置全局的TCKUS模型参数、通过函数blkdyn.BindTCKUSMat将全局参数与单元关联。</td>
    </tr>
         <td>KUS模型</td><td>"KUS"</td><td>17</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数。<br>通过blkdyn.SetTCKUSMat设置全局的TCKUS模型参数、通过函数blkdyn.BindTCKUSMat将全局参数与单元关联。</td>
    </tr>
         <td>Young模型</td><td>"Young"</td><td>18</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数。等效拉伸应变由抗拉强度及弹性模量计算获得。<br>通过dyna.Set函数设置"Block_Soften_Value"，设置Young模型中损伤因子计算时的系数及指数，第一个为系数（一般为105~106量级），第二个为指数（一般为1-3）。</td>
    </tr>
         <td>橡胶模型</td><td>"MR"</td><td>19</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数，主要为密度，弹性模量及泊松比。<br>通过blkdyn.SetMRMat设置全局的MR模型参数、通过函数blkdyn.BindMRMat将全局参数与单元关联。</td>
    </tr>
 <td>SJRock-Wu随机结构面岩体模型</td><td>"SJRock"</td><td>20</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数。<br>通过blkdyn.SetSJRockMat设置随机结构面参数。</td>
    </tr>
         <td>饱和岩体动力模型</td><td>"SatRock"</td><td>21</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数，主要为密度，弹性模量及泊松比。<br>通过blkdyn.SetSatRockMat设置全局的SatRock模型参数、通过函数blkdyn.BindSatRockMat将全局参数与单元关联。</td>
</tr>
  <td>ElemJoint模型</td><td>"ElemJoint"</td><td>22</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数（主要为密度）。<br>全局接口dyna.Set("If_ElemJoint_Model 1");如果打开，则后续通过blkdyn.SetElemJointMat接口设置的节理穿过的单元都施加ElemJoint本构，其他单元依然通过blkdyn.SetModel施加。</td>
    </tr>
 <td>HJC-KUS联合模型</td><td>"HJCKUS"</td><td>23</td><td>通过blkdyn.SetMat…系列函数设置基础材料参数（主要为密度）。<br>通过blkdyn.SetHJCKUSMat设置全局的HJC模型参数、通过函数blkdyn.BindHJCKUSMat将全局参数与单元关联。</td>
    </tr>
         <td>自定义模型</td><td>"Custom"</td><td>1024</td><td>通过dyna.LoadUDF调入动态链接库。
<br>通过dyna.SetUDFValue函数设置用户自定义的全局参数，供自定义本构模型使用。</td>
    </tr>


注：

（1）    当单元的本构为"linear"、"DP"、"MC"、"SoftenMC"、"burger"、"Joint"、"SRSoftenMC"时，通过dyna.Set设置" If_Bulk_Nolinear"，可以设置单元在体积压缩时是否执行非线性计算；通过dyna.Set设置"K_G_Degrad_With_Strain"，可以设置是否根据体积总应变及等效剪切总应变，自动折减体积模量及剪切模量。

（2）    当单元模型为"burger"时，单元内置参量（Para）的6个参量分别表示开尔文偏应变，可通过dyna.Plot("Elem","Para")进行查看。

（3）    当单元模型为"FEP"时，单元内置参量（Para）的前5个参数变量分别表示压力、温度、能量、等效塑性应变、等效塑性应变率，可通过dyna.Plot("Elem","Para")进行查看。

（4）    当单元模型为" HJC"时，单元内置参量（Para）的6个分量分别表示压力、损伤因子、卸载前的最大压缩应变、卸载前的最大压力、累计塑性压缩应变、累计塑性剪应变，可通过dyna.Plot("Elem","Para")进行查看。

（5）    当单元模型为" JH2"时，单元内置参量（Para）的前4个参数变量分别表示压力、损伤因子、等效塑性应变及压力增量，可通过dyna.Plot("Elem","Para")进行查看。

（6）    当单元模型为"TCK"、"KUS"及"Young"时，损伤计算采用全量法；若未达到损伤条件，则采用增量法计塑性流动，选择用DP模型，且DP模型中的强度随损伤增加线性减小为0。此外，采用上述模型时，当单元出现损伤，设置残余模量为初始模量的1/100。

（7）    当单元模型为"TCK"、"KUS"时，单元内置参量（Para）的前3个参数变量分别表示裂纹密度、损伤因子及有效泊松比，可通过dyna.Plot("Elem","Para")进行查看。

（8）    当单元模型为"Young"时，单元内置参量（Para）的前2个参数变量分别表示裂纹密度、损伤因子，可通过dyna.Plot("Elem","Para")进行查看。

（9）    当单元模型为"MR"模型时，采用全量法进行计算。单元内置参量（Para）的6个参数变量分别表示：应变第一不变量、应变第二不变量、体积变化率、应变能密度、体应力、等效偏应变率。

（10）  当单元模型为"SatRock"时，单元内置参量（Para）的前5个参数变量分别表示损伤因子、等效塑性应变、孔隙率、有效应力、水压力，可通过dyna.Plot("Elem","Para")进行查看。

<!--HJS_blkdyn_SetModel-->

### SetModel方法

#### 说明

设置单元的本构模型。

#### 格式定义

共包含三种函数格式。

（1）blkdyn.SetModel(strModelName)

​       设置所有单元为某一种本构模型。

（2）blkdyn.SetModel(strModelName, iGroup)

​       设置组号为*iGroup*的单元为某一种本构模型。

（3）blkdyn.SetModel(strModelName, iGroupLow, iGroupUp)

​       设置组号为*iGroupLow*~ *iGroupUp*的之间的单元为某一种模型。即

*iGrp*>= *iGroupLow*&&*iGrp*<= *iGroupUp*

#### 参数

*strModelName*（`str`，取值 `"none"` / `"linear"` / `"DP"` / `"MC"` / `"SoftenMC"` / `"burger"` / `"FEP"` / `"Joint"` / `"TransIso"` / `"Landau"` / `"JWL"` / `"SRSoftenMC"` / `"Air"` / `"TransJoint"` / `"HJC"` / `"JH2"` / `"TCK"` / `"KUS"` / `"Young"` / `"MR"` / `"SJRock"` / `"SatRock"` / `"ElemJoint"` / `"HJCKUS"` / `"Custom"`）：本构模型的名称，具体含义见表3.4。

*iGroup*（`int`）：单元组号。

*iGroupLow*（`int`）：单元组号下限。

*iGroupUp*（`int`）：单元组号上限。

####  备注

工程人员常用接口函数

#### 范例

```python
# 将所有单元设置为线弹性模型
blkdyn.SetModel("linear")
# 将组号为1的单元设置为Drucker-Parger模型
blkdyn.SetModel("DP",1)
# 将组号为1-3的单元设置为遍布节理模型
blkdyn.SetModel("Joint",1,3)
```

<!--HJS_blkdyn_SetModelByCoord-->

### SetModelByCoord方法

#### 说明

根据坐标设置模型类型。通过x、y、z三个坐标的控制，将体心落在控制范围之内的单元设定为指定模型。

#### 格式定义

blkdyn.SetModelByCoord(strModelName, x0, x1, y0, y1, z0, z1)

#### 参数

*strModelName*（`str`，取值 `"none"` / `"linear"` / `"DP"` / `"MC"` / `"SoftenMC"` / `"burger"` / `"FEP"` / `"Joint"` / `"TransIso"` / `"Landau"` / `"JWL"` / `"SRSoftenMC"` / `"Air"` / `"TransJoint"` / `"HJC"` / `"JH2"` / `"TCK"` / `"KUS"` / `"Young"` / `"MR"` / `"SJRock"` / `"SatRock"` / `"ElemJoint"` / `"HJCKUS"` / `"Custom"`）：本构模型的名称，具体含义见表3.4。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

无。

#### 范例

```python
# 将坐标范围内的单元设置为线弹性模型
blkdyn.SetModelByCoord("linear", 3, 5, 3, 5, -1, 10)
```



<!--HJS_blkdyn_SetModelByCylinder-->

### SetModelByCylinder方法

#### 说明

如果单元体心落在两个同心圆柱面之内，将该单元设定为指定模型。

####  格式定义

blkdyn.SetModelByCylinder(strModelName, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*strModelName*（`str`，取值 `"none"` / `"linear"` / `"DP"` / `"MC"` / `"SoftenMC"` / `"burger"` / `"FEP"` / `"Joint"` / `"TransIso"` / `"Landau"` / `"JWL"` / `"SRSoftenMC"` / `"Air"` / `"TransJoint"` / `"HJC"` / `"JH2"` / `"TCK"` / `"KUS"` / `"Young"` / `"MR"` / `"SJRock"` / `"SatRock"` / `"ElemJoint"` / `"HJCKUS"` / `"Custom"`）：本构模型的名称，具体含义见表3.4。

*x0*、*y0*、*z0*（`float`）：圆柱轴线某一端的坐标（单位：m）。

*x1*、*y1*、*z1*（`float`）：圆柱轴线另一端的坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

无。

#### 范例

```python
blkdyn.SetModelByCylinder("linear",0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 10.0)
```

<!--HJS_blkdyn_SetModelByPlaneAndGroup-->

### SetModelByPlaneAndGroup方法

#### 说明

如果单元的组号位于组号的下限与上限之间（包含下限及上限），且单元被设定的平面所穿过，则将该单元设定为指定的本构模型。

#### 格式定义

blkdyn.SetModelByPlaneAndGroup(strModelName, nx, ny, nz, ox, oy, oz, iGroupLow, iGroupUp)

#### 参数

*strModelName*（`str`，取值 `"none"` / `"linear"` / `"DP"` / `"MC"` / `"SoftenMC"` / `"burger"` / `"FEP"` / `"Joint"` / `"TransIso"` / `"Landau"` / `"JWL"` / `"SRSoftenMC"` / `"Air"` / `"TransJoint"` / `"HJC"` / `"JH2"` / `"TCK"` / `"KUS"` / `"Young"` / `"MR"` / `"SJRock"` / `"SatRock"` / `"ElemJoint"` / `"HJCKUS"` / `"Custom"`）：本构模型的名称，具体含义见表3.4。

*nx*、*ny*、*nz*（`float`）：设定平面的法向分量。

*ox*、*oy*、*oz*（`float`）：设定平面上一点的坐标（单位：m）。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

2026-08-28 在 CDEM473 环境中按真实调用核验：该接口实际接收 6 个标量参数 `nx, ny, nz, ox, oy, oz`，不接受两个三元列表 `origin` / `normal` 作为整组入参。

当单元的节点位于设定平面的两侧时，则判定为该单元被设定的平面穿过。

#### 范例

```python
# 法向沿 x 方向、且过原点的平面
blkdyn.SetModelByPlaneAndGroup("linear", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1, 5)
```

<!--HJS_blkdyn_SetModelByTable-->

### SetModelByTable方法

#### 说明

若某单元的体心位于某Table表格中的数据表示的封闭多边形内部，则将该单元设定为指定的本构模型。

#### 格式定义

blkdyn.SetModelByTable(strModelName, strTableName)

#### 参数

*strModelName*（`str`，取值 `"none"` / `"linear"` / `"DP"` / `"MC"` / `"SoftenMC"` / `"burger"` / `"FEP"` / `"Joint"` / `"TransIso"` / `"Landau"` / `"JWL"` / `"SRSoftenMC"` / `"Air"` / `"TransJoint"` / `"HJC"` / `"JH2"` / `"TCK"` / `"KUS"` / `"Young"` / `"MR"` / `"SJRock"` / `"SatRock"` / `"ElemJoint"` / `"HJCKUS"` / `"Custom"`）：本构模型的名称，具体含义见表3.4。

*strTableName*（`str`）：Table表格的名字。

#### 备注

使用Table进行范围选择时，首先需借助dyna.CreateTable()函数建立table 表格（见2.12.1节中的dyna.CreateTable函数）。Table中的坐标数据应安装顺时针或逆时针书写。

#### 范例

```python
blkdyn.SetModelByTable("linear", "feng")
```

<!--HJS_blkdyn_SetModelByGroupAndCoord-->

### SetModelByGroupAndCoord方法

#### 说明

当单元组号位于给定范围内，且单元体心坐标位于给定的 x、y、z 取值区间内时，将该单元设定为指定的本构模型。

#### 格式定义

blkdyn.SetModelByGroupAndCoord(strModelName, iGrpL, iGrpU, fx, fy, fz)

#### 参数

*strModelName*（`str`，取值 `"none"` / `"linear"` / `"DP"` / `"MC"` / `"SoftenMC"` / `"burger"` / `"FEP"` / `"Joint"` / `"TransIso"` / `"Landau"` / `"JWL"` / `"SRSoftenMC"` / `"Air"` / `"TransJoint"` / `"HJC"` / `"JH2"` / `"TCK"` / `"KUS"` / `"Young"` / `"MR"` / `"SJRock"` / `"SatRock"` / `"ElemJoint"` / `"HJCKUS"` / `"Custom"`）：本构模型的名称，具体含义见表3.4。

*iGrpL*、*iGrpU*（`int`）：组号的下限及上限。

*fx*（`list[float, float]`，长度固定为2）：x 坐标范围的下限及上限（单位：m）。**必须传 `[下限, 上限]` 形式的列表，不能拆成两个独立标量**。

*fy*（`list[float, float]`，长度固定为2）：y 坐标范围的下限及上限（单位：m）。**必须传 `[下限, 上限]` 形式的列表，不能拆成两个独立标量**。

*fz*（`list[float, float]`，长度固定为2）：z 坐标范围的下限及上限（单位：m）。**必须传 `[下限, 上限]` 形式的列表，不能拆成两个独立标量**。

#### 备注

2026-08-28 在 CDEM473 环境中按真实调用核验：该接口实际接收 3 个长度为 2 的列表 `fx`、`fy`、`fz`，不接受 6 个独立的坐标标量 `x0, x1, y0, y1, z0, z1`。

#### 范例

```python
blkdyn.SetModelByGroupAndCoord("linear", 1, 1, [0, 2], [-1e5, 1e5], [-1e5, 1e5])
```

<!--HJS_blkdyn_SetMat-->

### SetMat方法

#### 说明

指定单元的基础材料参数。

#### 格式定义

共包含三种函数格式。

（1）blkdyn.SetMat(density, young, poisson, cohesion, tension, friction, dilation)

设置所有单元为某一种材料参数。

（2）blkdyn.SetMat(density, young, poisson, cohesion, tension, friction, dilation, iGroup)

设置组号为*iGroup*的单元为某一种材料参数。

（3）blkdyn.SetMat(density, young, poisson, cohesion, tension, friction, dilation, iGroupLow, iGroupUp)

设置组号为*iGroupLow*~ *iGroupUp*的之间的单元为某一种材料参数。即*iGrp*>= *iGroupLow*&&*iGrp*<= *iGroupUp*

#### 参数

*density*（`float`）：材料密度（单位：kg/m<sup>3</sup>）

*young*（`float`）：弹性模量（单位：Pa）

*poisson*（`float`）：泊松比

*cohesion*（`float`）：粘聚力（单位：Pa）

*tension*（`float`）：抗拉强度（单位：Pa）

*friction*（`float`）：内摩擦角（单位：°）

*dilation*（`float`）：剪胀角（单位：°）

*iGroup*（`int`）：单元的组号

*iGroupLow*（`int`）：单元组号下限

*iGroupUp*（`int`）：单元组号上限

#### 备注

工程人员常用接口函数

执行该函数后，软件内部自动计算单元各节点的真实质量及虚拟质量，并根据全局加速度值及节点的真实质量计算单元各节点所受到的重力。

#### 范例

```python
blkdyn.SetMat(2500, 3.0e10, 0.25, 2e3, 1e3, 20.0, 10.0)
blkdyn.SetMat(2500, 3.0e10, 0.25, 2e3, 1e3, 20.0, 10.0, 5)
blkdyn.SetMat(2500, 3.0e10, 0.25, 2e3, 1e3, 20.0, 10.0,1, 1000)
```

<!--HJS_blkdyn_SetMatByGroup-->

### SetMatByGroup方法

#### 说明

当单元的组号为设定组号时，指定单元的基础材料参数。

#### 格式定义

blkdyn.SetMatByGroup(density, young, poisson, cohesion, tension, friction, dilation, iGroup)

#### 参数

*density*（`float`）：材料密度（单位：kg/m<sup>3</sup>）

*young*（`float`）：弹性模量（单位：Pa）

*poisson*（`float`）：泊松比

*cohesion*（`float`）：粘聚力（单位：Pa）

*tension*（`float`）：抗拉强度（单位：Pa）

*friction*（`float`）：内摩擦角（单位：°）

*dilation*（`float`）：剪胀角（单位：°）

*iGroup*（`int`）：单元的组号

#### 备注

工程人员常用接口函数

执行该函数后，软件内部自动计算单元各节点的真实质量及虚拟质量，并根据全局加速度值及节点的真实质量计算单元各节点所受到的重力。

#### 范例

```python
blkdyn.SetMatByGroup(2500, 3.0e10, 0.25, 2e3, 1e3, 20.0, 10.0, 1)
```

<!--HJS_blkdyn_SetMatByGroupRange-->

### SetMatByGroupRange方法

#### 说明

当单元的组号介于设定组号下限及上限之间（包含下限及上限）时，指定单元的基础材料参数。

#### 格式定义

blkdyn.SetMatByGroupRange(density, young, poisson, cohesion, tension, friction, dilation, iGroupLow, iGroupUp)

#### 参数

*density*（`float`）：材料密度（单位：kg/m<sup>3</sup>）

*young*（`float`）：弹性模量（单位：Pa）

*poisson*（`float`）：泊松比

*cohesion*（`float`）：粘聚力（单位：Pa）

*tension*（`float`）：抗拉强度（单位：Pa）

*friction*（`float`）：内摩擦角（单位：°）

*dilation*（`float`）：剪胀角（单位：°）

*iGroupLow*（`int`）：单元的组号下限

*iGroupUp*（`int`）：单元的组号上限

#### 备注

工程人员常用接口函数

执行该函数后，软件内部自动计算单元各节点的真实质量及虚拟质量，并根据全局加速度值及节点的真实质量计算单元各节点所受到的重力。

#### 范例

```python
blkdyn.SetMatByGroupRange(2500, 3.0e10, 0.25, 2e3, 1e3, 20, 10, 1, 5)
```

<!--HJS_blkdyn_SetMatByCoord-->

### SetMatByCoord方法

#### 说明

当单元的体心位于坐标控制范围内时，指定单元的基础材料参数。

#### 格式定义

blkdyn.SetMatByCoord(density, young, poisson, cohesion, tension, friction, dilation, x0, x1, y0, y1, z0, z1)

#### 参数

*density*（`float`）：材料密度（单位：kg/m<sup>3</sup>）

*young*（`float`）：弹性模量（单位：Pa）

*poisson*（`float`）：泊松比

*cohesion*（`float`）：粘聚力（单位：Pa）

*tension*（`float`）：抗拉强度（单位：Pa）

*friction*（`float`）：内摩擦角（单位：°）

*dilation*（`float`）：剪胀角（单位：°）

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

执行该函数后，软件内部自动计算单元各节点的真实质量及虚拟质量，并根据全局加速度值及节点的真实质量计算单元各节点所受到的重力。

#### 范例

```python
blkdyn.SetMatByCoord(2500, 3.0e10, 0.25, 2e3, 1e3, 20, 10,-1e5, 1e5, -1e5, 1e5, -3.0, 3.0)
```

<!--HJS_blkdyn_SetMatByCylinder-->

### SetMatByCylinder方法

#### 说明

当单元体心位于某内、外圆柱面中间时，设置该单元的基础材料参数。

#### 格式定义

blkdyn.SetMatByCylinder(density, young, poisson, cohesion, tension, friction, dilation, x0, y0, z0, x1, y1, z1, fRad1, fRad2)

#### 参数

*density*（`float`）：材料密度（单位：kg/m<sup>3</sup>）

*young*（`float`）：弹性模量（单位：Pa）

*poisson*（`float`）：泊松比

*cohesion*（`float`）：粘聚力（单位：Pa）

*tension*（`float`）：抗拉强度（单位：Pa）

*friction*（`float`）：内摩擦角（单位：°）

*dilation*（`float`）：剪胀角（单位：°）

*x0*、*y0*、*z0*（`float`）：圆柱轴线某一端的坐标（单位：m）。

*x1*、*y1*、*z1*（`float`）：圆柱轴线另一端的坐标（单位：m）。

*fRad1*（`float`）：圆柱体内半径（单位：m）。

*fRad2*（`float`）：圆柱体外半径（单位：m）。

#### 备注

执行该函数后，软件内部自动计算单元各节点的真实质量及虚拟质量，并根据全局加速度值及节点的真实质量计算单元各节点所受到的重力。

#### 范例

```python
blkdyn.SetMatByCylinder(2500, 3.0e10, 0.25, 2e3, 1e3, 20, 10,0.0, 0.0, -1.0, 0.0, 0.0, 1.0, 0.3, 1.2)
```

<!--HJS_blkdyn_SetMatByCoordAndGroup-->

### SetMatByCoordAndGroup方法

#### 说明

当单元的组号位于组号的下限及上限之间（包含下限及上限），且单元的体心坐标位于坐标控制范围之内，设置该单元的基础材料参数。

#### 格式定义

blkdyn.SetMatByCoordAndGroup(density, young, poisson, cohesion, tension, friction, dilation, x0, x1, y0, y1, z0, z1, iGroupLow, iGroupUp)

#### 参数

*density*（`float`）：材料密度（单位：kg/m<sup>3</sup>）

*young*（`float`）：弹性模量（单位：Pa）

*poisson*（`float`）：泊松比

*cohesion*（`float`）：粘聚力（单位：Pa）

*tension*（`float`）：抗拉强度（单位：Pa）

*friction*（`float`）：内摩擦角（单位：°）

*dilation*（`float`）：剪胀角（单位：°）

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

*iGroupLow*（`int`）：单元的组号下限

*iGroupUp*（`int`）：单元的组号上限

#### 备注

执行该函数后，软件内部自动计算单元各节点的真实质量及虚拟质量，并根据全局加速度值及节点的真实质量计算单元各节点所受到的重力。

#### 范例

```python
blkdyn.SetMatByCoordAndGroup(2500, 3.0e10, 0.25, 2e3, 1e3, 20, 10, -1e5,1e5,-1e5,1e5,-3.0, 3.0, 1, 5)
```

<!--HJS_blkdyn_SetMatByPorePAndGroup-->

### SetMatByPorePAndGroup方法

#### 说明

当单元的组号位于组号的下限及上限之间（包含下限及上限），且单元的孔隙压力位于下限值与上限值之间（包含下限及上限），设置该单元的基础材料参数。

#### 格式定义

blkdyn.SetMatByPorePAndGroup(density, young, poisson, cohesion, tension, friction, dilation, iGroupLow, iGroupUp, PorePLow, PorePUp)

#### 参数

*density*（`float`）：材料密度（单位：kg/m<sup>3</sup>）

*young*（`float`）：弹性模量（单位：Pa）

*poisson*（`float`）：泊松比

*cohesion*（`float`）：粘聚力（单位：Pa）

*tension*（`float`）：抗拉强度（单位：Pa）

*friction*（`float`）：内摩擦角（单位：°）

*dilation*（`float`）：剪胀角（单位：°）

*iGroupLow*（`int`）：单元的组号下限。

*iGroupUp*（`int`）：单元的组号上限。

*PorePLow*（`float`）：孔隙水压力下限值（单位：Pa）。

*PorePUp*（`float`）：孔隙水压力上限值（单位：Pa）。

#### 备注

2026-08-28 在 CDEM473 环境中按真实调用核验：该接口的实际参数顺序为“组号范围在前、孔压范围在后”，原先写成 `PorePLow, PorePUp, iGroupLow, iGroupUp` 会直接触发 `TypeError`。

执行该函数后，软件内部自动计算单元各节点的真实质量及虚拟质量，并根据全局加速度值及节点的真实质量计算单元各节点所受到的重力。

#### 范例

```python
blkdyn.SetMatByPorePAndGroup(2500, 3.0e10, 0.25, 2e3, 1e3, 20, 10, 1, 5, 0.001, 1e6)
```

<!--HJS_blkdyn_SetMatByStratum-->

### SetMatByStratum方法

#### 说明

根据地层信息设置单元的材料参数。

#### 格式定义

blkdyn.SetMatByStratum(strFileName, iGrpL, iGrpU, nDiv)
blkdyn.SetMatByStratum(strFileName)

#### 参数

*strFileName*（`str`）：地层信息的文件路径及文件名称。可以不写，不写则自动跳出文件选择对话框，进行鼠标选择。

**方式一新增参数**（三者必须同时提供，不能只写其中一两个）：

*iGrpL*（`int`）：组号下限。

*iGrpU*（`int`）：组号上限。

*nDiv*（`int`）：单元分割数。

#### 备注

（1）  调用成功，返回0；调用失败，返回-1。

（2）  地层信息文件是一个文本文件，内容包含了地层数量（大于等于1的自然数），自上而下每个地层的网格文件名（每个文件为GdemGrid格式文件）以及每个地层的材料参数。

（3）  需要注意的是，地层信息文件（即下图中的arrange.txt）中，地层网格文件名的排列顺序为按照高程自上而下，即靠近地表的地层放在前面。此外，每个地层的材料参数依次为：密度、弹性模量、泊松比、粘聚力、抗拉强度、内摩擦角、剪胀角。

（4）  算法实施时，根据模型最大单元边长及单元分割数nDiv，计算每个单元XYZ的格子数，而后判定每个格子与地层的拓扑情况，进而对材料参数进行平均。

（5）  进行单元与地层的关系搜索时，由于需要根据nDiv将单元分成若干格子，nDiv越大，搜索时间越长，默认nDiv值为10，软件中规定nDiv的值为1-100之间。

（6）  执行该函数后，软件内部自动计算单元各节点的真实质量及虚拟质量，并根据全局加速度值及节点的真实质量计算单元各节点所受到的重力。

2026-08-28 实测：pybind11 暴露两个重载，**要么传4个参数（strFileName, iGrpL, iGrpU, nDiv），要么只传1个参数（strFileName）**，不能传2个或3个参数。

<center>地层信息文件</center>



<center>GdemGrid网格文件</center>

#### 范例

```python
# 方式二：仅提供文件名，不指定组号范围
blkdyn.SetMatByStratum("arrange.txt")

# 方式一：指定组号范围（iGrpL=1, iGrpU=5）与细分数（nDiv=10）
blkdyn.SetMatByStratum("arrange.txt", 1, 5, 10)
```

<!--HJS_blkdyn_SetMatBySat-->

### SetMatBySat方法

#### 说明

按饱和度设置材料。

#### 格式定义

blkdyn.SetMatBySat(density, young, poisson, cohesion, tension, friction, dilation, iGroupLow, iGroupUp)

#### 参数

*density*（`float`）：材料密度（单位：kg/m<sup>3</sup>）

*young*（`float`）：弹性模量（单位：Pa）

*poisson*（`float`）：泊松比。

*cohesion*（`float`）：粘聚力（单位：Pa）。

*tension*（`float`）：抗拉强度（单位：Pa）。

*friction*（`float`）：内摩擦角（单位：°）。

*dilation*（`float`）：剪胀角（单位：°）。

*iGroupLow*（`int`）：单元的组号下限。

*iGroupUp*（`int`）：单元的组号上限。

#### 备注

2026-08-28 在 CDEM473 环境中按真实调用核验：pybind11 暴露签名为 `SetMatBySat(density, young, poisson, cohesion, tension, friction, dilation, iGroupLow, iGroupUp)`。

若要实际调用该接口，需在**建网格或导入网格之前**先开启孔隙渗流功能：`dyna.Set("Config_PoreSeepage 1")`。按该前置条件实测，上述签名可以正常调用。

> 待确认：当前仅确认了 Python 侧可调用签名与孔隙渗流前置条件；该接口如何依据“饱和度”筛选或更新单元，现有资料仍不足以写出更细的使用场景说明。

#### 范例

```python
blkdyn.SetMatBySat(2500, 3.0e10, 0.25, 2e3, 1e3, 20.0, 10.0, 1, 1)
```

<!--HJS_blkdyn_RandomizeMatByGroup-->

### RandomizeMatByGroup方法

#### 说明

对某特定组号单元的强度进行随机，强度的最终值=初始强度×随机系数。

#### 格式定义

blkdyn.RandomizeMatByGroup(strProperty, fRangeLow, fRangeUp, iGroup)

#### 参数

*strProperty*（`str`，取值 `"cohesion"` / `"tension"` / `"friction"` / `"dilation"`）：表示强度类型，可以是以下四个参数的任何一个——`"cohesion"`，材料的内聚力（单位：Pa）；`"tension"`，材料的抗拉强度（单位：Pa）；`"friction"`，材料的内摩擦角（单位：度）；`"dilation"`，材料的剪涨角（单位：度）。

*fRangeLow*（`float`）：随机系数的下限。

*fRangeUp*（`float`）：随机系数的上限。

*iGroup*（`int`）：单元组号。

#### 备注

该函数执行前必须设置材料的强度参数（粘聚力、抗拉强度、内摩擦角、剪胀角），而后本函数采用均匀分布的概率模式，产生随机系数，随机系数位于*fRangeLow*与*fRangeUp*之间，最终的强度参数=初始参数×随机系数。

对于内摩擦角及剪胀角，是对其角度进行随机。

#### 范例

```python
# 将组号为2的单元的粘聚力进行随机，随机系数的下限为0.1，上限为10，即最终的粘聚力的下限为初始粘聚力的0.1倍，上限为初始粘聚力的10倍。
blkdyn.RandomizeMatByGroup("cohesion", 0.1, 10.0, 2)
```

<!--HJS_blkdyn_RandomizeMatByCoord-->

### RandomizeMatByCoord方法

#### 说明

如果某单元的体心坐标位于坐标控制范围之内，对对该单元的强度参数进行随机，强度的最终值=初始强度×随机系数。

#### 格式定义

blkdyn.RandomizeMatByCoord(strProperty, fRangeLow, fRangeUp, x0, x1, y0, y1, z0, z1)

#### 参数

*strProperty*（`str`，取值 `"cohesion"` / `"tension"` / `"friction"` / `"dilation"`）：表示强度类型，可以是以下四个参数的任何一个——`"cohesion"`，材料的内聚力（单位：Pa）；`"tension"`，材料的抗拉强度（单位：Pa）；`"friction"`，材料的内摩擦角（单位：度）；`"dilation"`，材料的剪涨角（单位：度）。

*fRangeLow*（`float`）：随机系数的下限。

*fRangeUp*（`float`）：随机系数的上限。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

该函数执行前必须设置材料的强度参数（粘聚力、抗拉强度、内摩擦角、剪胀角），而后本函数采用均匀分布的概率模式，产生随机系数，随机系数位于*fRangeLow*与*fRangeUp*之间，最终的强度参数=初始参数×随机系数。

对于内摩擦角及剪胀角，是对其角度进行随机。

#### 范例

```python
# 对坐标控制范围内的单元的抗拉强度进行随机，随机系数的下限为0.2，上限为1.2，即最终的抗拉强度的下限为初始抗拉强度的0.2倍，上限为初始抗拉强度的1.2倍。
blkdyn.RandomizeMatByCoord("tension", 0.2, 1.2, -1e5, 1e5, -5, 5, -1e5, 1e5)
```

<!--HJS_blkdyn_AdvRandomizeMatByGroup-->

### AdvRandomizeMatByGroup方法

#### 说明

对某设定组号的单元进行材料参数的超级随机。

#### 格式定义

blkdyn.AdvRandomizeMatByGroup(strProperty, strDistribution, fParam1, fParam2, iGroup)

#### 参数

*strProperty*（`str`，取值 `"density"` / `"young"` / `"poisson"` / `"cohesion"` / `"tension"` / `"friction"` / `"dilation"`）：随机参数类型名，共包含7类，为——`"density"`，材料的密度（单位，kg/m<sup>3</sup>）；`"young"`，材料的弹性模量（单位：Pa）；`"poisson"`，材料的泊松比；`"cohesion"`，材料的内聚力（单位：Pa）；`"tension"`，材料的抗拉强度（单位：Pa）；`"friction"`，材料的内摩擦角（单位：度）；`"dilation"`，材料的剪涨角（单位：度）。

*strDistribution*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"`）：随机分布类型名，共包含3类，为——`"uniform"`，均匀分布；`"normal"`，正态分布；`"weibull"`，韦伯分布。

*fParam1*、*fParam2*（`float`）：随机分布的参数，为——如果分布模式为`"uniform"`，*fParam1*及*fParam2*为随机值的下限及上限；如果分布模式为`"normal"`，*fParam1*及*fParam2*为期望与标准差；如果分布模式为`"weibull"`，*fParam1*及*fParam2*分别表示韦伯分布的*k*值及*λ*值。

*iGroup*（`int`）：执行随机的单元组号。

#### 备注

（1）  当随机量为density时，程序内部自动更新了重力。

（2）  当随机量为弹性模量或者泊松比时，程序内部自动更新了虚质量。

（3）  正态分布时，如果产生的随机数小于0.0，强制等于0.0。

（4）  该函数产生的随机参数为绝对值，不需要提前设定基础材料参数。

（5）  对于内摩擦角及剪胀角，是对其角度进行随机。

#### 范例

```python
# 对组号为2的单元的粘聚力执行均匀分布模式的随机，下限为1MPa，上限为3MPa。
blkdyn.AdvRandomizeMatByGroup("cohesion", "uniform", 1e6, 3e6, 2)
```

<!--HJS_blkdyn_AdvRandomizeMatByCoord-->

### AdvRandomizeMatByCoord方法

#### 说明

对某设定组号的单元进行材料参数的超级随机。

#### 格式定义

blkdyn.AdvRandomizeMatByCoord(strProperty, strDistribution, fParam1, fParam2, x0, x1, y0, y1, z0, z1)

#### 参数

*strProperty*（`str`，取值 `"density"` / `"young"` / `"poisson"` / `"cohesion"` / `"tension"` / `"friction"` / `"dilation"`）：随机参数类型名，共包含7类，为——`"density"`，材料的密度（单位，kg/m<sup>3</sup>）；`"young"`，材料的弹性模量（单位：Pa）；`"poisson"`，材料的泊松比；`"cohesion"`，材料的内聚力（单位：Pa）；`"tension"`，材料的抗拉强度（单位：Pa）；`"friction"`，材料的内摩擦角（单位：度）；`"dilation"`，材料的剪涨角（单位：度）。

*strDistribution*（`str`，取值 `"uniform"` / `"normal"` / `"weibull"`）：随机分布类型名，共包含3类，为——`"uniform"`，均匀分布；`"normal"`，正态分布；`"weibull"`，韦伯分布。

*fParam1*、*fParam2*（`float`）：随机分布的参数，为——如果分布模式为`"uniform"`，*fParam1*及*fParam2*为随机值的下限及上限；如果分布模式为`"normal"`，*fParam1*及*fParam2*为期望与标准差；如果分布模式为`"weibull"`，*fParam1*及*fParam2*分别表示韦伯分布的*k*值及*λ*值。

*x0*、*x1*（`float`）：选择范围的x坐标下限及上限（单位：m）。

*y0*、*y1*（`float`）：选择范围的y坐标下限及上限（单位：m）。

*z0*、*z1*（`float`）：选择范围的z坐标下限及上限（单位：m）。

#### 备注

（1）  当随机量为density时，程序内部自动更新了重力。

（2）  当随机量为弹性模量或者泊松比时，程序内部自动更新了虚质量。

（3）  正态分布时，如果产生的随机数小于0.0，强制等于0.0。

（4）  该函数产生的随机参数为绝对值，不需要提前设定基础材料参数。

（5）  对于内摩擦角及剪胀角，是对其角度进行随机。

#### 范例

```python
# 对坐标范围内的内摩擦角执行正态分布模式的随机，期望为35°，标准差为2度。
blkdyn.AdvRandomizeMatByCoord("friction", "normal", 35.0, 2.0, -1e5, 1e5, -1e5, 1e5, -1e5, 1e5)
```

<!--HJS_blkdyn_SetKGMat-->

### SetKGMat方法

#### 说明

单独设置固体单元的体积模量及剪切模量，此函数必须在设置了基础参数后方可进行。

#### 格式定义

blkdyn.SetKGMat(K, G, iGroup)

#### 参数

*K*（`float`）：体积模量（单位：Pa）

*G*（`float`）：剪切模量（单位：Pa）

*iGroup*（`int`）：单元组号。

#### 备注

工程人员常用接口函数

此函数的意义在于设置一些极限状态：如体积模量为0，剪切模量不为0；或剪切模量为0，体积模量不为0 的情况。

#### 范例

```python
# 将组号为3的单元的体积模量设置为2.1GPa，剪切模量设置为0GPa（模拟水）。
blkdyn.SetKGMat(2.1e9, 0.0, 3)
```

<!--HJS_blkdyn_SetCreepMat-->

### SetCreepMat方法

#### 说明

设置全局蠕变材料参数。

#### 格式定义

blkdyn.SetCreepMat(iNumber, fMaxwellViscosity, fMaxwellShearModulus, fKelvinViscosity, fKelvinShearModulus)

#### 参数

*iNumber*（`int`）：全局材料序号，从1开始。

*fMaxwellViscosity*（`float`）：马克斯韦尔体的动力粘度（单位：Pa.s）。

*fMaxwellShearModulus*（`float`）：马克斯韦尔体的剪切模量（单位：Pa）。

*fKelvinViscosity*（`float`）：开尔文体的动力粘度（单位：Pa.s）。

*fKelvinShearModulus*（`float`）：开尔文体的剪切模量（单位：Pa）。

#### 备注

工程人员常用接口函数

（1）当单元的本构模型为"burger"时，上述蠕变参数起作用。

（2）通过dyna.Set函数设置" Creep_Cal"、"Creep_G_Inherit"、

"Elem_Plastic_Cal_Creep"、"Auto_Creep_Time"等，对蠕变的计算过程进行控制。如果" Creep_G_Inherit"为1，则本函数设置的马克斯韦尔体的剪切模量及开尔文体的剪切模量将不起作用。

#### 范例

```python
# 设置序号为1的蠕变材料参数
blkdyn.SetCreepMat(1, 3e12, 1e10, 1e11, 1e10)
```

<!--HJS_blkdyn_BindCreepMat-->

### BindCreepMat方法

#### 说明

将蠕变材料号与块体单元进行关联。

#### 格式定义

blkdyn.BindCreepMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局蠕变材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

工程人员常用接口函数

无。

#### 范例

```python
# 将组号1-3的单元的蠕变材料与全局蠕变材料库中的5号材料进行关联。
blkdyn.BindCreepMat(5, 1, 3)
```

<!--HJS_blkdyn_SetJCMat-->

### SetJCMat方法

#### 说明

设置全局的JohnsonCook材料参数。

#### 格式定义

blkdyn.SetJCMat(iNumber, fA, fB, fn, fC, fm, fTb, fTm, fHc, fChr, bIfChangeTemp)

#### 参数

*iNumber*（`int`）：JohnsonCook材料序号，从1开始。

*fA*（`float`）：JohnsonCook材料参数，屈服应力，（单位：Pa）

*fB*（`float`）：JohnsonCook材料参数，应变硬化系数，（单位：Pa）

*fn*（`float`）：JohnsonCook材料参数，应变硬化指数

*fC*（`float`）：JohnsonCook材料参数，应变率相关系数

*fm*（`float`）：JohnsonCook材料参数，温度相关系数

*fTb*（`float`）：数值计算开始时材料所处的温度（大于等于室温，单位：K）

*fTm*（`float`）：材料的融化温度（单位：K）

*fHc*（`float`）：材料的热容（单位：J/kg/K）

*fChr*（`float`）：功热转化率（0.0-1.0，1.0表示塑性功完全转化为热，材料温度将升高）

*bIfChangeTemp*（`bool`）：是否在计算中根据热改变温度，如果为`True`，则塑性功导致温度升高，材料的强度将降低。

#### 备注

（1）  当单元模型为"FEP"时起作用；

（2）  典型的JohnsonCook参数如表3.5所示。

<center>表3.5典型的JohnsonCook材料参数</center>

| **材料名** | ***fA*** | ***fB*** | ***fn*** | ***fC*** | ***fm*** | ***fTm*** | ***fHc*** |
| ---------- | -------- | -------- | -------- | -------- | -------- | --------- | --------- |
| 铝         | 324e6    | 114e6    | 0.42     | 0.016    | 1.34     | 877       | 875       |
| 铜         | 107e6    | 213e6    | 0.26     | 0.024    | 1.09     | 1189      | 385       |
| 钨         | 1200e6   | 1030e6   | 0.019    | 0.034    | 0.4      | 1723      | 134       |

#### 范例

```python
# 设置全局的JohnsonCook参数
blkdyn.SetJCMat(1, 324e6, 114e6, 0.42, 0.016, 1.34, 298, 877, 875, 1.0 , True)
```

<!--HJS_blkdyn_BindJCMat-->

### BindJCMat方法

#### 说明

将全局的JohnsonCook材料号与单元进行关联。

#### 格式定义

blkdyn.BindJCMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局JohnsonCook材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为1-10的单元的JohnsonCook材料设置为全局材料中的1号材料
blkdyn.BindJCMat(1, 1, 10)
```

<!--HJS_blkdyn_SetMGMat-->

### SetMGMat方法

#### 说明

设置全局的MieGrueisen材料。

#### 格式定义

blkdyn.SetMGMat(iNumber, fdensity, fC, fLamuda, fGama, fa)

#### 参数

*iNumber*（`int`）：全局MieGrueisen材料序号，从1开始。

*fdensity*（`float`）：材料的初始密度（单位：kg/m<sup>3</sup>）

*fC*（`float`）：材料的纵波波速（单位：m/s）

*fLamuda*（`float`）：MieGrueisen模型无量纲参数

*fGama*（`float`）：MieGrueisen模型无量纲参数

*fa*（`float`）：MieGrueisen模型无量纲参数

#### 备注

（1）  当单元模型为"FEP"时起作用；

（2）  典型的MieGrueisen参数如表3.6所示。

<center>表3.6典型的MieGrueisen材料参数</center>

| **材料名** | *fdensity* | *fC* | *fLamuda* | *fGama* | *fa* |
| ---------- | ---------- | ---- | --------- | ------- | ---- |
| 铝         | 2703       | 5350 | 1.34      | 1.97    | 1.5  |
| 铜         | 8930       | 3940 | 1.49      | 2.02    | 1.5  |
| 钨         | 19220      | 4020 | 1.24      | 1.67    | 1.3  |

#### 范例

```python
# 设置序号为1的全局的MieGrueisen参数
blkdyn.SetMGMat(1, 2703, 5350, 1.34, 1.97, 1.5)
```

<!--HJS_blkdyn_BindMGMat-->

### BindMGMat方法

#### 说明

将全局的MieGrueisen材料号与单元关联。

#### 格式定义

blkdyn.BindMGMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局MieGrueisen材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2-10的单元的MieGrueisen材料设置为全局材料库中的5号材料。
blkdyn.BindMGMat(5, 2, 10)
```

<!--HJS_blkdyn_SetUbiJointMat-->

### SetUbiJointMat方法

#### 说明

设置全局的遍布节理模型参数。

#### 格式定义

blkdyn.SetUbiJointMat(iNumber, friction, cohesion, tension, fArrayNormal)

#### 参数

*iNumber*（`int`）：全局材料序号，从1开始。

*friction*（`float`）：材料的内摩擦角（单位：度）

*cohesion*（`float`）：材料的内聚力（单位：Pa）

*tension*（`float`）：材料的抗拉强度（单位：Pa）

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：该组遍布节理面的单位法向。

#### 备注

（1）该参数在单元模型为"Joint"时起作用，且必须通过blkdyn.SetMat系列函数输入基础材料参数。

（2）通过dyna.Set()设置"UbJoint_Mode_Option"，可以设置遍布节理模型的破坏模式，1为脆性断裂，2为理想弹塑性。

#### 范例

```python
# 设定遍布节理面的法向
normal = [1, 1, 1]
# 设定序号为1的全局遍布节理参数
blkdyn.SetUbiJointMat(1, 35, 3e6, 1e6, normal)
```

<!--HJS_blkdyn_BindUbiJointMat-->

### BindUbiJointMat方法

#### 说明

将全局遍布节理模型的序号与单元进行关联。。

#### 格式定义

blkdyn.BindUbiJointMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局遍布节理材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2-4的单元的遍布节理参数与全局材料库中的5号材料关联。
blkdyn.BindUbiJointMat(5,2,4)
```

<!--HJS_blkdyn_SetTransIsoMat-->

### SetTransIsoMat方法

#### 说明

设定横观各向同性弹性模型的全局材料参数。

#### 格式定义

blkdyn.SetTransIsoMat(iNumber, E1, u1, E2, u2, fArrayNormal)

#### 参数

*iNumber*（`int`）：材料序号，从1开始。

*E1*（`float`）：各向同性平面上的弹性模量（单位：Pa）。

*u1*（`float`）：各向同性平面上的泊松比。

*E2*（`float`）：各向同性垂直面上的弹性模量（单位：Pa）。

*u2*（`float`）：各向同性垂直面上的泊松比。

*fArrayNormal*（`list[float, float, float]`，长度固定为3）：各向同性面的法向。

#### 备注

该参数在单元模型为"TransIso"时起作用，且必须通过blkdyn.SetMat系列函数输入基础材料参数。

#### 范例

```python
# 定义各向同性面的法向
normal = [1, 1, 1]
# 设定全局材料号为1的横观各向同性材料参数。
blkdyn.SetTransIsoMat(1, 3e10, 0.23, 1e10, 0.3, normal)
```

<!--HJS_blkdyn_BindTransIsoMat-->

### BindTransIsoMat方法

#### 说明

把横观各向同性模型的全局材料号赋给设定的单元。

#### 格式定义

blkdyn.BindTransIsoMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局横观各向同性材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2-10的单元的横观各向同性材料与全局材料号2进行关联。
blkdyn.BindTransIsoMat(2, 2, 10)
```

<!--HJS_blkdyn_SetLandauSource-->

### SetLandauSource方法

#### 说明

设置全局的朗道爆源模型参数。

#### 格式定义

blkdyn.SetLandauSource(iNumber, fdensity, fD, fQ, fGama1, fGama2, fP_CJ, fArrayFirePos, fBeginTime, fLastTime)

#### 参数

*iNumber*（`int`）：朗道爆源参数的序号，从1开始。

*fdensity*（`float`）：炸药的装药密度（单位：kg/m<sup>3</sup>）。

*fD*（`float`）：炸药爆速（m/s）

*fQ*（`float`）：单位质量下炸药的爆热（单位：J/kg）

*fGama1*（`float`）：爆生气体初始段的绝热指数（一般取3.0）

*fGama2*（`float`）：爆生气体第二段的绝热指数（一般取1.3333）

*fP_CJ*（`float`）：爆轰波阵面上的压力（CJ压力）（单位：Pa）

*fArrayFirePos*（`list[[float, float, float], ...]`，二维列表，每个起爆点为一个三元组 `[x, y, z]`；即使只有一个起爆点，也必须写成两层列表 `[[x, y, z]]`，不能写单层 `[x, y, z]`）：点火点的位置，可设置多个点火点，每个起爆点包含3个分量，（单位：m）

*fBeginTime*（`float`）：点火时间（单位：s）

*fLastTime*（`float`）：炸药单元加载持续时间（单位：s）

#### 备注

工程人员常用接口函数

（1）当单元本构模型为"Landau"时起作用。

（2）当当前时间位于起爆时间*fBeginTime*之前时，若该单元不指定其它类型的本构模型，则执行Mohr-Coulomb理想弹塑性计算，计算参数采用初始输入的材料参数；当当前时间大于（*fBeginTime*+ *fLastTime*）时，该单元自动设置为空模型（"null"）。

（3）典型炸药的朗道参数为见表3.7.

<center>表3.7典型炸药的朗道参数</center>

| **炸药名**           | ***fdensity*** | ***fD*** | ***fQ*** | ***fGama1*** | ***fGama2*** | ***fP_CJ*** |
| -------------------- | -------------- | -------- | -------- | ------------ | ------------ | ----------- |
| 黑索金（RDX）        | 1820           | 8350     | 5.4e6    | 3.0          | 1.33333      | 32e9        |
| 梯恩梯（TNT）        | 1630           | 6930     | 4.5e6    | 3.0          | 1.33333      | 20e9        |
| 乳化炸药（emulsion） | 1150           | 5600     | 3.4e6    | 3.0          | 1.33333      | 9e9         |

#### 范例

```python
# 设置起爆点位置
# pos = [[0.0, 0.0, 0.0]]
# 设置多个起爆点
pos = [[0,0,0], [1,0,0], [2,0,0]]
# 设置序号为1的朗道参数
blkdyn.SetLandauSource(1, 1150, 5600, 3.4e6, 3.0, 1.3333, 9e9, pos, 0.0, 1e-2)
```

<!--HJS_blkdyn_SetLandauGasLeakMat-->

### SetLandauGasLeakMat方法

#### 说明

将朗道爆源的气体逸散参数（将会引起炸药压力的衰减）。

#### 格式定义

blkdyn.SetLandauGasLeakMat(fCharTime, fCharIndex, iIDLow, iIDUp)

#### 参数

*fCharTime*（`float`）：特征时间（单位：s），大于0。

*fCharIndex*（`float`）：特征指数（单位：s），大于0。

*iIDLow*（`int`）：选择爆源ID号的下限。

*iIDUp*（`int`）：选择爆源ID号的上限。

#### 备注

工程人员常用接口函数

考虑到爆生气体将在爆炸发生后出现逸散现象，可借助指数衰减型函数刻画爆生气体压力由于逸散引起的衰减。其计算公式为：

p<sub>r</sub>=p*e<sup>-(t/t<sub>c</sub>)<sup>n</sup> </sup>

其中，*p*为根据爆源公式计算的爆炸压力，t<sub>c</sub>为特征时间（当*t*=时t<sub>c</sub>，表示压力变为了原有压力的36.8%），*n*为特征指数。

#### 范例

```python
# 设置ID号为1-10的朗道爆源的气体逸散参数。
blkdyn.SetLandauGasLeakMat(5e-4, 1.2, 1, 10)
```

<!--HJS_blkdyn_BindLandauSource-->

### BindLandauSource方法

#### 说明

将全局朗道材料库中特定的朗道材料号与单元内存中朗道材料号进行关联。

#### 格式定义

blkdyn.BindLandauSource(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局Landau材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

工程人员常用接口函数

#### 范例

```python
# 将组号为2及3的单元的Landau爆源模型序号设置为1。
blkdyn.BindLandauSource(1, 2, 3)
```

<!--HJS_blkdyn_SetJWLSource-->

### SetJWLSource方法

#### 说明

设置全局的JWL爆源模型参数。

#### 格式定义

blkdyn.SetJWLSource(iNumber, fdensity, fE0, fA, fB, fR1, fR2, fOmiga, fP_CJ, fD, fArrayFirePos, fBeginTime, fLastTime)

#### 参数

*iNumber*（`int`）：JWL爆源参数的序号，从1开始。

*fdensity*（`float`）：炸药的装药密度（单位：kg/m<sup>3</sup>）。

*fE0*（`float`）：爆轰产物的初始比内能（单位：J/m<sup>3</sup>）

*fA*（`float`）：材料参数（单位：Pa）

*fB*（`float`）：材料参数（单位：Pa）

*fR1*（`float`）：材料参数（无单位）

*fR2*（`float`）：材料参数（无单位）

*fOmiga*（`float`）：材料参数（无单位）

*fP_CJ*（`float`）：爆轰波阵面上的压力（CJ压力）（单位：Pa）

*fD*（`float`）：炸药爆速（m/s）

*fArrayFirePos*（`list[[float, float, float], ...]`，二维列表，每个起爆点为一个三元组 `[x, y, z]`；即使只有一个起爆点，也必须写成两层列表 `[[x, y, z]]`，不能写单层 `[x, y, z]`）：点火点的位置，可设置多个点火点，每个起爆点包含3个分量，（单位：m）

*fBeginTime*（`float`）：点火时间（单位：s）

*fLastTime*（`float`）：炸药单元加载持续时间（单位：s）

#### 备注

工程人员常用接口函数

（1）当单元本构模型为"JWL"时起作用。

（2）当当前时间位于起爆时间*fBeginTime*之前时，若该单元不指定其它类型的本构模型，则执行Mohr-Coulomb理想弹塑性计算，计算参数采用初始输入的材料参数；当当前时间大于（*fBeginTime*+ *fLastTime*）时，该单元自动设置为空模型（"null"）。

（3）典型炸药的JWL参数为见表3.8.

<center>表3.8 典型炸药的JWL参数</center>

| **炸药名** | ***fdensity*** | ***fE0*** | ***fA*** | ***fB*** | ***fR1*** | ***fR2*** | ***fOmiga*** | ***fP_CJ*** | ***fD*** |
| :--------- | -------------- | --------- | -------- | -------- | --------- | --------- | ------------ | ----------- | -------- |
| TNT        | 1630           | 7.0e9     | 371.2e9  | 3.2e9    | 4.2       | 0.95      | 0.3          | 20e9        | 6930     |

####  范例

```python
# 设定起爆点位置
# pos = [[0.0, 0.0, 0.0]]
# 设置多个起爆点
pos = [[0,0,0], [1,0,0], [2,0,0]]
# 设定TNT爆源参数
blkdyn.SetJWLSource(1, 1630, 7.0e9, 371.2e9, 3.2e9, 4.2, 0.95, 0.30, 21e9, 6930, pos, 0.0, 15e-3)
```

<!--HJS_blkdyn_SetJWLGasLeakMat-->

### SetJWLGasLeakMat方法

#### 说明

将JWL爆源的气体逸散参数（将会引起炸药压力的衰减）。

#### 格式定义

blkdyn.SetJWLGasLeakMat(fCharTime, fCharIndex, iIDLow, iIDUp)

#### 参数

*fCharTime*（`float`）：特征时间（单位：s），大于0。

*fCharIndex*（`float`）：特征指数（单位：s），大于0。

*iIDLow*（`int`）：选择爆源ID号的下限。

*iIDUp*（`int`）：选择爆源ID号的上限。

#### 备注

工程人员常用接口函数

考虑到爆生气体将在爆炸发生后出现逸散现象，可借助指数衰减型函数刻画爆生气体压力由于逸散引起的衰减。其计算公式为：

p<sub>r</sub>=p*e<sup>-(t/t<sub>c</sub>)<sup>n</sup> </sup>

其中，*p*为根据爆源公式计算的爆炸压力，t<sub>c</sub>为特征时间（当*t*=时t<sub>c</sub>，表示压力变为了原有压力的36.8%），*n*为特征指数。

#### 范例

```python
# 设置ID号为1-10的JWL爆源的气体逸散参数。
blkdyn.SetJWLGasLeakMat(5e-4, 1.2, 1, 10)
```

<!--HJS_blkdyn_BindJWLSource-->

### BindJWLSource方法

#### 说明

将全局JWL材料库中特定的JWL材料号与单元内存中JWL材料号进行关联。

#### 格式定义

blkdyn.BindJWLSource(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局JWL材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

工程人员常用接口函数

#### 范例

```python
# 将组号为2及3的单元的JWL爆源模型序号设置为1。
blkdyn.BindJWLSource(1, 2, 3)
```



<!--HJS_blkdyn_SetAirMat-->

### SetAirMat方法

#### 说明

设置全局的空气绝热膨胀方程参数。

#### 格式定义

blkdyn.SetAirMat(iNumber, fdensity, fP0, fGama)

#### 参数

*iNumber*（`int`）：空气参数的序号，从1开始。

*fdensity*（`float`）：空气的密度（单位：kg/m<sup>3</sup>）。

*fP0*（`float`）：空气的初始压力（单位：Pa）

*fGama*（`float`）：绝热膨胀指数（一般取1.333）

#### 备注

当单元本构模型为"Air"时起作用。

#### 范例

```python
# 编号为1，空气密度为2kg/m3，初始气压1MPa，绝热指数1.333

blkdyn.SetAirMat(1, 2.0, 1e6, 1.333)
```

<!--HJS_blkdyn_BindAirMat-->

### BindAirMat方法

#### 说明

将全局空气材料库中特定的材料号与单元内存中空气的材料号进行关联。

#### 格式定义

blkdyn.BindAirMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局空气材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2及3的单元的空气模型序号设置为1。
blkdyn.BindAirMat(1, 2, 3)
```

<!--HJS_blkdyn_SetHJCMat-->

### SetHJCMat方法

#### 说明

设置全局的HJC模型材料参数。

#### 格式定义

blkdyn.SetHJCMat(iNumber, afPara)

#### 参数

*iNumber*（`int`）：HJC模型参数的序号，从1开始。

*afPara*（`list[float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float]`，长度固定为18）：包含18个参数，依次为：

1)    无侧限抗压强度，fComS（单位：Pa）
2)    材料归一化的内聚强度，fA（单位：无单位）
3)    归一化的压力硬化系数，fB（单位：无单位）
4)    压力硬化指数，fn（单位：无单位）
5)    应变率系数，fC（单位：无单位）
6)    归一化的最大强度（Mises屈服应力的最大值），fSmax（单位：无单位）
7)    材料剪切模量，fG（单位：Pa）
8)    损伤计算用系数，fD1（单位：无单位）
9)    损伤计算用指数，fD2（单位：无单位）
10)    最小破碎塑性应变，fEfmin（单位：无单位）
11)    空洞坍塌压力，fPcrsh（单位：Pa）
12)    弹性极限体积应变，fUcrsh（单位：无单位）
13)    压实状态体积模量1，fK1（单位：Pa）
14)    压实状态体积模量2，fK2（单位：Pa）
15)    压实状态体积模量3，fK3（单位：Pa）
16)    空洞完全坍塌（压实）时的压力，fPlock（单位：Pa）
17)    空洞完全坍塌（压实）时的体积应变，fUlock（单位：无单位）
18)    材料能够承受的最大静水拉应力，fT（单位：Pa）

#### 备注

工程人员常用接口函数

（1）  当单元本构模型为"HJC"时起作用。

（2）  HJC模型共19个参数，密度通过blkdyn.SetMat进行设置，故此处输入18个参数。

（3）  弹性时刻的体积模量通过fPcrsh / fUcrsh进行计算。

（4）  fEfmin主要用于为了防止材料在小幅拉伸波作用下的断裂。

#### 范例

```python
HJCMat = [4.8e7, 0.79, 1.60, 0.61, 0.007, 7.0, 14.86e9, 0.04, 1.0, 0.01, 0.016e9, 0.001, 85e9, -171e9, 208e9, 0.8e9, 0.1, 0.004e9]
blkdyn.SetHJCMat(1, HJCMat)
```

<!--HJS_blkdyn_BindHJCMat-->

### BindHJCMat方法

#### 说明

将全局HJC材料库中特定的材料号与单元内存中HJC的材料号进行关联。

#### 格式定义

blkdyn.BindHJCMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局HJC材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

工程人员常用接口函数

#### 范例

```python
# 将组号为2及3的单元的HJC模型序号设置为1。
blkdyn.BindHJCMat(1, 2, 3)
```

<!--HJS_blkdyn_SetJH2Mat-->

### SetJH2Mat方法

#### 说明

设置全局的JH2模型材料参数。

#### 格式定义

blkdyn.SetJH2Mat(iNumber, afPara)

#### 参数

*iNumber*（`int`）：JH2模型参数的序号，从1开始。

*afPara*（`list[float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float]`，长度固定为17）：包含17个参数，依次为：

1)    弹性模量，E（单位：Pa）
2)    泊松比，Mu（单位：无单位）
3)    压力系数，K2（单位：Pa）
4)    压力系数，K3（单位：Pa）
5)    Hugoniot弹性极限时的等效应力，SgmHel（单位：Pa）
6)    Hugoniot弹性极限时的静水压应力，PreHel（单位：Pa）
7)    完整材料的强度系数，A（单位：无单位）
8)    完整材料的强度指数，N（单位：无单位）
9)    断裂材料的强度系数，B（单位：无单位）
10)    断裂材料的强度指数，M（单位：无单位）
11)    应变率系数，C（单位：无单位）
12)    材料能承受的最大静水拉力，T（单位：Pa）
13)    损伤系数，D1（单位：无单位）
14)    损伤指数，D2（单位：无单位）
15)    能量转化系数，Beta（单位：无单位，在0-1之间）
16)    最大断裂强度系数，SMax（单位：无单位）
17)    参考应变率，Eps0，一般取1（单位：1/s）

#### 备注

工程人员常用接口函数

（1）  当单元本构模型为"JH2"时起作用。

（2）  JH2模型共20个参数，密度通过blkdyn.SetMat进行设置；压力系数（体积模量）K1、剪切模量G，通过弹性模量及泊松比进行换算；故实际输入参数为17个。

#### 范例

```python
JH2Mat = [8e10, 0.3, -1.5e11, 2.0e11, 5e9, 1e10, 1.01, 0.83, 0.68, 0.76, 0.005, 3.5e7, 0.01, 0.9, 1.0, 7.0, 1.0]
blkdyn.SetJH2Mat(1, JH2Mat)
```

<!--HJS_blkdyn_BindJH2Mat-->

### BindJH2Mat方法

#### 说明

将全局JH2材料库中特定的材料号与单元内存中JH2的材料号进行关联。

#### 格式定义

blkdyn.BindJH2Mat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局JH2材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

工程人员常用接口函数

#### 范例

```python
# 将组号为2及3的单元的JH2模型序号设置为1。
blkdyn.BindJH2Mat(1, 2, 3)
```

<!--HJS_blkdyn_SetTCKUSMat-->

### SetTCKUSMat方法

#### 说明

设置全局的TCK及KUS模型参数。

#### 格式定义

blkdyn.SetTCKUSMat(iNumber, fKIC, fLimStrRatio, fk, fm, fSita)

#### 参数

*iNumber*（`int`）：空气参数的序号，从1开始。

*fKIC*（`float`）：断裂韧度（单位：$Pa\sqrt m$）。

*fLimStrRatio*（`float`）：最大体积拉伸应变率（单位：1/s）

*fk*（`float`）：材料参数，系数，用于计算裂纹密度

*fm*（`float`）：材料参数，指数，用于计算裂纹密度

*fSita*（`float`）：材料参数，系数，用于计算有效应变

#### 备注

工程人员常用接口函数

当单元本构模型为"TCK"或"KUS"时起作用。

#### 范例

```python
# 编号为1
blkdyn.SetTCKUSMat(1, 7.67e5, 100.0, 2.3e24, 7.0, 1.0)
```

<!--HJS_blkdyn_BindTCKUSMat-->

### BindTCKUSMat方法

#### 说明

将全局TCKUS材料库中特定的材料号与单元内存中TCK模型或KUS模型的材料号进行关联。

#### 格式定义

blkdyn.BindTCKUSMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局TCK或KUS材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

工程人员常用接口函数

#### 范例

```python
# 将组号为2及3的单元的模型序号设置为1。
blkdyn.BindTCKUSMat(1, 2, 3)
```

<!--HJS_blkdyn_SetHJCKUSMat-->

### SetHJCKUSMat方法

#### 说明

设置全局的HJCKUS模型材料参数。

#### 格式定义

blkdyn.SetHJCKUSMat(iNumber, afPara)

#### 参数

*iNumber*（`int`）：HJC模型参数的序号，从1开始。

*afPara*（`list[float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float]`，长度固定为21）：包含21个参数，依次为：

1)    无侧限抗压强度，fComS（单位：Pa）
2)    材料归一化的内聚强度，fA（单位：无单位）
3)    归一化的压力硬化系数，fB（单位：无单位）
4)    压力硬化指数，fn（单位：无单位）
5)    应变率系数，fC（单位：无单位）
6)    归一化的最大强度（Mises屈服应力的最大值），fSmax（单位：无单位）
7)    材料剪切模量，fG（单位：Pa）
8)    损伤计算用系数，fD1（单位：无单位）
9)    损伤计算用指数，fD2（单位：无单位）
10)    最小破碎塑性应变，fEfmin（单位：无单位）
11)    空洞坍塌压力，fPcrsh（单位：Pa）
12)    弹性极限体积应变，fUcrsh（单位：无单位）
13)    压实状态体积模量1，fK1（单位：Pa）
14)    压实状态体积模量2，fK2（单位：Pa）
15)    压实状态体积模量3，fK3（单位：Pa）
16)    空洞完全坍塌（压实）时的压力，fPlock（单位：Pa）
17)    空洞完全坍塌（压实）时的体积应变，fUlock（单位：无单位）
18)    材料能够承受的最大静水拉应力，fT（单位：Pa）
19)    断裂韧度，fKIC（单位：$Pa\sqrt m$）。
20)    材料参数，系数，用于计算裂纹密度，fk
21)    材料参数，指数，用于计算裂纹密度，fm

#### 备注

（1）  当单元本构模型为"HJCKUS"时起作用。

（3）  弹性时刻的体积模量通过fPcrsh / fUcrsh进行计算。

（4）  fEfmin主要用于为了防止材料在小幅拉伸波作用下的断裂。

#### 范例

```python
HJCKUSMat = [70.69e6, 0.761, 2.5, 0.79, 0.004423, 7, 9.76e9, 0.04, 1, 0.01, 23.56e6, 0.00102, 19.5e9, 24.76e9, 98.555e9, 1.57e9, 0.012, 5.82e6,1.14e6, 4.34e27, 7]
blkdyn.SetHJCKUSMat(1, HJCKUSMat)
```

<!--HJS_blkdyn_BindHJCKUSMat-->

### BindHJCKUSMat方法

#### 说明

将全局HJCKUS材料库中特定的材料号与单元内存中HJCKUS的材料号进行关联。

#### 格式定义

blkdyn.BindHJCKUSMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局HJCKUS材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

无。

#### 范例

```python
# 将组号为2及3的单元的HJCKUS模型序号设置为1。
blkdyn.BindHJCKUSMat(1, 2, 3)
```

<!--HJS_blkdyn_SetMRMat-->

### SetMRMat方法

#### 说明

设置全局的橡胶MR模型材料参数。

#### 格式定义

blkdyn.SetMRMat(iNumber, afPara)

#### 参数

*iNumber*（`int`）：MR模型参数的序号，从1开始。

*afPara*（`list[float, float, float, float, float, float, float, float, float, float, float]`，长度固定为11）：包含11个参数，依次为：C10、C01、C11、C20、C02、C21、C12、C30、C03、D、*μ*。

#### 备注

（1）  当单元本构模型为"MR"时起作用（9参数MR模型）。

（2）  C10~C03为MR模型的9个基本参数（主要用于描述剪切，单位MPa），D为MR体积模量常数（单位：MPa）、*μ*为应变率影响系数（无单位）。

（3）  C10 + C01 = G，D = K / 2， G、K分别为材料的初始剪切模量及体积模量。

（4）  应变率对应力的增强效应可表述为：
$$
\sigma_n=\sigma_0[1+\mu\ln(\dot{\varepsilon}+1)]
$$

#### 范例

```python
MRMat = [0.01, 0.28, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.1]
blkdyn.SetMRMat(1, MRMat)
```

<!--HJS_blkdyn_BindMRMat-->

### BindMRMat方法

#### 说明

将全局MR材料库中特定的材料号与单元内存中MR模型的材料号进行关联。

#### 格式定义

blkdyn.BindMRMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局MR材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

#### 范例

```python
# 将组号为2及3的单元的MR材料序号设置为1。
blkdyn.BindMRMat(1, 2, 3)
```

<!--HJS_blkdyn_SetSJRockMat-->

### SetSJRockMat方法

#### 说明

设置随机节理模型（SMRM模型）的材料参数。

#### 格式定义

blkdyn.SetSJRockMat(aProp, iGrpLow, iGrpUp)

#### 参数

*aProp*（`list[[float, float, float, float, float, float], ...]`，二维列表，每行代表一个节理组的参数，行数即节理组总数（最多3行）；即使只有一组，也必须写成两层列表 `[[倾向, 倾角, 密度, 半径, c, φ]]`）：节理组参数列表，每行包含6个元素，依次为：倾向（单位：°）、倾角（单位：°）、节理密度（单位：Pa）、节理半径（单位：m）、结构面粘聚力（单位：Pa）及结构面内摩擦角（单位：°）。

*iGrpLow*（`int`）：施加范围的单元组号下限。

*iGrpUp*（`int`）：施加范围的单元组号上限。

#### 备注

（1）  当单元本构模型为"SJRock"时起作用。

（2）  执行该施加前，应该先通过blkdyn.SetMat系列函数设置基础参数；因为本次施加会复制基础材料参数至本随机节理模型。

（3）通过设置"If_SMRM_Plastic_Cal"确定是否开启塑性计算，通过设置"If_SMRM_Joint_Brittle"确定节理计算是否为脆性。

> 待确认：`aProp` 每行的分量个数（6个）及各分量含义来自原始文档；实测表明 Python 层不拒绝每行少于6个元素的调用（静默接受），引擎内部行为未知，请谨慎使用，建议以实际工程应用进一步核实。

#### 范例

```python
# 倾向, 倾角, 节理密度, 节理半径, 粘聚力, 摩擦角（3个节理组）
aProp = [
    [0, 20, 20, 0.5, 0, 25],
    [0, 20, 20, 0.5, 0, 25],
    [0, 20, 20, 0.5, 0, 25],
]
blkdyn.SetSJRockMat(aProp, 1, 10)
```



<!--HJS_blkdyn_SetSatRockMat-->

### SetSatRockMat方法

#### 说明

设置饱和岩体动力学模型材料参数。

#### 格式定义

blkdyn.SetSatRockMat(iNumber, afPara)

#### 参数

*iNumber*（`int`）：SatRock模型参数的序号，从1开始。

*afPara*（`list[float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float, float]`，长度固定为25）：包含25个参数，依次为：表观剪切模量（单位：Pa），计算实体压力相关参数Beta_s1（单位：Pa）、Beta_s2（单位：Pa）、Beta_s3（单位：Pa），计算水压力相关参数Beta_f1（单位：Pa）、Beta_f2（单位：Pa）、Beta_f3（单位：Pa），材料泊松比fPoisson，初始孔隙率fPorosity0，水初始体积分数fWaterFai0，比奥系数fBiot，用于计算孔隙率的体积变形耗散率与偏应变耗散率的比值fmd，用于计算当前体积分数的与初始体积分数有关的拟合系数faf、ftf，初始屈服面拟合系数faq、fbq、fcq，破坏面的拟合系数fap、fbp、fcp，应变硬化系数（控制应变硬化速度）fk，计算损伤因子相关的参数：系数n1(单位：1/s)、指数n2、临界损伤因子Dc、临界塑性应变CriPlaStrain。

#### 备注

（1）  当单元本构模型为"SatRock"时起作用，共包含25个输入参数。

（2）  Beta_s1为实体单元体积模量，Beta_f1为水体积模量。

#### 范例

```python
afPara = [None] * 25

afPara[0] = 3.13e9  # 表观剪切模量  (Pa)

# 计算实体压力相关参数
afPara[1] = 25.91e9  # Beta_s1  (Pa) ，为实体体模量
afPara[2] = 32.65e9  # Beta_s2  (Pa)
afPara[3] = 8.05e9  # Beta_s3  (Pa)

# 计算水压力相关参数
afPara[4] = 3.61e9  # Beta_f1  (Pa) ，为水体模量
afPara[5] = 7.80e9  # Beta_f2  (Pa)
afPara[6] = 7.83e9  # Beta_f3 (Pa)

# 材料泊松比，fPoisson
afPara[7] = 0.307

# 初始孔隙率，fPorosity0 文献中给出
afPara[8] = 0.0

# 水初始体积分数，fWaterFai0
afPara[9] = 0.34

# 比奥系数，fBiot
afPara[10] = 1.0

# 用于计算孔隙率，体积变形耗散率与偏应变耗散率的比值，0-1之间，取1，fmd
afPara[11] = 0.0

# 与初始体积分数有关的拟合系数，用于计算当前体积分数
afPara[12] = -0.20289    # faf
afPara[13] = 0.14657    # ftf

# 拟合初始屈服面的拟合系数
afPara[14] = 0.711e9    # faq
afPara[15] = 0.56e-9    # fbq
afPara[16] = 0.685e9    # fcq

# 拟合破坏面的拟合系数
afPara[17] = 1.92e9    # fap
afPara[18] = 0.335e-9    # fbp
afPara[19] = 1.89e9    # fcp

# 应变硬化系数（控制应变硬化速度）, fk
afPara[20] = 2300.0

# 计算损伤因子相关材料参数
afPara[21] = 784  # 系数，n1 (1/s)
afPara[22] = 0.07  # 指数，n2
afPara[23] = 0.56  # 临界损伤因子，Dc
afPara[24] = 0.005  # 临界塑性应变，CriPlaStrain
# 设定饱和岩体材料参数
blkdyn.SetSatRockMat(1, afPara)
```

<!--HJS_blkdyn_BindSatRockMat-->

### BindSatRockMat方法

#### 说明

将全局SatRock材料库中特定的材料号与单元内存中SatRock模型的材料号进行关联。

#### 格式定义

blkdyn.BindSatRockMat(iNumber, iGroupLow, iGroupUp)

#### 参数

*iNumber*（`int`）：全局SatRock材料序号，从1开始。

*iGroupLow*（`int`）：选择组号范围的下限。

*iGroupUp*（`int`）：选择组号范围的上限。

#### 备注

#### 范例

```python
# 将组号为2及3的单元的SatRock材料序号设置为1。
blkdyn.BindSatRockMat(1, 2, 3)
```

<!--HJS_blkdyn_SetElemJointMat-->

### SetElemJointMat方法

#### 说明

设置细观节理单元模型参数。

#### 格式定义

blkdyn.SetElemJointMat(iNumber, friction, cohesion, tension, fThickness, fLength, cx, cy, cz, nx, ny, nz)

#### 参数

*iNumber*（`int`）：细观节理参数的序号，从1开始。

*friction*（`float`）：内摩擦角（单位：$°$）。

*cohesion*（`float`）：粘聚力（单位：$Pa$）。

*tension*（`float`）：抗拉强度（单位：$Pa$）。

*fThickness*（`float`）：节理厚度（单位：$m$）。

*fLength*（`float`）：节理长度（单位：$m$）。

*cx*、*cy*、*cz*（`float`）：节理中心坐标（单位：$m$）。

*nx*、*ny*、*nz*（`float`）：节理面法向向量的三个分量。

#### 备注

2026-08-28 在 CDEM473 环境中按真实调用核验：该接口当前只确认这一种调用方式；文档旧写法中的 `fCentroid` / `fArrayNormal` 两个三元列表入参，以及带 `young` / `poisson` 的另一重载，实测都会与真实签名不一致。

二维计算中节理为线段，`(cx, cy, cz)` 表示线段中点坐标，*fLength*表示线段长度；三维计算中节理为圆面，`(cx, cy, cz)` 表示圆心坐标，*fLength*表示圆的直径。使用该接口前需要事先通过blkdyn.SetMat等接口设置单元参数，主要为密度、弹模和泊松比。

#### 范例

```python
# 设定序号为1的单元节理参数
blkdyn.SetElemJointMat(1, 20, 5e5, 5e5, 0.004, 10, 0.05, 0.1, 0.0, 1, 1, 0)
```
