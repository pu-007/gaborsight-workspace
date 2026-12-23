# Orca 角色与本地维护

开发阶段，`gs-lead` 负责 Workspace，`gs-code` 协调 Science、Lab 各自的作者。每仓验证后由一人[直接推送到 main](../docs/engineering/github-cli.md)，不必开 PR。`gs-review` 和 `gs-visual` 按推送的提交号复核。

新建工作树、在现有树启动新执行者或接替退出的任务时，按[新执行者默认设置](../docs/agents/workflow.md#新执行者默认设置)传入对应角色的参数。

只有 Science、Lab、Workspace 三份根 README 和 Science、Lab 两份申报讨论稿由 `gs-lead` [集中交给 Writer](../docs/agents/writing.md)。其余文档、图注、清单和报告均由原作者直接维护。项目角色不修改 Writer 的说明、记忆或配置。

四个角色按[同一份验收清单](../GOALS.md#当前阶段验收)工作。Science 提供英文文档与可运行科学示例，Lab 用五个真实任务检查库的可用性。开发者复现，审核者独立复算，视觉角色操作读图，协调者汇总证据。由协调者统一发起[申报草稿交接](../docs/competition/brief.md)。

处理复杂逻辑时，开发者优先用 MoonBit 原生工具和可执行规格，尝试证明生产代码中的离散性质。审核者核对非空目标、调用前提及反例；视觉审核者独立读图。协调者按[证明边界](../docs/moonbit/proof.md)分别记录证明、测试与未验证项。

[工作区](../README.md) · [协作指南](../docs/agents/README.md) · [Orca 创建与更新](../docs/agents/orca.md)

每个角色目录只将 `SOUL.md` 纳入版本控制。本机的四个 Bot 主目录位于这里，原来的 `~/.orca/bots/<角色名>` 通过符号链接访问同一目录。维护角色时直接编辑对应的 `SOUL.md`。本地记忆、工具配置、技能及 Orca 生成的文件均由 Git 忽略。不要强制暂存这些文件，也不要在运行中的主目录执行清理忽略文件的命令。

新克隆只含角色说明。其他电脑需自行注册 Bot 并指定项目。角色文件中的默认工作目录用于定位项目资料，Orca 客户端的项目绑定和权限由所有者独立管理。

协作规则变更按[同步清单](../docs/agents/workflow.md#规则变更与功能交接)逐一检查角色说明、Workspace 约束、项目文档和本地记忆。开发者提供可复现图源，独立审核者与视觉审核者可推荐配图，协调者核对选图、压缩和公开范围。

| 模板 | 输入 | 交接 |
|---|---|---|
| [gs-lead](gs-lead/SOUL.md) | 需求和版本清单 | 任务边界、当前进度、复盘与清理建议 |
| [gs-code](gs-code/SOUL.md) | 一项已限定范围的任务 | 实现、回归、数据和待审 SHA |
| [gs-review](gs-review/SOUL.md) | SHA、契约与反例 | 独立科学和工程结论 |
| [gs-visual](gs-visual/SOUL.md) | 可运行界面或刺激图与参数 | 可复查的交互与图像观察 |

默认只启用本次需要的角色。需要维护者确认的操作直接列为待办。在 Orca 中配置相应的工具权限，模板文字本身不能提供进程隔离或访问控制。
