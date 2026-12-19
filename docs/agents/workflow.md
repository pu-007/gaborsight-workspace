# 任务、worktree 与上下文交接

[协作目录](README.md) · [PR 操作](../engineering/github-cli.md) · [进度](../../PROGRESS.md)

协调者先从 `scripts/status.sh` 和清单核对当前分支，记录需求、验收判据、独立参考、可写路径与依赖版本。一个任务一位写入者，多个任务共享公开类型、`moon.mod`、同一 `moon.pkg` 或导出协议时串行修改。父仓忽略子仓，复制 Workspace worktree 不会带上活动源码。

```sh
git -C gaborsight-science fetch origin main
git -C gaborsight-science worktree list
git -C gaborsight-science worktree add -b feat/GS-001 ../.worktrees/GS-001 origin/main
moon -C .worktrees/GS-001 tree
```

在 Orca 中打开新目录。运行 `git rev-parse --show-toplevel` 和 `git status -sb`，核对目标仓。向新 Agent 明示 Workspace 根路径、任务文件、目标仓 AGENTS、基础 SHA、依赖契约和验证命令。AI 工具不保证自动读取父仓技能。子任务结束记录变更前后 SHA，审核用独立检出，不能依赖实现者未提交的文件。

跨仓接口按 Science PR → 版本发布 → 空项目安装 → Lab 升级与联调 → Workspace 证据顺序推进。每一步都能独立失败。重试前核对上次副作用，遇到网络超时先查远端分支、PR 或版本。保存实际失败原因，避免重复发布或覆盖他人分支。

## 规则变更与功能交接

- 每次改规则，先标明影响哪些仓库与角色。同步 Workspace 的 `AGENTS.md`、对应专题和受影响项目文档，检查 [Bot 说明及各角色 SOUL.md](../../bots/README.md)。相关 Bot 各自在本地更新长期记忆，交接时只说明同步状态，不上传记忆内容。复核时查找仍在引用旧规则的入口。
- 功能交付说明选图理由，采用时附源文件、提交、尺寸、压缩前后字节数和读图结论。没有合适素材时说明缺口。后续功能变更要核对相关 README 和功能页。详见[选图与压缩](../verification/visual.md#文档配图)。

交接示例：`GS-001 · science@<SHA> · 几何包 · 90° 解析用例通过 · 离轴采样待验证 · 下一步由 gs-review 复算`。状态变化时更新任务，协调者同步摘要。没有运行证据的步骤写“未验证”。
