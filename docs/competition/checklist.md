# 2026 年 12 月 · 申报和验收

[月赛资料](README.md) · [版本发布](../engineering/release.md) · [发布与版本](../releases/README.md)

[12 月报名表](https://bxup9uklfcb.feishu.cn/share/base/form/shrcnWUMlgpbwHaXgzV7HmNhNhg) · [章程](https://bxup9uklfcb.feishu.cn/wiki/Dx4Bwd6D1i3GfHkajQCcF7SznEd) · [12 月执行规则记录](https://github.com/Milky2018/osc2026-guide/blob/a8ce738b2832647ba5c34dbf9cda078d4d9ffab3/references/2026-09-12-hackathon-research.md) · [格式与样本](proposal.md)

采用 12 月 11 日核对的当月执行口径。通用章程的组队、项目数、自动参与评优及旧金额有不同表述，提交时按当月表单与主办方最新答复复核。12 月个人参赛，最多申报 3 项，激励每人最多计 1 项。报名和验收均截至 **2026-12-31 23:59 北京时间**。12 月 23 日按 [Science](https://github.com/pu-007/gaborsight-science) 与 [Lab](https://github.com/pu-007/gaborsight-lab) 两项分别准备。每份只填对应的公开 GitHub 仓库，不要求 Gitlink。

12 月 24 日，负责人确认申报已完成。12 月 28 日，负责人确认 GaborSight 项目初审通过。两项的通知细节、赛事终验和奖励状态待确认。以下保留提交前自查和证据，勾选记录对应 12 月 23 日。

## 12 月 23 日自查

当时两份[讨论稿](README.md)均有三个完整的预期场景、项目方向、原作和本仓链接。正式稿须由本人独立撰写。章程 §5.1 将 Mooncakes 发布列在验收阶段，当日两个项目已[发布并验证下载](../engineering/release.md#首次发布)。

| 核对项 | Science | Lab |
| --- | --- | --- |
| 实际需求与独立贡献（§4.1、§5.1） | 给实验开发者独立调用的刺激、视角换算、应答转移。用六连对和单位反例说明为何重写 | 面向实际使用者的全屏校准、练习、恢复、下载。核心贡献是应用状态与操作流程，不重复计算库的成果 |
| 可运行示例与测试（§5.1） | 七组合成图共 42,461 个灰度码匹配，四后端各 93 项测试，22 个证明目标 | 默认预览和校准，25 项 JS 测试。单图正式任务只在[固定源码组合](../../tasks/active/GS-012.md#从练习到分频结果)验证，非默认入口 |
| 主要承诺与不足 | 计划和单步规则可用；侧翼布局、阈值估计、模拟观察者尚不能完整运行 | 有可复现单图流程，但未依赖已发布的 Science 包，其他四模式未完成。默认预览不能替代完整演示 |
| 开源与来源（§7） | [MIT 和原作范围](https://github.com/pu-007/gaborsight-science/blob/1c5ae7764b2d479d2c2916fbb76e544935b936f0/docs/provenance.md)，自建合成算例 | [MIT、原作与 Rabbita 许可](https://github.com/pu-007/gaborsight-lab/blob/3c6e4a7c5fba1712310aa4761df337398a4d0837/README.md)。当前发的是源码；分发编译产物时另核 Apache-2.0 声明 |

两个项目都不能仅凭测试数判断通过。首发树中剔除示例、测试、空行和整行注释后，`.mbt` 粗计约 1,079 行与 2,426 行（含声明和绑定，非官方有效行数）。规模只作参考，优先补真实可复用场景，不为行数扩写。

## 提交记录

表单第 8 项仍写“不少于 10 个有效 commits”。按 12 月 11 日主办方确认的执行口径，新项目可以零提交报名，验收时核实实际成果。不做空提交、重复提交或无意义拆分。

截至 12 月 23 日，两个公开仓库的默认分支均为 `main`。在各自完整克隆中运行 `git log --no-merges --stat <提交> -- '*.mbt'`，可按改动核对下表。统计包含测试，不等于主办方认定的有效提交数。

| 仓库及核对版本 | 非合并提交总数 | 涉及 `.mbt` | 实质改动举例 |
| --- | ---: | ---: | --- |
| [Science `1c5ae77`](https://github.com/pu-007/gaborsight-science/commits/1c5ae7764b2d479d2c2916fbb76e544935b936f0/) | 33 | 17 | 间距和阶梯规则、灰度帧、两时段计划 |
| [Lab `3c6e4a7`](https://github.com/pu-007/gaborsight-lab/commits/3c6e4a7c5fba1712310aa4761df337398a4d0837/) | 30 | 17 | 校准、跨重启恢复、历史导出、单图演示 |

## 提交前由本人核对

- [ ] 按[申报素材](brief.md)分别核对每份讨论稿中的至少三种场景、TypeScript + Vue 原作、MoonBit 重写范围与实验证据；逐个检查三个首页之间的六条链接及介绍。
- [ ] 每项由本人独立写一页以内的 Markdown，不使用 AI 编写，逐项区分已复现的成果和计划。清楚说明痛点、三种完整场景、通用性、技术取舍、实现范围、测试文档、交付目标与本项仓库链接。讨论稿不能冒充本人定稿。联系方式仅填表单。
- [ ] 如实区分已有基础和本期贡献。据作者说明，原作未作为 MoonBit 作品申报，原基准没有根许可证，归档时原创代码采用 MIT。交代重写范围和排除资产。新项目最终认定由主办方决定。
- [x] 12 月 23 日首发前以 `moon search <关键词> --limit 5` 核对：`psychophysics`、`amblyopia`、`visual acuity` 无结果，`staircase` 仅见 SSH 项目。`gabor` 包括 [图像滤波](https://mooncakes.io/docs/walkzzz/image.process) 和 [信号变换](https://mooncakes.io/docs/hwlxmm/dsp)，`vision training` 也返回机器学习项目。在这些结果中未见覆盖相同实验流程的成熟项目，不据此宣称绝对首创。
- [ ] 如有意参与季度评选，在报名时勾选。用同一 GitHub 账号登录 MoonBit365 领取符合条件的激励。MoonBit365、Mooncakes、GitHub 各自独立。12 月口径为初审 300 元等值 MoonBit365 Token，验收另 500 元现金，非本项目收益承诺。
- [ ] 在两份正式稿中分别写清本期交付、明确不做的内容和检验方法。核实 Lab 作为应用单独申报的适用性；公开源码包不等于上线网站。提交后按报名提示加入通知群并查收两项审核邮件。

## 交付核查

**12 月 31 日复核**　以下勾选保留 12 月 23 日自查状态。公开提交的九项结果分别见 [Science](acceptance-matrix-science.md) 和 [Lab](acceptance-matrix-lab.md)。Science 默认 22 个证明目标通过，附加机器整数模型有 2 个超时。Lab 主 CI 单图失败，7 个后续功能步骤跳过。两仓 `0.6.0` 的安装和发布证据见[版本索引](../releases/README.md#安装勘误)。

- [x] 两仓均为公开 `main`，根目录有 MIT 许可，提交历史和来源说明可追溯。本人仍需在表单核对账号和实际贡献。
- [x] 首发提交均以 MoonBit 实现核心功能，`moon check`、`moon build`、`moon test`、严格警告、格式及[两仓主线 CI](../engineering/release.md#首次发布)通过。CI 不覆盖所有隔离演示。
- [ ] 独立克隆 Science，照 README 跑刺激和应答示例；再核 Lab 默认预览和固定源码演示中的恢复、导出。检查无阈值时的原因。逐项列出申报范围变化和未完成项。
- [x] 两个 `0.1.0` 已逐包核对内容、服务端版本、空模块安装和源码一致性。见[首发记录](../engineering/release.md#首次发布)。
- [ ] 交付前按正式承诺逐项检查文档和可运行结果，复查生成材料与样例授权、第三方许可、署名及赛事展示条款（§7）。
- [ ] Lab 依赖已发布库，按[反馈记录](../feedback/README.md)复查真实问题、库修改与应用复测。三轮是项目自定目标，源码预演和发布包复测分列。核五模式从空档案到导出、恢复和重算的证据。

## 下一阶段验收矩阵 · 2026-12-29

分别为两个项目建立可逐项核对的验收矩阵：[Science](acceptance-matrix-science.md) · [Lab](acceptance-matrix-lab.md)。每个矩阵记录阶段三九项标准与季度四项维度的当前状态、已有证据、对应提交、复现命令、公开链接、仍存问题、解决办法和验收条件。P4（2026-12-30）Science `0.6.0` 已按授权正式发布并独立 verify；P5（2026-12-30）Lab `0.6.0` 已从授权固定源 `12fa035` 正式发布（注册表 206 文件、压缩 4,371,898 字节、SHA-256 `4dcd82a0…`），并启用/部署 GitHub Pages 在线 Demo：<https://pu-007.github.io/gaborsight-lab/>（`build_type=workflow`、自动构建部署与公网验证）；三仓 About/Website/Topics/README 已更新，旧工作树已按规范安全清理。P5 主任务自身未创建 GitHub Release 或标签；P5-B 随后为 Science 与 Lab 创建 annotated `v0.6.0` 标签与 GitHub Release，详见[发布与版本](../releases/README.md)。未提交赛事终验/获奖申请。[P5 记录](../../tasks/active/GS-017.md)。

季度评审可参考此前公布的四项维度整理证据。工程深度看可用流程，技术贡献看科学设计与 MoonBit 实现，生态增量看独立复用，验证能力看失败反例、修正和自动化结果。先前季度的权重不作为 12 月硬性规则。
