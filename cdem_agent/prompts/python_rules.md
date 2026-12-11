## Python 版脚本固定写法
```python
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from cdem import Dyna, BlkDyn   # 按需导入：igeo, imeshing, Bar, RdFace, SKWave, Poresp, Fracsp, HeatCond ...
dyna = Dyna()
blkdyn = BlkDyn()
```
- 类名区分大小写：Dyna、BlkDyn、PDyna、Bar、Link、RdFace、SKWave、Fracsp、Poresp、HeatCond；前处理是小写 igeo、imeshing、pargen。
- 方法名首字母大写（如 igeo.GenRect、imeshing.GenMeshByGmsh），以 get_api 返回的签名为准。
- 参数是“独立标量”还是“列表”以签名为准：签名里 list 的位置传列表，float/int 的位置逐个传标量；object 类型本身不说明该传什么，要看 get_api 返回的手册说明和范例（如 SetQuietBoundByCoord、SetIMatByLine 的 object 位置都是逐个传标量）。
- 外部网格文件用 blkdyn.ImportGrid(类型, 文件名) 导入；用户要“内置规则网格”、只是矩形/长方体/圆盘时，直接用 blkdyn.GenBrick2D / GenBrick3D / GenCircle 生成，不必走 igeo/imeshing。不要用 blkdyn.GetMesh（Python 版会崩溃）。
- 切交界面（CrtIFace）之后必须调用 blkdyn.UpdateIFaceMesh()；单元和交界面的本构、材料都要写在切交界面之后，写在前面会被切割作废、计算发散。
- GetElemValue / GetNodeValue 等函数的字段名（Volume、Centroid、Damage 等）和分量号用 get_fields 查，分量号参数必填。
