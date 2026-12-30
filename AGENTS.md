# GaborSight Workspace · 开发约定

[首页](README.md) · [文档地图](docs/README.md) · [进度](PROGRESS.md) · [任务](tasks/README.md) · [贡献与推送](CONTRIBUTING.md)

本文件是 Workspace 的唯一规范来源。Git 中大写的 `AGENT.md` 是指向 `AGENTS.md` 的兼容符号链接。Windows Git 在 `core.symlinks=false` 时会把它检出为一行目标名，此时直接读 `AGENTS.md`。保留这两个文件名的大小写，避免在 Windows 上产生同名路径冲突。

## 接手任务

1. 在分配到的树中执行 `git rev-parse --show-toplevel`、`git status --short --branch`、`git fetch origin main`、`git rev-parse HEAD origin/main`。先读 [PROGRESS](PROGRESS.md)、[GOALS](GOALS.md) 和[任务索引](tasks/README.md)。在 WSL 从 Workspace 根运行 `scripts/status.sh`，核对本地工作树、远端 main、[联验基线](repositories.tsv)三者的关系。旧树和上次联验 SHA 都可能落后。需要子仓时用 `scripts/bootstrap.sh` 补齐缺失克隆，已有树由各自写入者处理。
2. 在 WSL 的 Workspace 根执行 `moonx scripts/skills.mbtx`，校验固定版本的七项官方 Skills。只读本任务需要的 `.agents/skills/<名称>/SKILL.md`。Windows 原生开发可从[固定上游与技能索引](docs/moonbit/skills.md)核对同版说明，Bash 校验入口在 WSL 的独立树运行。独立使用 Science 或 Lab 无需安装 Agent 技能。
3. 每棵树只安排一位写入者。Windows 原生 MoonBit 365 负责后续主开发，WSL Orca 承接明确分派的工作和独立复核。涉及同一仓库或接口时，先确认另一端的分支、未提交和未推送改动。保留现有工作，遇到重叠先留候选并交回差异。档案与旧树按只读处理。[任务与工作树](docs/agents/workflow.md)
4. 在任务记录写明仓库、目录、起点 SHA、负责路径、目标和第一项验证。进入子仓后单独读该仓 `AGENTS.md` 与 `docs/README.md`，找出实际调用入口和最小失败输入。复核者在独立树检出明确的 SHA，先按规格推导预期，再检查实现与证据。

## 仓库和资料边界

- **Workspace** 管跨仓架构、协作、研究索引、阶段目标和验收证据。根目录没有 `moon.mod`。子仓内容及 gitlink 禁止提交到父仓。仅在完成相应联验后更新 `repositories.tsv`。[架构](docs/architecture/README.md)
- **Science** 提供可独立使用的刺激、心理物理测量、实验与验证工具。公式、单位、解析算例和可重建图版随库交付。英文文档为默认入口，同时提供中文入口。库保持与界面、宿主时钟、数据库和训练策略解耦。[科学文档](docs/project/science-docs.md)
- **Lab** 是 MoonBit + Rabbita 的 JS 浏览器应用。源码联调使用独立副本和固定 Science SHA。主线只依赖已发布包。本地路径不得进入提交。源码预演、发布包接入和实机测量分别留证。[模式与验收](docs/project/training.md) · [应用反馈](docs/feedback/README.md)
- **Archive** 仅用于追溯历史。禁止修改、重新发布、复制旧代码树或恢复未获授权的第三方内容。公开仓、测试和 CI 只使用获授权的素材和合成实验数据。患者隐私、个人病史、私聊和凭据留在本机。负责人明确授权的公开叙述按其用途与范围处理。禁止把密钥传给模型。

## MoonBit 开发与验证

| 工作 | 官方技能 |
| --- | --- |
| 核对版本、语法、诊断或平台 | `moonbit-orientation` |
| 常规代码、模块、测试、脚本 | `moonbit-agent-guide` |
| 新接口、规格和反例 | `moonbit-spec-test-development` |
| 从现有实现提取测试 | `moonbit-extract-spec-test` |
| 证明、契约和循环不变量 | `moonbit-proof` |
| 语义重构与拆包 | `moonbit-refactoring` |
| 独立 C 绑定与 ABI | `moonbit-c-binding` |

定位（[决策 0003](docs/decisions/0003-moonbit-first.md)）：核心算法与业务规则优先用 MoonBit 表达，验证不能只让同一份实现证明自己。生产路径、开发工具与外部参考分层；构建/清单优先复用 `.mbtx`，数值与拟合保留独立 Python/NumPy/SciPy 参考，Playwright 留在浏览器测试边界。白盒格式测试通过不等于整页通过，界面结论必须验真实浏览器页面。语言分账以固定提交的 Git blob 字节分列全仓与生产路径，不把 Markdown、配置、Python 或生成物改算 MoonBit；只有证实 `.mbtx` 等真实脚本被 GitHub Linguist 漏判时才加最窄 `linguist-language=MoonBit` 规则。定位调整不按语言占比打分，不作为删除独立参考或测试的依据。

1. 在目标仓运行 `moon version --all` 和 `moon tree`，读 `moon.mod`、目标 `moon.pkg` 和 `pkg.generated.mbti`。用 `moon ide doc`、`peek-def` 或 `find-references` 核对实际类型和调用。重命名先用 `moon ide rename` 预览。遇诊断先用 `moon check --explain`。[语义导航](docs/moonbit/ide.md)
2. 先定输入域、单位、错误和可观察结果。公开接口优先黑盒测试，文档示例用 `mbt check`。数值对照先定容差，以解析算例或独立实现核对。修改时用显式类型表达状态与单位，用受检错误处理非法输入。新增开发自动化用 `.mbtx` 和 `moonx`，脚本显式检查子进程退出码。[语言与脚本](docs/moonbit/language.md) · [数值验证](docs/verification/numerical.md)
3. 从窄测试开始。软件交付在目标仓执行 `moon fmt`、`moon fmt --check`、`moon check --deny-warn`、`moon build`、`moon test --deny-warn` 和 `moon info`，检查生成的 `.mbti` 差异。Science 验证 `--target all`。Windows 原生验证从 x64 MSVC 开发环境执行，先查 `where.exe cl.exe` 和 `where.exe link.exe`，再运行 `moon test --target native --deny-warn`。Lab 验证 JS。[构建与环境](docs/engineering/build.md) · [MSVC 实测](PROGRESS.md#windows-原生-msvc-验证--12-月-29-日)
4. Science 离散规则在 Linux / WSL 和 Linux CI 验证。在 Science 根执行 `moon prove --deny-warn` 和 `moonx validation/prove.mbtx`，核对目标数、报告与契约前提。零目标、超时、harness 错误均记为未通过。浮点、图像与物理显示各用适用的核对方法。[证明范围和 Windows 限制](docs/moonbit/proof.md)
5. Lab 页面改动在 WSL 使用隔离的 Linux Playwright Chromium 无头运行，按目标提交的测试说明操作并实际读图。软件联验从 Workspace 根执行 `scripts/verify.sh --browser`，先核对两个子仓的接口与各自 Git 索引。公开文档改动从[文档地图](docs/README.md)检查可达性。新页面先暂存，再执行 `moonx scripts/docs.mbtx`，另查外链、锚点和配图。[无头环境](docs/engineering/build.md#wsl-无头全量复现) · [视觉复核](docs/verification/visual.md)

## 交付与授权

- 已获写入授权的作者验证后，将目标仓普通快进推送到 `main`。推送前复查远端提交及跨工作树的重叠，主线有新提交时先核对差异并复测。受阻时保留候选，禁止强推。常规交付直接走主线。网络结果不明确时先查远端 SHA。[主线核对](docs/engineering/github-cli.md)
- 按仓库和完整 SHA 记录命令、环境、结果、未覆盖条件和下一步。分别记录同提交 CI、独立复核、GitHub 审批、发布及下游接入。失败反例和原始证据随任务留存，删除前由负责人确认。[审查](docs/agents/review.md) · [问题簿](docs/verification/incidents.md) · [维护](docs/agents/maintenance.md)
- 发布在对应独立仓运行 `moonx scripts/release.mbtx check`；回查注册表用 `moonx scripts/release.mbtx verify <版本>`。 `dry-run` 会上传候选。每次上传或正式发布先核对包内容、远端 main、完整 SHA、同提交 CI 与身份，按负责人明确授权的仓库、版本、提交与操作执行。结果不明先查注册表和下载内容。Lab 接包、站点部署、赛事申报、权限调整和清理另行确认。[发布手册](docs/engineering/release.md#固定脚本)
