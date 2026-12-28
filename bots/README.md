# Orca 常驻协调与任务分工

[gs-lead](gs-lead/SOUL.md) 是 GaborSight 唯一常驻 Bot，负责确定优先级、划分工作树与任务范围、验收证据和维护 Workspace 进度。它用 Orca `worker-start` 直接分派新任务，用 `send` 续接已有执行者。

| 分工 | 交接 |
| --- | --- |
| code | 在指定工作树实现，提交 SHA、差异、反例和复跑命令。每棵树仅一位写入者。 |
| review | 在独立工作树按固定 SHA 只读复算，记录结论、阻断与未验项。 |
| visual | 实际操作并读图，记录所看文件、环境、输入、观察位置与结论。 |

启动前按[工作流](../docs/agents/workflow.md#新执行者默认设置)核对模型、工作树和写入者，启动后核对回执。额度耗尽时[保留现场并请负责人手动恢复](../docs/agents/workflow.md#额度暂停)。

Git 跟踪 `gs-lead/SOUL.md`。本地记忆、技能、工具配置和 Orca 生成的文件由 Git 忽略。Bot 的注册和项目绑定由负责人在 Orca 管理。项目外 Bot 由各自的所有者维护。

[工作区](../README.md) · [阶段目标](../GOALS.md) · [协作指南](../docs/agents/README.md) · [Orca 配置](../docs/agents/orca.md)
