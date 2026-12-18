# Orca 角色模板

[工作区](../README.md) · [协作指南](../docs/agents/README.md) · [Orca 创建与更新](../docs/agents/orca.md)

每个目录只提供一个可读的 `SOUL.md`。使用 Orca 的 Bots 面板创建后，将对应模板填入该 Bot 的 Soul。仓库目录本身不会自动注册角色。首轮给它指定任务、仓库目录与提交。

| 模板 | 输入 | 交接 |
|---|---|---|
| [gs-lead](gs-lead/SOUL.md) | 需求和版本清单 | 任务边界、当前进度、复盘与清理建议 |
| [gs-code](gs-code/SOUL.md) | 一项已限定范围的任务 | 实现、回归、数据和待审 SHA |
| [gs-review](gs-review/SOUL.md) | SHA、契约与反例 | 独立科学和工程结论 |
| [gs-visual](gs-visual/SOUL.md) | 可运行界面或刺激图与参数 | 可复查的交互与图像观察 |

默认只启用本次需要的角色。需要维护者确认的操作直接列为待办。在 Orca 中配置相应的工具权限，模板文字本身不能提供进程隔离或访问控制。
