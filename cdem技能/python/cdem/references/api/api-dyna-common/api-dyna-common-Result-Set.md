<!--HJS_dyna_Result_Set-->

## 结果查看设置

结果查看中主要包括时程信息的监测（Monitor）、区域监测（RegionMonitor）、结果推送（PutStep）等多个功能函数，具体见表2.4。

<center>表2.4结果查看设置的相关函数</center>

| **序号** | **方法**                   | **说明**                                                     |
| -------- | -------------------------- | ------------------------------------------------------------ |
| 1        | Monitor                    | 监测典型测点的时程信息。                                     |
| 2        | RegionMonitor              | 对某一区域内的节点、弹簧、颗粒等信息进行监测。               |
| 3        | PutStep                    | 将当前时步的结果信息推送至Genvi平台上进行展示。              |
| 4        | PutGroup                   | 将Dyna核心求解模块中各类单元按照当前的组号推送至平台         |
| 5        | OutputMonitorData          | 将当前时步的监测信息输出至Result文件夹下的监测文件中。       |
| 6        | OutputModelResult          | 将当前时步的结果信息在Result文件夹下存储为其他软件可导入的格式。 |
| 7        | GetGroupId                 | 获取块体、颗粒、刚性面、裂隙单元等的组号ID数组。             |
| 8        | GetBoundingBox             | 获取块体、颗粒、刚性面、杆件、裂隙流单元、冲击波单元的最大、最小边界坐标。 |
| 9        | ExportResultContour        | 导出结果云图。                                               |
| 10       | ExportTecplotResult        | 导出Tecplot格式结果。                                        |
| 11       | GetBoundingBoxAPI          | 获取边界框（API版本）。                                      |
| 12       | GetDynaMonitorInfo         | 获取监测信息。                                               |
| 13       | GetDynaRegionMonitorInfo   | 获取区域监测信息。                                           |
| 14       | GetGroupNumArray           | 获取组号数组。                                               |
| 15       | GetTimeInfo                | 获取时间信息。                                               |

工程人员常用：Monitor

可能使用：OutputMonitorData、  RegionMonitor



<!--HJS_dyna_Monitor-->

### Monitor方法

#### 说明

监测某一测点或全局的时程信息。

#### 格式定义

包含两种函数类型。

dyna.Monitor(strType, strName, x, y, z)

监测某一点的信息。内置可使用的strType与strName见下方``参数``与``备注``。**只接受这 5 个参数（无块体 ID）**，多传一个参数报 `TypeError`。

dyna.Monitor(strType, strName)

监测全局信息。

#### 参数

**抽象定义：**

*strType*（`str`，取值 `"block"` / `"block1"` / `"spring"` / `"spring1"` / `"fracsp"` / `"bar"` / `"particle"` / `"rdface"` / `"skwave"` / `"gvalue"` 之一）：监测类型。

*strName*（`str`，可取值见下方各表）：监测内容，根据不同的strType，可设置的strName不同。可设置参数strName如下。"block"可设置的strName见下方``备注``的**表 2.4.1**，"block1"可设置strName见下方``备注``的**表 2.4.2**，"spring"可设置strName见下方``备注``的**表 2.4.3**，"spring"可设置strName见下方``备注``的**表 2.4.4**，"fracsp"可设置strName见下方``备注``的**表 2.4.5**，"bar"可设置strName见下方``备注``的**表 2.4.6**，"particle"可设置strName见下方``备注``的**表 2.4.7**，"rdface"可设置strName见下方``备注``的**表 2.4.8，表2.4.9， 表2.4.10**，"skwave"可设置strName见下方``备注``的**表 2.4.11**，"gvalue"可设置strName见下方``备注``的**表 2.4.12**，

*x*、*y*、*z*（`float`，可选，当 `strType` 为 `"gvalue"` 时不传）：监测点的三个分量（可以为坐标，可以为ID号，不同的监测类型及监测内容其意义有所不同）。

#### 备注

**块体模块（blkdyn）block模式下的dyna.Monitor使用说明：**

```python
dyna.Monitor("block", strName, x, y, z)
```

strName：见下表

x、y、z表示节点的坐标

**表2.4.1 block监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类别(strType)</th>
      <th>类别</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="16">block</td>
      <td rowspan="3">运动学</td>
      <td>xacc, yacc, zacc, magacc</td>
      <td>X/Y/Z向加速度、合加速度</td>
    </tr>
    <tr>
      <td>xvel, yvel, zvel, magvel</td>
      <td>X/Y/Z向速度、合速度</td>
    </tr>
    <tr>
      <td>xdis, ydis, zdis, magdis</td>
      <td>X/Y/Z向位移、合位移</td>
    </tr>
    <tr>
      <td rowspan="2">力学</td>
      <td>xforce, yforce, zforce, magforce</td>
      <td>内力（变形力/接触力/水压力/动态施加的节点力等）</td>
    </tr>
    <tr>
      <td>ext_xforce, ext_yforce, ext_zforce, ext_magforce</td>
      <td>外力（包括重力及静态节点力、面力等）</td>
    </tr>
    <tr>
      <td rowspan="3">应力</td>
      <td>sxx, syy, szz, sxy, syz, szx</td>
      <td>6个应力分量</td>
    </tr>
    <tr>
      <td>principal_stress_max, _mid, _min</td>
      <td>最大主应力、中间主应力、最小主应力</td>
    </tr>
    <tr>
      <td>average_normal_stress, average_shear_stress</td>
      <td>平均正应力及平均剪应力（Mises应力）</td>
    </tr>
    <tr>
      <td rowspan="3">应变</td>
      <td>soxx, soyy, sozz, soxy, soyz, sozx</td>
      <td>6个应变分量</td>
    </tr>
    <tr>
      <td>principal_strain_max, _mid, _min</td>
      <td>最大主应变、中间主应变、最小主应变</td>
    </tr>
    <tr>
      <td>bulk_plastic_strain, shear_plastic_strain</td>
      <td>塑性体应变、塑性剪应变</td>
    </tr>
    <tr>
      <td rowspan="2">渗流/流体</td>
      <td>fpp, satruation, porosity, fdensity, discharge</td>
      <td>流体压力、饱和度、孔隙率、密度、不平衡流量</td>
    </tr>
    <tr>
      <td>fxvel, fyvel, fzvel, magfvel</td>
      <td>x方向流速、y方向流速、z方向流速、合流速</td>
    </tr>
    <tr>
      <td>热传导</td>
      <td>temperature, heat_xvel, heat_yvel, heat_zvel, heat_magvel</td>
      <td>热传导计算中的温度、X方向热流速、Y方向热流速、Z方向热流速、热流速合量</td>
    </tr>
    <tr>
      <td rowspan="2">自定义</td>
      <td>UDM_P1、UDM_P2、UDM_P3、UDM_P4、UDM_P5、UDM_P6</td>
      <td>用户自定义的块体信息（插值后存储于节点）</td>
    </tr>
    <tr>
      <td>General_P1、General_P2、General_P3、General_P4、General_P5、General_P6</td>
      <td>内置单元变量，不同的模型具有不同的意义（插值后存储与节点）</td>
    </tr>
  </tbody>
</table>
**block监测类型范例：**

```python
# 监测块体在(10,10,0)出的x位移
dyna.Monitor("block", "xdis", 10, 10, 0)
```

**表2.4.2 block监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类别(strType)</th>
      <th>说明</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>block1</td>
      <td>监测内容与 "block" 完全相同。区别在于位置参数：x=块体全局ID，y=块体内局部节点序号，z=占位符。<br>主要用于接触面两侧坐标重合但分属不同块体的情形。</td>
    </tr>
  </tbody>
</table>



**spring（半弹簧）下的dyna.Monitor使用说明：****

半弹簧是 CDEM（连续-非连续单元法）中用于处理块体间接触的一种**局部接触力计算单元**。它并非连接两点的完整弹簧，而是**仅附着于母块体角点或边上的一侧**，通过与目标块体表面的侵入量计算接触力。

```python
dyna.Monitor("spring", strName, x, y, z)
```

strName：见下表

x、y、z表示半弹簧的坐标。

**表2.4.3 spring监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="7">spring</td>
      <td>sp_ndis, sp_s1dis, sp_s2dis</td>
      <td>接触面法向位移、切向位移1、切向位移2</td>
    </tr>
    <tr>
      <td>sp_nstress, sp_s1stress, sp_s2stress</td>
      <td>接触面法向应力，切向应力1，切向应力2</td>
    </tr>
    <tr>
      <td>sp_tensileD, sp_shearD</td>
      <td>接触面拉伸损伤因子及剪切损伤因子</td>
    </tr>
    <tr>
      <td>sp_broken</td>
      <td>接触面破坏标记 (0-未坏，1-已坏)</td>
    </tr>
    <tr>
      <td>sp_crack</td>
      <td>接触面断裂标记 (0-未断，1-已断)</td>
    </tr>
    <tr>
      <td>sp_BrokenTypeNow, _Init</td>
      <td>当前/初始破裂类型 (0-无,1-拉,2-剪,3-拉剪)</td>
    </tr>
    <tr>
      <td>sp_BrokenTypeInit, _Init</td>
      <td>当前/初始破裂类型 (0-无,1-拉,2-剪,3-拉剪)</td>
    </tr>
    <tr>
      <td>sp_UDM_P1、sp_UDM_P2、sp_UDM_P3、sp_UDM_P4、sp_UDM_P5、sp_UDM_P6</td>
      <td>用户自定义接触面变量</td>
    </tr>
  </tbody>
</table>
**spring监测类型范例：**

```python
# 监测在(10,10,0)处的接触面法向位移
dyna.Monitor("spring", "sp_ndis", 10, 10, 0)
```

**表2.4.4 spring1监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>说明</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>spring1</td>
      <td>监测内容与 "spring" 完全相同。区别在于位置参数：x=目标块体ID，y=块体局部面号，z=面内局部点号。</td>
    </tr>
  </tbody>
</table>



**裂隙渗流fracsp下的dyna.Monitor使用说明：**

CDEM中两个物体之间的接触作用使用弹簧表示，可以监测在接触面，破裂面等处的弹簧信息

```python
dyna.Monitor("fracsp", strName, x, y, z)
```

strName：见下表

x、y、z表示裂隙节点的坐标。

**表2.4.5 fracsp监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="4">fracsp</td>
      <td>sc_xvel, sc_yvel, sc_zvel, sc_magvel</td>
      <td>裂隙节点X/Y/Z向流速、合流速</td>
    </tr>
    <tr>
      <td>sc_pp</td>
      <td>裂隙压力</td>
    </tr>
    <tr>
      <td>sc_satruation, sc_discharge</td>
      <td>节点饱和度、节点不平衡流量</td>
    </tr>
    <tr>
      <td>sc_width</td>
      <td>节点裂隙开度</td>
    </tr>
  </tbody>
</table>
**fracsp监测类型范例：**

```python
# 监测在裂隙节点(10,10,0)处x方向的流速
dyna.Monitor("fracsp", "sc_xvel", 10, 10, 0)
```





**杆件对象bar下的dyna.Monitor使用说明：**

CDEM中两个物体之间的接触作用使用弹簧表示，可以监测在接触面，破裂面等处的弹簧信息

```python
dyna.Monitor("bar", strName, x, y, z)
```

strName：见下表

x、y、z表示杆件节点的坐标。

**表2.4.6 bar监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="10">bar</td>
      <td>a_xacc, a_yacc, a_zacc</td>
      <td>全局坐标系下加速度</td>
    </tr>
    <tr>
      <td>a_xvel, a_yvel, a_zvel</td>
      <td>全局坐标系下速度</td>
    </tr>
    <tr>
      <td>a_xdis, a_ydis, a_zdis</td>
      <td>全局坐标系下位移</td>
    </tr>
    <tr>
      <td>a_xforce, a_yforce, a_zforce</td>
      <td>全局坐标系下内力</td>
    </tr>
    <tr>
      <td>a_normal_force, a_shear_force1, a_shear_force2</td>
      <td>局部坐标系：法向力、切向力1、切向力2</td>
    </tr>
    <tr>
      <td>a_xrot, a_yrot, a_zrot</td>
      <td>全局坐标系下转角（Pile模式下有效）</td>
    </tr>
    <tr>
      <td>a_normal_moment, a_shear_moment1, a_shear_moment2</td>
      <td>局部坐标系：扭矩/弯矩（Pile模式下有效）</td>
    </tr>
  </tbody>
</table>
**bar监测类型范例：**

```python
# 监测在杆件节点(10,10,0)处x方向的加速度
dyna.Monitor("bar", "a_xacc", 10, 10, 0)
```





**颗粒模块（pdyna）particle下的dyna.Monitor使用说明：**

```python
dyna.Monitor("particle", strName, x, y, z)
```

strName：见下表

x、y、z表示颗粒体心坐标。

**表2.4.7 particle监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="10">particle</td>
      <td>pa_xacc, pa_yacc, pa_zacc, pa_magacc</td>
      <td>颗粒X/Y/Z方向的加速度分量及合量</td>
    </tr>
    <tr>
      <td>pa_xvel, pa_yvel, pa_zvel, pa_magvel</td>
      <td>颗粒X/Y/Z方向的速度分量及合量</td>
    </tr>
    <tr>
      <td>pa_xdis, pa_ydis, pa_zdis, pa_magdis</td>
      <td>颗粒X/Y/Z方向的位移分量及合量</td>
    </tr>
    <tr>
      <td>pa_xforce, pa_yforce, pa_zforce, pa_magforce</td>
      <td>颗粒X/Y/Z方向的受力分量及合量</td>
    </tr>
    <tr>
      <td>pa_xrodis, pa_yrodis, pa_zrodis</td>
      <td>颗粒X/Y/Z方向的转角分量</td>
    </tr>
    <tr>
      <td>pa_xmoment, pa_ymoment, pa_zmoment</td>
      <td>颗粒X/Y/Z方向的转矩分量</td>
    </tr>
    <tr>
      <td>pa_sxx, pa_syy, pa_szz, pa_sxy, pa_syz, pa_szx</td>
      <td>颗粒6个应力分量</td>
    </tr>
    <tr>
      <td>pa_bulk_strain, pa_shear_strain</td>
      <td>颗粒体积应变、剪切应变</td>
    </tr>
  </tbody>
</table>
**particle监测类型范例：**

```python
# 监测体心坐标位于点(10,10,0)处x方向的加速度分量
dyna.Monitor("particle", "pa_xacc", 10, 10, 0)
```





**刚性面模块（rdface）rdface下的dyna.Monitor使用说明：**

```python
dyna.Monitor("rdface", strName, x, y, z)
```

strName：见下表

x、y、z表示颗粒体心坐标。

**表2.4.8 rdface监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>监测方式</th>
      <th>类别</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="18">rdface</td>
      <td rowspan="18">方式1：x表示组号下限，y表示组号上限，z在局部坐标系下表示ID，z在全局坐标系下无意义，但必须有一个z的占位符，必须写一个数值</td>
      <td rowspan="6">块体接触力/力矩<br>(全局坐标系)</td>
      <td>rg_bxForce, rg_byForce, rg_bzForce</td>
      <td>刚性面与块体接触的 X/Y/Z 方向全局接触力</td>
    </tr>
    <tr>
      <td>rg_bmagForce</td>
      <td>刚性面与块体接触的全局接触合力</td>
    </tr>
    <tr>
      <td>rg_bxMoment, rg_byMoment, rg_bzMoment</td>
      <td>刚性面与块体接触的 X/Y/Z 方向全局力矩</td>
    </tr>
    <tr>
      <td>rg_bxLocalForce, rg_byLocalForce</td>
      <td>局部坐标系下切向力 (rg_bzLocalForce 为法向力)</td>
    </tr>
    <tr>
      <td>rg_bzLocalForce</td>
      <td>局部坐标系下法向力</td>
    </tr>
    <tr>
      <td>rg_bxLocalMoment, rg_byLocalMoment, rg_bzLocalMoment</td>
      <td>局部坐标系下力矩</td>
    </tr>
    <tr>
      <td rowspan="6">颗粒接触力/力矩<br>(全局坐标系)</td>
      <td>rg_pxForce, rg_pyForce, rg_pzForce</td>
      <td>刚性面与颗粒接触的 X/Y/Z 方向全局接触力</td>
    </tr>
    <tr>
      <td>rg_pmagForce</td>
      <td>刚性面与颗粒接触的全局接触合力</td>
    </tr>
    <tr>
      <td>rg_pxMoment, rg_pyMoment, rg_pzMoment</td>
      <td>刚性面与颗粒接触的 X/Y/Z 方向全局力矩</td>
    </tr>
    <tr>
    >
      <td>局部坐标系下切向力 (rg_pzLocalForce 为法向力)</td>
    </tr>
    <tr>
      <td>rg_pzLocalForce</td>
      <td>局部坐标系下法向力</td>
    </tr>
    <tr>
      <td>rg_pxLocalMoment, rg_pyLocalMoment, rg_pzLocalMoment</td>
      <td>局部坐标系下力矩</td>
    </tr>
    <tr>
      <td rowspan="3">位移<br>(全局坐标系)</td>
      <td>rg_xDis, rg_yDis, rg_zDis</td>
      <td>刚性面 X/Y/Z 方向全局平均位移</td>
    </tr>
    <tr>
      <td>rg_magDis</td>
      <td>刚性面全局合位移</td>
    </tr>
    <tr>
      <td>rg_xLocalDis, rg_yLocalDis, rg_zLocalDis</td>
      <td>刚性面局部坐标系下平均位移分量</td>
    </tr>
    <tr>
      <td rowspan="3">速度<br>(全局坐标系)</td>
      <td>rg_xVel, rg_yVel, rg_zVel</td>
      <td>刚性面 X/Y/Z 方向全局平均速度</td>
    </tr>
    <tr>
      <td>rg_magVel</td>
      <td>刚性面全局合速度</td>
    </tr>
    <tr>
      <td>rg_xLocalVel, rg_yLocalVel, rg_zLocalVel</td>
      <td>刚性面局部坐标系下平均速度分量</td>
    </tr>
  </tbody
</table>


**表2.4.9 rdface监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>监测方式</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="8">rdface</td>
      <td rowspan="8">方式2：监测刚（柔）性面某个节点的信息，此时的监测坐标x、y、z起作用，软件自动搜索离输入坐标点最近的节点，作为监测点。</td>
      <td>rg_NodeVelX, rg_NodeVelY, rg_NodeVelZ</td>
      <td>节点的 X/Y/Z 方向速度分量</td>
    </tr>
    <tr>
      <td>rg_NodeVelMag</td>
      <td>节点的合速度</td>
    </tr>
    <tr>
      <td>rg_NodeDisX, rg_NodeDisY, rg_NodeDisZ</td>
      <td>节点的 X/Y/Z 方向位移分量</td>
    </tr>
    <tr>
      <td>rg_NodeDisMag</td>
      <td>节点的合位移</td>
    </tr>
  </tbody>
</table>



**表2.4.10 rdface监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>监测方式</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="10">rdface</td>
      <td rowspan="10">方式3：监测刚性面片组成的part（刚体），此时，监测坐标x表示part的id号（从1开始），监测坐标y及z无意义，但必须写。</td>
      <td>rg_PartAccX, rg_PartAccY, rg_PartAccZ</td>
      <td>Part 的 X/Y/Z 方向加速度分量</td>
    </tr>
    <tr>
      <td>rg_PartAccMag</td>
      <td>Part 的合加速度</td>
    </tr>
    <tr>
      <td>rg_PartVelX, rg_PartVelY, rg_PartVelZ</td>
      <td>Part 的 X/Y/Z 方向速度分量</td>
    </tr>
    <tr>
      <td>rg_PartVelMag</td>
      <td>Part 的合速度</td>
    </tr>
    <tr>
      <td>rg_PartDisX, rg_PartDisY, rg_PartDisZ</td>
      <td>Part 的 X/Y/Z 方向位移分量</td>
    </tr>
    <tr>
      <td>rg_PartDisMag</td>
      <td>Part 的合位移</td>
    </tr>
    <tr>
      <td>rg_PartRotaAccX, rg_PartRotaAccY, rg_PartRotaAccZ</td>
      <td>Part 的 X/Y/Z 方向转动加速度分量</td>
    </tr>
    <tr>
      <td>rg_PartRotaAccMag</td>
      <td>Part 的转动加速度合量</td>
    </tr>
    <tr>
      <td>rg_PartRotaVelX, rg_PartRotaVelY, rg_PartRotaVelZ</td>
      <td>Part 的 X/Y/Z 方向转动速度分量</td>
    </tr>
    <tr>
      <td>rg_PartRotaVelMag</td>
      <td>Part 的转动速度合量</td>
    </tr>
  </tbody>
</table>



**rdface监测类型范例：**

```python
#监测组号1到组号10的刚性面上与块体接触的全局坐标系下X方向的平均接触力
dyna.Monitor("rdface"," rg_bxForce ", 1, 10 ,1)
```









**冲击波模块（skwave）skwave下的dyna.Monitor使用说明：**

```python
dyna.Monitor("skwave", strName, x, y, z)
```

strName：见下表

x、y、z表示节点的坐标。

**表2.4.11 skwave监测类型下的可用strName**

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="8">skwave</td>
      <td>sw_pp</td>
      <td>流体压力</td>
    </tr>
    <tr>
      <td>sw_dens</td>
      <td>流体密度</td>
    </tr>
    <tr>
      <td>sw_xvel, sw_yvel, sw_zvel, sw_magvel</td>
      <td>X/Y/Z向流速、合流速</td>
    </tr>
    <tr>
      <td>sw_e</td>
      <td>能量密度</td>
    </tr>
    <tr>
      <td>sw_temp</td>
      <td>温度（单位：开尔文）</td>
    </tr>
    <tr>
      <td>sw_gastype</td>
      <td>气体类型（1:未燃, 0:惰性/已燃, -1:固体）</td>
    </tr>
    <tr>
      <td>sw_gama</td>
      <td>绝热指数</td>
    </tr>
    <tr>
      <td>sw_solid</td>
      <td>固体标记</td>
    </tr>
  </tbody>
</table>
**skwave监测类型范例：**

```python
#监测与（1,2,3）点最近的节点的冲击波压力
dyna.Monitor("skwave"," sw_pp ", 1, 2 ,3)
```





**获取全局参数值gvalue下的dyna.Monitor使用说明：**

```python
dyna.Monitor("gvalue", strName)
```

strName：见下表（全局量，不需要坐标）

**表2.4.12 gvalue监测类型下的可用strName**

> 注意：gvalue 是全局监测，调用写 `dyna.Monitor("gvalue", strName)`，**不传坐标**；这些 `gv_*` 名字只用于 Monitor，不是 `dyna.Set` 的全局变量，用全局变量表查不到。

<table>
  <thead>
    <tr>
      <th>监测类型(strType)</th>
      <th>类别</th>
      <th>监测量名称(strName)</th>
      <th>物理意义</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="18">gvalue</td>
      <td rowspan="4">不平衡率</td>
      <td>gv_solid_unbal</td>
      <td>固体计算不平衡率</td>
    </tr>
    <tr>
      <td>gv_fluid_unbal</td>
      <td>流体计算不平衡率</td>
    </tr>
    <tr>
      <td>gv_anchor_unbal</td>
      <td>杆件计算不平衡率</td>
    </tr>
    <tr>
      <td>gv_ball_unbal</td>
      <td>颗粒计算不平衡率</td>
    </tr>
    <tr>
      <td rowspan="6">接触面损伤</td>
      <td>gv_spring_broken_ratio</td>
      <td>弹簧总破坏度</td>
    </tr>
    <tr>
      <td>gv_spring_crack_ratio</td>
      <td>弹簧总破裂度（强度归零）</td>
    </tr>
    <tr>
      <td>gv_spring_strong_damage_ratio</td>
      <td>强损伤区占比 (D≥0.9)</td>
    </tr>
    <tr>
      <td>gv_spring_weak_damage_ratio</td>
      <td>弱损伤区占比 (D≥0.1)</td>
    </tr>
    <tr>
      <td>gv_spring_equiv_crack_ratio</td>
      <td>等效破裂率（面积加权）</td>
    </tr>
    <tr>
      <td>gv_sbr_now</td>
      <td>当前破坏状态的弹簧占比</td>
    </tr>
    <tr>
      <td rowspan="6">块体损伤</td>
      <td>gv_block_broken_ratio</td>
      <td>块体总破坏度</td>
    </tr>
    <tr>
      <td>gv_block_crack_ratio</td>
      <td>块体总破裂度</td>
    </tr>
    <tr>
      <td>gv_block_strong_damage_ratio</td>
      <td>强损伤区体积占比 (D≥0.9)</td>
    </tr>
    <tr>
      <td>gv_block_weak_damage_ratio</td>
      <td>弱损伤区体积占比 (D≥0.1)</td>
    </tr>
    <tr>
      <td>gv_block_equiv_crack_ratio</td>
      <td>等效破裂率（体积加权）</td>
    </tr>
    <tr>
      <td>gv_bbr_now, gv_block_equiv_frac_volume</td>
      <td>当前破坏块体占比、等效破裂体积</td>
    </tr>
    <tr>
      <td rowspan="2">流体/裂隙流</td>
      <td>gv_fluid_total_mass, gv_fluid_saturation_volume</td>
      <td>流体总质量、饱和单元总体积</td>
    </tr>
    <tr>
      <td>gv_fracsp_total_mass, gv_fracsp_eff_rad</td>
      <td>裂隙流总质量、等效半径</td>
    </tr>
  </tbody>
</table>



**gvalue监测类型范例：**

```python
#监测系统的断裂度
dyna.Monitor("gvalue","gv_spring_crack_ratio")
```









#### 范例

```python
#监测与（1,1,1）点最近的节点的x方向的位移
dyna.Monitor("block","xdis",1.0,1.0,1.0)
#监测组号1到组号10的刚性面上与块体接触的全局坐标系下X方向的平均接触力
dyna.Monitor("rdface"," rg_bxForce ", 1, 10 ,1)
#监测系统的断裂度
dyna.Monitor("gvalue ","gv_spring_crack_ratio")
#监测与（1,2,3）点最近的节点的冲击波压力
dyna.Monitor("skwave"," sw_pp ", 1, 2 ,3)
```

<!--HJS_dyna_RegionMonitor-->

### RegionMonitor方法

#### 说明

监测某一区域内的节点、弹簧或颗粒的信息。

#### 格式定义

dyna.RegionMonitor(strType, strName, nCoordType, nValueType, nRegionType, afRegionValue)

#### 参数

*strType*（`str`，取值 `"block"` / `"spring"` / `"particle"` / `"bar"` / `"fracsp"` / `"skwave"` 之一）：监测类型。

*strName*（`str`）：监测内容。

*nCoordType*（`int`，取值 `1` 或 `2`）：坐标类型，为`1`表示初始坐标，为`2`表示当前坐标。

*nValueType*（`int`，取值 `1` / `2` / `3`）：监测值的类型，为`1`表示区域内所有元素加权平均值，为`2`表示区域内所有元素累加值，为`3`表示区域内各个元素的监测值。

*nRegionType*（`int`，取值 `1` / `2` / `3`）：范围的类型，为`1`表示group范围，为`2`表示sphere范围，为`3`表示box范围。

> 待确认：此前文档把 `nRegionType=1`/`nRegionType=3` 的含义写反了（原文写1是box、3是group）。2026-08-28 实测：CDEM473 底层对 `nRegionType=1` 只接受长度为2的数组（stdout原文：`Error! For region type 1, afRegion should have 2 elements.`），对 `nRegionType=3` 只接受长度为6的数组（stdout原文：`Error! For region type 3, afRegion should have 6 elements.`），且按下方修正后的写法调用均返回 `0`（成功）。现已按实测结果更正为：`1`=group、`2`=sphere、`3`=box。

*afRegionValue*（`list[float, ...]`，长度随 `nRegionType` 变化）：控制范围的值。当 `nRegionType=1`（group）时包含2个元素 `[grp1, grp2]`；当 `nRegionType=2`（sphere）时包含4个元素 `[radius, originX, originY, originZ]`；当 `nRegionType=3`（box）时包含6个元素 `[xLow, xUp, yLow, yUp, zLow, zUp]`。

#### 备注

（1）"block"、"spring"、"particle" 、"bar" 、"fracsp"、"skwave"的监测内容*strName*，与dyna.Monitor()的描述一致，此处不再赘述。

（2）  *nCoordType*为1时（初始坐标），区域内用于统计的点是保持一致的，计算过程中始终跟踪这些点的变化，无论这些点在计算过程中是否超出了区域（可以认为是某一物质点组的变化，拉格朗日量的变化）；如果为2（当前坐标），区域内用于统计的点是变化的，计算过程中会有不同的点进入区域，也会有点跑出区域（可以认为是监测某一视窗中的变量变化，欧拉量的变化）。

（3）  如果控制范围类型为1（group）时，如果监测类型为"block"、"particle" 、"bar" 、"fracsp"或"skwave"，则grp1及grp2分别表示组号下限及组号上限。如果检测类型为spring，则grp1及grp2分别表示弹簧两侧的组号；如果两个组号均大于0（有效组号），则当接触面两侧的组号分别为grp1及grp2时被选中。如果grp1及grp2均为0，表示接触对两侧块体相同组号时被选中，如果grp1及grp2均为-1，表示接触对两侧块体不同组号时被选中。如果一侧组号大于0（有效组号），另一侧为0，表示对该组号对应单元自由面部分的接触被选中；如果一侧组号大于0（有效组号），另一侧为-1，表示对相应单元的非自由面接触被选中。

（4）*nValueType*为3时，监测文件每一行的输出信息分别是监测元素的ID、3个方向的坐标值以及监测信息。

#### 范例

```python
#监测组号为1的颗粒的X方向的正应力平均值
dyna.RegionMonitor("particle","pa_sxx", 1, 1, 1, [1, 1])
#若弹簧两侧的单元组号分别为1及2，则监测这类弹簧正应力的平均值
dyna.RegionMonitor("spring","sp_nstress", 1, 1, 1, [1,2])
#监测半径2m，原点(2.5,2.6,2.7)所圈定的球形区域内单元x方向位移的平均值
dyna.RegionMonitor("block","xdis", 1, 1, 2, [2.0, 2.5, 2.6, 2.7])
#监测X[-1e5, 1e5], Y[9.99, 11], Z[-1e5, 1e5] 区域内单元y方向位移的平均值
dyna.RegionMonitor("block","ydis", 1, 1, 3, [-1e5, 1e5, 9.99, 11, -1e5, 1e5])
#监测X[-1e5, 1e5], Y[9.99, 11], Z[-1e5, 1e5] 区域内冲击波压力的平均值
dyna.RegionMonitor("skwave","sw_pp", 1, 1, 3, [-1e5, 1e5, 9.99, 11, -1e5, 1e5])
```

<!--HJS_dyna_PutStep-->

### PutStep方法

#### 说明

将块体模块或颗粒模块环境中当前时步的计算结果推送至Genvi平台上进行展示。

#### 格式定义

包含两种格式：

dyna.PutStep()

dyna.PutStep(iStage, iStep, fTime)

#### 参数

*iStage*（`int`，可选）：计算阶段号。

*iStep*（`int`，可选）：计算时步号。

*fTime*（`float`，可选）：当前时步。

#### 备注

（1）如果不输入任何参数，则iStage为0，iStep及fTime为块体模块环境中的全局时步及全局时间。

（2）通过dyna.Solve(<>)、dyna.DynaCycle(<>)及dyna.SuperCal(<>)等内置函数进行求解时，每隔设定的时步（通过idyan.Set(<>)设置"Output_Interval"实现）、或每个求解过程结束，将自动推送结果值Genvi中进行展示。如果用户自定义了求解器及求解过程，需要适时调用本接口进行结果的推送。

#### 范例

```python
dyna.PutStep()
dyna.PutStep(0, 1000, 1e-3)
```

<!--HJS_dyna_PutGroup-->

### PutGroup方法

#### 说明

将Dyna Suite环境中当前时步的单元组号推送至Genvi平台上进行展示。

#### 格式定义

dyna.PutGroup(strType="all")

#### 参数

*strType*（`str`，可选，默认为`"all"`，取值 `"all"` / `"block"` / `"particle"` / `"rdface"` / `"bar"` / `"fracsp"` / `"skwave"` / `"link"` 之一）：要推送的单元类型。

#### 备注

（1）如果不输入任何参数，则认为所有单元均推送一遍，"all\"。

#### 范例

```python
dyna.PutGroup()
dyna.PutGroup("block")
```

<!--HJS_dyna_OutputMonitorData-->

### OutputMonitorData方法

#### 说明

用户开发自己的求解器时，调用该函数可将块体模块或颗粒模块Result文件夹下的"监测信息.dat"文件夹中。

#### 格式定义

dyna.OutputMonitorData()

#### 参数

#### 备注

在每个迭代步调用该函数，每隔设定的监测时步（通过dyna.Set("Monitor_Iter")设定）输出监测信息。

#### 范例

```python
dyna.OutputMonitorData()
```

<!--HJS_dyna_OutputModelResult-->

### OutputModelResult方法

#### 说明

将当前时步内存中的模型结果数据在Result文件夹下存储为其他软件可以读入的文件，同时输出块体、颗粒等模块对应的Save文件。通过dyna.Set(<>)函数设置是否输出相应的文件格式，可输出的格式包括MSR、GiD、Patran、Flac3D、GiD、Ba，以及被块体或颗粒模块调用的Save文件，具体参见表1.2。

#### 格式定义

dyna.OutputModelResult()

#### 参数

#### 备注

该接口函数可用在用户自定义的核心求解流程中，每隔设定时步输出文件；也可以在后处理中，通过dyna.Restore(<>)恢复某一时步结果文件，然后调用该接口导出对应格式文件。

#### 范例

```python
dyna.Set("Tecplot_Out 1")
dyna.OutputModelResult()
```

<!--HJS_dyna_GetGroupId-->

### GetGroupId方法

#### 说明

获取某类单元的组号列表。

#### 格式定义

dyna.GetGroupId(sElemType)

#### 参数

*sElemType*（`str`，取值 `"block"` / `"particle"` / `"bar"` / `"rdface"` / `"fracsp"` 之一）：单元类型。

#### 备注

返回值为组号列表。

#### 范例

```python
aGrpId = dyna.GetGroupId("block")
print(aGrpId)
```



<!--HJS_dyna_GetBoundingBox-->

### GetBoundingBox方法

#### 说明

获取某一类或某几类单元的最小、最大坐标（Bounding Box）。

#### 格式定义

dyna.GetBoundingBox()

#### 参数

无参数。

#### 备注

（1）返回值为边界坐标列表，共6个元素，分别为X坐标下限、X坐标上限、Y坐标下限、Y坐标上限、Z坐标下限、Z坐标上限。

#### 范例

```python
afBoundBox = dyna.GetBoundingBox()
XCoordMin = afBoundBox[0]
XCoordMax = afBoundBox[1]
YCoordMin = afBoundBox[2]
YCoordMax = afBoundBox[3]
ZCoordMin = afBoundBox[4]
ZCoordMax = afBoundBox[5]
```

<!--HJS_dyna_ExportResultContour-->

### ExportResultContour方法

#### 说明

导出结果云图数据。

#### 格式定义

dyna.ExportResultContour()

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_ExportTecplotResult-->

### ExportTecplotResult方法

#### 说明

导出Tecplot格式的结果数据。

#### 格式定义

dyna.ExportTecplotResult(strFilePath)

#### 参数

*strFilePath*（`str`）：导出的 Tecplot 结果文件路径。

#### 备注

> 待确认：文件格式细节与最小可行范例尚未核实；目前仅已通过 pybind11 签名确认参数个数。

<!--HJS_dyna_GetBoundingBoxAPI-->

### GetBoundingBoxAPI方法

#### 说明

获取边界框（API版本）。

#### 格式定义

包含两种函数形式。

dyna.GetBoundingBoxAPI(strType="all", nGroupLow=-10000000, nGroupUp=10000000)

dyna.GetBoundingBoxAPI(strType, nGroup)

#### 参数

*strType*（`str`，可选，默认为`"all"`，取值 `"all"` / `"block"` / `"particle"` / `"bar"` / `"rdface"` / `"fracsp"` / `"skwave"` 之一）：单元类型。

*nGroupLow*、*nGroupUp*（均为`int`，可选）：组号下限及上限。

*nGroup*（`int`）：单个组号。

#### 备注

> 待确认：两种重载的实际生效范围与返回结果虽已由 pybind11 签名确认，但尚未完成最小模型实测。

<!--HJS_dyna_GetDynaMonitorInfo-->

### GetDynaMonitorInfo方法

#### 说明

获取监测信息。

#### 格式定义

dyna.GetDynaMonitorInfo()

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetDynaRegionMonitorInfo-->

### GetDynaRegionMonitorInfo方法

#### 说明

获取区域监测信息。

#### 格式定义

dyna.GetDynaRegionMonitorInfo()

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。

<!--HJS_dyna_GetGroupNumArray-->

### GetGroupNumArray方法

#### 说明

获取组号数组。

#### 格式定义

dyna.GetGroupNumArray(strElemType)

#### 参数

*strElemType*（`str`）：单元类型。

#### 备注

> 待确认：`strElemType` 的可取值范围尚未完成实测；目前仅已通过 pybind11 签名确认该参数必填。

<!--HJS_dyna_GetTimeInfo-->

### GetTimeInfo方法

#### 说明

获取时间信息。

#### 格式定义

dyna.GetTimeInfo()

#### 参数

> 待定：参数签名与使用场景尚未核实，暂不写调用示例。
