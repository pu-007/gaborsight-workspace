# GaborSight · MoonBit 365 接手提示词

[当前进度](../PROGRESS.md) · [阶段目标](../GOALS.md) · [GS-014](../tasks/active/GS-014.md) · [交付核查](competition/checklist.md#交付核查)

请在 Windows 原生 PowerShell、Git for Windows、MoonBit 365 和原生 MoonBit 工具链下接手 GaborSight。从已有候选收尾，给出带依赖、产物、验收命令和失败判据的阶段表，然后在已授权范围内从第一项开始。每阶段记录主线 SHA 与 CI、独立工程与视觉复核、发布及真实下游接入。

## Windows 原生开发环境

MoonBit 365 仅运行于 Windows。今后在 Windows 原生 PowerShell、Git for Windows、MoonBit 365 和原生 MoonBit 工具链开发。不要假定 WSL 路径、符号链接、Orca、临时报告、Bash 或 Linux 编译器存在。公开说明以 `%USERPROFILE%` 占位。开发树目标为 `%USERPROFILE%\gabor-sight-workspace`，旧 WSL 源目录保留原位。浏览器交互验收仍只在隔离 WSL Linux 无头 Chromium 中执行。若 Windows MoonBit 365 不能访问该环境，记为未验并交负责人另行决定，不操作桌面。

PowerShell 初始核对命令

```powershell
$ErrorActionPreference = 'Stop'
$Workspace = Join-Path $env:USERPROFILE 'gabor-sight-workspace'
Get-Command git.exe, moon.exe, moonc.exe -ErrorAction Stop | Select-Object Name, Source
git.exe --version
moon.exe version --all
if (-not (Test-Path -LiteralPath $Workspace)) { throw 'Workspace is missing' }
foreach ($Repo in @($Workspace, (Join-Path $Workspace 'gaborsight-science'), (Join-Path $Workspace 'gaborsight-lab'), (Join-Path $Workspace 'gaborsight-archive'))) {
    git.exe -C $Repo rev-parse --show-toplevel
    git.exe -C $Repo status --short --branch
    git.exe -C $Repo worktree list --porcelain
    git.exe -C $Repo remote -v
}
```

Lab 独立克隆中的 bundle 导入命令

```powershell
$Lab = Join-Path $Workspace 'gaborsight-lab'
$Bundle = Join-Path $Workspace 'lab-candidates.bundle'
if ((Get-FileHash -LiteralPath $Bundle -Algorithm SHA256).Hash -ne 'deb5557e4111647c8290d49ba1d45b151a44a1a0d0a92db7ce318055204a475c') { throw 'Bundle digest mismatch' }
git.exe -C $Lab bundle verify $Bundle
git.exe -C $Lab bundle list-heads $Bundle
git.exe -C $Lab fetch --no-tags $Bundle 'refs/heads/handoff/three-mode-redacted:refs/heads/handoff/three-mode-redacted' 'refs/heads/handoff/calibration-redacted:refs/heads/handoff/calibration-redacted'
git.exe -C $Lab switch --create handoff/three-mode handoff/three-mode-redacted
git.exe -C $Lab switch --create handoff/calibration handoff/calibration-redacted
```

Windows 独立副本已有完整 SHA 的候选 refs，可直接在 Lab 从 preserved/wsl/pu-007/lab-calibration-checkpoint 建新分支。候选缺失时用上述命令导入脱敏 bundle。先分别核对 main 与候选。脱敏候选树 SHA 应和随包清单相同，原提交与脱敏 SHA 映射仅在本机私有清单。Lab 候选可尝试 `moon.exe fmt --check`、`moon.exe check --deny-warn`、`moon.exe build`、`moon.exe test cmd/web --target js --deny-warn` 和 `moon.exe info`。原生工具链为 RC3。仓库按 LF 检出，以仓库级配置启用长路径。Git 的符号链接检出为单行指针，直接读 AGENTS.md。候选原生构建兼容性须执行命令确认。`moonx`、`.mbtx`、Python、Playwright 和 Chromium 也需在 Windows 核实。正式浏览器验收仍限 Linux 无头 Chromium。

## 先恢复已有成果

1. Workspace 管目标和证据。Science 提供无界面的 MoonBit 心理物理库。Lab 是 MoonBit + Rabbita 实验性训练应用。Archive 只读，用于追溯原作的刺激、输入、状态和规则。先读各仓维护约定与测试文档，核对远端 main、Git 工作树、未提交和未合入变更。保留全部原树、历史和首败。已有后续提交时按祖先与差异确认可接续点。[Workspace 约定](../AGENTS.md) · [Science](https://github.com/pu-007/gaborsight-science) · [Lab](https://github.com/pu-007/gaborsight-lab) · [Archive](https://github.com/pu-007/gaborsight-archive)
2. 在 Windows PowerShell 运行顶部的版本与仓库检查命令。版本清单记录 12 月 23 日已经联验的首发组合，交接快照记录各轨最新证据。[联验基线](../repositories.tsv)
3. Lab main 提供正式接包的单图路径。候选脱敏 bundle 随提示词包提供。三模式联合及校准候选从随包的脱敏 Git bundle 恢复。先核摘要和前置版本，再用 `git bundle verify`、`git bundle list-heads` 核实，在独立克隆导入新分支。用完整 SHA 和源码树比对证据，若交付件采用脱敏提交则按所附映射核对。候选缺失时先做其余可核实工作。

## 交接快照 · 2026-12-28

| 对象 | 固定版本与验收范围 |
| --- | --- |
| Workspace | 交接前主线 `4d1bc89d665903ae1eb5be7d2ae5606fd66d0ad4`。负责人确认项目已通过初审，终验和奖励状态待确认。[同提交 CI](https://github.com/pu-007/gaborsight-workspace/actions/runs/52259491965) |
| Science main | `a7fe432813997c62288d2aebf8d1902faea4f6b0` 已含多目标布局、局部帧和 `photometry.ContrastPair`。联合候选仍锁定 Science 源码 `c1694687b784927f93ce15d4f0751a7bf0060c40`，至主线仅文档和测试注释有变化。[同提交 CI](https://github.com/pu-007/gaborsight-science/actions/runs/52276755819) |
| Lab main | `4968899af178d02fdbc7e7f492fd44a1f7478359`。普通构建解析 Science Mooncakes `0.1.0`，支持单图。两仓已发布的 `0.1.0` 仍对应各自首发源码。[同提交 CI](https://github.com/pu-007/gaborsight-lab/actions/runs/52270236456) · [首发证据](engineering/release.md#首次发布) |
| Lab 联合候选 | `f22578c4a2520e4e5a0ab3d73fb820b68827574b`，固定源码构建提供单图、三图和清晰图像。独立工程复核通过，视觉发现下述合入阻断。 |
| Lab 校准增量 | `f59a369338ba92c5842890916f895d2be3ddc143`，直接父提交为联合候选。作者普通／源码构建通过 38／39 项测试，十份恢复校准反例已拒绝。宽度冲突增量通过独立复核，十例中七例独立复跑，source-single、source-triplet、source-spacing 沿用作者证据。宽度 1440→1441 时旧版接受，新版拒绝且原件不变。小数 DPR、110% 缩放、舍入边界、重校准及旧会话正例通过。整批自洽的视距或高度需外部原始输入。 |
| 旧实验 | Science `210ca791e635ca27293dd4358984a6f8f940621a` 的本地 `0.2.0` 候选只含三图增量。Lab `45880d1ce532dd7c056a00385f8e9cf95b72444e` 是对应切换实验。保留作来源验证和旧历史对照。正式发布候选须同时含布局与配对 API。 |

## A · 复现合入阻断并完成三模式联合验收

先在联合候选及校准修订各自复现。单图、三图主动停止以及清晰图像超时后停止时，历史按钮获键盘焦点，但焦点框位于首屏可见区域之外。记录键序、`scrollY`、焦点、矩形与实际截图。修订后逐模式、逐协议在 1440×900 DPR 1 与 1920×1080 DPR 2 验证（另验窄屏拒绝路径）。要求停止后历史焦点可见、键盘能进入历史与下载、返回无误触和重复计分。测试过程中保留实际滚动路径。通过前暂停合入。

- 在隔离 Linux 无头 Chromium 同源、同一上下文切换五种条件。覆盖校准、练习、正式作答、重复键、失焦、退全屏、刷新、进程重启、超时、主动停止、保存失败重试和旧会话。练习不写正式记录，失效后复校沿用原题且新尝试号，旧原件保持逐字节一致。原始检查点与恢复后的导出视图按实际语义核对。JSON/CSV 用合成数据独立逐字段复算。核整数 CSS 卡宽、分数 DPR、缩放、舍入与合法新批次。整批自洽的视距或 CSS 高度要靠外部原始输入验证。[浏览器门禁](engineering/build.md#wsl-无头全量复现) · [视觉审核](verification/visual.md)
- 单图回归 2 cpd 四有效一无效、计划用尽，以及 4 cpd 零有效一无效、主动停止。两组阈值均空，原因不同。核 4K 缓冲、局部帧、分频记录和两档焦点框，补读屏、跨标签并发及快速调宽首败的因果核查。[固定单图](../tasks/active/GS-014.md#lab-接包与单图复验) · [单图余项](../GOALS.md#单图复验待核项)
- 三图两段共用侧翼，选择有中心目标的一段。核固定间距只调中心对比度、固定对比度只调侧翼中心距。匹配无侧翼对照归三图。核两个中心时序、单位、裁剪、全幅抖动相位和实际采样窗边缘。[三图协议](project/training.md#三图的两个协议) · [三图余项](../GOALS.md#三图待核项)
- 清晰图像比较同几何的两段对比度。参考 0.4、初始 Δ=0.6，高低为参考乘、除 (1+Δ)，得到 0.64、0.25。参考 0.75、Δ=0.6 应拒绝。演示 Δ 线性步长 0.1、范围 [0.04,1]，三对一错的四题用值依次为 0.6、0.6、0.5、0.6。保留四题演示标签与空阈值原因。旧版 30 题 log10 阶梯单独按原作输入溯源。[五模式条件](project/training.md#五种模式的完成条件)
- 恢复后用候选的 `docs/testing.md` 中「同一构建的三模式验收」和 `docs/clear-image.md` 中「记录和复算」执行。本地先分别跑 `moon fmt --check`、`moon check --deny-warn`、`moon build`、`moon test cmd/web --target js --deny-warn` 和 `moon info`，源码走 `moonx tests/build-training-source.mbtx` 的锁定构建。完成独立复测后先交付可复跑的固定源码组合。普通入口、源码组合和发布包的能力各自记录。

## B · 正式依赖与科学测量

- 从最新验明的 Science 主线重新准备同时包含布局与配对的候选。在干净副本检查版本、许可、外部消费者、包内清单与摘要。先比较未改动的实包，再在副本编译，保留 RC2 工作区检查曾改写 18 份接口文件首行的负对照。用 `moon test scripts/release.mbtx --deny-warn` 和离线替身验证脏树、错 SHA、错账号、CI、版本、注册表地址、正式请求前复查和超时。上传预检和正式发布均须负责人对仓库、操作、版本与完整 SHA 当次授权。响应不明先只读回查。获准发布后空缓存安装，核注册表来源与摘要，复验旧记录、所有已交付模式和正式依赖 CI。Lab 发布、部署和赛事操作分别确认。[固定发布入口](engineering/release.md#固定脚本)
- 补停止规则、反转、阈值估计与缺失原因，再做可配置阶梯、恒定刺激、分条件测量和模拟观察者。以固定种子及已知应答曲线独立复算，报告偏差与证据不足条件。核旧版 log10 步长 0.16/0.08/0.04 的定义与连对计数。单图有有效估计后再验证清晰路径是否可借用估计。按 Lab 首败、Science 修订、Lab 同输入复测闭合第二轮反馈。[停止与估计](feedback/02-stop-estimate.md) · [反馈规则](feedback/README.md)

## C · 完成五模式和其余规划

- 追溯 Archive 中移图、拥挤的刺激、时序、输入、计分和失败路径。移图在三图布局上核垂直排列轴的偏移和四向响应。拥挤先验 Tumbling E 掩码、阵列与中心可选呈现。复用几何、采样、规则归 Science，浏览器状态及导出归 Lab。每种模式从空档案跑到恢复、结果和导出，覆盖全无效条件。完成五模式交叉回归与第三轮反馈后，再推进长期训练编排和个人历史分析。[逐模式目标](project/training.md) · [阶段任务](../GOALS.md#后续规划)
- 补 Science 英文优先文档与中文入口、双语图版、独立模拟和示例、JSON 重放、CSV 导出。补 Lab 操作说明、演示、结果解释和局限。保留可重建输入和实际读图。Science 验 Native、JS、Wasm、Wasm GC，按 `moon prove --deny-warn` 与 `moonx validation/prove.mbtx` 核非空目标及约束。浮点、浏览器和物理量各用对应独立参考。[Science 文档](project/science-docs.md) · [证明与检查](moonbit/proof.md)
- 逐项核对赛事的公开仓、有效提交、MoonBit 核心实现、可运行例子、版本、CI、开源许可、第三方来源、展示授权、线上链接和正式承诺。正式材料和提交由负责人处理。物理亮度和发光时序另测，独立开口方向识别、心理测量函数拟合、贝叶斯方法和双眼实验另行研究。[赛事交付核查](competition/checklist.md#交付核查) · [另行安排](../GOALS.md#另行安排)

每阶段按仓规使用官方 MoonBit 技能和原生工具，以最小首败与可执行规格开始。一树一写入者，验证通过且具备权限后普通快进推送，并核对同一 SHA 的主线 CI。重大范围变更、发布、删除原始记录和权限调整由负责人另行授权。只使用合成数据和脱敏证据。将实际覆盖、局限、恢复点和下一步写回 Workspace。
