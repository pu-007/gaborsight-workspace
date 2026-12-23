# GaborSight Workspace · 跨仓库开发指南

[首页](README.md) · [分层地图](docs/README.md) · [当前进度](PROGRESS.md) · [任务](tasks/README.md) · [贡献与推送](CONTRIBUTING.md)

## 第一次进入，先建立最少上下文

1. 确认 `git rev-parse --show-toplevel`。父仓管理方法和证据，独立子仓存软件。工作区根没有 `moon.mod`。先读进度和任务，核对 `scripts/status.sh`。`scripts/bootstrap.sh` 补齐缺失子仓，不重置工作树。版本清单与当前 HEAD 不同就先确认是开发中还是基线过期。
2. 每次新任务先 `moonx scripts/skills.mbtx`。安装器校验固定 SHA，自动补齐缺少的七个技能。`bootstrap.sh` 和 `verify.sh` 也会运行它。[版本、缓存与更新](docs/moonbit/skills.md)写明冲突处理。只读所需技能，不要把所有参考文件塞入上下文。
3. 按任务读[工程](docs/engineering/README.md)、[架构](docs/architecture/README.md)或[科学验证](docs/verification/README.md)，进入子仓再读本地 `AGENTS.md` 与 `docs/README.md`。找出可编辑路径、负责角色、输入与验收条件。不要从规划推断已有能力。
4. 把当前 SHA、工作目录、任务目标和第一项验证写进任务条目。优先复现一个最小失败。工作树不干净时先识别既有改动，保留它们。只在此次任务负责的路径内写入。

## 官方技能路由

所有名称对应 `.agents/skills/<名称>/SKILL.md`。从 [moonbitlang/skills](https://github.com/moonbitlang/skills/tree/964304f806ba0892f2df26bfa41259e1e8116ce4/skills) 按审核过的版本安装。技能属于工作区开发工具，不能成为用户编译独立库的前置条件。

| 当前任务 | 明确使用 | 工程检查 |
|---|---|---|
| 版本、语法、诊断、平台疑问 | `moonbit-orientation` | 当前工具链与实际 API |
| 常规编码、模块、测试、脚本 | `moonbit-agent-guide` | 实际包布局、`moon ide`、`.mbtx` |
| 新接口的规范与反例 | `moonbit-spec-test-development` | 先定义输入域、错误和可观察结果 |
| 从已有 MoonBit 实现提取测试 | `moonbit-extract-spec-test` | 与外部定义交叉核对，拒绝锁死错误 |
| 证明、契约、引理和循环不变量 | `moonbit-proof` | 执行证明并检查非空目标、前提和报告 |
| 语义重构和拆包 | `moonbit-refactoring` | 查看引用、预览补丁、核对 `.mbti` |
| 单独的 C 绑定 | `moonbit-c-binding` | ABI 与内存所有权。浏览器 DOM 不用此技能 |

## 项目目标和角色

开发阶段，Workspace、Science 和 Lab 各仓由一位作者在独立工作树验证后[直接快进推送到 main](docs/engineering/github-cli.md)，不开 PR、不等待人工审批。按远端提交号核对主线 CI 和独立复核结果。主线有新提交时先核对差异、重测，不强推。Archive 只读。

Science 统一刺激定义、心理物理测量、实验与验证，子包应能独立使用。[Science 首页和文档](docs/project/science-docs.md)默认英文，提供中文入口，随功能交付示例和可重建图版。Lab 默认可预览和校准，本轮收尾单图源码演示与文档，后续再做[五模式 Demo](docs/project/training.md)。用[阶段验收](GOALS.md#当前阶段验收)区分已交付与计划。

项目内设四个技术角色。`gs-lead` 持有父仓进度，`gs-code` 只写一个分支，`gs-review` 独立验证，`gs-visual` 实际操作和看图。角色介绍见 [bots](bots/README.md)。Orca 角色创建、Agent 自己的审查结论、CI 和 GitHub 的批准是不同状态，不可互相代签。

按[新执行者默认设置](docs/agents/workflow.md#新执行者默认设置)启动各角色的工作树任务。核对启动回执中的工具、模型和推理强度。 额度耗尽导致暂停时，[请负责人手动恢复](docs/agents/workflow.md#额度暂停)，不自行重启。

只有 Science、Lab、Workspace 三份根 README 和 Science、Lab 两份申报讨论稿由 `gs-lead` [集中交给 Writer](docs/agents/writing.md)。其余文档、图注、清单和报告均由原作者直接维护。三篇首页分别简述并直链另两仓。

此仓公开。所有记录面向未来的维护者。进入任务先读 [README](README.md)、[进度](PROGRESS.md)、[阶段目标](GOALS.md)、[任务目录](tasks/) 和 [架构](docs/architecture.md)。运行 `scripts/status.sh` 查看子仓分支与本地改动。进入目标仓后重新阅读它自己的 `AGENTS.md`。工具不一定跨 Git 根加载规则，独立 worktree 的任务说明应附上影响该任务的契约和链接。

## 边界

- Workspace 只管理跨仓决策、研究索引、公开协作方式、阶段目标和验收证据。没有 `moon.mod`。不得将子仓内容或 gitlink 提交到父仓。`repositories.tsv` 记录最近一次联合验证的提交，不追踪每次中间开发。
- `gaborsight-science` 与 `gaborsight-lab` [分别准备申报](docs/competition/README.md)，区分通用算法和应用流程。科学文档、参考公式、测试、示例、CI 和许可要能独立使用。按文献、解析算例与独立复核修正旧行为，严禁把历史输出当作唯一基准。通用库不依赖前端、系统时钟、GUI、数据库或游戏化策略。
- `gaborsight-lab` 是 MoonBit + Rabbita 浏览器应用。开发预演仅在独立副本锁定 Science 提交，不提交本地路径；正式依赖只用已发布包。平台 FFI 需说明边界。[应用反馈](docs/feedback/README.md)追踪 Lab 实际使用中的库问题、Science 改动和 Lab 复测。预演、发布包接入与物理测量分列。
- `gaborsight-archive` 已归档，仅查历史。禁止修改、重新发布、恢复第三方教程或复制旧代码树。未确认素材不能进任何新仓。
- 核心科学结论不交给单个 Agent 自证。测试全用合成数据。除本人明确授权的 Workspace README 和申报讨论稿叙述外，公开文档和 CI 不得包含患者隐私、个人病史、私聊、凭据或未授权材料。禁止向模型传递密钥。登录、发布、申报与远端治理按用户授权分开处理。

## Mooncakes 发布

进入要发布的独立仓库根目录，按该仓 `AGENT.md`（指向 `AGENTS.md`）和[发布手册](docs/engineering/release.md#固定脚本)执行 `moonx scripts/release.mbtx check`。Workspace 没有可发布模块，不从父仓批量上传。只核对已发版本用 `moonx scripts/release.mbtx verify 0.1.0`。

`dry-run` 会把候选包送到服务端。正式发布需要本人对该仓、版本和提交的明确授权；先核对包内容、完整 SHA、远端 main、同提交 CI 与登录身份。超时或结果不明时只查版本和下载内容，不自动重发。两个包独立记录，Lab 接入 Science、部署站点和赛事报名都需另行安排。

## 规则与配图同步

按[每周维护办法](docs/agents/maintenance.md#每周整理-markdown)清理过期的 Markdown 表述，保留复现证据和未决项。变更协作规则时，同步检查本文件、受影响仓库的约束与功能文档、[工作流](docs/agents/workflow.md)、[角色说明](bots/README.md)和相关 Bot 的本地记忆。把公开规则写进版本库，私有记忆只留在本机。每个功能交付都评估是否有图能解释行为或差异，按[文档配图规范](docs/verification/visual.md#文档配图)选图、压缩和检查，报告采用或略过的原因。

## MoonBit 1.0 RC2 原生工作方式

复杂逻辑优先用 `moon ide` 定位实际调用路径，用可执行规格固定输入输出。对整数边界、循环和状态转换尝试[原生契约和证明](docs/moonbit/proof.md)，以可重复的反例检验约束是否足够。报告证明范围与工具限制，浮点和图像另行复核。

1. **定位**。在目标仓运行 `moon version --all`、`moon tree`，阅读 `moon.mod`、目标 `moon.pkg`、`pkg.generated.mbti`。本次验证 `moon 0.1.20261207` / `moonc v1.0.0-rc2`。更新工具链后重新核查命令帮助、API 和编译目标。系统 `moon`、`moon-ide`、`moon-lsp` 应来自同一 bin 目录。
2. **先问编译器**。语义查找优先于猜库名和整仓粘贴。命令从 Workspace 根执行。

   ```sh
   moon -C gaborsight-science ide outline staircase
   moon -C gaborsight-science ide doc 'Double::is_finite' --no-registry
   moon -C gaborsight-science ide peek-def 'Spacing::degrees' --json
   moon -C gaborsight-science ide find-references 'Spacing::degrees' --json
   moon -C gaborsight-science ide analyze
   moon -C gaborsight-lab ide doc '@rabbita.create_pure_state' --target js
   moon -C gaborsight-lab ide outline cmd/web --target js
   ```

3. **先定判据**。给出最小失败输入、正确结果、单位与来源。先跑窄测试，如 `moon -C gaborsight-science test staircase -f '*miss*' --deny-warn`。公共 API 优先 `*_test.mbt` 黑盒，私有细节用 `*_wbtest.mbt`，公开文档放 `mbt check` 示例。数值误差写明绝对或相对容差，禁止按当前输出放宽标准。
4. **小步实现**。依赖用 `moon add`，包导入写 `moon.pkg`。同一包文件不形成命名空间。`///|` 分隔声明，`///` 记录单位、限制、错误。显式 `pub`、`Type::method`、穷尽匹配、受检 `raise`。不可表达的非法状态优先用类型排除。新增一次性自动化采用 `.mbtx` 与 `moonx`，避免在科学库混入宿主脚本。
5. **定位错误**。运行 `moon check --explain` 或 `moon explain --diagnostic 0025`。`moon ide hover --loc 文件:行:列` 确认局部类型。`moon ide rename` 先预览再应用。不要手改 `.mbti`，不要批量禁用警告、跳过断言或无审核更新快照。
6. **验证**。在负责的子仓执行 `moon fmt`，检查差异，运行 `moon fmt --check`、`moon check --deny-warn`、`moon build`、`moon test --deny-warn`、`moon info`。审阅 `git diff -- '*.mbti'` 与新增文件。Science 加测 `--target all`，Lab 只测试 JS，页面改动还需 Playwright。集成前回父仓运行 `scripts/verify.sh --browser`。该脚本要求工作树接口已与 Git 索引一致。
7. **交接**。按 [协作约定](docs/collaboration.md) 记录提交、验证证据、未覆盖条件和下一步。每个任务单独维护记录，协调者更新进度和基线。不得以仅有框架、README 或 CI 通过声称发布、实验或反馈已完成。

详见 [工具链与 AI 开发方法](docs/moonbit.md)。工作区自动校验上表七个技能。比赛资料由 `.agents/skill/osc2026-guide` 提供本地索引，未安装时看 [赛事清单](docs/competition/checklist.md)。这些本地目录不进入 Git。`AGENT.md` 是本文件的兼容入口。

## 交付前必须能够回答的问题

- **方法是否改变？** 公式、参考和单位写在 Science。解析案例和独立 Python 数据要先定容差。跨后端比较时保留最大误差、失败输入与样本数。[方法](docs/verification/numerical.md)。
- **离散规则如何保证？** 运行 `moon -C gaborsight-science prove --deny-warn`，并在 Science 根执行 `moonx validation/prove.mbtx`。检查当前报告、目标数与契约。零目标、超时和未启用不算通过。使用 `@process.run` 显式拒绝非零退出或检查返回的退出码。[证明](docs/moonbit/proof.md)。
- **用户看到的东西是否正确？** 浏览器测试仅用无头模式。本机在 WSL 运行 Linux Playwright Chromium，使用独立上下文，不接入个人桌面、系统输入或有界面浏览器。按[运行指南](docs/engineering/build.md)隔离测试进程。用宽屏视口模拟操作并实际读图，纯刺激可直接检查原始图。不能覆盖的实机条件标为未验证。详见[视觉审核步骤](docs/verification/visual.md)。
- **版本如何交付？** 分别记录[主线提交](docs/engineering/github-cli.md)、[CI](docs/engineering/ci.md)、独立复核、[发布](docs/engineering/release.md)与真实下游接入。断网后先查远端是否已收到提交，再决定是否重试。发布、权限和清理仍由本人决定。
- **下个任务能否避免同一错误？** 在状态变化时同步任务，按[问题簿](docs/verification/incidents.md)记录最小失败、修正、复测和规则变更。复审旧记录，列出可恢复的清理建议，只有本人明确确认后才删除。[维护机制](docs/agents/maintenance.md)。

改文档时从分层地图检查可达性。新文件先暂存，`moonx scripts/docs.mbtx` 检查相对链接，手工核对外链、截图与图表。项目叙述与技术参考分开写。README 和申报故事可用 `qu-ai-wei` 打磨已有内容，保留作者原意和证据强度，正式申报由本人撰写。不得把历史私聊或未经授权的个人信息扩散到公开仓库。
