# GaborSight

GaborSight 是基于 MoonBit 的跨平台视觉心理物理学实验工具链。屏幕先后闪两次，你判断哪一次有条纹。导出作答记录，就能逐题查看对比度怎样变化，再自己算一遍阈值。

[打开在线 Demo](https://pu-007.github.io/gaborsight-lab/) · [独立复现](#快速运行与复现) · [路线与工具选择](ROADMAP.md) · [English](#english)

## 在线体验

1. 打开 Demo，选择「进入单图练习」。按提示全屏校准，调好卡片宽度，输入视距。
2. Science 生成一块边缘渐淡的条纹（Gabor 刺激）。Lab 依次呈现条纹和灰底，顺序由试次计划决定。等提示出现，按 `1` 或 `2` 选择有条纹的时段。
3. 练习后开始正式作答。在设定范围内，默认单图阶梯连对三次降低对比度，答错一次提高对比度。中断可重试，只有有效作答才推进阶梯。
4. 选择「退出全屏查看历史与导出」。展开每次尝试，导出 JSON 和 CSV。结果会给出对比度阈值估计，或说明缺少估计的原因。[单图操作](https://github.com/pu-007/gaborsight-lab/blob/main/docs/training.md#单图键盘操作)

**怎样核对结果？** 在固定的 2 cpd（每度两个周期）合成样例中，7 次有效作答依次为「对、对、对、错、对、对、对」。第 1 次答对后另有 1 次中断。

对比度从 0.4 降到 0.2，回到 0.4，再降到 0.2。调节方向改变了两次，这叫反转。取两次反转处的对比度，几何平均为 `√(0.2 × 0.4) ≈ 0.282843`。独立 Python 脚本会按同一组输入重放下载记录。你自己的结果随作答而变。[复跑这个样例](docs/engineering/build.md#单图下载复算)

![GaborSight Lab P6 首页：统一品牌导航、探索视觉感知主行动、实验原理预览与五模式实验大厅入口（1440×900 合成无头截图）](docs/images/p6-home-1440.webp)

*P6 时期的 Lab 首页，1440×900、DPR 1，无头 Chromium 合成截图。图中的「开始快速体验」在 0.6.1 中显示为「进入单图练习」。也可以从[画廊](https://pu-007.github.io/gaborsight-lab/gallery/)先看五种实验的刺激。*

记录保存在当前浏览器。GitHub Pages 可能保留访问日志，同一账号下的 `github.io` 项目共享来源。页脚和 [version.json](https://pu-007.github.io/gaborsight-lab/version.json) 显示部署版本。

## Science、Lab 与 Workspace 的职责

| 你想做什么 | 从哪里开始 |
| --- | --- |
| 在自己的程序里生成刺激、控制试次或拟合数据 | [Science](https://github.com/pu-007/gaborsight-science) 是可复用的 MoonBit 计算库，支持 Native、JavaScript、Wasm 和 Wasm GC。 |
| 在浏览器里演示或做实验 | [Lab](https://github.com/pu-007/gaborsight-lab) 是用 MoonBit 和 Rabbita 编写的交互式实验与教学应用，调用已发布的 Science 包。 |
| 查版本、重放失败案例或了解下一步 | Workspace（本仓）汇集[项目路线](ROADMAP.md)和[复现证据](PROGRESS.md)。 |

## 快速运行与复现

打开 [Gabor 跨平台复现](https://pu-007.github.io/gaborsight-lab/repro/)，把方向改为 45°，切换后端查看差异图。下载 JSON 可逐像素核对浏览器实算结果与构建时生成的 Native 参考。这是 Lab 0.6.1 发布后新增的在线演示。

**当前发布包版本为 0.6.1。** 可以直接[安装 Science 并运行首个示例](docs/releases/README.md#science-061)。输入对比度阈值 `0.5`，应输出对比敏感度 `2`。也可以[下载 Lab 源码包](docs/releases/README.md#lab-061)。

从 Git 复现时，以下两组命令可独立运行。按[联验清单](repositories.tsv)固定提交，准备 MoonBit RC3、C 编译器、Node.js、Python 3.10+ 和独立依赖环境。[构建说明](docs/engineering/build.md)

**Science 示例（Linux / WSL）**

```sh
git clone https://github.com/pu-007/gaborsight-science.git
cd gaborsight-science
git switch --detach f28e559aacc72cfc012bd106563d82be8cbfacdb
export MOON_WORK=off
moon run examples/psychometric --target js | python3 validation/psychometric.py
```

同一行输出有两个 `threshold`。`estimate=Estimated threshold=0.447213595499958` 是 7 次模拟试次的阶梯估计。`fit threshold=0.476011108662` 是另用 192 条观测拟合出的 Weibull 尺度 T。上面的 Lab 单图样例用固定作答计算，得到约 0.282843。

首帧示例 `moon run examples/generate_stimulus --target native | python3 validation/frame.py` 的末行应为 `Exact gray8 matches: 42461`。[Quickstart](https://github.com/pu-007/gaborsight-science/blob/main/docs/quickstart.md) · [Windows MSVC 说明](https://github.com/pu-007/gaborsight-science/blob/main/docs/quickstart.md#windows-native-builds)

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

打开 <http://127.0.0.1:4178/>，按[在线体验](#在线体验)的步骤操作。自动复算固定样例时，运行到 `moon build --target js` 即可。接着按[单图下载复算](docs/engineering/build.md#单图下载复算)准备无头浏览器并核对来源戳。

## 真实应用画面

![Lab 三图完整实验（固定对比度调间距）结果页：有效 7 次、阈值 2.738613λ。](docs/images/full-spacing-result.webp)

*三图完整实验固定对比度，调整中心与侧翼的间距。图中 7 次有效作答得到 2.738613λ，单位是载波波长。侧翼与中心的信号可能重叠，这个间距只作探索性估计。图为无头 Chromium 的合成会话。[两种三图协议](docs/project/training.md#三图的两个协议)*

## 科学图版与品牌设计

![三组同载频 Gabor，分别呈竖纹、横纹和斜纹，下方曲线表示各自中心行的线性光强度。](docs/images/gabor.webp)

*三个图案都是每度两个周期。沿中心行看，竖纹有多个波峰，横纹只剩包络。[Science 采样参数与读图方法](docs/project/README.md#从条纹读出方向与相位)*

![GaborSight 视觉科学画廊首页：Visual Gallery / 视觉科学画廊标题与 Gabor 孔径品牌标记（1440×900 合成无头截图）](docs/images/p6-gallery-1440.webp)

*画廊首页的合成截图。打开图版可以查看刺激参数、来源与固定提交。*

![GaborSight 三个仓库的 Social Preview 组合预览](docs/branding/previews/comparison.webp)

*0.6.0 时期的三仓封面取材于 Gabor 采样、合成观察者曲线和 Lab 实验画面。[素材来源与重建](docs/branding/README.md)*

## 技术亮点、验证与工程案例

### 项目问题与 MoonBit 价值

我最初想给自己做视觉训练，用 TypeScript + Vue 写了第一版。想比较昨天和今天的作答，必须先知道两次到底看到了什么。同样填一个 3，侧翼距中心三个波长还是三个高斯包络标准差？载频 6 cpd、σ 为 0.7° 时，两种读法分别得到 0.5° 和 2.1°。[间距图解](docs/project/README.md#三个波长和三个标准差)

初版还有个计数错误。连续答对六次，本该只在第 3、6 次下调对比度，程序却从第 3 次起连降四次。旧测试只看前三次。现在 Science 用 `Spacing` 区分单位，用显式状态记录连对和反转。命令行和浏览器共用这些规则，第四次该保持对比度也能单独测试。[工程案例](docs/cases/README.md)

## 发布与版本溯源

2026 年 12 月 31 日，Science 和 Lab 均已发布 `0.6.1`。Science 发布源为 `248ecf9`，联验检出补入发布证据后的 `f28e559`。Lab 发布源及当次 Pages 部署为 `6ef8536`。当日较早的月赛快照使用注册表 Science `0.6.0`。[版本与复验记录](PROGRESS.md)

## 项目故事、协作与赛事材料

从[项目演进](docs/story/evolution.md)看共用计算库怎样接入 Lab。[协作记录](docs/collaboration.md)说明谁复算结果、谁核对画面。现场展示可用[三分钟介绍](docs/competition/three-minute-introduction.md)。十二月自查与复跑材料收在[赛事目录](docs/competition/README.md)。

## 已知限制与贡献

短阶梯适合演示和教学。合成输入能核对计算、浏览器交互和导出。屏幕亮度、实际视距和发光时序需要实机测量。现有结果不能用于诊断或判断疗效。[验证范围](docs/verification/README.md) · [贡献指南](CONTRIBUTING.md)

## 文档地图

[按任务查找文档](docs/README.md)，包括科学方法、复现实验、架构与协作。

## English

GaborSight is a cross-platform toolkit for reproducible visual psychophysics in MoonBit.

In the [online demo](https://pu-007.github.io/gaborsight-lab/), choose which of two intervals contained a striped target. Each valid response updates the contrast staircase. Export JSON and CSV to trace the estimate back to the reversals.

The [cross-backend demo](https://pu-007.github.io/gaborsight-lab/repro/) went online after the Lab 0.6.1 release. Compare pixels computed in your browser with the Native reference generated at build time.

[Science](https://github.com/pu-007/gaborsight-science) is the reusable computation library. [Lab](https://github.com/pu-007/gaborsight-lab) is an interactive browser app for experiments and teaching. Lab 0.6.1 uses the published Science 0.6.1 package. Run the [fixed-seed example](https://github.com/pu-007/gaborsight-science/blob/main/docs/examples.md) independently, or use this workspace to find the [roadmap](ROADMAP.md) and [verification records](PROGRESS.md). The synthetic examples exercise software. Physical display measurements and clinical effectiveness remain unverified.

[MIT](LICENSE)
