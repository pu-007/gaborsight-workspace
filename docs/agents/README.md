# Agent 协作入口

[文档地图](../README.md) · [顶层约定](../../AGENTS.md) · [Windows 开发与 WSL 复核](workflow.md#windows-开发与-wsl-复核)

1. 已分派的任务从当前协调会话和独立工作树开始。需要查 Orca 会话、命令或旧 Bot 背景时读 [Orca](orca.md)。
2. [任务和工作树](workflow.md) 说明分支、交接、异常网络和跨仓依赖。选用 [任务模板](../../tasks/TEMPLATE.md)。
3. [审查](review.md) 说明怎样复核主线上的具体提交。视觉变更另做[多模态检验](../verification/visual.md)。
4. [问题复盘和清理](maintenance.md) 将真实失败转成测试、文档和规范变更。当前记录在[问题簿](../verification/incidents.md)。
5. [写作与改稿](writing.md) 说明原作者如何写清技术结果，以及怎样核对改稿。
6. [当前开发状态索引](development-status.md) 汇总实时三仓主线、活动工作树、P6 完成状态与下一步；接手或更换主对话时先读该页，再读 [GS-018](../../tasks/active/GS-018.md) 的任务清单与验收门槛。
7. [P6 Orca 交接文档](handoffs/P6-orca-review.md) 是交给 Orca gs-lead 独立验收的统一入口：最终版本与发布/部署区分、并行任务与合入清单、产品与视觉变化、页面地图、设计系统、科学正确性、验证命令、问题与反例、截图索引和独立复核顺序。
