<!--HJS_append_table_1_overview-->

### 附表1 可供设置及获取的全局变量

附表1.1-附表1.10的表格中的所有变量均可通过dyna.Set(<>)进行设置，并通过dyna.GetValue(<>)进行获取。附表1.11中的变量仅能通过dyna.GetValue(<>)进行获取。

工程人员常用：Gravity、UnBalance_Ratio、Large_Displace、If_Virtural_Mass、Virtural_Step、Time_Step

可能使用：Auto_Cal_TimeStep、Time_Now、Iter_Now、TimeStep_AutoCorrectRatio

<!--HJS_append_table_1_1_ComputeProcess-->

#### 附1.1 计算过程类

<table>
    <tr>
        <th>变量名</th>
        <th>参数序号</th>
        <th>参数类型</th>
        <th>取值限定</th>
        <th>作用说明</th>
        <th>默认值</th>
    </tr >
    <tr >
        <td>Gravity</td>
        <td>1</td>
        <td>F</td>
        <td rowspan="3">不限</td>
        <td rowspan="3">设置全局坐标系下三个方向的重力加速度值，当通过命令blkdyn.SetMat(<>)、pdyna.SetMat(<>)设置材料参数，或通过命令blkdyn.ApplyGravity(<>)、pdyna.ApplyGravity(<>)设置重力时，自动根据重力加速度值计算3个方向的重力分量。</td>
        <td>0</td>
    </tr>
    <tr>
        <td></td>
        <td>2</td>
        <td>F</td>
        <td>-9.8</td>
    </tr>
    <tr>
        <td></td>
        <td>3</td>
        <td>F</td>
        <td>0</td>
    </tr>
    <tr>
        <td>UnBalance_Ratio</td>
        <td>1</td>
        <td>F</td>
        <td>≥0.0</td>
        <td>系统达到稳定时的不平衡率，dyna.Solve()求解时，自动退出求解的条件。</td>
        <td>1e-5</td>
    </tr>
    <tr>
        <td>Large_Displace</td>
        <td>1</td>
        <td>I</td>
        <td>0、1</td>
        <td>是否开启大变形计算，0-不开启，1-开启。</td>
        <td>0</td>
    </tr>
    <tr>
        <td>If_Virtural_Mass</td>
        <td>1</td>
        <td>I</td>
        <td>0、1</td>
        <td>是否开启虚质量计算（适用于静态或准静态问题），0-不开启，1-开启。</td>
        <td>1</td>
    </tr>
    <tr>
        <td>Virtural_Step</td>
        <td>1</td>
        <td>F</td>
        <td>0.0-1.0</td>
        <td>虚质量时步。</td>
        <td>0.5</td>
    </tr>
     <tr>
        <td>Iter_Now</td>
        <td>1</td>
        <td>I</td>
        <td>≥0</td>
        <td>迭代步数</td>
        <td>0</td>
    </tr>
    <tr>
        <td>Exit_Iter</td>
        <td>1</td>
        <td>I</td>
        <td>≥0</td>
        <td>采用dyna.Solve()进行求解时，当达到此时步时，自动退出求解。</td>
        <td>200000000</td>
    </tr>
    <tr>
        <td>Time_Step</td>
        <td>1</td>
        <td>F</td>
        <td>≥0.0</td>
        <td>块体计算、颗粒计算、冲击波计算、渗流计算、热传导计算、杆件计算等的计算时步。</td>
        <td>1e-4</td>
    </tr>
    <tr>
        <td>Time_Now</td>
        <td>1</td>
        <td>F</td>
        <td>≥0.0</td>
        <td>当前的时间。</td>
        <td>0.0</td>
    </tr>
    <tr>
        <td>Auto_Cal_TimeStep</td>
        <td>1</td>
        <td>I</td>
        <td>0、1</td>
        <td>是否每次计算（Solve、DynaCycle）前自动调整计算时步，0-不调整，1-调整。</td>
        <td>0</td>
    </tr>
     <tr>
        <td>TimeStep_AutoCorrectRatio</td>
        <td>1</td>
        <td>F</td>
        <td>>0.0</td>
        <td>时步比例因子。当Auto_Cal_TimeStep为真时，该参数起作用；Auto_Cal_TimeStep计算的时步乘以本比例因子，获得最终的计算时步。</td>
        <td>1.0</td>
    </tr>
     <tr>
        <td>Stop_Cal</td>
        <td>1</td>
        <td>I</td>
        <td>0、1</td>
        <td>是否停止核心计算，0-不停止，1-停止。该指标适用于C++二次开发时在用户自定义核心迭代步中让核心求解按照用户设定的指标自动停止。</td>
        <td>0</td>
    </tr>
</table>
