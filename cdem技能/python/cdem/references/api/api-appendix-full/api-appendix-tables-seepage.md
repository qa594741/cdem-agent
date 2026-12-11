# API appendix 附表：渗流变量

本文件保存按模块拆分后的 appendix 附表。表格内容、编号和 anchor 保持原样；查询前可先看 `api-appendix-table-index.md`。

<!--HJS_append_table_6_poresp_Node-->

### 附表6 可供设置及获取的孔隙渗流节点变量

| **关键词**(msValueName) | **含义**                              | **是否可设置** | **关键词**(msValueName) | **含义**                                     | **是否可设置** |
| :---------------------: | ------------------------------------- | :------------: | :---------------------: | -------------------------------------------- | :------------: |
|        FDensity         | 流体密度（单位：kg/m<sup>3</sup>）    |       √        |         IfFixPP         | 是否固定流体压力                             |       √        |
|          Mass           | 流体质量（单位：kg）                  |       ×        |         FixedPP         | 固定流体压力值（单位：Pa）                   |       √        |
|          FBulk          | 流体体积模量（单位：Pa）              |       √        |          PoreP          | 孔隙压力（单位：Pa）                         |       √        |
|        Porosity         | 孔隙率                                |       √        |          FXVel          | X方向流体速度（单位：m/s）                   |       √        |
|        Porosity0        | 初始孔隙率                            |       ×        |          FYVel          | Y方向流体速度（单位：m/s）                   |       √        |
|           Sat           | 饱和度（由于可压性，返回值可能大于1） |       √        |          FZVel          | Z方向流体速度（单位：m/s）                   |       √        |
|         KCoeff1         | x方向渗透系数（单位：m2/(Pa·s)）      |       ×        |         FMagVel         | 流体合速度（单位：m/s）                      |       ×        |
|         KCoeff2         | y方向渗透系数（单位：m2/(Pa·s)）      |       ×        |       SatDurTime        | 节点饱和持续时间                             |       ×        |
|         KCoeff3         | z方向渗透系数（单位：m2/(Pa·s)）      |       ×        |          LGaa           | 煤的最大吸附瓦斯量（单位：m<sup>3</sup>/kg） |       √        |
|          BiotM          | 比奥模量（单位：Pa）                  |       √        |          LGbb           | 吸附常数（单位：Pa-1）                       |       √        |
|          BiotC          | 比奥系数                              |       √        |       LGSolidDens       | 煤的密度（单位：kg/m<sup>3</sup>）           |       √        |
|        Discharge        | 不平衡流量                            |       √        |      LGKlinFactor       | 瓦斯滑脱效应的描述（单位：Pa）               |       √        |
|        FluxBound        | 流量边界（单位：m/s）                 |       √        |       AdsorbDens        | 吸附瓦斯密度（单位：kg/m<sup>3</sup>）       |       ×        |
|       SourceBound       | 点源边界（单位：m<sup>3</sup>/s）     |       √        |       AdsorbMass        | 吸附瓦斯质量（单位：kg）                     |       ×        |

孔隙渗流的节点变量无ID分量。

该表中的变量可通过poresp.GetNodeValue(<>)、poresp.SetNodeValue(<>)等接口函数进行查询及设置。

> 注：当前 CDEM473 中 `poresp.GetNodeValue` 与 `poresp.SetNodeValue` 的函数签名为2个参数（无 iflag 分量参数），与文档中其他模块的3参数形式不同。

<!--HJS_append_table_7_fracsp_ElemNode-->

### 附表7 可供设置及获取的裂隙渗流单元、节点变量

<table>
    <tr>
        <th colspan="4"><center>节点信息</center></th>
        <th colspan="4"><center>单元信息</center></th>
    </tr>
    <tr>
        <th>关键词(msValueName)</th>
        <th>含义</th>
        <th>ID分量</th>
        <th>是否可设置</th>
        <th>关键词(msValueName)</th>
        <th>含义</th>
        <th>ID分量</th>
        <th>是否可设置</th>
    </tr>
    <tr>
        <td>TotalNeighborElem</td>
        <td>该节点对应的邻居单元总数（N）</td>
        <td>1</td>
        <td>×</td>
        <td>IfUsed</td>
        <td>单元是否被使用</td>
        <td>0-不使用（挖空）
1-使用</td>
        <td>√</td>
    </tr>
    <tr>
        <td>NeighborElemID</td>
        <td>邻居单元序号</td>
        <td>1-N</td>
        <td>×</td>
        <td>Group</td>
        <td>单元组号</td>
        <td>1</td>
        <td>√</td>
    </tr>
    <tr>
        <td>Coord</td>
        <td>坐标范围</td>
        <td>3，三个方向坐标</td>
        <td>×</td>
        <td>TotalVertex</td>
        <td>单元总节点数N</td>
        <td>1</td>
        <td>×</td>
    </tr>
    <tr>
        <td>FVelocity</td>
        <td>裂隙渗流速度标范围</td>
        <td>3，三个方向渗流速度</td>
        <td>×</td>
        <td>NodeID</td>
        <td>节点号序号</td>
        <td>1-N</td>
        <td>×</td>
    </tr>
    <tr>
        <td>NodeVolume</td>
        <td>节点体积</td>
        <td>1</td>
        <td>×</td>
        <td>FDensity</td>
        <td>流体密度</td>
        <td>1（单位：kg/m<sup>3</sup>）</td>
        <td>×</td>
    </tr>
     <tr>
        <td>Discharge</td>
        <td>节点不平衡流量</td>
        <td>1</td>
        <td>×</td>
        <td>FBulk</td>
        <td>流体体积模量</td>
        <td>1（单位：Pa）</td>
        <td>√</td>
    </tr>
    <tr>
        <td>FluxBound</td>
        <td>面流量边界</td>
        <td>1（单位：m/s）</td>
        <td>√</td>
        <td>DynaVisc</td>
        <td>动力粘度</td>
        <td>1（单位：Pa.s）</td>
        <td>√</td>
    </tr>
    <tr>
        <td>SourceBound</td>
        <td>点源流量边界</td>
        <td>1（单位：m<sup>3</sup>/s）</td>
        <td>√</td>
        <td>KCoeff</td>
        <td>当前渗透系数</td>
        <td>1（单位：m<sup>2</sup>/(Pa.s)）</td>
        <td>×</td>
    </tr>
    <tr>
        <td>IfFixPP</td>
        <td>是否固定流体压力</td>
        <td>1</td>
        <td>√</td>
        <td>KCoeffIni</td>
        <td>初始渗透系数</td>
        <td>1（单位：m<sup>2</sup>/(Pa.s)）</td>
        <td>√</td>
    </tr>
    <tr>
        <td>FixedPP</td>
        <td>固定流体压力值</td>
        <td>1（单位：Pa）</td>
        <td>√</td>
        <td>CWidth</td>
        <td>当前裂隙开度</td>
        <td>1（单位：m）</td>
        <td>×</td>
    </tr>
    <tr>
        <td>FracP</td>
        <td>裂隙压力</td>
        <td>1（单位：Pa）</td>
        <td>√</td>
        <td>CWidthIni</td>
        <td>初始裂隙开度</td>
        <td>1（单位：m）</td>
        <td>√</td>
    </tr>
    <tr>
        <td>Sat</td>
        <td>饱和度</td>
        <td>1</td>
        <td>√</td>
        <td>Strength</td>
        <td>裂隙上的剪切强度（宾汉流体）</td>
        <td>1（单位：Pa）</td>
        <td>√</td>
    </tr>
    <tr>
        <td>FDensity</td>
        <td>流体密度</td>
        <td>1（单位：kg/m<sup>3</sup>）</td>
        <td>×</td>
        <td>Centroid</td>
        <td>单元体心</td>
        <td>3，三个方向坐标</td>
        <td>×</td>
    </tr>
    <tr>
        <td>CharTime</td>
        <td>节点标记时间</td>
        <td>1（单位：s）</td>
        <td>√</td>
        <td>Volume</td>
        <td>单元体积</td>
        <td>1</td>
        <td>×</td>
    </tr>
    <tr>
        <td>JetPropID</td>
        <td>注入点流体性质ID</td>
        <td>1</td>
        <td>√</td>
        <td>FVelocity</td>
        <td>单元流速</td>
        <td>3，三个方向流速</td>
        <td>×</td>
    </tr>
    <tr>
        <td>UserDefNodeValue</td>
        <td>节点自定义变量</td>
        <td>6（用户自定义）</td>
        <td>√</td>
        <td>RelaElemID1</td>
        <td>裂隙一侧单元的ID</td>
        <td>1，若无返回-1</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>RelaElemID2</td>
        <td>裂隙另一侧单元ID</td>
        <td>1，若无返回-1</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>RelaElemFaceID1</td>
        <td>裂隙一侧单元面的ID（与RelaElemID1匹配）</td>
        <td>1，若无返回-1</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>RelaElemFaceID2</td>
        <td>裂隙另一侧单元面的ID（与RelaElemID2匹配）</td>
        <td>1，若无返回-1</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>IndiCrackID</td>
        <td>单元从属的独立裂隙ID号</td>
        <td>≥1</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>PipeSum</td>
        <td>与该单元相关的连接管道数量。连接管道用于非连接单元间透传流量。</td>
        <td>≥0</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>Face1NeiSum</td>
        <td>第1个面的邻居总数</td>
        <td>≥0</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>Face1NeiID</td>
        <td>第1个面的邻居ID</td>
        <td>≥1</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>Face2NeiSum</td>
        <td>第2个面的邻居总数</td>
        <td>≥0</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>Face2NeiID</td>
        <td>第2个面的邻居ID</td>
        <td>≥1</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>Face3NeiSum</td>
        <td>第3个面的邻居总数</td>
        <td>≥0</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>Face3NeiID</td>
        <td>第3个面的邻居ID</td>
        <td>≥1</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>Face4NeiSum</td>
        <td>第4个面的邻居总数</td>
        <td>≥0</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>Face4NeiID</td>
        <td>第4个面的邻居ID</td>
        <td>≥1</td>
        <td>×</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td>UserDefElemValue</td>
        <td>单元自定义变量</td>
        <td>6（用户自定义）</td>
        <td>√</td>
    </tr>
</table>
注：

（1） 本表中所有的裂隙渗流节点、单元变量均可获取，但仅有打"√"的变量才能设置。该表中的变量可通过fracsp.GetElemValue(<>)、fracsp.SetElemValue(<>)、fracsp.GetNodeValue(<>)、fracsp.SetNodeValue(<>)等接口函数进行查询及设置。

（2） 对于杆单元，Face1NeiSum~ Face2NeiSum、Face1NeiID~ Face2NeiID起作用；对于三角形单元Face1NeiSum~ Face3NeiSum、Face1NeiID~ Face3NeiID起作用；对于四边形单元，Face1NeiSum~ Face4NeiSum、Face1NeiID ~ Face4NeiID起作用。

（3）第一个面对应单元中的节点局部ID为1～2；第二个面对应单元中的节点局部ID为2～3；第三个面对应对应单元中的节点局部ID为3～4；第一个面对应对应单元中的节点局部ID为4～0；
