# 2026 年 12 月 · 申报和验收

[月赛资料](README.md) · [版本发布](../engineering/release.md)

[12 月报名表](https://bxup9uklfcb.feishu.cn/share/base/form/shrcnWUMlgpbwHaXgzV7HmNhNhg) · [章程](https://bxup9uklfcb.feishu.cn/wiki/Dx4Bwd6D1i3GfHkajQCcF7SznEd) · [12 月执行规则记录](https://github.com/Milky2018/osc2026-guide/blob/a8ce738b2832647ba5c34dbf9cda078d4d9ffab3/references/2026-09-12-hackathon-research.md) · [一页草稿](proposal.md)

采用 12 月 11 日核对的当月执行口径。通用章程的组队、项目数、自动参与评优及旧金额有不同表述，提交时按当月表单与主办方最新答复复核。12 月个人参赛，最多申报 3 项，激励每人最多计 1 项。报名和验收均截至 **2026-12-31 23:59 北京时间**。本项目只报 [Science](https://github.com/pu-007/gaborsight-science)，申请新生态项目方向。Lab 是专门开发的下游应用，Workspace 展示工程过程，Archive 是原作。月赛只需公开 GitHub 地址。

## 提交前由本人核对

- [ ] [当前阶段目标](../../GOALS.md#当前阶段验收)完成后，按[交稿安排](brief.md)请 Writer 使用 `$osc2026-guide` 和 `qu-ai-wei` 起草讨论稿。复核新旧版本分界、三种场景、原作归属与证据后，由本人撰写正式稿。

- [ ] 核对申报书中的成果能否从所列版本复现，保留计划与实测的区别，由本人定稿。

- [ ] 亲自写一页 Markdown。清楚说明痛点、三种完整场景、通用性、技术取舍、实现范围、测试文档、交付目标与唯一参赛链接。讨论稿不能冒充本人定稿。联系方式仅填表单。
- [ ] 如实区分已有基础和本期贡献。据作者说明，原作未作为 MoonBit 作品申报，原基准没有根许可证，归档时原创代码采用 MIT。交代重写范围和排除资产。新项目最终认定由主办方决定。
- [ ] 检查生态重合。12 月 18 日 `moon search psychophysics --limit 5` 未命中，`staircase` 仅见 SSH 项目。`gabor` 含 [图像处理](https://mooncakes.io/docs/walkzzz/image.process) 和 [DSP](https://mooncakes.io/docs/hwlxmm/dsp)，与实验刺激、应答状态和阈值估计的用途不同。提交前再查一次，避免绝对首创表述。
- [ ] 如有意参与季度评选，在报名时勾选。用同一 GitHub 账号登录 MoonBit365 领取符合条件的激励。MoonBit365、Mooncakes、GitHub 各自独立。12 月口径为初审 300 元等值 MoonBit365 Token，验收另 500 元现金，非本项目收益承诺。
- [ ] 本人核对提交记录、邮箱和初审反馈。允许尚无代码时申报，无需为提交数制造空提交。

## 交付核查

- [ ] 公开 `main`，主要贡献、账号和申报人一致，真实提交和已知限制可追溯。MIT、上游、依赖与夹具来源完整，无未授权材料或患者资料。
- [ ] 核心实现使用 MoonBit，`moon check`、`moon test` 和持续集成的检查、构建、测试通过。附严格警告、格式、接口、性能、跨后端和回归结果。行数只作参考。
- [ ] 独立克隆 Science，照 README 跑示例和主要场景。核对可用阈值、无效记录、恢复、导出。逐项列出申报范围变化和未完成项。
- [ ] `moon package --list` 检查内容。本人登录、确认账号和发布范围后运行 `moon publish --dry-run`。正式发布后在新项目 `moon add` 安装核验，附 Mooncakes 版本链接。
- [ ] Lab 依赖已发布库，按[反馈记录](../feedback/README.md)复查真实问题、库修改与应用复测。三轮是项目自定目标，源码预演和发布包复测分列。核五模式从空档案到导出、恢复和重算的证据。

季度评审可参考此前公布的四项维度整理证据。工程深度看可用流程，技术贡献看科学设计与 MoonBit 实现，生态增量看独立复用，验证能力看失败反例、修正和自动化结果。先前季度的权重不作为 12 月硬性规则。
