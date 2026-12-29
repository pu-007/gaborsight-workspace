# GaborSight Workspace

[快速运行](#本地复现) · [当前进度](PROGRESS.md) · [验收与下一步](GOALS.md) · [文档地图](docs/README.md) · [开发约定](AGENTS.md) · [English](#english)

GaborSight 由两个 MoonBit 项目组成。[Science](https://github.com/pu-007/gaborsight-science) 是可单独使用的心理物理库，负责刺激生成、显示几何、试次编排、模拟观察者与阈值估计。[Lab](https://github.com/pu-007/gaborsight-lab) 用 Rabbita 把这些方法接进浏览器，提供单图、三图、移图、拥挤和清晰图像五种训练模式。本仓保存两边的接口决策、验证方法和复现记录。

![三组同载频 Gabor，分别呈竖纹、横纹和斜纹，下方曲线表示各自中心行的线性光强度。](docs/images/gabor.webp)

*三个图案都是每度两个周期。沿中心行看，竖纹有多个波峰，横纹只剩包络。[参数与读图方法](docs/project/README.md#从条纹读出方向与相位)*

## 为什么把实验方法单独做成库

我最初是想自己做视觉训练，用 TypeScript + Vue 写了第一版。屏幕闪两次，判断哪一次出现了条纹。想比较昨天和今天的作答，我得先知道两次到底看到了什么。同样填一个 3，侧翼距中心三个波长还是三个高斯包络标准差？载频取每度 6 个周期（6 cpd），σ 取 0.7°，两种读法分别得到 0.5° 和 2.1°。初版还有个计数错误。连对第三次该降难度并归零，旧测试在第三次就停了，第四次才暴露重复降难度的问题。[间距图解](docs/project/README.md#三个波长和三个标准差) · [初版代码与历史](https://github.com/pu-007/gaborsight-archive)

重写后，Science 的 `Spacing` 显式区分角度、波长倍数和标准差倍数，阶梯用状态类型表达连对计数。于是单位换算和六次连对都能离开浏览器单独验证。Lab 负责现场校准、呈现、键盘作答、中断恢复和记录。[原版首页中的反例与核验记录](https://github.com/pu-007/gaborsight-workspace/blob/bec8c3f49efcaf4267c9b47b15ec530be4834611/README.md#为什么把实验方法单独做成库)

## 四题做完之后，阈值从哪里来

Lab 早期的单图演示答完四题，能回看逐次对比度，却没有可用的阈值估计。Science 后来把阶梯会话、停止原因、估计与缺失原因做成公开接口，Lab 接入发布包后用合成作答走了一遍。2 cpd 会话有 7 次有效作答，达到两次反转，阈值约为 0.282843（Michelson 对比度）。4 cpd 会话没有有效作答，导出的阈值为空，并附原因。独立 Python 脚本从浏览器下载的 JSON 和 CSV 重放结果。[两仓改动、两档无头浏览器及复算证据](docs/feedback/02-stop-estimate.md#2026-12-29-发布包复测与闭环)

同一个估计器在少量试次下会有多大偏差？Science 的 `psychometric` 示例用已知 Weibull 作答曲线和固定种子模拟会话，对照已知目标，报告多种阶梯设置下的偏差、离散度和边界命中率。独立 Python 参考可以复算。这些结果用来比较合成条件下估计的稳定性。[Science 的模拟与拟合示例](https://github.com/pu-007/gaborsight-science/blob/main/docs/examples.md)

## 已经可以使用的功能

- **Science** 可生成刺激、模拟会话、拟合心理测量曲线，并在 Native、JS、Wasm 和 Wasm GC 上运行；提供四端帧生成 benchmark、内存测量与独立 NumPy 审计，并附带两个可独立构建的消费者示例（项目提供，不是第三方采用）。[英文文档](https://github.com/pu-007/gaborsight-science/blob/main/docs/README.md) · [中文文档](https://github.com/pu-007/gaborsight-science/tree/main/docs/zh-CN) · [独立消费者](https://github.com/pu-007/gaborsight-science/blob/main/docs/independent-consumers.md)
- **Lab** 可做全屏校准、练习和正式作答，恢复中断的会话，在当前浏览器回看历史并下载 JSON/CSV；三图和清晰图像的完整自适应协议与四题演示各有独立入口，拥挤方向识别是独立协议。本轮集成加入实验配置预设与不可变 `config_snapshot`、历史中心（筛选、单次详情与阶梯轨迹、多次趋势与条件对照、长期归档和导入只读记录）、本地备份 v1（导出、预览、导入、隔离与回滚），以及跨标签保存冲突保护。[Lab 首页](https://github.com/pu-007/gaborsight-lab#readme) · [协议与操作](https://github.com/pu-007/gaborsight-lab/blob/main/docs/training.md) · [历史中心](https://github.com/pu-007/gaborsight-lab/blob/main/docs/history.md) · [备份与恢复](https://github.com/pu-007/gaborsight-lab/blob/main/docs/backup-and-restore.md)
- **发布与源码**分别核对。两仓 Mooncakes 最新均为 0.5.0，两仓主线为 0.6.0 候选，Lab 主线仍依赖 Science 0.5.0。复验以清单中的提交与对应 CI 为准。[Science 包](https://mooncakes.io/docs/pu-007/gaborsight-science@0.5.0) · [Lab 包](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.5.0) · [复验基线](repositories.tsv) · [发布记录](docs/engineering/release.md)

本轮完成了实验配置、历史中心、本地备份与跨标签协调的跨模块集成：Lab 的 93 项 JS 测试、五个集成验收场景（配置→实验→历史、多次实验趋势、备份恢复、跨标签恢复、旧版本兼容）以及质量矩阵中的跨模式、故障恢复、跨标签、可访问性、多视口和模块浏览器回归均在 WSL 无头 Chromium 中复跑通过；Science 在 WSL RC3 下四端各 139 项测试、22 个证明目标、独立帧审计、benchmark 与独立消费者检查通过。跨标签回归为同一 Linux 无头 Chromium 的并发上下文，不等同实体显示器上的多窗口人工验证；真实亮度、发光时序、读屏和临床有效性仍待验证。软件回归使用合成输入，项目供研究、教学和训练辅助，不能替代专业诊疗。[当前进度和证据](PROGRESS.md) · [阶段目标与历史安排](GOALS.md)

## 本地复现

**先跑 Science。** 在 Linux / WSL 准备 [MoonBit](https://www.moonbitlang.com/download)、Git、Node.js 与 Python 3，运行下面的 JS 示例并用独立参考复算。当前源码验证使用 RC3。[工具链与 Windows MSVC 步骤](docs/engineering/build.md)

```sh
git clone https://github.com/pu-007/gaborsight-science.git
cd gaborsight-science
moon run examples/psychometric --target js | python3 validation/psychometric.py
```

在[清单所列的 Science 提交](repositories.tsv)，复算应报告 7 次模拟试次、192 条拟合观测及约 0.476011 的拟合阈值。

**打开 Lab。** 在另一个目录克隆 Lab，构建后访问 <http://127.0.0.1:4178/>，从「进入单图训练」走一次校准、练习和作答。自动复验使用 WSL/Linux 无头 Chromium。[本地运行说明](https://github.com/pu-007/gaborsight-lab/blob/main/README.md#本地运行) · [浏览器复验](docs/engineering/build.md#wsl-无头全量复现)

```sh
git clone https://github.com/pu-007/gaborsight-lab.git
cd gaborsight-lab
moon build
python3 -m http.server 4178 --bind 127.0.0.1
```

## 跨仓开发与复核

Windows 原生 MoonBit 365 负责后续主开发，WSL Orca 用独立工作树做分派的工程、视觉与文档任务。官方 Skills 指向同一套工具入口，`moon ide` 和生成的 `.mbti` 可核对实际接口。测试固定六次连对等反例，`moon prove` 在 Linux 上验证离散契约，视觉复核再用无头浏览器实际操作、读图。[分工与一次焦点复核](docs/agents/workflow.md#windows-开发与-wsl-复核)

- 接手改动，读[开发约定](AGENTS.md)、[贡献指南](CONTRIBUTING.md)和[任务索引](tasks/README.md)。
- 核对验收，读 [Science 验收矩阵](docs/competition/acceptance-matrix-science.md)、[Lab 验收矩阵](docs/competition/acceptance-matrix-lab.md)和[应用反馈](docs/feedback/README.md)。
- 查设计与原始记录，读[文档地图](docs/README.md)和[只读 Archive](https://github.com/pu-007/gaborsight-archive)。

## 故事与专题

- [项目演进](docs/story/evolution.md)：从 TypeScript + Vue 到独立 Science 与 Lab 的十个阶段。
- [工程案例](docs/cases/README.md)：最小反例、旧测试为何没发现、修复、防回归与仍存限制。
- [协作方式](docs/collaboration.md)与[MoonBit 与 AI 原生开发](docs/moonbit/ai-native.md)：多 Agent、多工作树、官方 Skills 与跨平台验证。
- [评审证据导航](docs/competition/evidence-navigation.md)：按四项评审维度和十分钟路径查找入口。

## English

[Science](https://github.com/pu-007/gaborsight-science) is a standalone MoonBit library for visual psychophysics, with stimulus generation, simulated observers, and threshold estimation. [Lab](https://github.com/pu-007/gaborsight-lab) is the Rabbita browser application for five training modes, calibration, session recovery, experiment configuration, a local history center with trends and read-only imports, backup/restore, and JSON/CSV export. Both packages are published at 0.5.0. The 0.6.0 source candidates include full adaptive protocols for the Lab three-target and clear-image modes alongside their four-trial demos, plus cross-tab save conflict protection.

Run the fixed-seed [psychometric example](https://github.com/pu-007/gaborsight-science/blob/main/docs/examples.md) or [build Lab locally](https://github.com/pu-007/gaborsight-lab/blob/main/README.md#本地运行). The [verification baselines](repositories.tsv) and [progress log](PROGRESS.md) identify the commits and recorded checks. The software evidence uses synthetic responses. Display luminance, emission timing, screen-reader use, physical multi-window focus, and clinical effectiveness remain unverified.

[MIT](LICENSE)
