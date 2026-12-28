# 任务、worktree 与上下文交接

[协作目录](README.md) · [主线推送](../engineering/github-cli.md) · [进度](../../PROGRESS.md)

## 直接分派

`gs-lead` 是唯一常驻协调者，直接用 Orca `worker-start` 发起任务。对同一工作的已有执行者，用 `send --to dispatch:<dispatch_id>` 交接或续跑。先查关联事项、现有执行者和工作树，确认各树只有一个写入者。共享公开类型、`moon.mod`、`moon.pkg` 或导出协议时串行修改。

启动前运行 `scripts/status.sh`，对照 `git worktree list` 与 `orca worktree ps`。核对目标仓、分支、HEAD、未提交改动和可写路径。任务说明包含 Workspace 根路径、目标仓 `AGENTS.md`、适用技能、依赖版本、输入、验收条件和验证命令。Workspace 的工作树只包含父仓内容，子仓任务要明确指定目标仓的树。

`orca orchestration worker-start --task <task_id> --worktree <selector>` 可在指定树上开启已建任务，临时任务用 `--spec-file` 提供任务说明，并追加下表对应的启动参数。新的独立代码工作树可由 `worker-start` 创建，指定目标仓和基础分支。review 使用与作者隔离的已有工作树，对固定提交只读复算，临时产物放在隔离目录。交回记录包含实际检出的 SHA 和复跑命令。

## 新执行者默认设置

| 分工 | 启动参数 | 核对重点 |
| --- | --- | --- |
| code | `--agent codex --model sevenai/gpt-6.2-sol --effort high` | 单一写入者，在分配路径先固定最小反例。 |
| review | `--agent opencode --model magpie/seven-ds/deepseek-v4.1-flash --effort high` | 用已有独立树，只读复核，先独立推导预期。 |
| visual | `--agent codex --model sevenai-6-3astra/gpt-6.3-astra --effort high` | 核对读图能力，交回实际操作和像素观察。 |

启动前在执行主机用 `orca agent models --agent <agent>` 查询模型，已有树可加 `--worktree <selector>`。新建、接替或获准重试时显式指定 agent、model、effort，按回执核对实际配置与工作树。配置缺失或不符时报告具体限制，等待负责人决定。续接原会话沿用其实际配置。

## 额度暂停

额度耗尽导致聊天或执行者暂停时，保留工作树、未提交修改和已有证据，记录受影响的角色、事项和最后成功步骤。通知负责人在哪个主聊天或任务上手动恢复。不要自动重试、定时唤醒、另开聊天或启动替代执行者。补充额度本身不等于已经恢复。

负责人确认手动恢复后，先查主聊天、关联事项、实际执行者和远端提交。已有结果直接核验，仍在执行的任务不重复派工。仅在明确是临时网络错误而非额度用尽时，才等待后重试。

## 主线交付

开发阶段，作者验证后直接快进推送到目标仓 `main`，不等待 PR 审批。协调者按远端提交核对 CI，安排独立复核。修复由原作者追加提交。网络超时先查远端，避免重复推送或覆盖他人工作。

Science 发布前可在隔离副本固定两仓提交，预演公开接口。只提交能独立复现的材料，不将本机路径写入 Lab 主线。发布仍需本人确认。发布后先在空项目安装，再升级 Lab 并按[反馈记录](../feedback/README.md)复测。

涉及子仓约束时按仓安排同步。Science 文档保留英文默认和中文入口，Lab 的五模式范围与发布依赖按实际验收进展更新。

## 发布交接

主线推送、Mooncakes 发布、应用接入分别验收。项目作者维护各仓 `scripts/release.mbtx` 和 `AGENTS.md`；交回模块名、版本、完整 SHA、CI、实包清单及离线反例。审核者不触发上传。协调者按[固定脚本](../engineering/release.md#固定脚本)逐仓记录授权范围和结果。

## 规则变更与功能交接

原作者维护公开文档和图注。需要协助时由 `gs-lead` [直接安排改稿与复核](writing.md)，复核者检查改稿后的原意、版本和证据。

复杂代码交接时附 [MoonBit 验证记录](../moonbit/proof.md)：说明实际函数、运行时检查、可执行规格、证明目标及反例。证明受限时保留最小诊断和确定性复测命令。复核者检查前提是否成立，图像与浮点另列证据。

- 每次改规则，先标明影响哪些仓库与角色。同步 Workspace 的 `AGENTS.md`、对应专题和受影响项目文档，检查 [Bot 说明与 gs-lead 的职责](../../bots/README.md)。本地记忆由负责人维护，交接只说明同步状态。复核时查找仍在引用旧规则的入口。
- 功能交付说明选图理由，采用时附源文件、提交、尺寸、压缩前后字节数和读图结论。没有合适素材时说明缺口。后续功能变更要核对相关 README 和功能页。详见[选图与压缩](../verification/visual.md#文档配图)。

交接示例：`GS-001 · science@<SHA> · 几何包 · 90° 解析用例通过 · 离轴采样待验证 · 下一步由 review worker 复算`。状态变化时更新任务，协调者同步摘要。没有运行证据的步骤写“未验证”。
