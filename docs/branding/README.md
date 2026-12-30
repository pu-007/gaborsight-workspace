# GaborSight 品牌与 Social Preview

本目录定义 GaborSight 三个公开仓库的统一视觉识别，并交付三张可直接用于 GitHub Social Preview 的 1280×640 PNG、可编辑 SVG 源文件、素材溯源与自动重建脚本。视觉规范见[设计规范](design-guide.md)。

![三仓 Social Preview 并排预览](previews/comparison.webp)

## 交付物

| 仓库 | 最终封面 | SVG 源文件 | 尺寸 | 字节数 | 设计意图 |
| --- | --- | --- | --- | --- | --- |
| `pu-007/gaborsight-science` | [gaborsight-science.png](social/gaborsight-science.png) | [science.svg](source/science.svg) | 1280×640 | 109,879 | 科学计算库：三组真实 Science Gabor 刺激 + 合成观察者 Weibull 曲线。 |
| `pu-007/gaborsight-lab` | [gaborsight-lab.png](social/gaborsight-lab.png) | [lab.svg](source/lab.svg) | 1280×640 | 95,705 | 交互实验应用：真实 Lab 2IFC 三图预览 + 历史详情阶梯曲线。 |
| `pu-007/gaborsight-workspace` | [gaborsight-workspace.png](social/gaborsight-workspace.png) | [workspace.svg](source/workspace.svg) | 1280×640 | 101,862 | 项目总入口：Science 刺激输出 → Lab 交互实验的同一套开源栈。 |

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
- **素材源**：Lab 候选提交 `12fa03529962718606214f534bcd47a3a263fad4`。原始截图与裁剪参数记录在 [source/assets/provenance.json](source/assets/provenance.json)。Lab 当前尚未发布 0.6.0，封面不声称 0.6.0 已发布，只标注 `LOCAL-FIRST` 与当前已发布的 `Science 0.6.0` 依赖。

### GaborSight Workspace

- **设计意图**：总入口只讲清楚一件事：Science 生成刺激，Lab 呈现、记录并导出实验。左侧 2.5 cpd / 30° 真实 Gabor 图版通过一枚琥珀色箭头指向右侧真实 Lab 2IFC 预览裁切，底部两行文字解释这一关系。
- **采用素材**：
  - Science 2.5 cpd / 30° 的真实 Gabor 输出（与 Science 封面同一来源）；
  - Lab 提交 `12fa035` 的 `lab-preview-cards.png` 裁切。
- **素材源**：Science `9687f4c82bc9e3dfa822293c0aaa899fa19de201` 与 Lab `12fa03529962718606214f534bcd47a3a263fad4`。

### 三张封面的共同规范

- **画布**：1280×640 px，2:1，8-bit RGB PNG，无透明背景，无远端字体或资源。
- **字体**：Noto Sans（Regular、SemiBold、Bold）、Noto Serif（Bold）、Noto Sans Mono（Regular）；均为 **SIL Open Font License 1.1**（WSL Arch 包 `noto-fonts` / `noto-fonts-extra`，字体文件内嵌许可声明已核对）。仓库不重新分发字体文件；完整授权见 <https://scripts.sil.org/OFL>。
- **颜色**：暖纸 `#F3F0E7`、深墨 `#101826`、奶白 `#F5F1E6`、深绿 `#155D52`、青 `#2FB5B2`、琥珀 `#E7A33C`。正文/标签与底色对比度均高于 5.4:1，详见[设计规范](design-guide.md#3-颜色与对比度)。
- **页边安全区**：文字距画布边缘至少 40 px（主要文字 56 px），避免社交平台边缘裁切。
- **缩略检查**：已实际读取 1280×640 成品，并检查 640×320 与 320×160 缩略图；标题与三类右侧视觉在 320×160 仍可区分。

## 重建与验证

所有最终 PNG 由提交的 SVG 源文件直接用 **WSL Linux 无头 Chromium**（Chromium 161.0.8219.4，Playwright）在 1280×640、DPR 1 下渲染；不使用桌面、不访问远端字体。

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

- 已验证：三张最终 PNG 的尺寸、字节数、字体渲染、文本无裁切/无重叠、素材哈希、相对路径、三张并排与 640/320 缩略图。
- 未验证：GitHub 上传后的真实分享卡片缓存与各社交平台（X、Slack、LinkedIn 等）抓取效果；实体显示器上的亮度/时序与设计无关。本任务不执行上传、部署或发布。

## GitHub Social Preview 上传说明

### 官方支持情况（2026-12-30 查询）

- GitHub 官方文档只提供 **Settings → Social preview → Edit → Upload an image…** 的手动流程；支持 PNG/JPG/GIF、小于 1 MB，推荐至少 640×320、最佳 1280×640。透明 PNG 可选，但本交付使用不透明暖纸/深墨底，避免部分平台透明显示为黑/白导致文字消失。参考：<https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview>。
- GitHub REST 与 GraphQL **没有公开的写入接口**可上传或替换仓库 Social preview。GraphQL 仅提供只读字段 `usesCustomOpenGraphImage` 与 `openGraphImageUrl`；社区讨论也确认目前只能通过设置页手动修改。不要使用未公开端点、浏览器登录会话或个人 Cookie 自动化上传。
- 只读查询当前状态（`gh api graphql`）显示三个仓库的 `usesCustomOpenGraphImage` 均为 `false`，即尚未设置自定义 Social preview。仓库的 About、Website、Topics 均未在本任务中修改。

### 手动上传步骤

1. 打开对应仓库的 Settings 页面。
2. 左侧选择 **General**，滚动到 **Social preview**，点击 **Edit**。
3. 点击 **Upload an image…**，选择下表中的 PNG；上传后确认页面预览。
4. 如需核对，可在上传后用只读 GraphQL 查询 `usesCustomOpenGraphImage` 是否变为 `true`（缓存可能有延迟）。

| 仓库 | Settings 页面 | 要上传的最终文件 |
| --- | --- | --- |
| Science | <https://github.com/pu-007/gaborsight-science/settings> | [social/gaborsight-science.png](social/gaborsight-science.png) |
| Lab | <https://github.com/pu-007/gaborsight-lab/settings> | [social/gaborsight-lab.png](social/gaborsight-lab.png) |
| Workspace | <https://github.com/pu-007/gaborsight-workspace/settings> | [social/gaborsight-workspace.png](social/gaborsight-workspace.png) |

上传到 GitHub 时使用仓库内绝对路径：

- `docs/branding/social/gaborsight-science.png`
- `docs/branding/social/gaborsight-lab.png`
- `docs/branding/social/gaborsight-workspace.png`

## 给主对话的集成清单

- 需要主对话使用的成品：三张 `docs/branding/social/*.png`。
- 需要展示或链接的预览：`docs/branding/previews/comparison.webp`。
- 可编辑设计源：`docs/branding/source/*.svg` 与 `docs/branding/source/assets/`。
- 本任务不修改根 `README.md`、`AGENTS.md`、`PROGRESS.md`、`GOALS.md`、`repositories.tsv`、赛事材料、子仓或发布脚本；主对话可在统一集成时决定是否在根 README 增加预览入口。
