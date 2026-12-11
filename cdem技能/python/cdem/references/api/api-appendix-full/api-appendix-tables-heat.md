# API appendix 附表：热传导变量

本文件保存按模块拆分后的 appendix 附表。表格内容、编号和 anchor 保持原样；查询前可先看 `api-appendix-table-index.md`。

<!--HJS_append_table_8_heat_Node-->

### 附表8 可供设置及获取的热传导节点变量

| **序号** | **关键词(msValueName)** | **含义**                                             | **是否可设置** |
| :------: | :---------------------: | ---------------------------------------------------- | :------------: |
|    1     |          Temp           | 当前温度（单位：℃）                                  |       √        |
|    2     |          Temp0          | 初始温度（单位：℃）                                  |       √        |
|    3     |        IfFixTemp        | 是否固定初始温度（0-不固定初始温度；1-固定初始温度） |       √        |
|    4     |       HeatTransC        | 热传导系数（单位：W/m/℃）                            |       √        |
|    5     |        SpeciHeat        | 比热容（单位：J/kg/℃）                               |       √        |
|    6     |        BulkExpC         | 体膨胀系数（单位：1/℃）                              |       √        |
|    7     |         Density         | 固体的密度（单位：kg/m<sup>3</sup>）                 |       √        |
|    8     |          HXVel          | X方向热流速（单位：W/m<sup>2</sup>）                 |       √        |
|    9     |          HYVel          | Y方向热流速（单位：W/m<sup>2</sup>）                 |       √        |
|    10    |          HZVel          | Z方向热流速（单位：W/m<sup>2</sup>）                 |       √        |
|    11    |         HMagVel         | 热流速合量（单位：W/m<sup>2</sup>）                  |       ×        |
|    12    |        FluxBound        | 边界流量（单位：W/m<sup>2</sup>）                    |       √        |
|    13    |       SourceBound       | 点源边界（单位：W/m<sup>3</sup>）                    |       √        |
|    14    |        Discharge        | 不平衡热流量（单位：W）                              |       √        |

注：本表中所有的热传导节点变量均可获取，但仅有打"√"的变量才能设置。

热传导的节点变量无ID分量。

该表中的变量可通过heatcd.GetNodeValue(<>)、heatcd.SetNodeValue(<>)等接口函数进行查询及设置。

> 注：当前 CDEM473 中 `heatcd.GetNodeValue` 与 `heatcd.SetNodeValue` 的函数签名为2个参数（无 iflag 分量参数），与文档中其他模块的3参数形式不同。
