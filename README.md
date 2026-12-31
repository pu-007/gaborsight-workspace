# GaborSight

[在线 Demo](https://pu-007.github.io/gaborsight-lab/) · [视觉科学画廊](https://pu-007.github.io/gaborsight-lab/gallery/) · [运行示例](#快速运行与复现) · [安装与版本](docs/releases/README.md) · [验收结论](PROGRESS.md) · [文档地图](docs/README.md) · [English](#english)

GaborSight 是用 MoonBit 开发的视觉心理物理实验与训练项目。可以在浏览器里完成一次实验，下载作答记录，也可以单独调用计算库，复现刺激图像和阈值估计。

## Science、Lab 与 Workspace 的职责

| 仓库 | 从这里开始 |
| --- | --- |
| [Science](https://github.com/pu-007/gaborsight-science) | 独立计算库，提供显示几何、光度、刺激生成、阶梯会话与拟合。[中文快速上手](https://github.com/pu-007/gaborsight-science/blob/main/docs/zh-CN/quickstart.md) · [可运行示例](https://github.com/pu-007/gaborsight-science/blob/main/docs/examples.md) |
| [Lab](https://github.com/pu-007/gaborsight-lab) | MoonBit + Rabbita 应用，使用已发布的 Science 包。支持单图、三图、清晰图像、移图和拥挤五种模式。[操作说明](https://github.com/pu-007/gaborsight-lab/blob/main/docs/training.md) |
| [Workspace](docs/architecture/README.md) | 本仓记录跨仓接口、设计决策、独立复算和验收结果。[工程案例](docs/cases/README.md) · [历史任务](tasks/README.md#历史任务) |

**12 月 31 日，两仓已发布 0.6.1。** 联验通过 Science 四端各 139 项、Lab JS 115 项及两档浏览器预览和校准。十二月月赛自查采用当天较早的 0.6.0 快照，赛事终验待确认。[联验记录](tasks/history/GS-022.md#lab-061-与三仓联验) · [月赛证据](docs/competition/evidence-navigation.md)

## 在线体验

打开 [Lab 在线 Demo](https://pu-007.github.io/gaborsight-lab/)，从单图开始，按提示完成全屏校准、练习和正式作答。在结果页查看历史、下载 JSON 或 CSV。也可以先在[画廊](https://pu-007.github.io/gaborsight-lab/gallery/)了解刺激原理。

记录保存在当前浏览器。GitHub Pages 可能保留访问日志，同一 `github.io` 账号下的项目共享来源。页脚和 [version.json](https://pu-007.github.io/gaborsight-lab/version.json) 显示部署提交与 Science 版本。

![GaborSight Lab P6 首页：统一品牌导航、探索视觉感知主行动、实验原理预览与五模式实验大厅入口（1440×900 合成无头截图）](docs/images/p6-home-1440.webp)

*P6 首页（1440×900、DPR 1 隔离无头 Chromium 合成截图）：新增品牌导航、三层首次使用指南、五模式实验大厅与视觉画廊入口；不含真实用户记录，不代表实体显示器或临床测量。*

## 快速运行与复现

[安装 Science 0.6.1 并运行首个示例](docs/releases/README.md#science-061) · [下载并构建 Lab 0.6.1](docs/releases/README.md#lab-061)

以下命令从 Git 克隆复现 [0.6.1 联验清单](repositories.tsv)，使用 MoonBit RC3、Node.js、Python 3 和独立依赖环境。[构建环境](docs/engineering/build.md) · [月赛原始命令](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/tasks/active/GS-021.md#lab-最终提交的最小复验)

**Science 示例（Linux / WSL）**

```sh
git clone https://github.com/pu-007/gaborsight-science.git
cd gaborsight-science
git switch --detach f28e559aacc72cfc012bd106563d82be8cbfacdb
export MOON_WORK=off
moon run examples/psychometric --target js | python3 validation/psychometric.py
```

固定种子与已知 Weibull 观察者下应报告 7 次模拟试次、192 条拟合观测、约 `0.476011` 的拟合阈值。首帧示例 `moon run examples/generate_stimulus --target native | python3 validation/frame.py` 的末行应为 `Exact gray8 matches: 42461`。[Quickstart](https://github.com/pu-007/gaborsight-science/blob/main/docs/quickstart.md) · [Windows MSVC 说明](https://github.com/pu-007/gaborsight-science/blob/main/docs/quickstart.md#windows-native-builds)

**Lab 本地构建（另开 Linux / WSL 终端）**

```sh
git clone https://github.com/pu-007/gaborsight-lab.git
cd gaborsight-lab
git switch --detach 6ef8536578fad01eb49dfc6f2eae13748e142f9d
export MOON_WORK=off
moon update
moon build --target js
python3 -m http.server 4178 --bind 127.0.0.1
```

打开 <http://127.0.0.1:4178/> 或直接打开[在线 Demo](https://pu-007.github.io/gaborsight-lab/)。从首页选择五种模式的演示或完整实验入口，按「全屏校准 → 练习 → 正式作答 → 结果/历史」操作。[Lab 测试指南](https://github.com/pu-007/gaborsight-lab/blob/main/docs/testing.md) · [Lab 首页](https://github.com/pu-007/gaborsight-lab#readme)

## 真实应用画面

![Lab 三图完整实验（固定对比度调间距）结果页：有效 7 次、阈值 2.738613λ。](docs/images/full-spacing-result.webp)

*Lab 固定提交的隔离无头 Chromium 合成截图：三图完整实验拥有独立协议 ID、存储键、阶梯配置和导出；图中结果为探索性估计，不表示临床阈值或视力结果。*

## 科学图版与品牌设计

![GaborSight 三个仓库的 Social Preview 组合预览](docs/branding/previews/comparison.webp)

*三仓封面用 Science 的 Gabor 采样、合成观察者曲线和 Lab 的实验画面展示从刺激到作答的流程。[品牌设计](docs/branding/README.md) · [素材来源与摘要](docs/branding/source/assets/provenance.json) · [重建脚本](tools/branding/README.md)*

![GaborSight 视觉科学画廊首页：Visual Gallery / 视觉科学画廊标题与 Gabor 孔径品牌标记（1440×900 合成无头截图）](docs/images/p6-gallery-1440.webp)

*Lab 视觉科学画廊（`/gaborsight-lab/gallery/`）：三仓统一品牌封面、Gabor 刺激解剖、五模式实验形态与科学图版；页面所有图像均标注合成/来源与固定提交，不加载外部字体、CDN 或追踪脚本。*

![三组同载频 Gabor，分别呈竖纹、横纹和斜纹，下方曲线表示各自中心行的线性光强度。](docs/images/gabor.webp)

*三个图案都是每度两个周期；沿中心行看，竖纹有多个波峰，横纹只剩包络。来自 Science 示例的真实采样输出。[参数与读图方法](docs/project/README.md#从条纹读出方向与相位)*

## 技术亮点、验证与工程案例

### 项目问题与 MoonBit 价值

我最初想给自己做视觉训练，用 TypeScript + Vue 写了第一版：屏幕闪两次，判断哪一次出现条纹。想比较昨天和今天的作答，必须先知道两次到底看到了什么。同样填一个 3，侧翼距中心三个波长还是三个高斯包络标准差？载频取每度 6 个周期（6 cpd），σ 取 0.7°，两种读法分别得到 0.5° 和 2.1°。初版还有一个计数错误：连对第三次该降难度并归零，旧测试在第三次就停了，第四次才暴露重复降难度的问题。[间距图解](docs/project/README.md#三个波长和三个标准差) · [初版代码与历史](https://github.com/pu-007/gaborsight-archive)

重写为 MoonBit 后，单位、状态和错误进入类型系统，同一套计算可编译到 native、JavaScript、Wasm 与 Wasm GC：

- `Spacing` 显式区分角度、波长倍数和标准差倍数；抽象类型通过受检构造函数创建，非法输入返回具体错误而不是静默裁剪。
- 阶梯用状态类型表达连对、反转、停止原因和估计缺失原因；同一份计划可在中断后重放，重复提交只计一次。
- 计算与宿主时钟、浏览器存储和界面分离；Lab 通过已发布的 Science 包调用公开接口，不在前端复制公式。
- Linux/WSL 上 Z3 默认数学整数模型通过 22 个目标，附加机器整数模型通过 30 个目标，见[索引契约与复测](docs/moonbit/proof.md)。浮点帧生成、阶梯会话和拟合另用独立 Python/NumPy/SciPy 参考与四端测试核对。
- **独立复算与证明：** 四端共享 139 项测试；独立 Python 参考逐字节核对 42,461 个 gray8 帧字节与 226,367 个三图字节；17 场景 benchmark、内存/帧审计与可选 NumPy/SciPy 同目标对照；两个项目自带消费者示例在注册表 `0.6.0` 上分别通过 7/7 与 6/6。
- **浏览器与失败驱动：** WSL/Linux 隔离无头 Chromium 实际按键、校准、恢复、下载并读图；Lab 十组质量矩阵覆盖五模式、配置/历史/备份、跨标签、可访问性、视觉与故障恢复，单字段篡改由独立 Python 参考拒绝。
- **保留失败样本：** 六次连对计数、`:cfg:` 自定义配置历史、跨标签回滚/复活、并发归档索引、页面卸载同步写入等均保留最小复现、旧行为、修复位置和回归入口。[工程案例](docs/cases/README.md) · [问题簿](docs/verification/incidents.md) · [验证矩阵](docs/verification/README.md) · [系统设计](docs/architecture/README.md) · [MoonBit 与 AI 原生开发](docs/moonbit/ai-native.md)

## 发布与版本溯源

[Lab 0.6.1](docs/releases/README.md#lab-061) 使用 Mooncakes 上的 [Science 0.6.1](docs/releases/README.md#science-061)。Science 发布源为 `248ecf9`，联验检出的是补入发布证据后的 `f28e559`。Lab 发布源与本次 Pages 部署均为 `6ef8536`。[0.6.0 正式标签与摘要](docs/releases/github/release-manifest.md)

## 项目故事、协作与赛事材料

- [项目演进](docs/story/evolution.md) · [协作方式](docs/collaboration.md) · [MoonBit 与 AI 原生开发](docs/moonbit/ai-native.md) · [工程案例](docs/cases/README.md)
- [三分钟项目介绍](docs/competition/three-minute-introduction.md) · [十分钟现场演示](docs/competition/ten-minute-demo.md) · [季度四维证据](docs/competition/quarterly-evidence.md) · [评审证据导航](docs/competition/evidence-navigation.md) · [Science 验收矩阵](docs/competition/acceptance-matrix-science.md) · [Lab 验收矩阵](docs/competition/acceptance-matrix-lab.md) · [申报与验收清单](docs/competition/checklist.md)

## 已知限制与贡献

- **科学边界：** 短阶梯是流程/教学配置；三图自适应侧翼间距是探索性估计，存在支持重叠与相位翻转；模拟观察者不是人类被试；软件验证不等于实体显示器亮度、视距、发光时序或临床效果测量；本工具不是医疗器械，不提供诊断或疗效保证。
- **验证边界：** AX 自动检查不等于真实读屏；无头 Chromium 不等于实体显示器或物理多窗口焦点；NumPy/SciPy 对照不是 PsychoPy/Psychtoolbox 完整验证；项目自带消费者不是第三方采用；在线 Demo 为静态站点，localStorage 不是敏感数据的安全隔离边界。
- **贡献：** 见[贡献指南](CONTRIBUTING.md)与[开发约定](AGENTS.md)。提交前先确定改动所属仓库（算法与科学说明归 Science，训练体验与浏览器交互归 Lab，跨仓接口/流程/展示归 Workspace），保留最小失败输入、验证记录和证据边界。

## 文档地图

| 想了解 | 入口 |
|---|---|
| 在线体验与发布状态 | [在线 Demo](https://pu-007.github.io/gaborsight-lab/) · [发布与版本](docs/releases/README.md) · [当前进度](PROGRESS.md) |
| 品牌、图版与素材来源 | [品牌与社交封面](docs/branding/README.md) · [视觉设计规范](docs/branding/design-guide.md) · [科学图版](docs/project/README.md) |
| 项目整体与架构 | [项目与术语](docs/project/README.md) · [组合架构](docs/architecture/README.md) · [决策记录](docs/decisions/README.md) · [MoonBit 定位与分层验证](docs/decisions/0003-moonbit-first.md) |
| 科学方法与数值验证 | [数值验证](docs/verification/numerical.md) · [证明范围与 Windows 限制](docs/moonbit/proof.md) · [视觉复核](docs/verification/visual.md) |
| 发布、环境与协作 | [发布记录](docs/engineering/release.md) · [构建与环境](docs/engineering/build.md) · [开发约定](AGENTS.md) · [贡献指南](CONTRIBUTING.md) |
| 历史与只读归档 | [Archive](https://github.com/pu-007/gaborsight-archive) · [阶段进度](PROGRESS.md) · [阶段目标](GOALS.md) |

## English

GaborSight is an open-source MoonBit project for visual psychophysics and experimental vision training. [Science](https://github.com/pu-007/gaborsight-science) is the standalone calculation library (display geometry, photometry, Gabor/Tumbling-E/crowding/moving layouts, deterministic trial plans, staircase sessions, simulated observers, Weibull fitting); [Lab](https://github.com/pu-007/gaborsight-lab) is the local Rabbita browser application for five training modes, calibration, practice/formal trials, recovery, experiment configuration, history/trends, backup/restore, and JSON/CSV export. Workspace records architecture, failure cases, independent verification, release provenance, and competition material.

[Science 0.6.1](docs/releases/README.md#science-061) and [Lab 0.6.1](docs/releases/README.md#lab-061) were published on 31 December. In a fresh module, the Science README example printed `2`. The Lab package resolved Science `0.6.1` from Mooncakes and passed all 115 JavaScript tests.

In the 31 December competition snapshot, [Science `28e1445`](docs/competition/acceptance-matrix-science.md) passed 22 mathematical-integer and 30 machine-integer proof goals. [Lab `02cbff0`](docs/competition/acceptance-matrix-lab.md) used the published Science `0.6.0` package. Both viewport sizes passed the download and replay checks. The single-target test rejected a hidden focus outline at both sizes. Check [version.json](https://pu-007.github.io/gaborsight-lab/version.json) for the deployed commit.

Start with the [online demo](https://pu-007.github.io/gaborsight-lab/), the [fixed-seed psychometric example](https://github.com/pu-007/gaborsight-science/blob/main/docs/examples.md), or [build Lab locally](https://github.com/pu-007/gaborsight-lab/blob/main/README.md#本地运行). See [branding and social previews](docs/branding/README.md), the [docs map](docs/README.md), the [release hub](docs/releases/README.md), the [verification baselines](repositories.tsv), and the [progress log](PROGRESS.md). All software evidence uses synthetic inputs; physical luminance/timing, real screen readers, physical multi-window focus, third-party adoption, and clinical effectiveness remain unverified. Not a medical device.

[MIT](LICENSE)
