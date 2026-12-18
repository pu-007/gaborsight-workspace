# GaborSight Workspace · 跨仓库开发指南

此仓公开。所有记录面向未来的维护者。进入任务先读 [README](README.md)、[进度](PROGRESS.md)、[阶段目标](GOALS.md)、[任务目录](tasks/) 和 [架构](docs/architecture.md)。运行 `scripts/status.sh` 查看子仓分支与本地改动。进入目标仓后重新阅读它自己的 `AGENTS.md`。工具不一定跨 Git 根加载规则，独立 worktree 的任务说明应附上影响该任务的契约和链接。

## 边界

- Workspace 只管理跨仓决策、研究索引、公开协作方式、阶段目标和验收证据。没有 `moon.mod`。不得将子仓内容或 gitlink 提交到父仓。`repositories.tsv` 记录最近一次联合验证的提交，不追踪每次中间开发。
- `gaborsight-science` 是唯一申报主体。科学文档、参考公式、测试、示例、CI 和许可要能独立使用。按文献、解析算例与独立复核修正旧行为，严禁把历史输出当作唯一基准。通用库不依赖前端、系统时钟、GUI、数据库或游戏化策略。
- `gaborsight-lab` 是 MoonBit + Rabbita 浏览器应用。真实接入只使用已发布的 Science 版本。平台 FFI 需说明边界。预览、应用、物理测量的证据分开记录。[三轮真实反馈](docs/feedback/README.md) 必须能复现。
- `gaborsight-archive` 已归档，仅查历史。禁止修改、重新发布、恢复第三方教程或复制旧代码树。未确认素材不能进任何新仓。
- 核心科学结论不交给单个 Agent 自证。测试全用合成数据。公开文档和 CI 不得包含患者隐私、个人病史、私聊、凭据或未授权材料。禁止向模型传递密钥。登录、发布、申报与远端治理按用户授权分开处理。

## MoonBit 1.0 RC2 原生工作方式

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

详见 [工具链与 AI 开发方法](docs/moonbit.md)。本地可选 `.agents/skills/moonbit-orientation`、`moonbit-agent-guide`、`moonbit-refactoring`、`moonbit-spec-test-development`。比赛资料由 `.agents/skill/osc2026-guide` 提供本地索引，未安装时看 [赛事清单](docs/competition/checklist.md)。这些本地目录不进入 Git。`AGENT.md` 是本文件的兼容入口。
