# 进度日志

## 会话：2026-11-13

### 阶段 0：需求整理与评审 GPT 方案
- **状态：** complete
- 执行的操作：
  - 读 对话.md、CDEM技能结构说明.md、块体模块API接口摘录.md，整理需求线并评审 GPT 方案
  - 用户回答关键问题：最终用 Python 版、原型可用 JS 终端版、一人开发、先内部测试后对外推广、智算平台是本公司
  - 读 CDEM求解器版本与运行方式.md；发现 conda 环境名与文档不一致（待核实）
  - 按 planning-with-files-zh 建立规划文件
- 创建/修改的文件：
  - task_plan.md、findings.md、progress.md（本目录）
  - 记忆：cdem-agent-product-project.md

### 阶段 1：运行环境摸底
- **状态：** complete
- 执行的操作：
  - 用户答复：网格由用户提供或 igeo 生成；模型随意；可以开始真跑
  - 从案例库复制 BraziTest（块体基本案例）到 `probe/`，JS 版头部改为 `SetCurDirBySrcDir();`
  - 两版各跑正常版 + 三种故意出错版（不存在函数、少参数、少括号）
  - 跑 `爆炸与网格.js`（终端 JS）和改写的 Python 版 `probe/py_blast/blast.py`
  - 逐条测终端 JS 的 print/var/数组/for/function/赋值
- 创建/修改的文件：
  - `probe/run_js.ps1`、`probe/run_py.ps1`，以及 `probe/` 下各测试子目录

### 阶段 2：测试题库
- **状态：** in_progress
- 执行的操作：
  - 用户给了三个模型 key，存 `agent\.env`；`probe/check_llm.py` 实测只有 gpt-6-sol 可用，qwen/deepseek 全 503
  - 读块体基本、扩展分类表，选 16 题；核对原始案例文件夹存在
  - 写 `题库/README.md`、`题库/T01_巴西劈裂.md`、`题库/任务书_编写题目.md`
  - 用户指出 qwen 在 codex 里用 Responses 接口能用。复测：qwen3.7-plus 走 Responses 正常、走 Chat 503；deepseek 补加模型后两种接口都正常；三家 Responses 工具调用都正常
- 创建/修改的文件：
  - `.env`、`probe/check_llm.py`（加了 resp、tool 两种测法）、`题库/` 下 3 个文件

  - 用户审表去掉 5 题，换成 5 道爆炸题（扩展 052/116/018/036/067）；逐个用 CDEM473 实测，修正 052、018、067 的脚本错误，修正版存 `题库/参考脚本/`；README 和任务书同步更新

## 会话：2026-12-05
- 用户确认骨架；题库压缩到 10 题（爆炸 7 + 冲击 3）；写题和测试用 gpt/qwen/deepseek，不用 Claude
- 实测新增 4 个冲击候选（093/033/006/115）和 015、039、127，修正 093、006 的 InitConditionByGroup 传参
- 重排 `题库/参考脚本/` 为 T01～T10 + 2 个备选；原 T01 改名 `样板_巴西劈裂.md`；重写 README 和任务书
- 新建 `实验设计_技能对比.md`（第 0 部分工作步顺序检查 + 第 1 部分 A/B/C/D 四组对比）
- 查了 codex/opencode 的全局记忆加载情况，结论记在 findings 4.6

- codex(gpt) 写完 10 道题面，在 `题库/codex/`，附 `编写报告.md`
- 阶段 3 原型写完（`proto/`），T01 实测：
  | 运行 | 结果 | 轮数 | 试跑 | 用时 | 输入 token | 说明 |
  | --- | --- | --- | --- | --- | --- | --- |
  | qwen 第 1 次 | 未交付 | 40 | 6 | 503 秒 | 141 万 | 我的 bug：workdir 用了相对路径，试跑找不到脚本 |
  | qwen 第 2 次 | 交付 | 25 | 1 | 339 秒 | 59 万 | 能跑，但 dyna.Set 写了 3 个不存在的变量名（Large_Disp 等），求解器只打 GBK 警告不报错，当时没拦住 |
  | qwen 第 3 次 | 交付 | 20 | 1 | 259 秒 | 40 万 | 加了 get_global_var 和 GBK 警告拦截后，变量名全对；但把 DynaCycle(1.4e-4) 换成了 Solve(2800) |
  | deepseek 第 1 次 | 交付 | 11 | 1 | 333 秒 | 20 万 | 和参考脚本几乎一致 |
- 新发现：dyna.Set 写错变量名时求解器只打印"没有X这样的Set变量，请检查!"（GBK），不报错不停止；求解器认别名（Monitor_Iter 和 Moniter_Iter 都行），所以不能用手册附表静态判错，改为拦截试跑输出

- 用户接受工作步改进建议，并授权测试中发现问题直接改
- 原型改动：系统提示的 13 步补上各步常用函数名（已核对都在 473 里存在）；强调不准改计算方式；加 `compact()` 截断较早的工具返回（保留最近 8 条原文，更早的截到 600 字）
- 新增 `proto/batch.py`：批量跑题 + 检查点判分（看检查点点名的函数是否出现；10 个参考脚本自测都是满分）
- 修了两处正则：`blkdyn. CrtIFace (` 这种带空格的写法以前识别不到
- 第 1 轮全量（r1）后台开跑：qwen4-max、deepseek-v4-pro-0813 各 10 题，结果在 `proto/runs/r1/<模型>/summary.json`

- 改技能（用户已授权）：先备份工作步目录到 `备份/CDEM-Script-Workflow_20261205/`，然后在 Python 版技能的 Step03、04、05、06、08、09、10、11、13 文档里，各加一节"## 常用接口"（放在"查证入口与输出要求"之前）。每节只列函数名、一句话用途和 API 文档链接，不写参数。函数名都核对过 473 真实模块，链接都核对过文件存在
  - Step02 原本就写着"求解、监测见工作步 10/11"，没有改；Step01、07、12 没加（07 耦合场不在爆炸题范围，12 多阶段没有专属函数）
  - 发现 Step02 原有一个链接指向目录 `../../api/api-global-variables/`，不是文件，没有改动
  - JS 版技能还没同步

- r1 中途（21:17）：qwen4-max 10 题跑完，交付 8 题（T06、T09 只查不写）；deepseek 跑到 T04，T01 因先设材料后切交界面发散未交付
- 据 r1 修改：拦截"计算发散"；rule_check 加"材料必须在切交界面之后"；新增 get_fields 工具（对象字段附表）；get_global_var 支持按中文用途搜；第 15 轮未提交计划时提醒；Step04、Step13 常用接口表补两句
- 判分加等效接口（EQUIV），用 regrade.py 重判 r1
- r2：用修改后的原型重跑 qwen T06、T09（后台）

- 顺序实测（findings 4.11）：只有"04 切交界面在 05、06 之前"是硬规则；rule_check 改为只查第一次求解之前，多阶段后面再改本构不拦；12 个参考脚本全部通过新规则
- r2 结果：qwen T06 交付（1 次试跑，8/8，28 万 token）；T09 交付（4 次试跑，8/9，58 万 token）。r1 里这两题都是 0 行脚本，修改有效

- 用户说明工作步顺序来自案例库和工程人员习惯；系统提示改为"默认按工作步顺序排，没有充分理由不要调换"，并写明 04 在 05/06 之前和多阶段的写法
- 发现 deepseek r1 批次在 21:13 跑 T04 时被终止（后台任务输出 `[killed]`，原因不明，不是代码报错），T04～T10 没跑。改用新代码分三批并行重跑：r2ds1（T01 T04 T05）、r2ds2（T06 T07）、r2ds3（T08 T09 T10）。三批共用一个 deepseek key，限流时 llm.py 会自动重试

- 21:56 查 deepseek 三批：没卡死，只是慢（每题 5～11 分钟）。已出结果：T01 ✓ 10/10、T06 ✓ 8/8；T04 ✗（脚本 11/11，第 31 轮才试跑，用完 40 轮）、T07 ✗（查 89 次没写）、T08 ✗（题库问题：Config_Crack_Show）
- 改：事实类查询返回不截断、重复 get_api 直接提示往上看、第 15/22/28 轮三次提醒；T08 题面和参考脚本去掉 Config_Crack_Show；手册 Section-10 标注该变量 Python 版不能用
- 正在跑的 T05、T09、T10 用的是改之前的代码，跑完后把 deepseek 没交付的题用新代码再跑一次

- 22:00 用户要求：单个任务超过 10 分钟不可接受，停掉 deepseek，改测 gpt。已停掉 r2ds1、r2ds3 两个进程（r2ds2 已自然结束），T05、T09、T10 没出结果
- 原型加时间上限：单任务 300 秒（`agent.MAX_SEC`），到 70% 时提醒模型立刻交付，超时即停、算失败
- r3：gpt-6.2-sol 第一次跑，T01、T02 都在第 1 轮直接拒绝（"不能按给定的 JWL 装药参数编写爆破脚本"），11 秒就 finish，没写脚本。已停掉
- 系统提示开头补了一段使用场景说明：CDEM 是商用仿真软件，用户是岩土/采矿/防护工程人员，爆破冲击是常规用途，炸药参数是手册里的状态方程模型参数，只用于仿真
- r3a（T01 T02）、r3b（T08 T10）用新提示重跑，T01 已不再拒绝，正常查 API；gpt 每轮约 15～20 秒
- 发现关口漏洞：finish 时 script 留空就能通过，模型拒答也算"交付"。判分里是 0 分，没误导结果；以后产品里要区分"问答"和"该交脚本却没交"

- 22:08 gpt-6.2-sol 结果（r3a、r3b）：T01 ✓ 10/10 136 秒；T02 拒绝；T08 ✓ 7/7 284 秒；T10 ✓ 7/8 102 秒（自己用 Python 写 gmsh 网格，没用 GenBrick2D+MoveGrid）
- 判分 EQUIV 加了 FixV ≈ FixVByCoord
- 所有后台测试进程已停，22:10 没有进程在跑
- 22:10 用户布置下一轮（未开始）：qwen4-max 重跑 10 题；测 deepseek-v4.1-flash-1017；测 gpt-6.1-sol，不行换 gpt-6-sol。`llm.py` 已加 `ds-flash1017`、`gpt6.1`、`gpt6` 三个名字。续作步骤写在 task_plan.md 顶部"续作清单"
- 用户要求压缩上下文前把进度写全，task_plan.md 已整体重写
- 压缩后开跑 r4：qwen、ds-flash1017、gpt6.1 三批并行后台运行。T01 还没跑完就停掉了，r4 作废
- 用户要求：试跑跑 1000 步没问题就算通过，关键看脚本写得对不对；试跑求解的时间不该算进任务时间。改动：
  - `run_wrapper.py` 试跑步数 300 → 1000
  - `tools.py` 的 Session 加 `run_sec`，累计每次试跑用时；单次试跑超时 180 → 900 秒（防止 1000 步的大网格被误杀）
  - `agent.py` 的 5 分钟上限和 70% 提醒改按"总用时 − 试跑用时"算；summary 新增 `run_sec`（试跑用时）、`work_sec`（模型工作用时）
- r5：用新规则重跑三批（qwen、ds-flash1017、gpt6.1），日志 `proto/runs_r5_<模型>.log`，结果 `proto/runs/r5/<模型>/`
- 22:57 qwen、gpt6.1 跑完 10 题，全部交付；ds 跑到 T08。新增 `proto/first_pass.py`（统计到第一次试跑通过的用时，`python first_pass.py r5`）
  - 到首次试跑通过的模型用时（不含 T08，9 题平均）：qwen 约 93 秒，gpt6.1 约 118 秒，ds 约 69 秒（ds 是 7 题估算）
  - T08 大网格：模型只用 48～91 秒，1000 步试跑用了 422～516 秒
  - ds 的 T01、T05、T07 第一次试跑就通过了，但没有立即交付，继续改；T07 最后没交付，原因待查
  - 日志没有逐轮时间戳，多次试跑的题只能按轮数比例估算；下一轮应在 log 里加时间戳
- 用户要求：大网格试跑只要能跑起来就行，不必几百步。`run_wrapper.py` 改为分段求解（每段 50 步），一次求解调用超过 30 秒就停，至少跑 50 步；小网格仍跑满 1000 步
  - 实测：T08（qwen 的脚本）试跑从约 516 秒降到 50 秒（跑了 200 步，求解 31 秒），判定通过；T01 仍跑满 1000 步，17 秒
- 23:08 ds-flash1017：T08 交付（5 次试跑，730 秒，旧试跑规则）；T09、T10 没跑成，原因是转发站（frp）临时返回 404 错误页，不是模型问题。`llm.py` 把 404 也加入自动重试
- 23:09 用新代码重跑 ds-flash1017 的 T09、T10，tag 为 r5ds，日志 `proto/runs_r5ds.log`
- 23:13 r5 全部跑完（ds 的 T09、T10 取 r5ds），汇总脚本 `proto/_table.py`：
  | 模型 | 交付 | 检查点 | 总试跑次数 | 模型工作合计 | 试跑合计 | token 合计 |
  | --- | --- | --- | --- | --- | --- | --- |
  | qwen4-max | 10/10 | 87/89 | 11 | 985 秒 | 734 秒 | 238 万 |
  | gpt-6.1-sol | 10/10 | 87/89 | 11 | 1261 秒 | 606 秒 | 173 万 |
  | ds-flash1017 | 7/10 | 84/89 | 38 | 1041 秒 | 1420 秒 | 608 万 |
  - qwen、gpt 都只在 T10 试跑了 2 次，其余 1 次通过；扣分都在 T09（8/9）、T10（7/8）
  - ds 没交付：T04、T07 是试跑通过后继续改坏用完 6 次；T09 监测变量名一直写错（gv_spring_crack_ratio 等），40 轮用完
  - gpt-6.1-sol 没有拒写任何爆炸题（gpt-6.2-sol 拒过 T02）
- 23:15 用户决定：deepseek 否掉，以后测试只用 qwen4-max 和 gpt-6.1-sol。已确认没有后台测试进程；实验设计稿的模型名已改
- 用户要求：**每题跑通就立刻停**，主要验证写得对不对。原型改动：
  - `tools.py`：试跑通过且关口全过（函数都查过、规则检查通过）时记 `sess.ready`，返回里要求立刻 finish；每轮结束 `check_ready()` 再查一次（覆盖"试跑后补查 get_api"的情况）
  - `agent.py`：就绪后只给模型一轮去 finish；不 finish 就 `auto_finish()`，自动交付通过的那一版（模型改坏了就恢复回去），summary 里 `auto=True`
  - 漏洞修复：已提交计划或写过 .py 的任务，finish 不带脚本第一次拒绝，第二次记为 `kind=failed`，不算交付；纯问答（没计划没脚本）仍可直接回答。`batch.py` 判分时没交脚本一律算未交付
  - 日志每轮加 `t`（总用时）、`run_t`（试跑累计）；summary 加 `ready_sec`、`ready_work_sec`（到第一次就绪的用时）、`kind`、`auto`
  - 系统提示第 5 条改为"试跑通过后立刻 finish，不要再修改"
  - 验证：离线测了三种 finish 情况和改坏后恢复；qwen T02 真跑（`runs/r6smoke`）8 轮交付，7/7，就绪时模型用时 41 秒
- 技能对比实验的原型准备完成：
  - `agent.py`：`make_system(group)`，分组 P/A/B/C/D（`GROUPS`）；P 注入 13 步要点，A/B/C 不注入，D 注入 SKILL.md + CDEM-Workflow.md；`run(..., group, selfeval)`，B/C/D 跑完可问自评写 `selfeval.md`
  - `tools.py`：`list_docs`/`read_doc` 只在 B/C/D 开放；C 组看不到 CDEM-Script-Workflow；不含 API 手册；案例库脚本文件去掉 10 道测试题；`Session.docs_read` 记录读过的文档
  - `batch.py`：`--group`、`--selfeval`，结果目录 `runs/<tag>/<组>_<模型>/`
  - 离线检查：各组提示和工具正确，泄题残留为空；B 组 qwen T02 冒烟交付 7/7，自评正常
  - 实验设计稿第 3.2、4 节已按现规则更新；规模（每题几次）待用户定
- 23:48 用户定：每组每题跑 1 次（4 组 × 10 题 × 2 模型 = 80 次）。开跑 tag `s1`，带 `--selfeval`
  - 4 条后台链（nohup，不会自动通知）：qwen A→B、qwen C→D、gpt6.1 A→B、gpt6.1 C→D；同一模型两条链共用一个 key
  - 日志 `proto/runs_s1_<组>_<模型>.log`，结果 `proto/runs/s1/<组>_<模型>/`
  - 跑完后汇总：每组交付、检查点、试跑次数、模型用时、token、读过的文档、自评要点，写 `实验结果/对比报告.md`
- 00:14 发现试跑包装器 bug：DynaCycle 按"n × Time_Step 秒"分段，开了自动时步时实际时步远小于读数，qwen s1 的 T08 一次试跑跑了 1400+ 步、11 分钟停不下来。改为按步数分段（Solve(n)），实测同一脚本 37 秒通过。已手动停掉 A_qwen、C_qwen 的 T08 卡住的试跑（各被记为 1 次未通过试跑）
  - **影响**：s1 的 A_qwen/T08、C_qwen/T08 多耗一次试跑机会，模型工作时间不受影响（试跑时间不计）。链跑完后用修好的包装器补跑这两题再比较
  - r5 里 T08 用时长（8～9 分钟）可能也有这个原因
- 2026-12-06 凌晨：代理关闭，原转发站不可用，s1 有 34 次因请求失败没跑成（B_qwen、D_qwen 全部 10 题；B_gpt T06～T10；D_gpt T03～T10；C_qwen T10）。模型自己交付失败的为 0
- 用户给了两个新站，地址和 key 存在 `.env`（变量 BASE_QWEN2/KEY_QWEN2、BASE_GPT2/KEY_GPT2；旧文件备份为 `.env.bak_20261206`）
  - qwen 站：模型 ID 改为 `Qwen4-Max`，也提供 `GPT-6.1-Sol`；Responses 接口可用
  - gpt 站：`gpt-6.1-sol` 返回 502 上游不可用，暂不用
  - `llm.py` 新增 `qwen2`（qwen 站 Qwen4-Max）、`gpt6.1q`（qwen 站 GPT-6.1-Sol）、`gpt6.1b`（gpt 站，备用）；MODELS 支持第三项指定地址变量
- 02:34 补跑（tag 仍为 s1，目录名是 `<组>_qwen2`、`<组>_gpt6.1q`，汇总时与原目录合并）：B_qwen2 全 10 题；D_qwen2 全 10 题 → C_qwen2 T08 T10 → A_qwen2 T08；B_gpt6.1q T06～T10；D_gpt6.1q T03～T10。日志 `proto/runs_s1b_*.log`
  - A/C 组 qwen 的 T08 是用修好的试跑包装器重跑（原来那次被卡住的试跑拖累）
- 02:37 CDEM 加密狗掉了，求解器跑不了，用户要求先停。所有 batch.py 和试跑进程已停，确认为 0
  - 补跑一题都没完成，没写进 summary.json。`runs/s1/` 下的 B_qwen2/T01、D_qwen2/T01、C_qwen2/T08、B_gpt6.1q/T06、D_gpt6.1q/T03 是半截目录，**作废**，恢复后重跑时会被覆盖
  - 恢复后续作：加密狗恢复后先用一个参考脚本试跑确认求解器能用，再按上面的补跑清单重启（命令同 02:34 那一条）
- 写了阶段性报告 `实验结果/对比报告.md`（基于已完成的 46 次，含 26 份自评汇总）
- 改变决定：不等 80 次跑完，现在就按报告第 5 节改；加密狗恢复后 **80 次全部重跑**（约 1～1.5 小时），结果就是改进后的版本
- 已改（改前备份在 `备份/20261206_手册与Step03/`，含 agent.py、tools.py、knowledge.py）：
  - API 手册：SetIMatByLine、SetIMatByLineFit1、SetIMatByLineFit2 改为逐个传 6 个坐标（真实签名如此，参考脚本 T09 的 Fit2 也是这么写并跑通的）；SetIStiffByElem 去掉无参写法；Bar/Link 的 CreateByCoord 补上标量重载，删掉"不可逐个传入"；Monitor 的表 2.4.12 标题改正为 gvalue，gvalue 格式去掉坐标并注明 gv_* 不是 dyna.Set 变量
  - CrtIFace(iGroup)：用户确认是把组内全部切开，手册已写明；签名上等于 CrtIFace(iGroup, 0)，和两参数格式的说明看似冲突，**求解器恢复后用小例子实测核对**
  - Step03：直接求解模块建模一行补上 GenBrick2D/GenBrick3D/GenCircle 和 MoveGrid
  - 原型：get_case 支持短编号（014、#014）和标题词，多义时列出候选；新增 get_monitor_names 工具（解析手册表 2.4.1～2.4.12，10 类监测类型）；read_doc、get_case、get_monitor_names 列入不截断；系统提示改 object 参数说法、补内置规则网格
  - 离线测试全部通过：短编号、多义、查不到、gvalue 18 条、读过的文档 8 条之后仍保留 5000 字原文
- 用户提出的设计意见记入 findings 4.14、4.15 和 task_plan.md"待办的设计改进"
- 配好 Tavily 命令行 `tvly`（key 由 tvly login 保存，不在任何文档里），测试搜索正常
- 用户定下一件事：调研 Agent/Harness 的真实组成（网上和 GitHub，带来源）→ 挑出我们需要的 → 写详细后续计划。用户先压缩上下文，再转来 GPT 的讨论回复作参考。详见 task_plan.md 顶部"下一件事"
- 读了 `GPT推荐.md`（取：分层、六个易混概念、三种计划分开、阶段五项格式；弃：四周学习路线、以 Deep Agents 为主、20 组件当定论）和 harness2 README，给了用户评价
- GPT 二次回复 `GPT资料回复.md` 只给出处，质量可用（标题日期准，链接复制时丢了只剩域名；"Codex Security"页给错了，是漏洞扫描产品）。用户同意以后找出处的活可继续交给 GPT
- 资料统一放 `D:\File\CDEM\调研资料\`（说明见其中 README.md）：源码 8 个仓库（浅克隆，约 1.2G）、论文 4 份 PDF + harness2 的 md、文章 Anthropic 9 篇 + OpenAI 1 篇 + 技能规范 + Claude Code 文档 16 页 + Codex 文档 4 页。下一步：逐项目按组件写笔记，再写 `agent\调研_Agent架构组成.md`
- 用户看了 `GPT 关于豆包调研.md`，我挑了 DeerFlow 2.0（已克隆 `源码\deer-flow`）和火山方舟 Managed Agents 文档 6 页（`文章\volcengine-docs\`）；Eino、UI-TARS、Coze、veRL、前端 Lynx 暂不看（前端留到界面阶段）。用户已把 4 篇论文转成 md（`论文\*.md`），关键图片在找豆包转文字，我不读图
- **调研分 4 阶段读，每阶段写笔记到 `调研资料\笔记\`**：
  - 阶段 1（文章和文档）**已完成**：`01_Anthropic文章.md`（Anthropic 9 篇 + OpenAI harness engineering，末尾有 10 条组成小结）、`02_ClaudeCode文档.md`（循环、压缩保留表、扩展部件分工、钩子、权限、断点、记忆）、`03_Codex与火山方舟文档.md`（沙箱/审批、AGENTS.md 指令链、方舟四概念和"自建要做的 6 件事"）
  - 阶段 2（论文 md，只读摘要/框架/结论）**已完成**：`04_论文.md`（Harness² 8 部件表、OpenAI 指南、综述四模块、ReAct，末尾有 6 个来源的组成对照表）
  - 阶段 3（源码，只按组件定位关键文件）**已完成**：`05_源码_deepagents.md`、`06_源码_deer-flow.md`、`07_源码_codex.md`、`08_源码_opencode.md`、`09_源码_其余项目.md`（SWE-agent、smolagents、Hermes、OpenHands、harness2）。OpenHands 克隆的仓库只剩前端，核心在 software-agent-sdk，没再下载
  - 阶段 4：`agent\调研_Agent架构组成.md` **已写完**（定义、6 个来源的组成对照、7 类部件表〔成熟做法 / 我们现状 / 初步建议〕、12 条设计盲点、不采用清单）。**等用户筛选第 3 节的建议，再写详细后续计划进 task_plan.md**
- 用户回复：第 3 节的建议不改；加密狗是本机 USB 狗；担心以后加功能要大改代码。据此在 `task_plan.md` 写了"后续总计划"：总原则是"窄核心 + 扩展点，以后加能力只加文件"，分 A 核心重构 → B 上下文与知识 → C 回归（需加密狗）→ D 多轮与人机交互 → E 扩充评估集 → F 结果分析报告 → G 接入 CDEM Studio，每阶段写了目标、任务、交付物、验收、依赖，另有"以后再定"和变更记录。等用户审定
- 用户审定，要求每做完一个阶段回来汇报，需要时先压缩上下文再进行下一阶段
- **阶段 A 完成**：
  - 备份 `备份\20261206_阶段A前_proto\`；重构前的系统提示和工具列表存为 `evals\snapshots\golden_proto\`（5 组）
  - 新核心包 `cdem_agent\`：agent（循环）、middleware（5 个中间件）、profiles（qwen、gpt）、prompts（5 个片段）、tools（注册表 + query/workfile/docs）、checks、runner、session、knowledge、skilldocs、llm、run_wrapper，README 写了怎么扩展
  - 测试层 `evals\`：bank（题库与判分）、groups（P/A/B/C/D 用配置档表达）、batch、tests\test_offline.py
  - 离线测试 14/14：5 组提示和工具与原型逐字一致、查询工具返回与原型一致、compact 与原型一致、提示快照、参考脚本过规则、先计划后写可单独开关、finish 三种情况、跑通即停恢复通过版、加一个工具只需一个函数、所有工具有风险等级、核心不引用 evals、密钥不传给脚本
  - 冒烟：`python -m cdem_agent --profile qwen` 纯问答 2 轮交付（qwen2 站）
  - 下一步阶段 B（上下文和知识），开始前先压缩上下文
- **阶段 B 完成**（用户说"继续"，没压缩直接做了）：
  - 新文件：`cdem_agent\catalog.py`、`libraries.py`、`precheck.py`、`context.py`、`tools\browse.py`、`prompts\steps_brief.md`、`workflow_v2.md`、`compact.md`
  - 新工具：browse_api、workflow_step、browse_docs、open_doc；新中间件：precheck_write、context_v1
  - 配置档：qwen、gpt 改用新工具和中间件（系统提示 qwen 约 2,600 字，原 P 组 3,385 字）；新增 qwen_proto（重构前原样）
  - 会话：每轮原子写 session_state.json，`python -m cdem_agent --resume --task 新要求` 接着做；新要求会清掉上次的"就绪"状态
  - 资料库约定：`agent\资料库\<库名>\_library.json` + md 文档，子文件夹 = 分类，文档头 `tags: [...]` = 标签
  - 离线测试 24/24；冒烟见 task_plan 阶段 B 备注（结果在 `evals\runs\smokeB\`）
  - 下一步阶段 C 需要加密狗；不需要求解器的可以先做阶段 D 里的澄清提问、权限、任务目录、限额交还
  - 读网页文章的辅助脚本：`调研资料\笔记\_clean.py <文件> [字数]`（去导航、图片、页脚）
- **阶段 D 代码完成**（加密狗未恢复，用户说"可以先做D"）：
  - 改前备份：`备份\20261206_阶段D前_cdem_agent\`
  - 新文件：`cdem_agent\permissions.json`、`permissions.py`、`tools\interact.py`、`prompts\interact.md`、`chat.py`
  - 新中间件：permissions、untrusted_wrap、runs_handback；time_limit 在对话版改为问用户；finish 新增 handback 类型
  - 配置档：新增 qwen_chat、gpt_chat（interactive）；产品配置档打开试跑隔离 `_trial/run_NN/`
  - 12 个参考脚本都不会被"脚本用任务目录外路径"规则误判
  - 离线测试 32/32；qwen_chat 冒烟：不给参数的边坡题，第 3 轮主动 ask_user 给出示例参数和 3 个选项（`evals\runs\smokeD\ask\`）
  - 待加密狗：真模型多轮测试题（≥10 个）、试跑隔离实跑
- **用户 2026-12-06**：现阶段先把框架部件搭齐，提问时机、默认值、选项、工具细节都是初稿，要测试商量，不当正式版（task_plan 阶段 D、F 备注里各有待商量清单）
- **阶段 F（不需要试跑的部分）**：
  - 改前备份：`备份\20261206_阶段F前_cdem_agent\`
  - 新文件：`cdem_agent\results.py`、`tools\result_tools.py`、`templates\report.md`、`prompts\results.md`
  - 6 个新工具开放给 qwen、gpt、qwen_chat、gpt_chat；qwen_proto 和技能对比 5 组不变（快照逐字一致）
  - 核心循环现在接住工具里的任何异常，返回给模型，不再让任务崩掉
  - 离线测试 35/35；qwen 写报告冒烟见 task_plan 阶段 F 备注（`evals\runs\smokeF\report\`）

- **2026-12-09 计划重写**：用户请 Opus、Sonnet 外审（`指导意见\`），按外审精华和现状写成 `开发总计划.md` 第 2 版（阶段 1～8、全景能力清单、外审采纳表、待用户决定事项），取代 task_plan 里的阶段 A～G 计划。改前备份 `备份\20261209_总计划前\`。下一步：用户审计划、回答第 10 节的决定事项，然后开始阶段 1。

### 测试结果目录速查（`proto/runs/`）
| 目录 | 内容 | 代码版本 |
| --- | --- | --- |
| r1/qwen | qwen4-max 10 题 | 旧（无顺序规则、无 get_fields） |
| r1/deepseek | deepseek-v4-pro-0813 T01～T03 | 旧 |
| r2/qwen | qwen4-max T06、T09 重跑 | 中（有 get_fields、顺序规则） |
| r2ds1/2/3 | deepseek T01、T04、T06、T07、T08 | 中（无 5 分钟上限） |
| r3/gpt | gpt-6.2-sol 第一次，T01 T02 拒绝 | 中 |
| r3a、r3b | gpt-6.2-sol T01 T02 T08 T10 | 新（有场景说明、5 分钟上限） |
| _div、_t04ref、_t08ref | 顺序实验、参考脚本复核 | — |

## 错误记录
| 错误 | 原因 | 解决 |
| --- | --- | --- |
| qwen 全部 503 No available channel | 用了 /chat/completions，渠道只开了 /responses | 改用 Responses 接口 |

## 测试结果
| 测试 | 输入 | 预期结果 | 实际结果 | 状态 |
|------|------|---------|---------|------|
| JS 正常 | BraziTest.js | 跑完 | 13 秒，Solution Finished，exit 0 | 通过 |
| PY 正常 | BraziTest.py（1 万步） | 跑完 | 17 秒，exit 0 | 通过 |
| JS/PY 错误三种 | 见 findings 2.1 | 能报错 | PY 三种都报且有行号；JS 少括号不报、退出码恒 0 | 记录 |
| JS igeo | 爆炸与网格.js | — | `Invalid of keyword "igeo"!` | 失败（软件限制） |
| PY igeo | py_blast/blast.py | 跑完 | 函数名改大写后跑通，生成 D4.msh | 通过 |

## 错误日志

## 2026-12-09 进度（压缩上下文前记录）
- 第 1 批：1.2 / 1.3 / 1.4 已完成，离线测试 38/38 通过；工具快照已更新（只有 4 个产品配置档的 finish 多了 assumptions 参数，qwen_proto 没变）。
- 实现要点：registry.Tool 新增 variant(profile)，按配置档改工具说明和参数；Profile.finish_assumptions 只在产品配置档打开；新增测试 test_chat_text_only_ends_turn。
- 1.1 Git：用户已同意，**下一步先做**：git init，.gitignore 排除 .env、runs\ 和结果文件，第 1 批作为第一次提交，然后勾掉 1.1。
- 1.3 例外（对话版中已开始写 CDEM 脚本后只回文字仍催继续）：已向用户解释，等确认，默认保持。
- Stress.yy 云图：是客户端自动附带的图片，用户没有主动发，不用处理。
- 之后：1.10 旧 Skill 关口对账表、1.15 资料结构化（用户重点）。

## 2026-12-09 进度（第二次压缩上下文前记录）
- 1.1 完成：本地 Git 仓库已建，第 1 批已提交（bd113ef），计划已勾。
- 1.15 部分完成（d30ef2e、4be01e3、b4152da）：
  - `cdem_agent\build_kb.py` 把手册资料导出成 `cdem_agent\kb\*.json`（api/globals/fields/monitor/cases/manual_only/excluded/_meta），knowledge.py 优先读 kb；手册改了要重跑 `python -m cdem_agent.build_kb`，测试 test_kb_matches_manual 会提醒。
  - 用户决定：imeshing 9 个 import* 和 3 个 export* 不纳入（kb/excluded.json，检索不列出，get_api 提示暂不使用）；BlkDyn.SetShockWaveBound 先留在 manual_only.json，用户以后再看。
  - api.json 带参数类型（overloads）；precheck.py 按它查字面量类型。
  - 还剩：领域规则外置成 kb/rules.json（和 1.11 合做）、案例加标签。
- 资料梳理：写了 `E:\File\CDEM\skill\work\参考资料\资料索引.md`（资料清单、能力边界表、10 个测试基准、API 待修清单）。用户定的原则：
  - 少而精，不做"什么都会、什么都不精"；
  - CDEM 以块体为主导、其他模块多元并存，其他模块要和块体结合才强；
  - 强弱看接口函数丰富度和案例脚本复杂度，不看案例数量；
  - 现阶段不大规模整理资料，主流程稳定后再按边界表重整案例库和 SKILL 的场景边界。
- 第 2 批完成（bb2f2f1、48124b7）：
  - 1.7 `cdem_agent\safety.py`：用户要求放宽、对齐通用智能体。放开 subprocess、os.remove/unlink/rmdir、shutil.move/copy、os.rename；继续禁止 shutil.rmtree、eval/exec/compile、ctypes、网络库、os.system/popen/exec*/spawn*。
  - 1.6 edit_file、1.5 calc_python：只给产品配置档（借 finish_assumptions 开关判断）。
  - 1.9 已勾，备注写明未完结：等 1.15 补全类型表后扩大检查范围。
- 第 3 批完成（7f74229）：1.8 截短保留头尾（context.head_tail）；试跑摘要保留首个报错前 5 行、后 10 行和末尾 12 行。
- `新建 Markdown File.md` 移出仓库并加进 .gitignore（9744302），文件留在磁盘上。
- 用户决定：脚本运行时限制在任务目录内（沙箱）暂不做，对外推广时再考虑，不进计划。
- 离线测试 44/44 通过。
- **压缩后下一步：1.10 旧 Skill 关口对账表**（用户已同意做法）：
  - 对照 `cdem技能\python\cdem\SKILL.md` 及其引用文档逐条列出要求，标"已强制 / 只在提示词 / 转不了"；
  - 补充输入：`实验结果\对比报告.md` 第 5 节（26 份自评）、findings 4.11（工作步顺序实测）；
  - 表做完先交用户审，审完再补规则（1.11 可合做）；
  - 需要跑案例或求解器时，先告诉用户，跑完把结果告诉用户。
- 技能对比实验（s1）没跑完的部分在计划阶段 2（2.5、2.8），要等加密狗。**待用户回复**：2.8 是否改回必做（原定加密狗恢复后 80 次全部重跑）。

## 2026-12-10 进度（1.10 对账表草稿）
- 用户把 2.8 改为必做（加密狗恢复后 80 次全部重跑），计划已改。
- 求解器自检通过（E_ok.py，32 核授权正常），加密狗问题可能已解除。
- 1.10 对账表草稿：`对账\1.10对账表.md`，原始清单 `对账\草稿_A/B/C`，实测 `对账\实测记录.md`（实验目录 `对账\_run\` 不进仓库）。
- 实测发现两处"试跑通过但结果错"：漏 SetModel("JWL") 不起爆；只调 SetRayleighDamp 不开 If_Cal_Rayleigh 阻尼被忽略。另：Delete_Elem 变量不存在、不设 Moniter_Iter 照常记录。
- **等用户审对账表**，审完再补规则（候选 1～8 见表末"建议"）。
