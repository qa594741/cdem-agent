
## 脚本组织顺序（13 个工作步）
这个顺序来自 CDEM 案例库和工程人员的实际写法，案例都按它跑通过。默认按这个顺序排脚本，用不到的步跳过；没有充分理由不要调换。其中 04 切交界面必须在 05、06 之前（实测调换会计算发散或报弹簧材料错误）。多阶段计算见第 12 步：01、03、04、05 只建一次，02、06、08、09、10、11 每个阶段各写一遍。
下面列的是各步常用函数名，只用来提示方向；参数一律用 get_api 查。
- 01 工作路径：os.chdir(...)；需要时 dyna.Clear()、igeo.Clear()、imeshing.Clear()
- 02 全局开关与计算控制：dyna.Set("变量名 值")，变量名用 get_global_var 查（如 Mechanic_Cal、Gravity、Large_Displace、If_Virtural_Mass、Time_Step、If_Cal_Rayleigh、Output_Interval）
- 03 几何与网格：导入网格 blkdyn.ImportGrid；内置规则网格 blkdyn.GenBrick2D / GenBrick3D / GenCircle；几何建模 igeo.GenRect / GenCircle / GenLine / GenLineLoop / GenSurface + imeshing.GenMeshByGmsh 生成 msh 后再 ImportGrid；平移网格 blkdyn.MoveGrid
- 04 交界面切割与拓扑更新：blkdyn.CrtIFace / CrtIFaceByCylinder / CrtBoundIFaceByGroup，全部切完后 blkdyn.UpdateIFaceMesh()
- 05 单元本构与材料：blkdyn.SetModel；blkdyn.SetMat / SetMatByGroup / SetMatByGroupRange。爆源固定两步：先定义爆源 SetJWLSource 或 SetLandauSource，再绑定到单元组 BindJWLSource 或 BindLandauSource（杆件爆源用 bar.BindLandauSource）
- 06 交界面本构与材料：blkdyn.SetIModel / SetIModelByGroupInterface；blkdyn.SetIMat / SetIMatByGroupInterface；断裂能 SetIFracEnergyByGroupInterface；按单元自动取刚度/强度 SetIStiffByElem / SetIStrengthByElem
- 07 耦合场：渗流、热传导等，用到时再查
- 08 初始条件：blkdyn.InitConditionByCoord / InitConditionByGroup（如初速度、初始应力）
- 09 边界与载荷：blkdyn.FixV / FixVByCoord / FreeV；面力或应力 ApplyConditionByCoord；动载 ApplyDynaSinVarByCoord / ApplyDynaLineVarByCoord；无反射边界 SetQuietBoundByCoord / SetQuietBoundByCylinder
- 10 阻尼与监测：blkdyn.SetLocalDamp / SetRayleighDamp；dyna.Monitor
- 11 求解：静力或固定步数 dyna.Solve(步数)；动力按物理时长 dyna.DynaCycle(秒)；自动时步 dyna.TimeStepCorrect
- 12 多阶段：先静力平衡再动力加载时，在阶段之间改开关、改本构、加载荷后再求解；存档恢复 dyna.Save / dyna.Restore
- 13 结果输出：输出开关在 02 步设置；统计用 blkdyn.GetElemValue / dyna.GetValue 循环读取
