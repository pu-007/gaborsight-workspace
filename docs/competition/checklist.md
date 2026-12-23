# 2026 年 12 月 · 申报和验收

[月赛资料](README.md) · [版本发布](../engineering/release.md)

[12 月报名表](https://bxup9uklfcb.feishu.cn/share/base/form/shrcnWUMlgpbwHaXgzV7HmNhNhg) · [章程](https://bxup9uklfcb.feishu.cn/wiki/Dx4Bwd6D1i3GfHkajQCcF7SznEd) · [12 月执行规则记录](https://github.com/Milky2018/osc2026-guide/blob/a8ce738b2832647ba5c34dbf9cda078d4d9ffab3/references/2026-09-12-hackathon-research.md) · [格式与样本](proposal.md)

采用 12 月 11 日核对的当月执行口径。通用章程的组队、项目数、自动参与评优及旧金额有不同表述，提交时按当月表单与主办方最新答复复核。12 月个人参赛，最多申报 3 项，激励每人最多计 1 项。报名和验收均截至 **2026-12-31 23:59 北京时间**。拟分别申报 [Science](https://github.com/pu-007/gaborsight-science) 与 [Lab](https://github.com/pu-007/gaborsight-lab)。每份只填对应的公开 GitHub 仓库，不要求 Gitlink。

## 提交记录

表单第 8 项仍写“不少于 10 个有效 commits”。按 12 月 11 日主办方确认的执行口径，新项目可以零提交报名，验收时核实实际成果。不做空提交、重复提交或无意义拆分。

截至 12 月 23 日，两个公开仓库的默认分支均为 `main`。在各自完整克隆中运行 `git log --no-merges --stat <提交> -- '*.mbt'`，可按改动核对下表。统计包含测试，不等于主办方认定的有效提交数。

| 仓库及核对版本 | 非合并提交总数 | 涉及 `.mbt` | 实质改动举例 |
| --- | ---: | ---: | --- |
| [Science `1c5ae77`](https://github.com/pu-007/gaborsight-science/commits/1c5ae7764b2d479d2c2916fbb76e544935b936f0/) | 33 | 17 | 间距和阶梯规则、灰度帧、两时段计划 |
| [Lab `3c6e4a7`](https://github.com/pu-007/gaborsight-lab/commits/3c6e4a7c5fba1712310aa4761df337398a4d0837/) | 30 | 17 | 校准、跨重启恢复、历史导出、单图演示 |

## 提交前由本人核对

- [ ] 按[交稿安排](brief.md)分别核对每份讨论稿中的至少三种场景、TypeScript + Vue 原作、MoonBit 重写范围与实验证据；逐个检查三个首页之间的六条链接及介绍。
- [ ] 每项由本人独立写一页以内的 Markdown，不使用 AI 编写，逐项区分已复现的成果和计划。清楚说明痛点、三种完整场景、通用性、技术取舍、实现范围、测试文档、交付目标与本项仓库链接。讨论稿不能冒充本人定稿。联系方式仅填表单。
- [ ] 如实区分已有基础和本期贡献。据作者说明，原作未作为 MoonBit 作品申报，原基准没有根许可证，归档时原创代码采用 MIT。交代重写范围和排除资产。新项目最终认定由主办方决定。
- [ ] 检查生态重合。12 月 18 日 `moon search psychophysics --limit 5` 未命中，`staircase` 仅见 SSH 项目。`gabor` 含 [图像处理](https://mooncakes.io/docs/walkzzz/image.process) 和 [DSP](https://mooncakes.io/docs/hwlxmm/dsp)，与实验刺激、应答状态和阈值估计的用途不同。提交前再查一次，避免绝对首创表述。
- [ ] 如有意参与季度评选，在报名时勾选。用同一 GitHub 账号登录 MoonBit365 领取符合条件的激励。MoonBit365、Mooncakes、GitHub 各自独立。12 月口径为初审 300 元等值 MoonBit365 Token，验收另 500 元现金，非本项目收益承诺。
- [ ] 分别核对两项的新增贡献、提交记录、邮箱和初审反馈。向主办方确认 Lab 作为应用的验收与发布要求，不能以 Science 发布代替 Lab 交付。

## 交付核查

- [ ] 公开 `main`，主要贡献、账号和申报人一致，真实提交和已知限制可追溯。MIT、上游、依赖与夹具来源完整，无未授权材料或患者资料。
- [ ] 核心实现使用 MoonBit，`moon check`、`moon test` 和持续集成的检查、构建、测试通过。附严格警告、格式、接口、性能、跨后端和回归结果。行数只作参考。
- [ ] 独立克隆 Science，照 README 跑刺激和应答示例；再核 Lab 默认预览和固定源码演示中的恢复、导出。检查无阈值时的原因。逐项列出申报范围变化和未完成项。
- [ ] `moon package --list` 检查内容。本人登录、确认账号和发布范围后运行 `moon publish --dry-run`。正式发布后在新项目 `moon add` 安装核验，附 Mooncakes 版本链接。
- [ ] Lab 依赖已发布库，按[反馈记录](../feedback/README.md)复查真实问题、库修改与应用复测。三轮是项目自定目标，源码预演和发布包复测分列。核五模式从空档案到导出、恢复和重算的证据。

季度评审可参考此前公布的四项维度整理证据。工程深度看可用流程，技术贡献看科学设计与 MoonBit 实现，生态增量看独立复用，验证能力看失败反例、修正和自动化结果。先前季度的权重不作为 12 月硬性规则。
