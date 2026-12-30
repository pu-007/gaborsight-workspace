# GaborSight 文档地图

[项目首页](../README.md) · [在线 Demo](https://pu-007.github.io/gaborsight-lab/) · [发布与版本](releases/README.md) · [品牌与封面](branding/README.md) · [当前进度](../PROGRESS.md) · [开发约定](../AGENTS.md)

## 按任务找入口

- **第一次进入：** [项目首页](../README.md) → [在线 Demo](https://pu-007.github.io/gaborsight-lab/) → [视觉科学画廊](https://pu-007.github.io/gaborsight-lab/gallery/) → [品牌与封面](branding/README.md)。状态：0.6.0 已发布；P6 视觉升级与品牌返工已集成，三张封面为最终稿，Lab 视觉画廊已上线；P6.1 与 P6.2 本地候选尚未推送/部署，见[任务记录](../tasks/README.md)。
- **核对正式版本、标签和产物：** [发布与版本](releases/README.md) → [GitHub Release 溯源](releases/github/release-manifest.md) → [工程发布记录](engineering/release.md)。Science/Lab `0.6.0`、annotated `v0.6.0`、GitHub Release、Lab Pages 实际部署 `dc51642`（P5 当时部署 `48de18a`）。
- **品牌规范与科学图版：** [品牌与 Social Preview](branding/README.md) → [视觉设计规范](branding/design-guide.md) → [重建脚本](../tools/branding/README.md) → [项目与术语](project/README.md)。三张最终社交封面、组合预览、真实素材溯源；[Lab 视觉科学画廊](https://pu-007.github.io/gaborsight-lab/gallery/) 已随 P6 部署上线。
- **使用 Science 或 Lab：** [组合架构](architecture/README.md) → [Science 文档](https://github.com/pu-007/gaborsight-science/blob/main/docs/README.md) / [中文入口](https://github.com/pu-007/gaborsight-science/tree/main/docs/zh-CN) → [Lab 首页](https://github.com/pu-007/gaborsight-lab#readme) / [训练说明](https://github.com/pu-007/gaborsight-lab/blob/main/docs/training.md)。发布包 `0.6.0` 安装与示例、Lab 本地构建和在线 Demo。
- **刚接触项目，为什么四个仓库：** [条纹、间距与术语图解](project/README.md) → [范围决策](decisions/README.md) → [版本清单](../repositories.tsv)。
- **理解项目为何这样演进：** [项目演进](story/evolution.md) → [工程案例](cases/README.md) → [问题簿](verification/incidents.md)。保留失败反例、修复与未验证边界。
- **核对科学方法、证明与数值：** [验证矩阵](verification/README.md) → [数值验证](verification/numerical.md) → [证明范围与 Windows 限制](moonbit/proof.md) → [视觉复核](verification/visual.md)。22 个 Z3 目标、独立 Python/NumPy 参考、合成数据边界。
- **评审证据与赛事展示：** [评审证据导航](competition/evidence-navigation.md) → [三分钟介绍](competition/three-minute-introduction.md) → [十分钟演示](competition/ten-minute-demo.md) → [四维证据](competition/quarterly-evidence.md) → [验收矩阵 Science](competition/acceptance-matrix-science.md) / [Lab](competition/acceptance-matrix-lab.md)。公网在线体验、发布与 Release 已补齐；终验与外部采用未确认。
- **回查赛事申报与历史材料：** [赛事目录](competition/README.md) → [申报与验收清单](competition/checklist.md) → [格式与 Moon ELK 样本](competition/proposal.md)。12 月申报已完成（本人撰稿）；正式稿不由 AI 代写。
- **用 MoonBit / AI Agent 协作：** [MoonBit 定位与分层验证](decisions/0003-moonbit-first.md) → [官方 Skills 与 AI 原生开发](moonbit/ai-native.md) → [协作方式](collaboration.md) → [任务与工作树](agents/workflow.md) → [MoonBit 工具](moonbit/README.md)。固定版本技能、唯一写入者、Windows/WSL 分工。
- **接手任务或维护文档：** [任务索引](../tasks/README.md) → [Windows 开发与 WSL 复核](agents/workflow.md#windows-开发与-wsl-复核) → [审核](agents/review.md) → [切换开发与推送](engineering/github-cli.md)。本地验证命令与发布授权边界。
- **阶段记录与历史入口：** [P2 集成](../tasks/active/GS-014.md#p2-集成与联合验收) · [P4 Science 发布](../tasks/active/GS-016.md) · [P5 发布与在线展示](../tasks/active/GS-017.md) · [P6 视觉升级与集成记录](../tasks/active/GS-018.md) · [P6.1 本地集成](../tasks/active/GS-019.md) · [P6.2 月赛快照收尾](../tasks/active/GS-020.md) · [P6 Orca 交接](agents/handoffs/P6-orca-review.md) · [真实应用反馈](feedback/README.md) · [0.5.0 历史交接](agents/orca-review-handoff-20261229.md)。阶段记录归档，不作为当前状态；当前状态见[开发状态索引](agents/development-status.md)。
- **接手 MoonBit 365：** [Windows 原生环境与迁移说明](moonbit365-handoff.md)。

约定由所属仓维护。科学公式以 Science 为准，产品需求在 Lab，跨仓流程、发布溯源与展示记录在 Workspace。原有 [架构页](architecture.md)、[MoonBit 实测表](moonbit.md)、[协作页](collaboration.md) 保留稳定入口。新文档应从上一级可达，并提供返回路径和验证入口。
