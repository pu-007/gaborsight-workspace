# GaborSight 品牌与 Social Preview

本目录定义 GaborSight 三个公开仓库的统一视觉识别，并交付三张用于 GitHub Social Preview 的 1280×640 PNG 最终封面、可编辑 SVG 源文件、素材溯源与自动重建脚本。视觉规范见[设计规范](design-guide.md)。

[项目首页](../../README.md) · [文档地图](../README.md) · [发布与版本](../releases/README.md) · [品牌设计规范](design-guide.md) · [重建脚本](../../tools/branding/README.md)

> **P6 版本记录（2026-12-30）：** 三张封面均已完成并合入 P6：Science 与 Lab 使用 `p5-social-preview` 初版提交 `cee3d93` 的资产，Workspace 封面采用独立视觉执行者的返工（对齐 Science/Lab 大标题与 Lab 第二时段预览裁切、标注 SYNTHETIC DATA），在提交 `fe5ce38` 中落入 Workspace 主线并重新通过 `tools/branding/build.mbtx --strict` 渲染。Science 与 Lab `0.6.0` 已正式发布并创建 `v0.6.0` GitHub Release；三张封面可作为 GitHub Social Preview 上传依据（实际上传仍需负责人在 Settings 手动操作）。Lab 视觉画廊已随 P6 集成部署到 <https://pu-007.github.io/gaborsight-lab/gallery/>。

![三仓 Social Preview 并排预览](previews/comparison.webp)

## 交付物

- **`pu-007/gaborsight-science`：** 封面 [gaborsight-science.png](social/gaborsight-science.png) · 源 [science.svg](source/science.svg) · 1280×640 · 109,879 字节。科学计算库：三组真实 Science Gabor 刺激 + 合成观察者 Weibull 曲线。
- **`pu-007/gaborsight-lab`：** 封面 [gaborsight-lab.png](social/gaborsight-lab.png) · 源 [lab.svg](source/lab.svg) · 1280×640 · 95,705 字节。交互实验应用：真实 Lab 2IFC 三图预览 + 历史详情阶梯曲线。
- **`pu-007/gaborsight-workspace`：** 封面 [gaborsight-workspace.png](social/gaborsight-workspace.png)（最终返工稿） · 源 [workspace.svg](source/workspace.svg) · 1280×640 · 98,502 字节。项目总入口：Science 真实 Gabor 输出 → Lab 第二时段 2IFC 预览（SYNTHETIC DATA）的同一套开源栈。

补充文件：

- [previews/comparison.webp](previews/comparison.webp)：三张封面并排组合预览（2032×384）。
- [previews/direction-comparison.webp](previews/direction-comparison.webp)：两个构图方向的实拍对比；A 方案（Split field）被采用，B 方案（Full-bleed atlas）仅作探索记录。
- [previews/render-report.json](previews/render-report.json)：无头 Chromium 渲染后的尺寸、字节数、文本边界、字体与嵌入图片检查结果。
- [source/assets/provenance.json](source/assets/provenance.json)：所有位图素材的固定提交、裁剪范围、参数、SHA-256 与生成脚本。
- [tools/branding/README.md](../../tools/branding/README.md)：构建脚本说明。

## 视觉方向

采用 **Split field（纸面 + 观测场）**：左侧 452 px 暖纸面承载标题与项目元数据，右侧深墨色观测场展示实际科学/产品素材。它同时保留：

- 科研图版式的留白、细网格、等宽图注与真实坐标曲线；
- Lab 已有的暖白纸面、深绿主色与橙色焦点；
- 深色与浅色平台背景都能成立的实底画面；
- 缩到 640×320 / 320×160 后仍能读出 **GaborSight + Science / Lab / Workspace**。

品牌标记是由 Gabor 条纹派生的圆形孔径：深墨圆底、五条竖直条纹，中心琥珀色、两侧青色、外侧渐隐。此标记为本项目新设计，不使用任何第三方 Logo。已有文字品牌、深墨色（来自 Science 图版）与暖纸/深绿体系（来自 Lab）被保留为识别基准。

## 逐张封面说明

### GaborSight Science

- **设计意图**：让读者第一眼看到“真实生成的视觉刺激 + 心理物理测量”，而不是抽象科技装饰。右侧三块 Gabor 图版按 0° / 90° / 30° 排列，下面给出同一示例中的真实 Weibull 曲线。
- **采用素材**：
  - 三个 481×481 线性光 Gabor 采样，由 Science `0.6.0` 的公开 `@stimulus.Gabor` API 生成（2 cpd 0°、4 cpd 90°、2.5 cpd 30°；背景线性光 0.5、对比度 0.4；σ 参数见图下标注）。输出经本项目记录的青—深板岩—琥珀色图映射与 4×4 Bayer 抖动后作为观测场图版使用。
  - 基线 Weibull 曲线取自 Science `examples/weibull_curves` 的 101 个实际输出点（`T=0.40`, `β=2.0`, `γ=0.5`, `δ=0.02`），图中明确标注 `WEIBULL / SYNTHETIC OBSERVER`。
- **素材源**：Science 正式发布源 `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（0.6.0）。采样器源码在 [tools/branding/science_sampler/main.mbt](../../tools/branding/science_sampler/main.mbt)，由 [tools/branding/regenerate_assets.py](../../tools/branding/regenerate_assets.py) 在临时导出副本中编译执行，不修改子仓。
- **边界说明**：Weibull 曲线来自合成的模拟观察者示例，不是人类被试数据，也不是临床结果；Gabor 条纹是 Science 实现的真实采样输出，不是手绘装饰。

### GaborSight Lab

- **设计意图**：展示“在浏览器中做完整实验”，而不是缩小微缩整页网页。上方是实际 Lab 2IFC 三图侧向掩蔽预览的两张刺激卡片裁切；下方是实际历史详情中的阶梯曲线裁切，配以 `Local-first · JSON / CSV` 说明。
- **采用素材**：
  - `lab-preview-cards.png`：Lab 提交 `12fa035` 的 `docs/images/preview/swapped.webp` 中 `(276,350)–(1164,690)` 的卡片区域裁剪。
  - `lab-history-staircase.png`：同一提交 `docs/images/history/history-detail-1440.webp` 中 `(534,535)–(1380,862)` 的阶梯详情裁剪。
  - 两张素材均为 Lab 仓库内已留存的隔离无头 Chromium 合成数据截图，不含个人信息；顶部明确标注 `SYNTHETIC DATA` 与 `APP UI CROP`。
- **素材源**：Lab 正式发布源提交（0.6.0）`12fa03529962718606214f534bcd47a3a263fad4`。原始截图与裁剪参数记录在 [source/assets/provenance.json](source/assets/provenance.json)。封面图中仍保留初版文字（`LOCAL-FIRST` 与当时已发布的 `Science 0.6.0` 依赖）；Lab 0.6.0 现已正式发布并创建 `v0.6.0` GitHub Release，原图未因此改写，后续如更新以视觉修订记录为准。

### GaborSight Workspace

- **设计意图**：总入口只讲清楚一件事：Science 生成刺激，Lab 运行实验。右侧以科学与 Lab 两个对齐的大号衬线标签和一枚加粗琥珀箭头连接真实 Gabor 图版与 Lab 2IFC 第二时段预览（`SYNTHETIC DATA` 标记），让 320×160 缩略图仍能辨认角色分工。
- **采用素材**：
  - Science 2.5 cpd / 30° 的真实 Gabor 输出（与 Science 封面同一来源）；
  - Lab 提交 `12fa035` 的 `lab-preview-cards.png` 中第二时段预览卡片裁切（原图为 888×340，裁切 viewBox `453 11 432 324`）。
- **素材源**：Science `9687f4c82bc9e3dfa822293c0aaa899fa19de201` 与 Lab `12fa03529962718606214f534bcd47a3a263fad4`。
- **视觉修订状态**：独立视觉执行者在 `p5-social-preview` 工作树留下的四项返工（`tools/branding/compose_svgs.py`、`docs/branding/source/workspace.svg`、`docs/branding/social/gaborsight-workspace.png`、`docs/branding/previews/comparison.webp`）已由主对话复制并合入 Workspace 主线提交 `fe5ce38`，然后重跑 `moonx tools/branding/build.mbtx` 重新生成 PNG、组合预览与 `render-report.json`；原 `wt-17` 工作树未被修改。

### 三张封面的共同规范

- **画布**：1280×640 px，2:1，8-bit RGB PNG，无透明背景，无远端字体或资源。
- **字体**：Noto Sans（Regular、SemiBold、Bold）、Noto Serif（Bold）、Noto Sans Mono（Regular）；均为 **SIL Open Font License 1.1**（WSL Arch 包 `noto-fonts` / `noto-fonts-extra`，字体文件内嵌许可声明已核对）。仓库不重新分发字体文件；完整授权见 <https://scripts.sil.org/OFL>。
- **颜色**：暖纸 `#F3F0E7`、深墨 `#101826`、奶白 `#F5F1E6`、深绿 `#155D52`、青 `#2FB5B2`、琥珀 `#E7A33C`。正文/标签与底色对比度均高于 5.4:1，详见[设计规范](design-guide.md#3-颜色与对比度)。
- **页边安全区**：文字距画布边缘至少 40 px（主要文字 56 px），避免社交平台边缘裁切。
- **缩略检查**：已实际读取 1280×640 成品，并检查 640×320 与 320×160 缩略图；标题与三类右侧视觉在 320×160 仍可区分。

## 重建与验证

提交的最终 PNG（含 Workspace 返工稿，98,502 字节）由提交的 SVG 源文件直接用 **WSL Linux 无头 Chromium**（Chromium 161.0.8219.4，Playwright）在 1280×640、DPR 1 下渲染，可由固定源逐字节重建；不使用桌面、不访问远端字体。

在 WSL/Linux 中、Workspace 根目录执行：

```sh
# 1. 校验素材哈希/字体，渲染三张 PNG、组合预览和构建报告
moonx tools/branding/build.mbtx

# 2. 额外生成 640×320 / 320×160 缩略图供人工检查
moonx tools/branding/build.mbtx --checks-dir /tmp/gs-branding-checks

# 3. 若要从素材重新生成 SVG 源文件，再渲染（会覆盖 source/*.svg）
moonx tools/branding/build.mbtx --recompose
```

也可以直接调用 Python 渲染器：

```sh
python3 -B tools/branding/render.py --strict \
  --checks-dir /tmp/gs-branding-checks \
  --report docs/branding/previews/render-report.json
```

重新生成素材（需要可只读访问 Science / Lab 的 git 检出；脚本只导出固定提交，不写入子仓）：

```sh
python3 -B tools/branding/regenerate_assets.py
# 默认在相邻工作区查找 gaborsight-science / gaborsight-lab，也可显式传入：
python3 -B tools/branding/regenerate_assets.py \
  --science-repo /path/to/gaborsight-science \
  --lab-repo /path/to/gaborsight-lab
python3 -B tools/branding/compose_svgs.py --direction split
```

依赖：Python 3（Pillow、Playwright）、WSL/Arch 的 Linux Chromium、`noto-fonts` / `noto-fonts-extra` 与 `moonx`。`build.mbtx` 显式检查每个子进程退出码；`render.py --strict` 还会核对 provenance SHA-256、字体 `fc-match`、SVG 文本边界与重叠、嵌入图片存在性、1280×640 尺寸和 900 KiB 预算。当前检查结果见 [previews/render-report.json](previews/render-report.json)。

### 已验证与未覆盖

- 已验证：三张最终 PNG（Science 109,879 字节、Lab 95,705 字节、Workspace 98,502 字节）的尺寸、字体渲染、文本无裁切/无重叠、素材哈希（6 项 provenance 校验）、相对路径、三张并排与 640/320 缩略图；P6 集成在采纳返工后重跑 `moonx tools/branding/build.mbtx --checks-dir /tmp/gs-branding-checks` 通过并更新 `render-report.json`。
- 未验证：GitHub 上传后的真实分享卡片缓存与各社交平台（X、Slack、LinkedIn 等）抓取效果；实体显示器上的亮度/时序与设计无关。本任务不执行上传、部署或发布。

## GitHub Social Preview 上传说明

### 官方支持情况（2026-12-30 查询）

- GitHub 官方文档只提供 **Settings → Social preview → Edit → Upload an image…** 的手动流程；支持 PNG/JPG/GIF、小于 1 MB，推荐至少 640×320、最佳 1280×640。透明 PNG 可选，但本交付使用不透明暖纸/深墨底，避免部分平台透明显示为黑/白导致文字消失。参考：<https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview>。
- GitHub REST 与 GraphQL **没有公开的写入接口**可上传或替换仓库 Social preview。GraphQL 仅提供只读字段 `usesCustomOpenGraphImage` 与 `openGraphImageUrl`；社区讨论也确认目前只能通过设置页手动修改。不要使用未公开端点、浏览器登录会话或个人 Cookie 自动化上传。
- 12 月 30 日只读查询（`gh api graphql`）显示三个仓库的 `usesCustomOpenGraphImage` 均为 `false`，即尚未设置自定义 Social preview。该品牌任务未修改仓库 About、Website、Topics（三仓元数据已由 P5 主线另行更新）。

### 手动上传步骤

三张封面现均为最终版本，但 GitHub Social Preview 上传是仓库设置操作，本阶段未代负责人执行；上传前按负责人授权范围操作并确认预览。

1. 打开对应仓库的 Settings 页面。
2. 左侧选择 **General**，滚动到 **Social preview**，点击 **Edit**。
3. 点击 **Upload an image…**，选择下表中的 PNG；上传后确认页面预览。
4. 如需核对，可在上传后用只读 GraphQL 查询 `usesCustomOpenGraphImage` 是否变为 `true`（缓存可能有延迟）。

- **Science：** [Settings](https://github.com/pu-007/gaborsight-science/settings) → [social/gaborsight-science.png](social/gaborsight-science.png)
- **Lab：** [Settings](https://github.com/pu-007/gaborsight-lab/settings) → [social/gaborsight-lab.png](social/gaborsight-lab.png)
- **Workspace：** [Settings](https://github.com/pu-007/gaborsight-workspace/settings) → [social/gaborsight-workspace.png](social/gaborsight-workspace.png)（最终返工稿）

上传到 GitHub 时使用仓库内绝对路径：

- `docs/branding/social/gaborsight-science.png`
- `docs/branding/social/gaborsight-lab.png`
- `docs/branding/social/gaborsight-workspace.png`

## P6 集成状态

- **最终成品：** 三张 `docs/branding/social/*.png`（含 Workspace 返工稿）、组合预览 `docs/branding/previews/comparison.webp`、可编辑源 `docs/branding/source/*.svg`、素材溯源与 `previews/render-report.json` 已在 Workspace 主线，提交 `fe5ce38` 记录返工的采纳；根 `README.md` 与文档地图已链接本页与 Lab 视觉画廊。
- **Lab 视觉画廊：** 已随 P6 合入 Lab `main`，经 `scripts/build-site.mbtx`（33 文件白名单）与 `.github/workflows/pages.yml` 部署到 <https://pu-007.github.io/gaborsight-lab/gallery/>；`tests/gallery_site.py` 在 `/gaborsight-lab/` 子路径验证 17 个固定提交资产、视口场景、灯箱焦点与返回 Lab。实际部署提交与公网验证记录见 [发布与版本记录](../releases/README.md) 与 P6 交接文档 `docs/agents/handoffs/P6-orca-review.md`。
- **P6 交接时：** 未上传 Social Preview（GitHub 仅支持设置页手动上传）、未发布新版本、未移动标签；发布与标签记录见[发布与版本](../releases/README.md)。
