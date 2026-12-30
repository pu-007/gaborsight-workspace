# GaborSight

[在线体验](https://pu-007.github.io/gaborsight-lab/) · [视觉画廊](https://pu-007.github.io/gaborsight-lab/gallery/) · [Science](https://github.com/pu-007/gaborsight-science) · [Lab](https://github.com/pu-007/gaborsight-lab) · [品牌与图版](docs/branding/README.md) · [发布与版本](docs/releases/README.md) · [文档地图](docs/README.md) · [English](#english)

GaborSight 是面向视觉心理物理实验与实验性视觉训练的开源 MoonBit 项目：**Science** 是可独立安装、跨端复现的 MoonBit 视觉心理物理工具箱；**Lab** 是使用已发布 Science 包并实际运行完整训练流程的 MoonBit + Rabbita 应用；**Workspace** 组织协议、复现、决策与跨仓证据。核心算法与业务规则优先用 MoonBit 表达，验证由独立实现和真实界面分别核对，不靠语言占比打分——详见[决策 0003](docs/decisions/0003-moonbit-first.md)。

## 在线体验

**打开 [GaborSight Lab 在线 Demo](https://pu-007.github.io/gaborsight-lab/)** — GitHub Pages 静态站点，无需安装即可体验校准、练习、正式作答、恢复、历史与导出。记录只保存在当前浏览器本地；页脚与 `version.json` 显示实际部署提交和 Science 版本摘要。在线站点由发布后 `main` 构建，不与 Mooncakes `0.6.0` 源码包逐字节相同；GitHub Pages 可能保留访问日志，同一 `github.io` 账号项目共享 origin。

![GaborSight Lab P6 首页：统一品牌导航、探索视觉感知主行动、实验原理预览与五模式实验大厅入口（1440×900 合成无头截图）](docs/images/p6-home-1440.webp)

*P6 首页（1440×900、DPR 1 隔离无头 Chromium 合成截图）：新增品牌导航、三层首次使用指南、五模式实验大厅与视觉画廊入口；不含真实用户记录，不代表实体显示器或临床测量。*

## Science、Lab 与 Workspace 的职责

- **[GaborSight Science](https://github.com/pu-007/gaborsight-science)**：不依赖浏览器或界面的 MoonBit 视觉心理物理库。负责显示几何、单位、光度、刺激帧、Tumbling E、三图/移图/拥挤布局、确定性试次、几何/线性阶梯会话、模拟观察者和 Weibull 拟合。四端共享 139 项测试、22 个 Z3 证明目标、17 场景性能/内存测量与独立帧审计。已发布 `0.6.0`：[Mooncakes](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) · [GitHub Release v0.6.0](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0) · [文档](https://github.com/pu-007/gaborsight-science/blob/main/docs/README.md)
- **[GaborSight Lab](https://github.com/pu-007/gaborsight-lab)**：MoonBit + Rabbita 本地浏览器应用。完成五种训练模式、全屏校准、练习隔离、正式作答、失焦/超时/重载恢复、实验配置与不可变快照、历史中心、趋势与条件对照、本地备份恢复、跨标签保存协调和 JSON/CSV 导出。已发布 `0.6.0`：[Mooncakes](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0) · [GitHub Release v0.6.0](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0) · [在线 Demo](https://pu-007.github.io/gaborsight-lab/) · [源码](https://github.com/pu-007/gaborsight-lab)
- **Workspace（本仓）**：记录跨仓架构、设计取舍、失败样本、独立复算、验证证据、发布溯源与赛事材料，不参与 Science/Lab 构建。旧版 TypeScript + Vue 代码只保存在只读的 [Archive](https://github.com/pu-007/gaborsight-archive)，用于追溯历史。

截至 2026-12-30，Science `0.6.0` 与 Lab `0.6.0` 均已正式发布到 Mooncakes，并分别创建 annotated `v0.6.0` 标签与 GitHub Release。完整标签、源提交、注册表归档摘要、发布后 `main` 与 Pages 部署提交见[发布与版本记录](docs/releases/README.md)。

## 真实应用画面

![Lab 三图完整实验（固定对比度调间距）结果页：有效 7 次、阈值 2.738613λ。](docs/images/full-spacing-result.webp)

*Lab 固定提交的隔离无头 Chromium 合成截图：三图完整实验拥有独立协议 ID、存储键、阶梯配置和导出；图中结果为探索性估计，不表示临床阈值或视力结果。*

## 快速运行与复现

**Science（Linux/WSL 推荐，Windows 原生需 MSVC x64）：**

```sh
git clone https://github.com/pu-007/gaborsight-science.git
cd gaborsight-science
moon run examples/psychometric --target js | python3 validation/psychometric.py
```

固定种子与已知 Weibull 观察者下应报告 7 次模拟试次、192 条拟合观测、约 `0.476011` 的拟合阈值。首帧示例 `moon run examples/generate_stimulus --target native | python3 validation/frame.py` 的末行应为 `Exact gray8 matches: 42461`。[Quickstart](https://github.com/pu-007/gaborsight-science/blob/main/docs/quickstart.md) · [Windows MSVC 说明](https://github.com/pu-007/gaborsight-science/blob/main/docs/quickstart.md#windows-native-builds)

**Lab（本地构建；浏览器验收在 Linux/WSL 无头 Chromium）：**

```sh
git clone https://github.com/pu-007/gaborsight-lab.git
cd gaborsight-lab
moon update
moon build
python3 -m http.server 4178 --bind 127.0.0.1
```

打开 <http://127.0.0.1:4178/> 或直接打开[在线 Demo](https://pu-007.github.io/gaborsight-lab/)。从首页选择五种模式的演示或完整实验入口，按「全屏校准 → 练习 → 正式作答 → 结果/历史」操作。[Lab 测试指南](https://github.com/pu-007/gaborsight-lab/blob/main/docs/testing.md) · [Lab 首页](https://github.com/pu-007/gaborsight-lab#readme)

## 科学图版与品牌设计

![GaborSight 三个仓库的 Social Preview 组合预览](docs/branding/previews/comparison.webp)

*三仓统一视觉：Science 使用真实 Gabor 刺激与合成观察者 Weibull 曲线，Lab 使用真实界面裁切与历史阶梯曲线，Workspace 使用返工后的最终稿说明 Science 生成刺激、Lab 运行实验的关系。三张封面均已合入（Workspace 返工采纳提交 `fe5ce38`）并通过 `tools/branding/build.mbtx` 重建验证；GitHub Social Preview 仍需在仓库 Settings 手动上传。*

- **完整品牌设计：** [品牌与 Social Preview](docs/branding/README.md) · [视觉设计规范](docs/branding/design-guide.md) · [重建脚本](tools/branding/README.md)。三张 1280×640 封面分别用于 Science、Lab、Workspace；组合预览为 2032×384。
- **素材来自真实科学输出：** 刺激位图由 Science `0.6.0` 公开 `@stimulus.Gabor` API 在固定发布源提交采样；Weibull 曲线来自 `examples/weibull_curves` 的真实输出；Lab 素材来自固定发布源的隔离无头 Chromium 合成数据截图裁切。逐项 SHA-256、裁剪范围、参数和生成方法见 [provenance.json](docs/branding/source/assets/provenance.json)。
- **展示边界：** Weibull 曲线是合成观察者示例，不是人类被试数据；封面尚不含任何平台抓取验证，GitHub Social Preview 需手动上传；最终封面与 Lab 视觉画廊（<https://pu-007.github.io/gaborsight-lab/gallery/>）已随 P6 集成上线。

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
- 离散规则用 Z3 形式化证明（当前 22 个目标，限 Linux/WSL）；浮点帧生成、阶梯会话和拟合另用独立 Python/NumPy/SciPy 参考与四端测试核对。
- 生成式 `.mbti` 接口、`moon ide` 导航和官方 Skills 让不同模型/开发者只读固定提交即可重复检查，而不必重建整个应用。
- **分层验证（2026-12-30 定位调整）：** 生产路径、开发工具与外部参考分开说明：构建/清单优先复用 MoonBit `.mbtx` 脚本，科学数值与拟合保留独立 Python/NumPy/SciPy 参考，Playwright 只在浏览器测试边界使用；白盒或格式测试通过不等于整页通过，界面结论必须验真实浏览器页面。独立 Python 参考不削弱 MoonBit 定位，验证也不由同一实现单独证明自己。[决策 0003](docs/decisions/0003-moonbit-first.md)

- **独立复算与证明：** 四端共享 139 项测试；独立 Python 参考逐字节核对 42,461 个 gray8 帧字节与 226,367 个三图字节；17 场景 benchmark、内存/帧审计与可选 NumPy/SciPy 同目标对照；两个项目自带消费者示例在注册表 `0.6.0` 上分别 7/7 与 6/6（不是第三方采用）。
- **浏览器与失败驱动：** WSL/Linux 隔离无头 Chromium 实际按键、校准、恢复、下载并读图；Lab 十组质量矩阵覆盖五模式、配置/历史/备份、跨标签、可访问性、视觉与故障恢复，单字段篡改由独立 Python 参考拒绝。
- **保留失败样本：** 六次连对计数、`:cfg:` 自定义配置历史、跨标签回滚/复活、并发归档索引、页面卸载同步写入等均保留最小复现、旧行为、修复位置和回归入口。[工程案例](docs/cases/README.md) · [问题簿](docs/verification/incidents.md) · [验证矩阵](docs/verification/README.md) · [系统设计](docs/architecture/README.md) · [MoonBit 与 AI 原生开发](docs/moonbit/ai-native.md)

## 发布与版本溯源

- **Science `0.6.0`：** [GitHub Release `v0.6.0`](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0) · 正式发布源 [`9687f4c`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201) · Mooncakes 正式归档 362 文件、961,355 字节，SHA-256 `3d93a390…64ffc`。
- **Lab `0.6.0`：** [GitHub Release `v0.6.0`](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0) · 正式发布源 [`12fa035`](https://github.com/pu-007/gaborsight-lab/tree/12fa03529962718606214f534bcd47a3a263fad4) · Mooncakes 正式归档 206 文件、压缩 4,371,898 字节，SHA-256 `4dcd82a0…97ef5`。

- **区分产物：** 正式发布源码固定在上述提交与各仓 annotated `v0.6.0` 标签；**Mooncakes 正式 ZIP** 才是注册表发行归档，摘要以上述为准；GitHub 自动生成的 `Source code (zip/tar.gz)` 只是标签源码快照，不是 Mooncakes 包；两个 Release 都没有上传本机候选 ZIP、验证日志或构建产物作为自定义资产。
- **发布后主线：** Science `main` 为 `dc0dd313d01a21616919078bc8cda85b620ba326`（P6 未修改 Science）；Lab `main` 为 `dc51642a6f02f0f83c5c0793de14243a4c234667`（P6 集成 `85dfdac` → `24409af` single-demo 兼容 → `5983b86` 清晰演示首页导航适配 → `dc51642` clear-demo Tab 预算），也是 GitHub Pages **实际部署提交**（页脚与 `version.json` 显示）。P6 产品视觉升级（首页、设计系统、视觉科学画廊、独立视觉审计）均已合入并通过同提交 CI/Pages；发布后的文档、站点与视觉提交不属于 Mooncakes `0.6.0` 源码包。
- **历史与详情：** [发布与版本记录](docs/releases/README.md) · [GitHub Release 溯源表](docs/releases/github/release-manifest.md) · [工程发布记录](docs/engineering/release.md) · 发布说明：[Science 0.6.0](docs/releases/science-0.6.0-draft.md) · [Lab 0.6.0](docs/releases/lab-0.6.0-draft.md)。
- P5 主任务（GS-017）自身未执行标签/Release 创建；项目已由 P5-B 于 2026-12-30 完成两个仓库的 annotated `v0.6.0` 标签和 GitHub Release。

## 项目故事、协作与赛事材料

- [项目演进](docs/story/evolution.md) · [协作方式](docs/collaboration.md) · [MoonBit 与 AI 原生开发](docs/moonbit/ai-native.md) · [工程案例](docs/cases/README.md)
- [三分钟项目介绍](docs/competition/three-minute-introduction.md) · [十分钟现场演示](docs/competition/ten-minute-demo.md) · [季度四维证据](docs/competition/quarterly-evidence.md) · [评审证据导航](docs/competition/evidence-navigation.md) · [Science 验收矩阵](docs/competition/acceptance-matrix-science.md) · [Lab 验收矩阵](docs/competition/acceptance-matrix-lab.md) · [申报与验收清单](docs/competition/checklist.md)
- 项目已通过 12 月初审，赛事终验、奖励状态与外部采用仍待确认；[进度记录](PROGRESS.md)与[版本清单](repositories.tsv)由维护者统一维护。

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

**Try it now:** [Lab online demo](https://pu-007.github.io/gaborsight-lab/) (GitHub Pages static site built from post-release `main`; the deployed commit is shown in the footer and `version.json`). **Release status:** Science `0.6.0` (release source `9687f4c`, current `main` `dc0dd31`, Mooncakes ZIP SHA-256 `3d93a390…64ffc`) and Lab `0.6.0` (release source `12fa035`, current `main` and Pages deployment `dc51642` (P5 deployment `48de18a`), Mooncakes ZIP SHA-256 `4dcd82a0…97ef5`, depending on published Science `0.6.0`) are both published to Mooncakes, with annotated `v0.6.0` tags and [GitHub Releases](docs/releases/README.md). The P5 main task itself did not execute release creation; a separate P5-B task created both releases.

Start with the [online demo](https://pu-007.github.io/gaborsight-lab/), the [fixed-seed psychometric example](https://github.com/pu-007/gaborsight-science/blob/main/docs/examples.md), or [build Lab locally](https://github.com/pu-007/gaborsight-lab/blob/main/README.md#本地运行). See [branding and social previews](docs/branding/README.md), the [docs map](docs/README.md), the [release hub](docs/releases/README.md), the [verification baselines](repositories.tsv), and the [progress log](PROGRESS.md). All software evidence uses synthetic inputs; physical luminance/timing, real screen readers, physical multi-window focus, third-party adoption, and clinical effectiveness remain unverified. Not a medical device.

[MIT](LICENSE)
