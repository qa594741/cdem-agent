# CDEM 脚本运行与日志规范

> 上一步：脚本已按 [`CDEM-Script-Generation-and-Delivery-Specification.md`](../Modeling-Guide/CDEM-Script-Generation-and-Delivery-Specification.md) 完成交付前检查。
> 本文：用户要求实际运行、实测、验证脚本，或诊断一次真实运行的报错时，规定在哪里运行、怎么保存日志、怎么判定跑通、怎么汇报。
> 下一步：浅埋爆炸算例需要出报告时，读 [`Shallow-Buried-Blast-Simulation-Report-Specification.md`](Shallow-Buried-Blast-Simulation-Report-Specification.md)。

---

## 1. 运行环境

CDEM 求解器带加密狗，只能在装有它的那台电脑上运行。

| 项 | 内容 |
| --- | --- |
| 求解器 | `cdem` 1.0.473（Python 绑定） |
| Python 环境 | conda 环境 `CDEM473`，解释器 `E:\Program\Anaconda3\envs\CDEM473\python.exe` |
| 脚本头部 | 第一句 `os.chdir(os.path.dirname(os.path.abspath(__file__)))`，写法见 [工作步 01](../Modeling-Guide/CDEM-Script-Workflow/Step01-Working-Path.md) |
| 导入名与实例别名 | 见 [`api-index.md`](../api/api-index.md) §2 |

运行前先确定用哪条通道：

- **远程求解工具**：当前环境里接入了远程 CDEM 求解器工具（能写入脚本、启动运行、查询状态、读取结果）时，用它运行。工具自带使用说明，调用顺序和参数以工具说明为准。本文 §3 ~ §5 的日志、判据和汇报要求照样适用。
- **本机运行**：当前环境能直接执行 PowerShell 且本机有上表的解释器时，按 §2 运行。
- 两条都没有时，不能运行。如实告诉用户"当前环境无法运行 CDEM"，不得用静态检查冒充运行结果。

每个算例放在单独的新目录里运行。CDEM 不清理旧的 `Result/`，在旧目录里重算会让上一次的结果混进来。必须复用旧目录时，先把旧 `Result/` 改名移走，不要删除。

---

## 2. 本机运行

用 `Start-Process` 把 stdout、stderr 分别重定向到日志文件，不要用 PowerShell 的 `>` 或 `Tee-Object`，它们会把 GB18030 输出转成乱码：

```powershell
$py  = 'E:\Program\Anaconda3\envs\CDEM473\python.exe'
$dir = '<脚本所在目录>'; $name = '<脚本名>'
$ts  = Get-Date -Format 'yyyyMMdd-HHmmss'
New-Item -ItemType Directory -Force "$dir\运行日志" | Out-Null
$out = "$dir\运行日志\${name}_$ts.out.log"; $err = "$dir\运行日志\${name}_$ts.err.log"
$p = Start-Process $py -ArgumentList '-u', "`"$dir\$name.py`"" -WorkingDirectory $dir `
     -RedirectStandardOutput $out -RedirectStandardError $err -NoNewWindow -PassThru -Wait
$p.ExitCode
```

求解可能持续几分钟到几小时。长任务去掉 `-Wait` 放到后台运行，定期回读日志汇报进度。进程运行时日志被占用，不能用 `Get-Content`，要用共享读取：

```powershell
$fs = [IO.File]::Open($out, 'Open', 'Read', 'ReadWrite')
$sr = New-Object IO.StreamReader($fs, [Text.Encoding]::GetEncoding(54936))
$sr.ReadToEnd(); $sr.Close(); $fs.Close()
```

一个进程只跑一个工况。多个工况要分别启动子进程，在同一进程里反复建模容易卡死或崩溃。

---

## 3. 日志约定

用户看不到运行时的实时输出，日志文件是唯一可核对的证据。

| 项 | 约定 |
| --- | --- |
| 位置 | 被运行脚本同目录下的 `运行日志\` 子目录 |
| 命名 | `<脚本名>_<时间戳>.out.log` / `.err.log`，时间戳格式不限（远程求解工具会在后面加一段任务编号） |
| 编码 | GB18030（读取用代码页 54936） |
| 内容 | 完整原始输出，不截断、不过滤、不美化 |

---

## 4. 判定跑通

四条同时满足才算跑通，缺一条都要如实说明缺哪条：

1. 退出码为 `0`；
2. stdout 中出现 `Solution Finished`；
3. `Result/` 中有本次新生成或更新的结果文件；
4. stdout 中没有 `没有XXX这个Set参数的名称!`。

第 4 条要单独检查：`dyna.Set()` 传入不存在的全局变量名时不报错、不中断计算，只往 stdout 打这一行，所以退出码为 0 不代表设置都生效了。

远程求解工具返回的检查结果就是这四条，直接引用即可。

后处理脚本（只读结果、出图出表，不调用求解器）不会输出 `Solution Finished`，以退出码为 0 且预期的图表文件已生成作为成功标准。

---

## 5. 汇报

依次给出：

1. 成败结论，按 §4 判定；
2. 日志路径；
3. 关键输出行，按需摘取，不要贴几千行日志全文：
   - 版本与模块加载：`CDEM 模块加载成功！版本: 1.0.473`、`已加载 26 个核心模块`；
   - 模型规模：总节点数、总块体数、单元类型分布；
   - 求解进程：`begin to step, total step is N`，以及首尾若干步的时间和不平衡率；
   - 终止状态：`Solution Finished` 或报错；
   - `Result/` 里生成了什么；
4. 失败时贴 stderr 原文，不改写、不省略。

没跑就说没跑。不得用静态检查、代码审查冒充运行结果。

---

## 6. 报错分流

先看 stderr 的特征，再决定去哪查。诊断步骤见 [`CDEM-Script-Debugging-Guide.md`](../Modeling-Guide/CDEM-Script-Debugging-Guide.md)。

| 报错特征 | 性质 | 去哪查 |
| --- | --- | --- |
| `AttributeError: ... has no attribute` | 接口不存在或版本不对 | 先 `print(cdem.__version__)` 核对版本，再查 `../api/` 中该接口是否存在 |
| `TypeError: incompatible function arguments` | 参数类型或个数错，多为该传列表的地方传了标量 | [`api-index.md`](../api/api-index.md) §1.1 |
| `ValueError: stoi` | 本构名字符串无效 | 核对 API 中的合法本构名；单元本构用 `SetModel`，接触面本构用 `SetIModel`，两套名称不通用 |
| `FileNotFoundError` / 找不到 `.msh` | 工作目录或文件名不匹配 | 脚本第一句是否为 `os.chdir(...)`（§1）；导出名与导入名是否一致 |
| `PermissionError: [WinError 32]` | `Result/` 被占用 | 确认没有残留的 `python.exe` 进程 |
| 无报错但卡死或崩溃 | 多为同一进程跑多个工况 | 改成每个工况一个子进程（§2） |
| 退出时 `0xC0000005` | 解释器退出阶段的已知问题 | 若 `Solution Finished` 已出现且结果完整，脚本末尾加 `os._exit(0)` |
| 计算发散、NaN、网格畸变 | 数值问题，不是代码问题 | [`CDEM-Numerical-Rationality-Check.md`](../Modeling-Guide/CDEM-Numerical-Rationality-Check.md) |
| 内核中文报错（材料、接触相关） | 建模组织问题 | [`CDEM-Runtime-Error-Handling.md`](../Modeling-Guide/CDEM-Runtime-Error-Handling.md) |
| 日志是 `锟斤拷` 一类乱码 | 用了 `>` 或 `Tee-Object` 重定向 | 该日志无法恢复，按 §2 的命令重跑 |
