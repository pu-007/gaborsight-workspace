# 评审证据导航

[赛事目录](README.md) · [Science 验收矩阵](acceptance-matrix-science.md) · [Lab 验收矩阵](acceptance-matrix-lab.md) · [Workspace 首页](../../README.md) · [三分钟介绍](three-minute-introduction.md) · [十分钟演示](ten-minute-demo.md) · [四维证据](quarterly-evidence.md) · [项目演进](../story/evolution.md) · [工程案例](../cases/README.md) · [文档地图](../README.md)

本页给第一次接触 GaborSight 的评委一条最短路径：先知道去哪跑、看什么、怎样独立核对，再按四项维度查证据和边界。这里不虚构官方评分或第三方采用；项目状态以 [进度](../../PROGRESS.md) 和[版本清单](../../repositories.tsv) 为准。截至 2026-12-30：Science `0.6.0` 已正式发布（发布源 `9687f4c`，当前 main `14b5a68`），Lab Mooncakes 最新发布仍为 `0.5.0`，Lab `0.6.0` 候选在主线（`12fa035`）且已依赖注册表 Science `0.6.0`、接入对比敏感度；P4 完成 Science `0.6.0` 发布/verify/消费者接入与 Lab 升级复验，Lab 发布待单独授权；项目已通过赛事初审，不代表正式终验或获奖。

## 十分钟路径

1. **主仓库入口。** [Science](https://github.com/pu-007/gaborsight-science) 是可独立使用的 MoonBit 视觉心理物理库；[Lab](https://github.com/pu-007/gaborsight-lab) 是 MoonBit + Rabbita 浏览器应用；[Workspace](https://github.com/pu-007/gaborsight-workspace)（本仓）记录跨仓架构、失败样本、决策与复验；[Archive](https://github.com/pu-007/gaborsight-archive) 是只读历史初版（TypeScript + Vue），不参与构建。
2. **可运行示例。** 在 Science 固定提交根目录先跑最小算例并复算：
   ```sh
   moon run examples/spacing
   moon run examples/psychometric --target js | python3 validation/psychometric.py
   ```
   前者核对 6 cpd 下 3λ 为 0.5° 等间距换算；后者在固定种子与已知 Weibull 观察者下报告 7 次模拟试次、192 条拟合观测，拟合阈值约 `0.476011`。更多示例（三图、拥挤、移图、阶梯稳健性、对比敏感度、benchmark）与预期输出见 [Science 示例文档](https://github.com/pu-007/gaborsight-science/blob/8f8d24c37073edb30a62f2be5a947d1752fa401d/docs/examples.md)。Lab 在 WSL/Linux 克隆后执行 `moon update && moon check --deny-warn && moon test --target js --deny-warn && moon build`，用 `python3 -m http.server 4178 --bind 127.0.0.1` 打开页面；无头预览与质量回归见 [Lab 测试指南](https://github.com/pu-007/gaborsight-lab/blob/a7c861e5abd56699b3a636c6a0e132dc7e7817a9/docs/testing.md)。
3. **真实应用截图。** 下图来自 Lab 固定提交 `a7c861e`（同一图片自 `17271d4` 起未变）的 `tests/full_modes.py`：在 1440×900、DPR 1 的隔离无头 Chromium 中用合成作答完成三图「固定对比度调间距」完整实验（7 次有效作答达到 2 次反转），实际下载 JSON/CSV 并由独立 Python 复算后保存的页面。图片为 Lab 仓库 `docs/images/full-spacing-result.webp` 的副本，未修改内容（仅统一行尾为 LF）；原始参数、复跑脚本与图注见 [Lab 三图说明](https://github.com/pu-007/gaborsight-lab/blob/a7c861e5abd56699b3a636c6a0e132dc7e7817a9/docs/three-target.md)。

   ![三图完整实验（固定对比度调间距）结果页：有效 7 次、无效 0 次，阈值估计 2.738613λ，2 次反转，7 条会话历史与导出按钮。](../images/full-spacing-result.webp)

   *图注（ALT 已描述主要数值）：页面显示探索性估计说明与范围 2–8λ；阈值 2.738613λ 由 Science `staircase.Session` 的终止状态计算，历史保留逐次尝试的校准与条件。图源：Lab `a7c861e`，`tests/full_modes.py` 生成，1440×900 DPR 1 合成截图，WebP 质量 82。*
4. **核心科学方法。** 从 [项目与术语](../project/README.md) 理解 Gabor、cpd、λ/σ、2IFC、阶梯与阈值；从 [Science 方法](https://github.com/pu-007/gaborsight-science/blob/main/docs/methods.md) 与[验证](https://github.com/pu-007/gaborsight-science/blob/main/docs/validation.md)查公式、单位和已有对照；[侧向掩蔽](https://github.com/pu-007/gaborsight-science/blob/8f8d24c37073edb30a62f2be5a947d1752fa401d/docs/lateral-masking.md)解释为什么自适应侧翼间距被标为探索性；[五种训练模式](../project/training.md#五种模式的完成条件)说明每种模式呈现什么、怎样复查；[科学文档设计](../project/science-docs.md)给出英文/中文入口。`photometry.contrast_sensitivity` 已随 `0.6.0` 正式发布，Lab `0.6.0` 候选已通过它展示并导出单图/无侧翼对照的对比敏感度（不表示视力或临床结果）；已发布 `0.5.0` 仍不导出该接口。
5. **独立验证方式。** 数值用独立 Python 实现（`validation/`，标准库为主）从原始输入重算；离散规则在 Linux/WSL 与 CI 用 Z3 做形式化证明（当前 22 目标：frame 18、staircase 2、two_interval 2，见[证明报告与边界](../moonbit/proof.md)）；浏览器用 WSL/Linux 无头 Chromium 实际按键、下载与读图；Lab 用 `tests/full_mode_reference.py` 等独立重放导出字段并拒绝单字段篡改。Lab 还用 `tests/full_mode_reference.py`、`tests/integration_acceptance.py`、`tests/quality_all.py` 等核对导出复算、配置/历史/备份与跨标签协调；固定提交与复跑命令见[工程案例](../cases/README.md)及[反馈记录](../feedback/README.md)。
6. **CI 与开源许可。** 三个仓库均采用 MIT 许可（Lab 说明 Rabbita 为 Apache-2.0，分发编译产物需附相应声明）；来源与旧作范围见 [Workspace LICENSE](../../LICENSE) 与 Science [provenance](https://github.com/pu-007/gaborsight-science/blob/8f8d24c37073edb30a62f2be5a947d1752fa401d/docs/provenance.md)。CI 入口：[Workspace workflow](../../.github/workflows/docs.yml)、[Science CI](https://github.com/pu-007/gaborsight-science/blob/main/.github/workflows/ci.yml)、[Science heavy](https://github.com/pu-007/gaborsight-science/blob/main/.github/workflows/heavy.yml)、[Lab CI](https://github.com/pu-007/gaborsight-lab/blob/main/.github/workflows/ci.yml)、[Lab quality](https://github.com/pu-007/gaborsight-lab/blob/main/.github/workflows/quality.yml)。P2 集成后候选同提交 CI：Science `8f8d24c` 的 `52577638069`（成功）、Lab `a7c861e` 的 `52584560658` 与质量工作流 `52584560305`（均成功）；更早版本与逐项状态见[验收矩阵](acceptance-matrix-science.md)与[发布记录](../engineering/release.md)。
7. **发布与下游使用。** Mooncakes 上可安装 `pu-007/gaborsight-science@0.6.0`、`pu-007/gaborsight-science@0.5.0` 与 `pu-007/gaborsight-lab@0.5.0`；Lab `0.5.0` 正式依赖 Science `0.5.0`，Lab `0.6.0` 候选（未发布）已依赖注册表 Science `0.6.0` 并通过公开 API 调用阶梯、布局、拥挤、移图协议和对比敏感度换算。Science `0.6.0` 发布源提交、文件数、ZIP SHA-256、预检/发布响应与空消费者安装记录见[发布记录](../engineering/release.md#science-060-发布--2026-12-30)。这是项目内部下游采用，不等同外部第三方采用；Lab `0.6.0` 发布需负责人授权。
8. **仍未完成的范围。** 实验配置、历史筛选/详情/轨迹/趋势、导入只读、备份恢复、跨标签保存冲突保护、内存测量与项目自带消费者示例已在 0.6.0 候选中集成；真实屏幕阅读器、实体显示器多窗口焦点、实体设备亮度/实际视距/硬件发光时序/物理换屏与临床有效性仍未验证，外部第三方采用与 PsychoPy/Psychtoolbox 同口径对照仍缺，Science 20 个专题尚有剩余文档，Windows 原生 `moon prove` 的 harness 异常按工具链限制记录。完整模式边界脚本仍以 1440×900 为主、正常路径覆盖两档视口。详见 [PROGRESS](../../PROGRESS.md)、[阶段目标](../../GOALS.md) 与两份验收矩阵的“仍存问题/剩余风险”。

## 四项维度证据导航

| 维度 | 先看哪里 | 可以核对什么 | 边界 |
| --- | --- | --- | --- |
| 工程深度与实现强度 | [系统设计](../architecture/README.md) · [刺激与数据流](../images/data-flow.svg) · [Science packages](https://github.com/pu-007/gaborsight-science/blob/8f8d24c37073edb30a62f2be5a947d1752fa401d/docs/api-reference.md) · [Lab 训练模式](../project/training.md) | 从几何、光度、Gabor、量化、局部/多目标帧到阶梯、估计、模拟观察者与拟合的独立包；Lab 五模式、校准、练习隔离、恢复、配置快照、历史中心/趋势/归档、备份 v1、跨标签协调与 JSON/CSV 导出；演示与完整协议分离 | 恒定刺激法、多阶段步长、拟合不确定度未实现；真实纵向训练数据、外部第三方采用与无障碍人工复核未验证 |
| 技术贡献与攻关 | [项目演进](../story/evolution.md) · [工程案例](../cases/README.md) · [证明](../moonbit/proof.md) · [数值验证](../verification/numerical.md) | 单位与状态的类型表达；42,461/226,367 等逐字节独立参考；22 个 Z3 目标；4K 局部窗口与全局 Bayer 相位；短协议稳健性与侧向掩蔽量化；17 场景性能/内存与 NumPy 11 场景审计/3 场景公式对照；单字段负例与回归 | 证明不覆盖浮点/渲染/设备；模拟只描述给定 Weibull 模型；NumPy/SciPy 为公式/同目标拟合对照；尚未与 PsychoPy/Psychtoolbox 做同口径运行对照 |
| 生态增量 | [发布记录](../engineering/release.md) · [反馈记录](../feedback/README.md) · [Lab 0.5.0](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.5.0) · [Science 0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) | 六版本连续发布（0.1.0→0.6.0）；Lab 是真实下游并调用公开 API；三轮应用反馈均在发布包上复测；旧版本记录只读兼容；两个项目自带独立消费者示例在注册表 0.6.0 上 7/7 与 6/6（非第三方采用）；官方 Skills 与 MoonBit 工程方法记录 | 尚无外部第三方采用记录；Lab 0.6.0 候选未发布；Archive 不重新发布 |
| 开发与验证能力 | [协作方式](../collaboration.md) · [AI 原生开发](../moonbit/ai-native.md) · [验证矩阵](../verification/README.md) · [问题簿](../verification/incidents.md) · [CI](#十分钟路径) | 多 Agent 独立实现/复核/视觉/复算/跨仓验收；多工作树唯一写入者；Windows 原生与 WSL 证明/无头浏览器分工；失败样本→测试→独立复算→CI/质量组/视觉断言的闭环；公开固定 SHA 与命令 | 实机显示与临床未验证；真实读屏与实体多窗口焦点未验证（跨标签并发已在无头 Chromium 回归）；外部 SciPy/内存及 expanded benchmark 在手动 heavy 工作流，部分外部对照不随每次 push |

## 如何核对本页引用的数字

- **单位与灰度。** [项目术语图解](../project/README.md)与 [Science 验证文档](https://github.com/pu-007/gaborsight-science/blob/main/docs/validation.md)给出解析算例、容差和 `python3 validation/*.py` 命令；灰度值比较区分线性光、sRGB 编码与 8 位码值。
- **阶梯与稳健性。** [阶梯稳健性示例](https://github.com/pu-007/gaborsight-science/blob/8f8d24c37073edb30a62f2be5a947d1752fa401d/examples/staircase_robustness/main.mbt)固定观察者、配置与 200 个种子；图 `docs/images/staircase-robustness.svg` 由独立脚本从实际输出生成；本仓副本在同一固定提交取得，未改数据。[详细分析](../story/evolution.md#9-从短演示协议到研究测量可靠性分析)
- **发布与来源。** 每个发布版本的完整 SHA、文件数、SHA-256、CI 链接、预检/发布响应和消费者验证均记录在[发布记录](../engineering/release.md)；Lab 构建时用 `scripts/science-stamp.mbtx` 核对注册表来源戳，导出与存储键保留来源信息。
- **状态与边界。** 已修复缺陷、已建立检查的工程风险、复核后排除的疑点与设计限制在[工程案例](../cases/README.md)中分别标注；本页不把候选能力、计划功能或内部采用写成已发布产品、正式终验或第三方成果。
