# GaborSight 文档地图

[项目首页](../README.md) · [当前进度](../PROGRESS.md) · [阶段目标](../GOALS.md) · [维护约定](../AGENTS.md)

| 读者与问题 | 阅读顺序 | 最后核对 |
|---|---|---|
| 当前状态与下一阶段 | [阶段状态](../GOALS.md#当前阶段验收) · [后续规划](../GOALS.md#后续规划) | [单图源码复验](../tasks/active/GS-012.md#从练习到分频结果) · [应用反馈](feedback/README.md) · [申报记录](competition/README.md) |
| 准备申报素材 | [BioSeqs 参考、MoonBit 与 Orca 工程实例](competition/brief.md) | [十二月规则](competition/checklist.md) |
| 准备赛事验收 | [Science 验收矩阵](competition/acceptance-matrix-science.md) · [Lab 验收矩阵](competition/acceptance-matrix-lab.md) | 2026-12-30 P5 发布与在线 Demo |
| P2 跨模块集成与验收 | [任务记录 P2 集成与联合验收](../tasks/active/GS-014.md#p2-集成与联合验收) · [Lab 配置](https://github.com/pu-007/gaborsight-lab/blob/main/docs/experiment-configuration.md) · [历史中心](https://github.com/pu-007/gaborsight-lab/blob/main/docs/history.md) · [备份恢复](https://github.com/pu-007/gaborsight-lab/blob/main/docs/backup-and-restore.md) | [P2 质量矩阵](https://github.com/pu-007/gaborsight-lab/blob/main/docs/quality-matrix.md) · [进度](../PROGRESS.md#p2-分支集成与联合验收--12-月-29-日) |
| 刚接触项目，为什么四个仓库 | [条纹、间距与术语图解](project/README.md) → [范围决策](decisions/README.md) | [版本清单](../repositories.tsv) |
| 想理解项目为什么这样演进 | [项目演进](story/evolution.md) → [工程案例](cases/README.md) | [评审证据导航](competition/evidence-navigation.md) |
| 用 MoonBit / AI Agent 协作开发 | [官方 Skills 与 AI 原生开发](moonbit/ai-native.md) → [协作方式](collaboration.md) | [官方技能安装](moonbit/skills.md) |
| 首次浏览或按维度找评审证据 | [在线 Demo](https://pu-007.github.io/gaborsight-lab/) · [评审证据导航](competition/evidence-navigation.md) · [三分钟介绍](competition/three-minute-introduction.md) · [十分钟演示](competition/ten-minute-demo.md) · [四维证据](competition/quarterly-evidence.md) | 公网在线体验 · 十分钟路径 · 四项维度 · 仍未完成范围 |
| 查看 0.6.0 发布说明 | [Science 0.6.0（已发布）](releases/science-0.6.0-draft.md) · [Lab 0.6.0（已发布）](releases/lab-0.6.0-draft.md) | 两者均已发布；在线 Demo 已部署 GitHub Pages；未创建 GitHub Release/标签 |
| 想使用通用库 | [架构](architecture/README.md) → [Science 文档](https://github.com/pu-007/gaborsight-science/blob/main/docs/README.md) | 运行 `moon -C gaborsight-science run examples/spacing` |
| 想做长期训练 | [五模式目标](project/training.md) → [数据流](architecture/contracts.md) | [Lab 实际能力](https://github.com/pu-007/gaborsight-lab#readme) |
| 接手一个任务 | [任务索引](../tasks/README.md) → [Windows 开发与 WSL 复核](agents/workflow.md#windows-开发与-wsl-复核) → [MoonBit 工具](moonbit/README.md) | [验收方法](verification/README.md) |
| 接手 MoonBit 365 | [Windows 原生环境与迁移说明](moonbit365-handoff.md) | [候选与阶段证据](../tasks/active/GS-014.md#三模式候选与-windows-迁移) |
| 回查 0.5.0 历史证据 | [0.5.0 阶段审核交接](agents/orca-review-handoff-20261229.md) | [发布记录](engineering/release.md#science-050-发布--2026-12-29) |
| 复核主线提交或发版 | [核对提交号与 CI](engineering/github-cli.md) → [独立复核](agents/review.md) | [真实应用反馈](feedback/README.md) |
| 了解月赛选题 | [申报与验收](competition/README.md) → [填写格式与 Moon ELK 样本](competition/proposal.md) | 核对承诺与当前状态 |
| 准备 README、指南、申报材料或阶段报告 | [写作与自查](agents/writing.md) | 拿一个例子检查读者能否照做并看懂结果 |

约定由所属仓维护。科学公式以 Science 为准，产品需求在 Lab，跨仓流程与版本记录在 Workspace。原有 [架构页](architecture.md)、[MoonBit 实测表](moonbit.md)、[协作页](collaboration.md) 保留稳定入口。新文档应从上一级可达，并提供返回路径和验证入口。
