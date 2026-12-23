# 任务、worktree 与上下文交接

[协作目录](README.md) · [主线推送](../engineering/github-cli.md) · [进度](../../PROGRESS.md)

协调者先从 `scripts/status.sh` 和清单核对当前分支，记录需求、验收判据、独立参考、可写路径与依赖版本。一个任务一位写入者，多个任务共享公开类型、`moon.mod`、同一 `moon.pkg` 或导出协议时串行修改。父仓忽略子仓，复制 Workspace worktree 不会带上活动源码。

```sh
git -C gaborsight-science fetch origin main
git -C gaborsight-science worktree list
git -C gaborsight-science worktree add -b feat/GS-001 ../.worktrees/GS-001 origin/main
moon -C .worktrees/GS-001 tree
```

在 Orca 中打开新目录。运行 `git rev-parse --show-toplevel` 和 `git status -sb`，核对目标仓。向新 Agent 明示 Workspace 根路径、任务文件、目标仓 AGENTS、基础 SHA、依赖契约和验证命令。AI 工具不保证自动读取父仓技能。子任务结束记录变更前后 SHA，审核用独立检出，不能依赖实现者未提交的文件。

## 新执行者默认设置

Bot 默认值用于未来对话和自动化。新工作树启动执行者、已有树另开执行者、重试或接替时，在启动命令中显式传入以下参数。按任务所属角色选择，负责人另有指定时以当次要求为准。

| 角色 | 启动参数 |
|---|---|
| `gs-code` | `--agent codex --model crab/gpt-6.2-sol --effort high` |
| `gs-review` | `--agent opencode --model magpie/crab/deepseek-v4.1-flash --effort high` |
| `gs-lead` | `--agent codex --model crab/gpt-6.3-astra --effort high` |
| `gs-visual` | `--agent codex --model crab/gpt-6.3-astra --effort high` |

OpenCode 先准备好独立工作树，再对已有树调用 `worker-start`。核对启动回执中的工具、模型和推理强度；选择不可用时报告具体限制。续接原会话沿用其实际设置，不为切换默认值中断在跑的任务。

## 额度暂停

额度耗尽导致聊天或执行者暂停时，保留工作树、未提交修改和已有证据，记录受影响的角色、事项和最后成功步骤。通知负责人在哪个主聊天或任务上手动恢复。不要自动重试、定时唤醒、另开聊天或启动替代执行者。补充额度本身不等于已经恢复。

负责人确认手动恢复后，先查主聊天、关联事项、实际执行者和远端提交。已有结果直接核验，仍在执行的任务不重复派工。仅在明确是临时网络错误而非额度用尽时，才等待后重试。

## 主线交付

开发阶段，作者验证后直接快进推送到目标仓 `main`，不等待 PR 审批。协调者按远端提交核对 CI，安排独立复核。修复由原作者追加提交。网络超时先查远端，避免重复推送或覆盖他人工作。

Science 发布前可在隔离副本固定两仓提交，预演公开接口。只提交能独立复现的材料，不将本机路径写入 Lab 主线。发布仍需本人确认。发布后先在空项目安装，再升级 Lab 并按[反馈记录](../feedback/README.md)复测。

下一轮首次交接时，Science 作者先同步子仓 `AGENTS.md` 的英文默认、中文跳转和关键稿按需送审规则；Lab 作者核对五模式范围与发布依赖，隔离预演不改变主线依赖。子仓规则更新随对应任务按提交复核。

## 发布交接

主线推送、Mooncakes 发布、应用接入分别验收。项目作者维护各仓 `scripts/release.mbtx` 和 `AGENTS.md`；交回模块名、版本、完整 SHA、CI、实包清单及离线反例。审核者不触发上传。协调者按[固定脚本](../engineering/release.md#固定脚本)逐仓记录授权范围和结果。

## 规则变更与功能交接

只有 Science、Lab、Workspace 三份根 README 和 Science、Lab 两份申报讨论稿由 `gs-lead` [集中交给 Writer](writing.md)。其余文档、图注、清单和报告均由原作者直接维护。复核者检查改稿有没有改变原意。

复杂代码交接时附 [MoonBit 验证记录](../moonbit/proof.md)：说明实际函数、运行时检查、可执行规格、证明目标及反例。证明受限时保留最小诊断和确定性复测命令。复核者检查前提是否成立，图像与浮点另列证据。

- 每次改规则，先标明影响哪些仓库与角色。同步 Workspace 的 `AGENTS.md`、对应专题和受影响项目文档，检查 [Bot 说明及各角色 SOUL.md](../../bots/README.md)。相关 Bot 各自在本地更新长期记忆，交接时只说明同步状态，不上传记忆内容。复核时查找仍在引用旧规则的入口。
- 功能交付说明选图理由，采用时附源文件、提交、尺寸、压缩前后字节数和读图结论。没有合适素材时说明缺口。后续功能变更要核对相关 README 和功能页。详见[选图与压缩](../verification/visual.md#文档配图)。

交接示例：`GS-001 · science@<SHA> · 几何包 · 90° 解析用例通过 · 离轴采样待验证 · 下一步由 gs-review 复算`。状态变化时更新任务，协调者同步摘要。没有运行证据的步骤写“未验证”。
