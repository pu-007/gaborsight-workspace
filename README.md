# GaborSight Workspace

[在线体验](https://pu-007.github.io/gaborsight-lab/) · [快速复现](#快速复现) · [评审入口](#给评审的十分钟入口) · [当前进度](PROGRESS.md) · [文档地图](docs/README.md) · [开发约定](AGENTS.md) · [English](#english)

GaborSight 是一个面向视觉心理物理学和弱视训练的开源项目，由两个可独立使用的 MoonBit 仓库组成：

- **[GaborSight Science](https://github.com/pu-007/gaborsight-science)**：不依赖浏览器或界面的视觉心理物理库，负责显示几何、单位、光度、刺激帧、Tumbling E、三图/移图/拥挤布局、确定性试次、阶梯会话、模拟观察者和 Weibull 拟合。
- **[GaborSight Lab](https://github.com/pu-007/gaborsight-lab)**：MoonBit + Rabbita 的本地浏览器应用，完成五种训练模式、校准、练习、正式作答、中断恢复、实验配置、历史/趋势、备份恢复和 JSON/CSV 导出。[在线 Demo](https://pu-007.github.io/gaborsight-lab/)（GitHub Pages 静态站点）。
- **Workspace（本仓）**：记录跨仓架构、设计取舍、失败样本、独立复算、验证证据和赛事材料；不是构建 Science/Lab 的前置依赖。

截至 2026-12-30，Science `0.6.0` 与 Lab `0.6.0` 均已正式发布：Science 发布源 `9687f4c`、当前 main `dc0dd31`，注册表 ZIP SHA-256 `3d93a390…64ffc`；Lab 发布源 `12fa035`、当前 main `48de18a`，注册表 ZIP SHA-256 `4dcd82a0…`，依赖注册表 Science `0.6.0`。Lab 在线 Demo 已部署到 GitHub Pages：<https://pu-007.github.io/gaborsight-lab/>（静态站点，由发布后的 main 构建，页脚与 `version.json` 记录实际部署提交；不与 Mooncakes `0.6.0` 源码包逐字节相同）。发布状态以 [repositories.tsv](repositories.tsv)、[进度记录](PROGRESS.md) 和[发布记录](docs/engineering/release.md) 为准。

![三组同载频 Gabor，分别呈竖纹、横纹和斜纹，下方曲线表示各自中心行的线性光强度。](docs/images/gabor.webp)

*三个图案都是每度两个周期。沿中心行看，竖纹有多个波峰，横纹只剩包络。[参数与读图方法](docs/project/README.md#从条纹读出方向与相位)*

## 项目问题与 MoonBit 价值

我最初想给自己做视觉训练，用 TypeScript + Vue 写了第一版：屏幕闪两次，判断哪一次出现条纹。想比较昨天和今天的作答，必须先知道两次到底看到了什么。同样填一个 3，侧翼距中心三个波长还是三个高斯包络标准差？载频取每度 6 个周期（6 cpd），σ 取 0.7°，两种读法分别得到 0.5° 和 2.1°。初版还有一个计数错误：连对第三次该降难度并归零，旧测试在第三次就停了，第四次才暴露重复降难度的问题。[间距图解](docs/project/README.md#三个波长和三个标准差) · [初版代码与历史](https://github.com/pu-007/gaborsight-archive)

重写为 MoonBit 后，单位、状态和错误进入类型系统，同一套计算可编译到 native、JavaScript、Wasm 与 Wasm GC：

- `Spacing` 显式区分角度、波长倍数和标准差倍数；抽象类型通过受检构造函数创建，非法输入返回具体错误而不是静默裁剪。
- 阶梯用状态类型表达连对、反转、停止原因和估计缺失原因；同一份计划可在中断后重放，重复提交只计一次。
- 计算与宿主时钟、浏览器存储和界面分离；Lab 通过已发布 Science 包调用公开接口，不在前端复制公式。
- 离散规则用 Z3 形式化证明（当前 22 个目标，限 Linux/WSL）；浮点帧生成、阶梯会话和拟合另用独立 Python/NumPy/SciPy 参考与四端测试核对。
- 生成式 `.mbti` 接口、`moon ide` 导航和官方 Skills 让不同模型/开发者只读固定提交即可重复检查，而不必重建整个应用。

![Lab 三图完整实验（固定对比度调间距）结果页：有效 7 次、阈值 2.738613λ。](docs/images/full-spacing-result.webp)

*Lab 固定提交的真实无头 Chromium 合成截图：三图完整实验独立于四题演示，拥有自己的协议 ID、存储键、阶梯配置和导出。*

## 已经可以使用的功能

- **Science**：生成单帧、局部窗口、三图、Tumbling E、拥挤阵列、移图与两时段计划；支持几何/线性阶梯、停止原因、阈值估计、确定性模拟观察者和 Weibull 拟合。四端有 139 项共享测试、17 场景 benchmark、独立帧审计与两个项目自带消费者示例（不是第三方采用）。[英文文档](https://github.com/pu-007/gaborsight-science/blob/main/docs/README.md) · [中文文档](https://github.com/pu-007/gaborsight-science/tree/main/docs/zh-CN) · [独立消费者](https://github.com/pu-007/gaborsight-science/blob/main/docs/independent-consumers.md)
- **Lab**：五种模式及拥挤方向识别；全屏校准、练习隔离、正式作答、失焦/超时/重载恢复、配置预设与不可变快照、历史中心（筛选/详情/阶梯曲线/趋势/对照/归档）、本地备份 v1（预览/幂等导入/冲突拒绝/隔离/回滚）和跨标签保存协调。[在线体验](https://pu-007.github.io/gaborsight-lab/) · [Lab 首页](https://github.com/pu-007/gaborsight-lab#readme) · [在线 Demo 与 Pages 说明](https://github.com/pu-007/gaborsight-lab/blob/main/docs/pages.md) · [训练说明](https://github.com/pu-007/gaborsight-lab/blob/main/docs/training.md) · [历史中心](https://github.com/pu-007/gaborsight-lab/blob/main/docs/history.md) · [备份恢复](https://github.com/pu-007/gaborsight-lab/blob/main/docs/backup-and-restore.md)
- **证据**：P2 集成了配置/历史/备份/跨标签等八个分支并完成联合验收；P3 从 GitHub 固定提交在全新环境重跑 Science、Lab 和两份发布包本地检查，并补充并发归档、页面卸载竞争、无 Web Locks、丢失存储事件和备份冲突等反例；P4 正式发布 Science `0.6.0`，Lab 升级到注册表 `0.6.0` 并通过 `photometry.contrast_sensitivity` 接入对比敏感度；P5 正式发布 Lab `0.6.0`，通过 GitHub Actions 构建并部署 GitHub Pages 在线体验，完成公网浏览器验证、三仓 About/Website/Topics 更新和旧工作树安全清理。[当前进度](PROGRESS.md) · [任务记录](tasks/active/GS-017.md)

## 快速复现

**Science（Linux/WSL 推荐，Windows 原生需 MSVC x64）：**

```sh
git clone https://github.com/pu-007/gaborsight-science.git
cd gaborsight-science
moon run examples/psychometric --target js | python3 validation/psychometric.py
```

固定种子与已知 Weibull 观察者下应报告 7 次模拟试次、192 条拟合观测、约 `0.476011` 的拟合阈值。首帧示例 `moon run examples/generate_stimulus --target native | python3 validation/frame.py` 的末行应为 `Exact gray8 matches: 42461`。[Quickstart](https://github.com/pu-007/gaborsight-science/blob/main/docs/quickstart.md) · [Windows MSVC 说明](https://github.com/pu-007/gaborsight-science/blob/main/docs/quickstart.md#windows-native-builds)

**Lab（在线体验：<https://pu-007.github.io/gaborsight-lab/>；本地构建用 MoonBit，浏览器验收在 Linux/WSL 无头 Chromium）：**

```sh
git clone https://github.com/pu-007/gaborsight-lab.git
cd gaborsight-lab
moon update
moon build
python3 -m http.server 4178 --bind 127.0.0.1
```

打开 <http://127.0.0.1:4178/>，从首页选择五种模式的演示或完整实验入口，按「全屏校准 → 练习 → 正式作答 → 结果/历史」操作。自动化预览与质量组见 [Lab 测试指南](https://github.com/pu-007/gaborsight-lab/blob/main/docs/testing.md)。

## 验证、失败案例与 AI 协作

- **先写失败反例，再修复。** 六次连对计数、`:cfg:` 自定义配置历史、跨标签回滚/复活、并发归档索引、页面卸载同步写入等案例都保留了最小复现、旧行为、修复位置和回归入口。[工程案例](docs/cases/README.md) · [问题簿](docs/verification/incidents.md)
- **独立复算与分工。** 数值由独立 Python 参考重算，离散规则由 Z3 证明，浏览器由无头 Chromium 实际按键/下载/读图，配置/历史/备份由独立参考重放并拒绝单字段篡改。实现、复核、视觉和跨仓验收分开记录。[协作方式](docs/collaboration.md) · [验证入口](docs/verification/README.md)
- **AI 原生开发但不替代证据。** 多 Agent 在独立工作树按唯一写入者约定工作，使用固定 SHA、`moon ide`、生成 `.mbti` 和可执行反例；失败样本、超时、未验证项和修复过程进入公开记录。没有测量成本节省或模型排名。[MoonBit 与 AI 原生开发](docs/moonbit/ai-native.md) · [项目演进](docs/story/evolution.md)
- **明确的证据边界。** 短阶梯是流程/教学配置；自适应侧翼间距为探索性估计；模拟观察者不是人类被试；软件验证不等于实体显示设备亮度/时序测量；项目自带消费者不是第三方采用；AX 自动检查不等于真实读屏；NumPy/SciPy 对照不等于 PsychoPy/Psychtoolbox 完整验证；本工具不是医疗器械，不提供诊断或疗效保证。

## 给评审的十分钟入口

0. **在线体验：** 直接打开 <https://pu-007.github.io/gaborsight-lab/>（GitHub Pages 静态站点，首页有「第一次使用？」说明、快速体验与配置/历史/备份入口；页脚与 `version.json` 显示 Lab/Science 版本和部署提交；记录只保存在当前浏览器）。
1. [三分钟项目介绍](docs/competition/three-minute-introduction.md)：问题、MoonBit 选择、Science/Lab 分工、最难技术点、交付与生态价值。
2. [十分钟现场演示路线](docs/competition/ten-minute-demo.md)：按时间分配直接执行命令、打开页面、预期输出和失败备用证据。
3. [季度评选四维证据对照](docs/competition/quarterly-evidence.md)：科学与 Lab 分别整理工程深度、技术贡献、生态增量和开发验证能力，含实现位置、复跑方式、实际结果与未解决限制。
4. [评审证据导航](docs/competition/evidence-navigation.md) · [Science 验收矩阵](docs/competition/acceptance-matrix-science.md) · [Lab 验收矩阵](docs/competition/acceptance-matrix-lab.md) · [申报与验收清单](docs/competition/checklist.md)
5. `0.6.0` 发布说明：[Science 0.6.0 已发布](docs/releases/science-0.6.0-draft.md) · [Lab 0.6.0 已发布](docs/releases/lab-0.6.0-draft.md)（两者均已发布到 Mooncakes；未创建 GitHub Release 或标签）。

## 文档地图

| 想了解 | 入口 |
|---|---|
| 项目整体与术语 | [项目说明](docs/project/README.md) · [架构](docs/architecture/README.md) · [决策记录](docs/decisions/README.md) |
| 科学方法与数值验证 | [数值验证](docs/verification/numerical.md) · [证明范围与 Windows 限制](docs/moonbit/proof.md) · [视觉复核](docs/verification/visual.md) |
| 发布、环境与协作 | [发布记录](docs/engineering/release.md) · [构建与环境](docs/engineering/build.md) · [开发约定](AGENTS.md) · [贡献指南](CONTRIBUTING.md) |
| 历史与只读归档 | [Archive](https://github.com/pu-007/gaborsight-archive) · [阶段进度](PROGRESS.md) · [阶段目标](GOALS.md) |

## English

GaborSight is an open-source MoonBit project for visual psychophysics and experimental vision training. [Science](https://github.com/pu-007/gaborsight-science) is the standalone calculation library (display geometry, photometry, Gabor/Tumbling-E/crowding/moving layouts, deterministic trial plans, staircase sessions, simulated observers, Weibull fitting); [Lab](https://github.com/pu-007/gaborsight-lab) is the local Rabbita browser application for five training modes, calibration, practice/formal trials, recovery, experiment configuration, history/trends, backup/restore, and JSON/CSV export. Science `0.6.0` (release source `9687f4c`, current main `dc0dd31`) and Lab `0.6.0` (release source `12fa035`, current main `48de18a`, depending on published Science `0.6.0`) are both published; the Lab online demo is available at <https://pu-007.github.io/gaborsight-lab/> (GitHub Pages static site built from post-release `main`, with the deployed commit shown in the footer and `version.json`). Workspace records architecture, failure cases, independent verification, and competition material.

Try the [Lab online demo](https://pu-007.github.io/gaborsight-lab/) first, then start with the fixed-seed [psychometric example](https://github.com/pu-007/gaborsight-science/blob/main/docs/examples.md) or [build Lab locally](https://github.com/pu-007/gaborsight-lab/blob/main/README.md#本地运行). The [verification baselines](repositories.tsv) and [progress log](PROGRESS.md) identify the commits and recorded checks. All software evidence uses synthetic inputs; physical luminance/timing, real screen readers, physical multi-window focus, third-party adoption, and clinical effectiveness remain unverified.

[MIT](LICENSE)
