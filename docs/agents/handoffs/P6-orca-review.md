# GaborSight P6 产品视觉升级与 Orca 验收交接

[文档地图](../../README.md) · [当前进度](../../../PROGRESS.md) · [阶段目标](../../../GOALS.md) · [任务 GS-018](../../../tasks/active/GS-018.md) · [开发状态](../development-status.md) · [品牌规范](../../branding/README.md) · [发布说明](../../releases/README.md)

本文件交接 2026-12-30 完成的 P6（产品视觉升级、首页与设计系统、视觉科学画廊、独立视觉审计、Workspace 品牌与公开展示整合）。主线已合并、联合验证并推送；Lab GitHub Pages 已部署。本交接写给 WSL Orca `gs-lead` 做独立复核，不替代任务记录、原始报告或私有证据。

**边界先说清楚：** P6 只改视觉、信息架构、静态展示与测试/构建接线。没有改 Science，没有改 Lab 的测量像素、显示几何、校准、作答时序、随机种子、阶梯逻辑、旧存储协议、历史导入/导出或备份语义；没有发布新版本，没有移动 `v0.6.0` 标签/Release，没有清理工作树或原始证据，没有操作桌面。保持非临床、探索性侧翼间距、合成观察者、无头浏览器不等于实体显示器、自动 a11y 不等于真实读屏等证据边界。

## 1. 项目概述

GaborSight 由三个公开仓库组成：

- **Science**（`pu-007/gaborsight-science`）：独立可用的 MoonBit 视觉心理物理计算库（Gabor/Tumbling E 刺激、阶梯会话、模拟观察者、Weibull 拟合、验证工具）。P6 未修改。`0.6.0` 已正式发布到 Mooncakes，并创建 annotated `v0.6.0` 与 GitHub Release。
- **Lab**（`pu-007/gaborsight-lab`）：MoonBit + Rabbita 的浏览器实验应用。P5 时已有五种实验模式、四题演示、完整自适应实验、配置、历史、备份与旧会话只读入口；P6 在此之上落地统一设计系统、新首页与五模式大厅、视觉科学画廊和独立视觉审计门禁，并接入本次集成提交。
- **Workspace**（`pu-007/gaborsight-workspace`）：跨仓架构、研究索引、发布/验收记录与公开展示文档；本交接文档位于此仓的 `docs/agents/handoffs/`。

本轮最终结果：Lab `0.6.0` 发布源与注册表归档保持不变；Lab `main` 前进到 P6 集成后的视觉升级提交，GitHub Pages 从该 `main` 重新构建，站点包含 `/gaborsight-lab/gallery/`；Workspace 合入 P5 两分支、P6-E 公开展示导航与 wt-17 品牌返工；三仓工作树干净（wt-17 保留原始未提交证据）。

## 2. 三仓最终版本清单

| 项目 | Science | Lab | Workspace |
| --- | --- | --- | --- |
| 本轮基线 | `dc0dd31`（P6 未改） | `48de18a` | `3253e4a`（合入前） |
| 本轮最终实现/主线提交 | `dc0dd313d01a21616919078bc8cda85b620ba326` | `dc51642a6f02f0f83c5c0793de14243a4c234667` | 本交接文档所在提交（父提交 `fe5ce38ae3fc571dcd7c3940836025141f62fc70`；最终 SHA 见聊天回复与 `repositories.tsv`） |
| 最新远端 `main` | 同最终实现 | 同最终实现 | 同本交接提交（普通快进推送） |
| 同提交 CI | [52688191281](https://github.com/pu-007/gaborsight-science/actions/runs/52688191281) 成功 | Lab [52714439406](https://github.com/pu-007/gaborsight-lab/actions/runs/52714439406)、quality [52714439333](https://github.com/pu-007/gaborsight-lab/actions/runs/52714439333)、Pages [52714439375](https://github.com/pu-007/gaborsight-lab/actions/runs/52714439375)（`dc51642` 同提交均成功；此前 `24409af` 的 CI 因 `clear_demo` 旧首页选择器失败，`5983b86` 修复后 CI 又因 `tab_to` 30 次上限失败，`dc51642` 提高到 120 并重跑） | 同提交 Workspace docs CI [52720420749](https://github.com/pu-007/gaborsight-workspace/actions/runs/52720420749) 成功（Orca 复核时从 GitHub API 确认；原交接记“见最终回复”） |
| 正式发布版本 | Mooncakes `0.6.0` | Mooncakes `0.6.0` | 无软件版本 |
| 发布源提交 | `9687f4c82bc9e3dfa822293c0aaa899fa19de201` | `12fa03529962718606214f534bcd47a3a263fad4` | —（发布/交接记录） |
| Mooncakes ZIP SHA-256 | `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc` | `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5` | — |
| annotated `v0.6.0` 指向 | tag 对象 `1c6c81ec27ccb558967b002352142e4a51ee6ea9` → `9687f4c` | tag 对象 `8cac9a605d60096620f883025a8248b8498953ae` → `12fa035` | — |
| GitHub Release | ID `503476322`，[v0.6.0](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0) | ID `503477067`，[v0.6.0](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0) | — |
| 发布依赖/接入 | 无外部依赖 | Rabbita `0.18.0`、Science `0.6.0` | 文档记录 Science/Lab 发布与在线站点 |
| 在线部署 | — | GitHub Pages 实际部署提交：`dc51642…`（内容与 `24409af`/`5983b86` 相同，仅测试导航适配差异）；页脚与 `version.json` 显示实际提交 | — |
| 在线地址 | — | <https://pu-007.github.io/gaborsight-lab/>；画廊 <https://pu-007.github.io/gaborsight-lab/gallery/>；版本 [version.json](https://pu-007.github.io/gaborsight-lab/version.json) | — |

**必须区分的四个状态：**

1. **发布源**（Science `9687f4c`、Lab `12fa035`）：`v0.6.0` 标签、Release、Mooncakes 归档固定指向的提交；P6 未改。
2. **发布后主线**（Science `dc0dd31`、Lab `dc51642`）：包含 P5 发布后站点/文档提交与 P6 视觉升级、画廊、测试适配；不属于 `0.6.0` 源码包。
3. **在线部署**：Lab GitHub Pages 由最新 `main` 构建。`24409af` 是 P6 集成后首个成功部署（含 `85dfdac` 与 single-demo 修复）；`5983b86` 修 `tests/clear_demo.py` 对新首页/折叠协议入口的导航；`dc51642` 把 `tab_to` 键盘预算从 30 提高到 120 以适配新顶部导航。三次部署的静态站点内容一致，`version.json` 的 `commit` 最终记录 `dc51642…`。
4. **本地候选/历史验证**：Windows RC3 源码树、WSL 隔离验证构建、GitHub Actions 运行、P6 各任务分支和 wt-17 未提交证据均保留，不把本地候选写成已发布。

## 3. 并行任务与集成清单

| 任务/分支 | 仓库 | 分支与基线 | 最终提交 | 合入提交 | 主要文件与内容 | 验证/限制 |
| --- | --- | --- | --- | --- | --- | --- |
| P6-A 首页 | Lab | `p6-lab-home`；基线 `48de18a` | `9d21e6b00d3d0e7034c72f473fe3397ea023f9a7`（含 `e37a68c`） | merge `745ad85` | 首页 `home_view.mbt`、`cmd/web/home_catalog.mbt`、`home.css`、`main.mbt` 首页分支、`tests/home_browser.py`；品牌导航、三步指南、五模式大厅、三图/配置 `<details>`、首页测试与截图 | 首页浏览器 10 项/7 视口+深色通过；P6-A 不具备最终公共接线，需主对话开关 `home_gallery_ready` 与 `build-site` |
| P6-B 设计系统 | Lab | `p6-lab-ui`；基线 `48de18a` | `3eb89ad959bc79500f673c6fb9fcc18a469e843f` | merge `a6b67a7` | `ui-tokens.css`、`lab.css`/`history.css` token 化、按钮/表单/焦点/深浅色、配置/历史/备份/训练/校准展示；`tests/ui_controls.py`；测量区域固定浅色 token | `ui_controls` 通过；真实读屏未跑；只改视觉 token/布局，不改 Canvas 像素/校准几何 |
| P6-C 视觉科学画廊 | Lab | `p6-lab-gallery`；基线 `48de18a` | `a77b8dc9c115c7478cbe73f32a778acc83541cc8` | merge `77e8543` | `gallery/` 画廊页面（`index.html`、CSS、JS）、17 个固定提交资产与 `manifest.json`、`scripts/gallery-assets.py`、`tests/gallery_site.py`、`docs/visual-gallery.md` | 六视口、17 资产、灯箱焦点恢复、8 路由+历史/返回链路通过；品牌资产最终以 Workspace `fe5ce38` 重建，Gallery 的 Lab/Science 固定为 `48de18a`/`9687f4c` |
| P6-D 独立视觉审计 | Lab | `p6-lab-visual-qa`；基线 `48de18a` | `d777509ef97ac952fa52726c28915303de1138df`（含 `f8d0924`） | merge `ed543cd` | 独立基线报告与截图、`tests/visual_audit_capture.py`、`tests/visual_audit_gate.py`、报告 JSON；不修改产品源码 | 最终门禁 0 硬失败 / 399 advisory（small-target 381、link-wall 9、premature-result-panel 9）；硬阈值未放宽 |
| P6-E 公开展示与导航 | Workspace | `p6-workspace-public`；基线 `3253e4a` | `26f8f47`（分支末 `97ff1d7fa3448620d59058562cb8c86c03c55ec4`） | main 普通快进到 `97ff1d7`，随后品牌返工 `fe5ce38` | 公开展示导航、发布/赛事/品牌文档整合；合并 P5 两分支（`01580b4`、`0be6601`）；不改 `PROGRESS/GOALS/repositories.tsv/tasks` 主对话保留文件 | docs 链接检查通过；无产品代码 |
| P5 发布记录 | Workspace | `p5-github-release`；基线 `cd3a36a` | `c2a32bafc9997e1fc10d28c3f618325fcd4f045f` | 经 `97ff1d7` 合入 | `docs/releases/github/{README,lab-v0.6.0,science-v0.6.0,release-manifest}.md` | 与 main 分文件无冲突；仅文档 |
| P5 品牌初版 + wt-17 返工 | Workspace | `p5-social-preview`；基线 `cd3a36a` | 初版 `cee3d93e9a7aa915587cd03f0909f72f2dfdf6a7`；返工采纳 `fe5ce38ae3fc571dcd7c3940836025141f62fc70` | 初版经 P6-E 合入；四项未提交返工由主对话复制进 main | wt-17 的 `compose_svgs.py`、`workspace.svg`、`gaborsight-workspace.png`、`comparison.webp` 全部采纳；WSL 重跑 `tools/branding/build.mbtx --strict` 与 `--checks-dir /tmp/gs-branding-checks` | 三封面 109,879 / 95,705 / 98,502 字节；provenance 6 项哈希通过；wt-17 保留原始未提交证据未清理 |
| 主对话集成 | Lab | `main`（`48de18a` 之上） | `85dfdac40c58d26a1989d080238f8d26edf6f525` → `24409afe3f13350f0bf511c9b8d1322efe7f68d0` → `5983b86ab0aebfa5d93e378df8ab567f9dd2ebcb` → `dc51642a6f02f0f83c5c0793de14243a4c234667` | 普通快进推送 | 公共 CSS/站点构建/Pages/文档/测试适配；历史布局与焦点修复；`single-demo` 隐藏导航 summary 跳过；`clear_demo` 首页新入口导航与 Tab 预算 120 | 本地 Windows/WSL 全过；WSL 本地 `clear_demo --combined` 三视口通过；GitHub Actions 以 `dc51642` 记录 |

**冲突与集成决策：**

- 唯一文本合并冲突是 Lab `docs/README.md`：P6-B 新增设计系统条目、P6-A 新增首页条目；人工保留两条并顺延续号，后续补到 17 视觉画廊、18 视觉审计。
- `index.html` 加载顺序固定为 `ui-tokens.css` → `lab.css` → `history.css` → `home.css`；`home_gallery_ready=true` 打开首页画廊入口。
- `scripts/build-site.mbtx` 白名单扩为 **33 文件**（12 基础 + `gallery/` 21）；递归建立 `gallery/` 子目录，对画廊文本类文件执行公开文本检查；`tests/public_demo.py` allowlist 同步；`pages.yml` 增加 `gallery_site.py` 验收与库存检查；`scripts/release.mbtx` 白名单补充 `home.css`、`ui-tokens.css`、`gallery/`，但本轮未执行发布。
- `scripts/gallery-assets.py` 固定 Workspace 提交为 `fe5ce38…`，从最终品牌提交重建 3 张封面与 3 张 Gabor 图版等 17 个资产（约 638,833 字节），`--check` 通过。

**并行任务监听等待方式（给 Orca 参考）：** 主对话在工作树之外用 MoonBit 脚本 `watch_p6.mbtx` 轮询 7 个 worktree（5 个 P6 任务与 P5 的 wt-17/wt-19）每 10 秒读取 HEAD、工作区状态、未跟踪文件与 diff 摘要，仅在有变化时输出；当 5 个 P6 任务分支都出现提交且工作区干净时打印 `ALL_P6_BRANCHES_COMMITTED_AND_CLEAN` 并退出。Mbtx 运行超过前台宽限会自动转为后台 job，用 `job_output`/`job_wait` 读取结果，不轮询 shell。该脚本位于本会话 scratch（`.openseek/sessions/desktop-20261230-062119-695-966994282/scratch/watch_p6.mbtx`），仅作为本次等待的记录。

## 4. 实际产品变化

| 范围 | 旧问题 | 本次修改 | 用户体验 | 主要代码/证据 | 不足/边界 |
| --- | --- | --- | --- | --- | --- |
| 首页与导航 | 旧首页偏“协议预览 + 训练链接墙”，首屏没有明确的主要行动，五模式入口缺少解释 | 新首页“探索视觉感知”：品牌导航、主标题/副标题/导语、双主按钮（开始快速体验→`?mode=single&session=a`、浏览实验模式→`#modes`）、首页预览卡（2AFC 两时段/配置/全屏校准）、三步指南、五模式实验大厅、项目探索卡片、统一页脚 | 首屏明确“开始快速体验”，可滚动到五种模式；模式卡显示任务说明与预览，三图/配置收在可展开 `<details>`，主次按钮有序 | `cmd/web/home_view.mbt`、`cmd/web/home_catalog.mbt`、`home.css`、`main.mbt` 首页分支；`docs/home.md`；`tests/home_browser.py` | 首页全长约 2987px（1440x900）/4905px（390）；长页面是否显冗长供复核；旧训练页底部仍保留 `nav.tools.training-entry` 21 个链接（未在本轮收敛） |
| 首次引导 | 引导不完整、藏在旧布局中 | 三步指南（选实验、校准屏幕、作答查看结果）；首次引导 `<details>` 与首页布局一致；指南链接高度 ≥24px | 新用户先知道流程再进入实验；可折叠减少干扰 | `home_view.mbt` `home_guide`；`home.css` `.gs-guide-links` | 真实首次用户可用性未做人工测试 |
| 五模式大厅 | 占位/链接堆叠，模式差异不直观 | 5 张模式卡：单图检测（2AFC·两时段）、三图实验（2AFC·侧向掩蔽）、清晰图像（2AFC·相对对比度）、移图实验（1AFC·四方向）、拥挤实验（2AFC/4AFC·拥挤）；每卡有编号、kicker、视觉示意、标题、描述、主操作与配置/协议展开 | 模式区分更直观；三图三组协议与配置按需展开；清晰图像保留演示与完整实验，拥挤保留存在性与方向识别两个独立入口 | `home_mode_single/triplet/clear/moving/crowding`、`home_triplet_protocol_rows`；`tests/home_browser.py` 五模式卡片与主按钮 5 项断言 | 展开项对键盘/触屏的体验需实际点验；说明文字较长 |
| 拥挤链接墙重构 | P6-D 基线审计发现 link-wall advisory 9 条（主要在历史/首页等） | 首页把 21 个训练链接收进模式卡与 `<details>`；导航只保留品牌、实验大厅、历史记录、备份与恢复、视觉画廊、使用说明、GitHub；训练页仍保留底部链接栏 | 首页不再直接铺 21 个链接；主要入口从 3 类快速动作可达 | `home_view.mbt`、`home.css`；P6-D 报告 `link-wall: 9` 残留 | 残留 9 条 link-wall advisory 在历史/详情等页面；旧训练页底部导航未收敛 |
| 预览与时段交换 | 旧预览样式与设计系统不一致 | 首页预览保持 2AFC 两时段卡片与“交换时段顺序”按钮；按钮/输入框/字段统一 token、圆角、焦点与布局 | 预览更易读，按钮/输入状态一致；不改变任何正式实验任务或计时 | `home_view.mbt` `home_preview`、`ui-tokens.css`、`lab.css`；`preview.py`、`home_browser.py` | 预览为示意图，不参与校准与计分（页面明确说明） |
| 设计系统 | 各页面颜色、字体、圆角、按钮、焦点样式分散 | `ui-tokens.css` 定义 `--gs-paper`、`--gs-surface`、`--gs-ink`、`--gs-muted`、`--gs-primary`、`--gs-border`、`--gs-accent`、`--gs-radius`、`--gs-focus`、字体栈；`lab.css`/`history.css` token 化；数值使用 `tabular-nums`/`tnum`；深色模式系统 token；测量区域固定浅色测量调色板 | 全站视觉统一，深浅色可读，表单/结果/历史数字对齐 | `ui-tokens.css`、`lab.css`、`history.css`、`docs/design-system.md`、`tests/ui_controls.py` | 深色与品牌整体协调性需审美复核；advisory small-target 仍 381 条（多为原生 details/摘要 <32px 咨询阈值，硬阈值 24px 通过） |
| 按钮、表单与配置 | 控件高度/间距/焦点不一致，配置页信息层级弱 | 统一主/次/小按钮（最小 44px 触控高度/紧凑按钮）；输入、select、字段、帮助文本、错误提示统一样式；配置页分组、摘要与错误提示更清晰；锁定/自定义/高级状态截图保留 | 键盘焦点清楚；小屏与 200% 下可操作；错误提示可见 | `ui-tokens.css`、`lab.css`、`experiment_config_view.mbt`；`tests/ui_controls.py`、`tests/config_browser.py`、`config-after-*` 截图 | 200% 缩放配置页仍需滚动；仅浏览器自动检查与部分人工读图 |
| 校准、正式训练与结果 | 焦点轮廓被视口裁切、历史详情嵌套滚动、结果与训练页视觉层级弱 | `html{scroll-padding-block:16px;scroll-padding-inline:12px}` 及可聚焦元素 `scroll-margin-block/inline:12px`；历史详情移除 `sticky/max-height/overflow-y`；训练/校准页保持测量区浅色；结果/历史按钮和导出焦点修复 | Tab 到按钮时轮廓完整在视口内；历史详情不再嵌套滚动；测量区域颜色不被深浅色或 token 改变 | `lab.css`、`calibration_view.mbt`、`session_history.mbt`、`trial_browser.mbt`；`quality_a11y.py`、`tests/quality_resilience.py`、`single-demo` | 校准在 200% 缩放仍需滚动（P6-D V-05 未关闭）；真实显示器校准/亮度/时序未验证 |
| 历史、趋势与详情 | 窄屏 SVG 图表文字过小，详情嵌套滚动 | `history_view.mbt` 将三张 SVG 包入 `.history-chart-wrap`；`history.css` 设置 `max-width:100%;overflow-x:auto;border-radius`、`:focus-visible` 轮廓；`.history-chart{min-width:760px}` 保持可读字号，窄屏横向滚动 | 桌面图表清晰；390/200% 不压扁；滚动容器可聚焦并显示轮廓 | `cmd/web/history_view.mbt`、`history.css`；`tests/history_browser.py`、`docs/images/history/history-trend-1440.webp` 等 | 窄屏改横向滚动是可访问性/可读性取舍，需产品审美复核是否可接受；真实读屏未验证 |
| 备份与恢复 | 超长无空格文件名撑宽、按钮换行 | `#backup-file{overflow-wrap:anywhere;word-break:break-word}`、`.backup-panel{min-width:0}`；备份页按钮/导入结果/空状态统一设计系统 | 长文件名不再撑破 390px 视口；导入/导出状态清晰 | `lab.css`、`backup_view.mbt`；`tests/backup_reference.py`、`tests/backup_browser.py`、`backup-after-*` 截图 | 真实大备份文件与浏览器下载行为未覆盖所有浏览器 |
| 视觉科学画廊 | 缺少集中展示视觉与科学图版的入口 | 新增 `/gaborsight-lab/gallery/`：静态展览页，17 个固定提交资产（3 张品牌封面、3 张 Gabor 图版、5 模式界面/刺激/结果等）、`manifest.json`、无外部依赖约 200 行 JS（`<dialog>` 灯箱、焦点陷阱/恢复、减少动态、`aria-pressed`） | 可从首页“项目探索”进入；桌面/手机/深浅色/200% 可浏览；图片懒加载；灯箱可键盘关闭并恢复焦点 | `gallery/index.html`、`gallery/gallery.css`、`gallery/gallery.js`、`gallery/assets/*`、`scripts/gallery-assets.py`、`tests/gallery_site.py`、`docs/visual-gallery.md` | 静态画廊不是实验入口；Gabor 图版是展示图不等于已校准刺激；未验证实体屏幕/打印色彩 |
| 品牌与专题 README | 三仓 Social Preview 初版与 Workspace 构图不一致，文档入口分散 | wt-17 返工采纳：`workspace.svg`、`gaborsight-workspace.png`（98,502 字节）、`comparison.webp`、`compose_svgs.py`；`docs/branding/README.md` 更新三封面与溯源；README 顶部增加画廊与在线 Demo 图；新增 `docs/images/p6-home-1440.webp`、`p6-gallery-1440.webp` | 三仓封面统一 Split field 视觉；项目首页直接看到在线体验与画廊入口 | `docs/branding/README.md`、`docs/branding/social/*`、`README.md`、`tools/branding/compose_svgs.py`、`render-report.json` | 三张 Social Preview 的 GitHub 设置页上传仍需负责人手动完成；未验证第三方采用 |
| 响应式、可访问性与页面图版 | 小屏溢出、焦点轮廓裁切、图表过小 | 统一断点与卡片/按钮换行；390×844、360×820、200% 缩放、深色逐项检查；新增 `tests/visual_audit_gate.py` 与基线；键盘焦点轮廓 `outline 3px` 可见；`prefers-reduced-motion` 与跳转链接 | 所有检查视口无横向溢出（overflow=0 硬失败）；键盘可达；对比度检查 0 失败 | `tests/visual_audit_gate.py`、`home_browser.py`、`ui_controls.py`、`quality_all.py`；私有报告 `visual-audit-final-report.json` | 399 advisory 未全部消除；真实读屏（NVDA/JAWS/VoiceOver/Orca）未运行；无实体触屏测试 |

## 5. 页面与功能入口地图

**在线（GitHub Pages，部署 `dc51642`，内容与 `24409af`/`5983b86` 相同）：**

- 首页/实验大厅：<https://pu-007.github.io/gaborsight-lab/>
- 视觉科学画廊：<https://pu-007.github.io/gaborsight-lab/gallery/>
- 版本信息：<https://pu-007.github.io/gaborsight-lab/version.json>
- 历史中心：<https://pu-007.github.io/gaborsight-lab/?view=history>
- 备份与恢复：<https://pu-007.github.io/gaborsight-lab/?mode=backup>
- 使用说明：<https://github.com/pu-007/gaborsight-lab/blob/main/README.md>
- 科学库：<https://github.com/pu-007/gaborsight-science>；项目故事：<https://github.com/pu-007/gaborsight-workspace/blob/main/docs/story/evolution.md>

**本地/实验入口（相对 Lab 根 `index.html`；在线路径加 `/gaborsight-lab/`）：**

| 入口 | 地址/位置 | 说明与前置条件 |
| --- | --- | --- |
| 单图检测 | 首页主按钮「开始快速体验」或模式卡 01「进入单图训练」→ `?mode=single&session=a` | 2AFC 两时段；演示四题；进入训练先全屏校准；`?mode=single&session=a&configure=1` 进入配置 |
| 三图实验 | 首页模式卡 02 主按钮「开始三图实验」→ `?mode=triplet&protocol=contrast-full&session=a`；卡内展开「演示与完整协议（3 组）」 | 主按钮为完整对比度协议；展开后可选对比度/间距/无侧翼演示与完整协议及配置；演示为固定四题，完整实验为自适应阶梯 |
| 清晰图像 | 首页模式卡 03「进入清晰图像实验」→ `?mode=clear-full&session=a`；次按钮「进入清晰图像演示」→ `?mode=clear&session=a` | 相对对比度 2AFC；配置 `?mode=clear-full&session=a&configure=1`（演示无配置） |
| 移图实验 | 首页模式卡 04「进入移图训练」→ `?mode=moving&session=a` | 1AFC 四方向判断；配置 `?mode=moving&session=a&configure=1` |
| 拥挤实验 | 首页模式卡 05「进入拥挤训练」→ `?mode=crowding&session=a`；次按钮「进入拥挤方向识别」→ `?mode=crowding-direction&session=a` | 中心存在性 2AFC 与开口方向 4AFC 独立协议/存储键；配置在卡内「实验配置」展开 |
| 完整实验配置 | 各模式卡内「实验配置 · …」链接或 `?mode=<mode>&session=a&configure=1`（三图需带 `protocol=`） | 配置快照随会话保存；未开始前可编辑；已有历史不被新配置改写 |
| 历史中心/趋势 | 导航「历史记录」→ `?view=history`；历史内切换阶梯/对比/趋势 | 只读本地记录；无记录时显示空状态；趋势与对比图表在窄屏可横向滚动 |
| 会话详情与导出 | 历史列表展开 `<details>`；训练页 `#trial-history` | 显示无效原因、有效次数、阈值/缺失说明；JSON/CSV 导出按钮带焦点轮廓 |
| 备份与恢复 | 导航「备份与恢复」→ `?mode=backup` | 备份导入/导出；旧版本只读记录仍可查看；超长文件名可换行 |
| 旧版本只读 | 训练/历史页中的「查看 0.4.0/0.5.0 旧会话」「查看旧源码单图会话」等 | 只读展示旧数据，不续跑、不写回原记录；仅在该存储存在对应旧记录时出现 |
| 视觉科学画廊 | 导航或首页项目探索「视觉设计与品牌画廊」→ `./gallery/`（在线 `/gaborsight-lab/gallery/`） | 独立静态展页；图片懒加载；灯箱 Esc 关闭恢复焦点；返回 Lab 链接 |
| 品牌素材 | Workspace `docs/branding/` | 三张 1280×640 Social Preview PNG、SVG 源、`comparison.webp`、`render-report.json`；上传 GitHub Settings 由负责人操作 |
| 说明/文档 | 导航「使用说明」→ Lab `README.md`；首页页脚链接 Science/Lab/Workspace | 公开文档；无外部追踪脚本 |

**旧 → 新映射：**

- 旧首页 `.training-entry` 直接列出单图/三图/清晰/移图/拥挤训练链接 → 新首页五模式卡片 + 卡内 `<details>` 展开；旧链接选择器只保留在训练页 `nav.tools.training-entry` 底部。
- 旧首页首屏协议预览 → 新首页首屏“开始快速体验/浏览实验模式” + 预览卡片；训练页本身的任务演示和正式实验逻辑不变。
- 旧首页顶部简单导航 → 统一品牌头（品牌、实验大厅、历史记录、备份与恢复、视觉画廊、使用说明、GitHub）；窄屏折叠菜单。
- 旧历史图版/备份/配置样式 → token 化设计系统；入口地址不变，旧 URL 仍可用。

**不虚构 URL：** 本文件只列已由代码/测试/构建核对存在的入口。未验证的部署预览地址、临时分支预览和猜测路由不写入。

## 6. UI 与视觉设计交接

### 6.1 设计令牌（`gaborsight-lab/ui-tokens.css`）

- 色板：暖纸 `--gs-paper:#f3f0e7`、表面 `--gs-surface:#fffdf9`、深墨 `--gs-ink:#101826`、次文 `--gs-muted:#4f5d64`、深绿 `--gs-primary:#155d52`、边框 `--gs-border:#d8d1c1`、青色 `--gs-accent:#2fb5b2`、焦点 `--gs-focus:#a44a1d`、琥珀品牌辅助 `#e7a33c`（品牌/图版）；深色由 `prefers-color-scheme: dark` 与 token 覆盖，首页深色截图背景实测 `rgb(14,20,23)`。
- 字体：正文系统无衬线栈（含 `Noto Sans CJK SC`、`PingFang SC`、`Microsoft YaHei` 等），等宽 token `--gs-font-mono`；基准 16px；数字/表格/配置/历史使用 `tabular-nums` 与 `tnum`。
- 间距/圆角：4px 基准网格；卡片/按钮圆角 `--gs-radius:10px` 及局部小圆角；按钮主 44px 高，紧凑按钮保持可读；焦点轮廓 3px `--gs-focus`，配合 `scroll-padding`/`scroll-margin` 避免裁切。
- 布局断点：桌面 1440×900、1920×1080 DPR2、1366×768、1280×720、1024×768；平板/窄屏 768×1024、390×844、360×820；200% 缩放（720×450 DPR2）与深浅色。
- 测量隔离：`.calibration`、`#trial-*` 等测量区域局部映射到 `--gs-measure-*`，`:root:fullscreen` 与 `body:has(.calibration)` 固定暖纸背景；深色模式只改外围界面，不改刺激/背景灰度或校准屏幕的显示关系。
- 品牌标记：由 Gabor 条纹派生的圆形孔径（深墨圆底、五条竖直条纹、中心琥珀、两侧青色、外侧渐隐），为项目自创，不使用第三方 Logo。科学图版（Science 真实采样 Gabor、Weibull 合成观察者曲线）与装饰性 SVG 示意区分：前者随图版注明来源与参数，后者在代码中标 `aria-hidden`，不声称是校准刺激。
- 主观取舍：首页采用长滚动叙事（Hero → 指南 → 五模式 → 项目探索）；深色模式与暖纸品牌并在；历史图表窄屏选择横向滚动而非缩小字号；三图协议默认折叠避免首页链接墙；旧训练页保留完整模式链接栏保证直达与测试兼容。

### 6.2 真实前后截图

- Lab 首页前后：`gaborsight-lab/docs/images/home/before-1440x900.webp` → `after-1440x900-first-screen.webp`、`after-1440x900-full.webp`、`after-390x844-full.webp`、`modes-1440x900.webp`、`modes-triplet-expanded-1440x900.webp`、`keyboard-focus-1440x900.webp`、`dark-1440x900-full.webp`、`narrow-menu-open-390x844.webp`。
- 设计系统前后：`gaborsight-lab/docs/images/ui/{config,history,backup}-before-1440.webp` 与 `*-after-1440.webp`，以及 `*-after-390.webp`、`*-after-zoom200.webp`、`*-after-dark-1440.webp`、`training-before-*.webp`/`training-after-*.webp`、`history-after-detail-1440.webp`。
- 最终候选/公网：私有 `.local/orca-handoff/P6/screenshots/` 下 `home-1440x900-dpr1-viewport.png`、`home-1440x900-dpr1-full.png`、`home-390x844-full.png`、`home-dark-1440x900-full.png`、`gallery-1440x900-dpr1-viewport.png`、`public-full/*.png`、`public-gallery-*.png`；公开仓压缩图 `gaborsight-lab/docs/images/online-demo-home.webp`、`docs/images/p6-home-1440.webp`、`docs/images/p6-gallery-1440.webp`。

### 6.3 逐项回答

1. **首页是否还有链接墙？** 首页不再有旧版 21 条训练链接墙；导航与模式卡分层，三图协议在 `<details>` 内。旧训练页底部仍保留 `nav.tools.training-entry` 链接栏（21 条），如要求全站收敛可另开任务。
2. **按钮是否整齐？** 命令按钮统一 token、高度/内边距/字体和焦点轮廓；卡片操作按主/次/链接分层。自动检查 0 硬失败；但 399 advisory 中大量 `small-target`（<32px 咨询阈值）仍存在（含原生 summary/链接），建议产品复核。
3. **模式区分是否清楚？** 五张卡各有编号、kicker、专属视觉示意图、标题、短说明与主操作；自动检查 5 张卡、5 个主按钮；人工看过 1440 与 390 首屏，模式差异可辨认。
4. **首屏用途是否明确？** 首屏主按钮“开始快速体验”指向单图训练，次按钮“浏览实验模式”锚点 `#modes`；导语说明 Gabor/Tumbling E 任务、校准屏幕与本地记录。人工查看首屏截图后认为主行动明显。
5. **主操作是否明显？** 主按钮深绿实底、次按钮描边、链接次之；首页首屏双按钮，每张模式卡一个主按钮；焦点轮廓可见。
6. **空白是否过多？** 1440×900 首页长 2987px、390×844 长 4905px，Hero/指南/五模式卡片有较大节奏留白；是否显长需 Orca 审美判断，开发者对“移动端首屏到模式卡距离”不完全满意。
7. **卡片末行是否对齐？** 首页视觉审计 `maxGroupHeightDiff=0`、`maxGroupCenterDiff=0`（桌面各卡组）；窄屏 390 通过硬检查，但各卡说明文字长度不同，视觉上末行高度不完全一致，需人工看 `modes-1440x900.webp` 与完整首页。
8. **画廊是否有价值？** 画廊把 17 个固定提交资产集中展示，提供科学图版、品牌封面和界面形态的统一入口；灯箱/返回/焦点恢复通过自动检查；它对项目和评委是展示窗口，不替代实验本身。
9. **品牌是否一致？** 三张 1280×640 封面使用统一 Split field 与品牌孔径，Lab 页面暖纸/深墨/深绿/青色/琥珀与品牌图版呼应；Workspace README 使用同一组图；但深色模式与暖纸品牌并置、旧训练页未完全采用新首页视觉仍是不完全一致点。
10. **证据诚实度：** 已人工打开查看的截图包括：首页最终候选 1440 首屏/深色/390、画廊 1440 首屏、Lab `docs/images/home/*` 关键图（before/after/modes/guide）、`docs/images/ui/{config,history,backup}-after-1440.webp`、三张品牌封面与 `comparison.webp`；**未逐张人工查看** 的公网 `public-full` 其余截图、P6-D 基线 26 张（P6-D 作者称已看）、全部 `ui/` 前后 30+ 张及 `public-gallery` 其余视口（由自动脚本生成并断言）。不要把这些未逐张看的图写成已人工确认。

## 7. 关键技术实现与科学正确性

### 7.1 源码路径、类型与接口

- **Lab 入口与状态**：`cmd/web/main.mbt` 的 `main()` 根据查询参数分发历史/配置/备份/训练；`lab()` 在无模式时渲染 `home_site_header` + `home_sections`（`home_view.mbt`），有模式时仍使用原训练/校准/结果页路径；`home_catalog.mbt` 提供 `home_triplet_protocol_rows()`、`home_gallery_ready=true`、`home_gallery_href="./gallery/"`。
- **首页视图**：`home_view.mbt` 中 `home_hero`、`home_preview`、`home_guide`、`home_modes`、`home_mode_single/triplet/clear/moving/crowding`、`home_mode_card`、`home_explore`、`home_sections`；链接 href 复用 `TrainingMode::href(SessionSlot)`、`ExperimentKind::config_href`，没有新协议路由。
- **设计系统**：`ui-tokens.css`（token 与深色覆盖）、`lab.css`（基础组件、焦点、备份、测量隔离）、`history.css`（历史/趋势/详情与 `.history-chart-wrap`）、`home.css`（首页布局与卡片）；`index.html` 引入顺序固定；`history_view.mbt` 的 `history_staircase_svg`/`history_compare_svg`/`history_trend_svg` 包裹在 `.history-chart-wrap`。
- **画廊**：`gallery/index.html`、`gallery/gallery.css`、`gallery/gallery.js`、`gallery/assets/manifest.json`（17 项，`sha256`、`source` 固定提交、`role`）；`scripts/gallery-assets.py` 可重建并 `--check`；`tests/gallery_site.py` 验证 6 视口、灯箱焦点陷阱/恢复、路由。
- **构建/部署**：`scripts/build-site.mbtx` 33 文件白名单与子目录递归复制、公开文本检查；`tests/public_demo.py` allowlist 与关键文件断言；`.github/workflows/pages.yml` 在构建后执行 `gallery_site.py` 并检查库存；`scripts/release.mbtx` 更新 allowlist（未发布）。
- **数据契约与存储**：所有模式存储键、协议 ID、配置快照、历史/备份格式未改；P6 不新增/重命名存储字段。`clear_demo.py` 的测试导航辅助 `open_mode_link` 只适配页面入口，不改变被测数据。
- **CSS 作用范围**：`ui-tokens.css` 定义全局变量；测量区域通过 `.calibration`/`#trial-*` 等局部映射隔离；`history.css` 只影响历史/趋势/详情容器；`home.css` 只在 `.gs-home` 及首页组件作用；`gallery/` 独立样式表与脚本，不加载外部 CDN/字体/统计。

### 7.2 科学正确性确认与回归证据

本轮确认“未影响”的项目及依据：

- **Canvas 像素/刺激/背景灰度**：没有修改 Science、渲染器、`triplet_training.mbt`、`clear_training.mbt`、`moving_gabor`/`crowding` 或测量页绘图参数；P6-B 只在测量面板外围 token 化并固定 `.calibration` 调色板；证据：`tests/single-demo.mbtx` 两档通过、`tests/modes-browser.mbtx`/`tests/triplet-browser.mbtx` 在 CI、`tests/quality_all.py` 十组通过、`recompute_*` 校验。
- **CSS 尺寸/DPR/全屏/校准**：未改校准数学或 `#enter` 流程；`lab.css` 只添加滚动边距与焦点轮廓；`tests/preview.py`、`tests/calibration.py`、`tests/quality_a11y.py`、`tests/ui_controls.py`、`tests/clear_demo.py` 的校准/全屏断言通过；`single-demo` 两档（1440x900-dpr1、1920x1080-dpr2）通过。
- **Gabor/背景/计时**：没有改渲染实现、计时器、`ResponseTimeout`、`FocusLost`/`PageRestart` 状态机；`clear_demo --combined` 在 WSL 本地通过三视口（1440x900-dpr1、1920x1080-dpr2、390x844-dpr1；无历史旧槽参数），CI `dc51642` 复跑完整链路（含历史旧槽）以最终结果为准；`quality` 的 `cross-mode` 147s 与 `resilience` 39s 通过。
- **键盘/焦点/随机/阶梯**：没有改事件处理、随机种子、阶梯或估计器；`tests/quality_all.py` 的 `tabs`、`history`、`config`、`backup`、`integration` 通过；键盘焦点轮廓修复由 `quality_a11y.py` 与 `home_browser.py` 断言。
- **历史/导出/备份/跨标签**：没有改存储格式、导出字段或备份解析；`tests/history_browser.py`、`tests/backup_browser.py`、`tests/quality_resilience.py`、`tests/backup_reference.py` 通过；`clear_demo` 回查历史导出与会话字节一致（除入口导航适配外未改断言）。
- **未覆盖边界**：实体显示器亮度/时序/视距、多窗口物理焦点、真实读屏、人类被试/临床结果、长期训练效果、第三方采用未验证。

## 8. 工程验证与复现命令

### 8.1 工具链与环境

- Windows 原生：MoonBit 365 RC3（`moon version --all`），x64 MSVC 开发环境（`where.exe cl.exe`、`where.exe link.exe` 已核对），Z 工作区 `C:\Users\zion\gabor-sight-workspace`。
- WSL：Arch 隔离环境，Python 3.14、Playwright 1.66.1、Chromium Headless Shell `161.0.8219.4`（`CHROMIUM_PATH=/home/pu/.cache/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell`）；WSL `moon` 为 RC2，无 registry 缓存，本地浏览器验证通过 `.local/orca-handoff/P6/manifests/science-stamp.json` 固定值运行（真实 registry 校验由 GitHub Actions 执行）。
- GitHub Actions：`ubuntu-latest`、Python 3.12、Playwright 1.66.0；工作流 `Lab`、`Lab quality`、`Lab Pages`、Workspace `docs.yml`。

### 8.2 Windows RC3（Lab）

```powershell
cd C:\Users\zion\gabor-sight-workspace\gaborsight-lab
moon fmt --check
moon fmt --check scripts/release.mbtx scripts/build-site.mbtx
moon check --deny-warn
moon build
moon test --deny-warn          # 99/99
moon info --target js          # 无 .mbti 差异
moon test scripts/release.mbtx --target wasm --deny-warn   # 7/7
moon test scripts/build-site.mbtx --target wasm --deny-warn # 2/2
moonx scripts/build-site.mbtx --output _site --commit local-test  # 33 files
```

### 8.3 WSL 隔离浏览器回归（Lab 根）

```bash
cd /mnt/c/Users/zion/gabor-sight-workspace/gaborsight-lab
export CHROMIUM_PATH=/home/pu/.cache/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell
export TMPDIR=$(mktemp -d /var/tmp/gs.XXXXXX)
STAMP=/mnt/c/Users/zion/gabor-sight-workspace/.local/orca-handoff/P6/manifests/science-stamp.json
python -B tests/preview.py
python -B tests/home_fix_browser.py
python -B tests/home_browser.py
python -B tests/ui_controls.py
python -B tests/public_demo.py --site _site --prefix /gaborsight-lab/
python -B tests/gallery_site.py --site _site --prefix /gaborsight-lab/
ROOT="$PWD"
OUT="$(mktemp -d /var/tmp/gs-audit.XXXXXX)"
python -B tests/visual_audit_gate.py "$ROOT" "$OUT"
moonx tests/single-demo.mbtx "$PWD" /tmp/gs-single-final "$(command -v python)" "$CHROMIUM_PATH" "$STAMP"
python -B tests/quality_all.py "$PWD" /tmp/gs-quality-final2 --stamp "$STAMP" --groups all --parallel 2
```

**P6.1 命令勘误（2026-12-30 复核补记，P6.2 再校）：** 原稿误写 `public_demo.py … --stamp "$STAMP"`、`quality_all.py --root "$PWD" … --output …` 与 `visual_audit_gate.py` 缺位置参数；实际：`tests/public_demo.py` 不接受 `--stamp`（本地子路径和公网版本同样不接受），公网复验用 `python -B tests/public_demo.py https://pu-007.github.io/gaborsight-lab/ --expect-commit <完整 40 位 SHA>`；`tests/quality_all.py` 使用 `root destination` 位置参数而非 `--root`/`--output`，`--stamp` 按组合需要必填；`tests/visual_audit_gate.py` 需要 `ROOT OUT` 两个位置参数（或 `--base-url URL OUT`），只给 `ROOT` 会 argparse 退出 2；`tests/gallery_site.py` 本地站用 `--site _site --prefix /gaborsight-lab/`。上面命令已改为可原样复跑的形式。原运行结果与历史记录不变。

**P6.1/P6.2 计数勘误：** §8.2 的 Lab 单测在 P6.1 为 **105/105**、`build-site` 脚本单测为 **4/4**（原稿 99/99、2/2 是 P6 数字，保留为历史）；P6.2 最终候选数字以 §13 为准。P6.1 独立复验还发现 preview.py 在候选上因首页按钮改名“试用校准”超时（P6.2 A 线修复）、候选表单脚本格式在 WSL RC3 退出 255（P6.2 D 线修复）；相关四项在 P6.2 一并回归。

**实际结果（本地证据见私有目录）：**

- `preview.py` 通过；本地 `public_demo.py --site _site --prefix /gaborsight-lab/` 287 请求通过；`home_browser.py` 10 项/7 视口+深色通过（报告在 `reports/home-browser-report.json`）；`ui_controls.py` 通过（`reports/ui-controls-report.json`）；`gallery_site.py` 6 视口、17 资产、灯箱/路由通过（`reports/gallery-site-report.json`）；`single-demo.mbtx` 两档通过；`quality_all.py` 十组全部 ok，263.44s（smoke 23.66s、cross-mode 147.0s、resilience 39.19s、tabs 53.99s、a11y 6.51s、visual 30.36s、config 17.11s、history 109.73s、backup 4.98s、integration 74.24s；日志 `logs/*.log`、`logs/summary.json`）。
- `visual_audit_gate.py` 最终候选：`hard_failure_count=0`、`advisory_count=399`（small-target 381、link-wall 9、premature-result-panel 9；按页 home 132、history 113、single-entry 89、dark-home 15 等）；报告 `reports/visual-audit-final-report.json`。硬阈值（溢出 1px、裁剪 2px、重叠 2px、组高差 3px、组中心差 3px、最小目标 24px、触控 44px、焦点轮廓 2px）未放宽。

### 8.4 GitHub Actions 与公网验证

- Lab 最终提交 `dc51642…`：Lab CI `52714439406` **completed success**、Lab quality `52714439333` **completed success**、Lab Pages `52714439375` **completed success**（部署 `dc51642`；私有 `manifests/final-status.md` 与 `gh run list` 可回查）。
  - 演变：`24409af` 时 Pages `52709472910` 与 quality `52709472712` 成功、CI `52709472717` 失败于 `tests/clear_demo.py:399` 首页 `.training-entry` 选择器；`5983b86` 用 `open_mode_link` 适配首页/折叠协议后，quality `52713287746` 与 Pages `52713287378` 成功，但 CI `52713287541` 在新顶部导航下 `tab_to` 30 次上限不足（`查看旧会话` 实际需第 35 次 Tab）；`dc51642` 将 `tab_to` 提高到 120 并在 WSL 测到 legacy 链接 Tab 35 命中，本地 `clear_demo --combined` 三视口通过（不含历史旧槽块），随后 CI `52714439406`、quality `52714439333`、Pages `52714439375` 均 completed success。
- 公网完整验证（最终部署 `dc51642`）：`python -B tests/public_demo.py https://pu-007.github.io/gaborsight-lab/ --expect-commit dc51642a6f02f0f83c5c0793de14243a4c234667 --screenshots .../screenshots/public-full` **PASS，287 requests**；产物已刷新在 `screenshots/public-full/`（含 `version.json`、首页 1440/390/1920 DPR2/200% zoom、历史、配置错误/应用、备份导出/导入、完整结果、单图结果、标签页冲突、路由等截图）。`24409af` 与 `5983b86` 部署时也曾完成核对并分别 PASS；`version.json` 最终 `commit=dc51642…`（见 `manifests/public-version.json` 与 `manifests/final-status.md`）。
- 公网画廊捕获脚本 `public_capture.py`（在私有目录）：读取 `version.json` 与 `gallery/assets/manifest.json`，生成 `manifests/public-version.json`、`manifests/public-gallery-manifest.json` 与 `screenshots/public-gallery-*.png`；灯箱 Escape 关闭并恢复焦点已断言为 `True`（`24409af` 捕获记录）；最终 `dc51642` 部署后已重跑，`manifests/public-version.json` 更新为 `commit=dc51642…`，画廊截图与 manifest 同步刷新。
- Workspace：`moonx scripts/docs.mbtx` 本地链接检查通过；`git diff --check` 通过；提交后推送 `main`，Workspace docs CI 结果见最终回复。

## 9. 本轮发现的问题修复反例

只记录真实发生、可复现的问题：

1. **single-demo 隐藏导航 `<summary>` 被 Tab 循环卡住**：新首页/导航含折叠 `<details>` 的隐藏摘要，`tests/single-demo.mbtx` 的顺序 Tab 假设所有 summary 可聚焦；修复为只激活可见的 summary（`24409af`），本地两档与后续 CI 重跑通过。
2. **CI `clear_demo.py` 仍用旧首页 `.training-entry` 选择器 + 新顶部导航超 `tab_to` 上限**：`tests/clear_demo.py` 在 `?mode=single&session=a` 等入口从首页激活 `.training-entry a[...]`，新首页无该容器（训练页才有），CI 在 `clear_demo.py:399` 超时。修复为 `open_mode_link()`：优先训练页 `training-entry`，否则首页 `.gs-mode-card`/通用 href 匹配；若目标在折叠 `<details>` 中先展开 `details.gs-protocols` 再键盘激活；已在 WSL 逐个验证 single/clear/三图三协议/390 小屏链接（`5983b86`）。随后 CI `52713287541` 暴露新顶部导航让旧 30 次 Tab 上限不足，`查看旧会话` 在第 35 次 Tab 才聚焦；`tab_to` 提高到 120（`dc51642`），WSL 本地 `clear_demo --combined` 三个视口（不含旧槽参数）全部通过。
3. **焦点轮廓被视口裁切**：P6-D 门禁发现 Tab 到顶部/底部按钮时 `:focus-visible` 轮廓超出视口；在 `lab.css` 增加 `scroll-padding` 与 `scroll-margin` 后 0 硬失败。
4. **历史图表在窄屏文字 <9.5px / 嵌套滚动**：原详情 sticky + `max-height/overflow-y` 与外层滚动冲突，窄屏图表压缩字号；改为 `.history-chart-wrap` 横向滚动（`min-width:760px`）加 focus-visible 轮廓，移除详情嵌套滚动；见 `history.css`、`history_view.mbt`。
5. **备份超长无空格文件名撑宽 390 视口**：`#backup-file` 加 `overflow-wrap:anywhere;word-break:break-word`，`.backup-panel{min-width:0}`；`backup-after-390` 与长文件名测试通过。
6. **首页指南链接高度 <24px**：`home.css` 中 `.gs-guide-links a` `min-height:24px`，通过硬可点击目标阈值。
7. **quality_resilience 并行竞态**：本地并行十组中第二次被拒绝写入断言偶发早于状态更新；测试等待 `refused.length >= 2`（timeout 5000ms）后再断言，保留所有断言，减少轮询竞态；单组与整组复跑通过。
8. **Lab `docs/README.md` 合并冲突**：P6-A/P6-B 同时改目录，人工保留两条并顺延续号 15/16，随后补 17/18。
9. **`home_browser.py` 深色背景 token 值变化**：深色断言改为实际设计 token `rgb(14, 20, 23)`；`ui_controls.py` 在读取 token 前等待应用挂载 `#cfg_start_level`。
10. **`visual_audit_gate.py` 旧选择器/启发式误报**：按新首页/画廊选择器适配（主按钮、模式卡、`.gs-mode-card`、`.history-chart-wrap` 作为滚动容器、灯箱 `dialog[open]` 等），未放宽硬阈值；画廊页单独做图片/灯箱/返回检查。
11. **真实未解决/候选事项**：P6-D V-03 单图入口未校准 0 结果面板（首页/单图入口显示空结果区域，advisory `premature-result-panel` 共 9 条）；V-05 校准页 200% 缩放仍需滚动；`history` 图表窄屏横向滚动取舍；旧训练页仍保留 21 条链接墙；`small-target` 399 中 381 条为 <32px 咨询项；真实读屏与实体显示器未测。不要把这些写成已解决。

## 10. 截图图版证据索引

统一环境：WSL Linux 隔离无头 Chromium Headless Shell `161.0.8219.4`（Playwright 1.66.1），合成校准流程、无人类被试数据；颜色/亮度不代表实体显示器。公开仓库只保留压缩后的 webp/png；原始大图在私有目录 `.local/orca-handoff/P6/screenshots/`（Windows: 工作区根目录 `.local\orca-handoff\P6\screenshots\`；WSL: 工作区根目录 `.local/orca-handoff/P6/screenshots/`）。

| # | 证据项 | 页面/视口/DPR | 提交/来源 | 文件位置 | 人工读图 |
| --- | --- | --- | --- | --- | --- |
| 1 | 首页旧版（Before） | 首页 1440×900 DPR1，浅色 | P6-A 基线 `48de18a` | `gaborsight-lab/docs/images/home/before-1440x900.webp` | 是（关键图） |
| 2 | 首页新版首屏（After） | 首页 1440×900 DPR1 首屏 | P6-A `9d21e6b` / 最终集成 | `gaborsight-lab/docs/images/home/after-1440x900-first-screen.webp`；私有 `home-1440x900-dpr1-viewport.png` | 是（首屏） |
| 3 | 首页桌面首屏最终候选 | 1440×900 DPR1，最终构建 | Lab `24409af`/`5983b86`/`dc51642` 内容 | 私有 `screenshots/home-1440x900-dpr1-viewport.png`；公开压缩 `docs/images/p6-home-1440.webp`、`gaborsight-lab/docs/images/online-demo-home.webp` | 是 |
| 4 | 完整实验大厅 | 首页 1440×900 DPR1 长图 | 最终集成 | `gaborsight-lab/docs/images/home/modes-1440x900.webp`；私有 `home-1440x900-dpr1-full.png` | 是（关键区） |
| 5 | 三图协议选择展开 | 首页/三图卡 `<details>` 1440×900 | P6-A | `gaborsight-lab/docs/images/home/modes-triplet-expanded-1440x900.webp` | 是 |
| 6 | 配置界面（前后） | 配置页 1440×900 DPR1，浅色 | P6-B `3eb89ad` | `gaborsight-lab/docs/images/ui/config-before-1440.webp`、`config-after-1440.webp` | 是（after） |
| 7 | 校准界面 | 校准页 1440×900 合成校准 | 最终集成 | `gaborsight-lab/docs/images/ui/training-after-calibration.webp`（before 同目录） | 否（自动检查） |
| 8 | 正式实验与结果 | 训练/结果页 1440×900 | 最终集成 | `gaborsight-lab/docs/images/ui/training-after-result.webp`、`training-after-result-dark.webp`；公网 `public-full/full-result-1440x900.png`、`single-result-1440x900.png` | 否（自动检查；部分公网图仅生成） |
| 9 | 历史趋势/中心 | 历史页 1440×900、详情 | P6-B/集成 | `gaborsight-lab/docs/images/history/history-trend-1440.webp`、`history-detail-1440.webp`、`docs/images/ui/history-after-1440.webp`、私有 `public-full/history-1440x900.png` | 是（部分 after 图） |
| 10 | 备份与恢复 | 备份页 1440×900、390、长文件名 | P6-B/集成 | `gaborsight-lab/docs/images/ui/backup-before-1440.webp`、`backup-after-1440.webp`、`backup-after-390.webp`、`docs/images/visual-audit/18-backup-long-filename-390.webp` | 是（after-1440） |
| 11 | 视觉科学画廊 | 画廊桌面 1440×900；公网六视口 | 最终集成 `fe5ce38` 品牌资产 | 私有 `screenshots/gallery-1440x900-dpr1-viewport.png`、`public-gallery-*.png`；`docs/images/p6-gallery-1440.webp`（`gaborsight-lab/docs/images/online-demo-home.webp` 为首页截图，已列在第 3 行） | 是（桌面首屏） |
| 12 | 三仓品牌封面 | 1280×640 PNG 三张 + 组合预览 | Workspace `fe5ce38` / wt-17 返工 | `docs/branding/social/{science,lab,workspace}.png`、`previews/comparison.webp`；Lab 画廊 asset 同源 | 是三张封面与组合图 |
| 13 | 手机 390×844 | 首页 390×844 DPR1 长图 | 最终集成 | `gaborsight-lab/docs/images/home/after-390x844-full.webp`；私有 `home-390x844-full.png`；`public-full/home-390x844.png` | 是（私有 390 长图） |
| 14 | 200% 缩放 | 首页 720×450 DPR2（zoom 200） | P6-A/最终集成 | `gaborsight-lab/docs/images/quality/zoom-200-home.webp`、`zoom-200-single-prompt.webp`、`zoom-200-calibration-confirmed.webp`；公网 `public-full/home-zoom-200.png` | 否（自动检查） |
| 15 | 键盘焦点 | 首页 1440×900，Tab focus-visible | P6-A/P6-B | `gaborsight-lab/docs/images/home/keyboard-focus-1440x900.webp`；`home-browser-report.json` `keyboard_focus` | 否（自动断言 + 报告） |
| 16 | 深色首页 | 首页 1440×900 DPR1 深色长图 | 最终集成 | `gaborsight-lab/docs/images/home/dark-1440x900-full.webp`；私有 `home-dark-1440x900-full.png` | 是 |
| 17 | 最终在线首页与版本 | 公网首页 1440×900/1920×1080 DPR2/390/200%，附 `version.json` | Pages 部署 `dc51642`（最终构建内容与 `24409af`/`5983b86` 一致；最终 `public_demo.py` 287 请求 PASS） | 私有 `screenshots/public-full/{home-1440x900.png,home-1920x1080-dpr2.png,home-390x844.png,home-zoom-200.png,version.json}` | 是（public-full 的首页 1440/390 曾查看；其余由脚本生成） |
| 18 | 视觉审计基线/最终门禁 | 26 张基线截图（`docs/images/visual-audit/*.webp`）与最终报告 JSON | P6-D `d777509` + 最终候选 | `gaborsight-lab/docs/images/visual-audit/`；私有 `reports/visual-audit-final-report.json` | 否（P6-D 作者称已看，主对话未逐张打开） |

**未完成/未验证：** 真实屏幕阅读器、实体显示器亮度/时序/视距、多窗口物理焦点、第三方采用、长期训练效果或临床结果未验证；P6-D 基线 26 张与全部前后截图未逐张人工读图；公网最终部署 `dc51642` 的 `version.json` 与完整 `public_demo.py --expect-commit` 已复验 PASS（287 请求），画廊重捕获结果记录在 `manifests/final-status.md`。

## 11. 给 Orca gs-lead 的独立复核入口

### 11.1 工程复核起点（先在独立检出/干净工作树核对）

1. 拉取三仓远端并核对 SHA：Science `dc0dd31`、Lab `dc51642`、Workspace 本交接提交；`git status --short --branch` 应干净；检查 Lab `dc51642` 的父提交 `5983b86`/`24409af`/`85dfdac` 与 Workspace `fe5ce38` 的四项品牌返工是否都在。
2. 按第 8 节命令复跑：Lab Windows `moon fmt --check`、`moon check --deny-warn`、`moon test --deny-warn`（99/99）、`moon test scripts/release.mbtx --target wasm --deny-warn`（7/7）、`moon test scripts/build-site.mbtx --target wasm --deny-warn`（2/2）、`moonx scripts/build-site.mbtx --output _site --commit test`（33 files）；WSL 环境按 `docs/testing.md` 复跑 `public_demo.py`、`home_browser.py`、`ui_controls.py`、`gallery_site.py`、`visual_audit_gate.py`、`single-demo.mbtx`、`quality_all.py --groups all --parallel 2`，以及 CI 的 `clear_demo.py --combined`（本次修复重点）。
3. 易出问题的位置：`tests/clear_demo.py` 的 `open_mode_link`（首页/训练页/折叠 details 的入口差异）；`tests/quality_resilience.py` 的等待条件；`tests/visual_audit_gate.py` 对新首页/画廊的排除逻辑是否误放行；`scripts/build-site.mbtx` 白名单是否真含 `gallery/` 全部 21 文件且拒绝路径穿越/外部依赖；`tests/public_demo.py` allowlist 与关键文件断言；`history.css` 窄屏滚动容器与焦点；测量区域 token 隔离是否影响 canvas 外部尺寸；`gallery/gallery.js` 的灯箱焦点陷阱/Escape/减少动态；品牌 `fe5ce38` 重建的 SHA-256 是否与 `manifest.json` 一致。
4. 用公网核对最终部署：<https://pu-007.github.io/gaborsight-lab/version.json> 的 `commit` 应等于最终 Lab `main`，页脚应显示同一短 SHA；`/gallery/` 应返回 200 且 17 个资产可加载。

### 11.2 产品体验完整点击路径

在线或本地按顺序点：首页 → 首屏「开始快速体验」（单图训练）→ 校准（全屏/退出）→ 演示/完整训练 → 结果/历史导出；返回首页 → 「浏览实验模式」→ 逐张模式卡：单图「进入单图训练」、三图主按钮与展开“演示与完整协议（3 组）”（对比度/间距/无侧翼）、清晰图像实验/演示、移图训练、拥挤训练/方向识别；在每个模式卡内展开“实验配置”查看配置链接；导航依次进入历史记录（切换阶梯/对比/趋势、展开详情、导出）→ 备份与恢复（导出/导入状态）→ 视觉设计与品牌画廊（滚动懒加载、打开灯箱、Escape/焦点返回、返回 Lab）→ 使用说明/GitHub 外链。用 390px 宽和 200% 缩放重复关键路径，检查主操作、模式区分、空白、卡片末行、深色模式与焦点。

### 11.3 视觉审美 12 维度（请主动指出开发者不满意点）

1. **首屏层级**：标题/副标题/导语/双按钮与预览卡是否一眼抓重点；移动端首屏到模式卡距离是否过长（开发者不完全满意）。
2. **信息架构**：Hero → 三步指南 → 五模式 → 项目探索的叙事是否顺；是否需要缩短长页。
3. **模式区分**：五张卡的编号/kicker/示意图/颜色/标题是否足够区分，尤其三图与清晰图像的 2AFC 视觉差异。
4. **卡片节奏与对齐**：1440 下 `maxGroupHeightDiff=0`，但说明长度不同造成末行不完全齐；请检查 `modes-1440x900.webp` 与全页。
5. **按钮与链接层级**：主/次/紧凑/链接层级是否清晰；首页 `.gs-guide-links`、`summary` 等小目标（399 advisory）是否影响触屏。
6. **色彩与品牌**：暖纸/深墨/深绿/青色/琥珀与三仓封面的统一度；深色首页是否仍显品牌而非纯黑模板。
7. **排版与数字**：系统字体栈、CJK 断行、表格/配置/历史 `tnum` 是否稳定；标题字重/行高是否舒适。
8. **图表可读性**：历史趋势/详情在 1440、390、200% 的对比度与字号；窄屏横向滚动取舍是否可接受。
9. **配置与表单密度**：配置页分组、错误提示、锁定/自定义状态是否过密或过空；备份长文件名与导入状态。
10. **训练与测量界面**：校准/训练/结果的浅色测量隔离是否与外围深色/暖纸协调；结果面板空状态（P6-D V-03）是否显得突兀。
11. **画廊审美与科学表达**：17 个资产排序、章节节奏、灯箱、品牌图版与示例数据标注是否清楚标明合成/非临床。
12. **响应式与可访问性细节**：390/360/200%/键盘/减少动态/焦点轮廓；深色下链接对比；未真实读屏。

**已知开发者不满意/需裁决的点：**历史图表窄屏横向滚动是否可接受；首页长页面与深色模式是否与画廊协调；旧训练页仍保留 21 链接墙是否收敛；单图入口未校准 0 结果面板（V-03）与校准 200% 滚动（V-05）未解决；399 advisory 是否继续收敛；真实读屏未测。

### 11.4 赛事与开源评审对照（不虚构评分、采用、奖项、临床）

**口径说明（2026-12-30 复核补记）：** 未重新取得可公开引用的现行章程全文。主办方 2026-11-13 官方站点固定源码逐字支持“工程深度与实现强度、技术贡献与攻关、生态增量、开发与验证能力”四个历史维度及当时每项 25 分；当前 12 月公开站点直接展示的是六条验收概述，章程链接匿名访问跳转飞书登录，无法直接确认 12 月章程原文、九项全文或当月评分权重。仓内[申报与验收清单](../../competition/checklist.md)亦注明此前季度权重不作为 12 月硬性规则。因此下表的四个维度按 **2026-11-13 历史口径** 排列并标明日期，正式评分、现行九项口径与通过状态仍未核实；项目内部的“科学性/创新性/工程性/社会价值/可用性”展示角度不是主办方四维。九项逐条证据分别见 [Science 验收矩阵](../../competition/acceptance-matrix-science.md) 与 [Lab 验收矩阵](../../competition/acceptance-matrix-lab.md)。

| 维度（2026-11-13 历史口径，非现行章程确认） | 已完成与最有力证据 | 不足 | 提升方向 |
| --- | --- | --- | --- |
| 工程深度与实现强度 | Lab MoonBit + Rabbita 与 Science 0.6.0 独立库；Lab 99/99、release 7/7、build-site 2/2、33 文件静态站点；P6 首页/设计系统/视觉科学画廊/独立视觉审计；三仓 CI 与 Pages 部署 | 恒定刺激法、多阶段步长、拟合不确定度未实现；P6 主要改前端视觉/展示，非新科学算法；历史图表取舍与 advisory 待收敛 | 继续 Science 可复现实验与估计器扩展，分层清理 advisory 与可访问性实测 |
| 技术贡献与攻关 | 单位/状态类型表达、独立 Python/NumPy 参考、22 个 Z3 目标、4K 局部窗口；校准/恢复/跨标签协调、配置快照、历史/趋势/备份 v1；P6 视觉门禁与品牌返工 | 证明不覆盖浮点/渲染/设备；模拟只描述给定 Weibull 模型；P6 没有外部性能/内存基准 | 补外部同口径对照、性能与环境测量并如实报告 |
| 生态增量 | Science/Lab 0.6.0 均已发布 Mooncakes（固定源/ZIP 摘要/tag/Release），Lab 是公开包真实下游；两个项目自带消费者在注册表 0.6.0 上 7/7 与 6/6；GitHub Pages 在线 Demo 与画廊可访问 | 尚无外部第三方采用记录；在线站点是发布后 main 的静态站点，与 0.6.0 源码包非逐字节相同；Archive 不重新发布 | 补外部消费者示例、采用证据与反馈；保持内部采用与第三方采用分开 |
| 开发与验证能力 | 三仓同提交 CI、Windows RC3 与 WSL 隔离无头 Chromium 分工、十组质量矩阵、视觉门禁 0 硬失败、公网完整 `public_demo` 287 请求、失败反例与独立复核记录 | advisory 399、真实读屏与实体显示器/亮度/时序/多窗口物理焦点未测；P6-D 基线与部分前后图未逐张人工读图 | 补人工读图记录、真实读屏轨迹与可复现命令，保持未验边界 |

**九项与发布边界：** 九项按两份验收矩阵逐条核对（官方当前章程原文与最终验收结论待核）。0.6.0 包源与当前主线/Pages 必须区分：Science 发布源 `9687f4c`、当前 main `dc0dd31`；Lab 发布源 `12fa035`、当前 main 与 GitHub Pages 部署 `dc51642`（P6 阶段）；三张 Social Preview 封面已交付到仓库与站内展示，但 GitHub 自定义分享图（Open Graph）目前未上传，未修改仓库设置。

**建议验收顺序：** 1) 核对远端 SHA/CI/Pages 与私有 manifests；2) 复跑 Lab Windows 单测与 `build-site`；3) WSL `clear_demo --combined`、`single-demo`、`quality_all` 与 `visual_audit_gate`；4) 公网 `version.json`/画廊/完整 `public_demo.py` smoke；5) 按 11.2 体验路径与 11.3 十二维度看图、点键盘/深色/390/200%；6) 对照 11.4 与不足清单给反馈；7) 在收到 Orca 反馈前主对话不启动下一阶段、不清理工作树或原始证据。

## 12. P6.1 本地集成结果（2026-12-30，未推、未部署）

按 `GaborSight-P6.1/MAIN.md`，主对话已完成 P6.1 四个交回单的核验/合入与主对话任务，并在本地完成完整回归。**本轮不推送、不部署、不发布、不清理**：`origin/main` 与在线 Pages 仍为 `dc51642a6f02f0f83c5c0793de14243a4c234667`；Lab 本地 `main` 为 `73aa49b2cb973a1695546d815756cfe5d8279db2`（领先 11 个提交），Workspace 本轮文档提交本地未推。记录见 [GS-019](../../../tasks/active/GS-019.md)，私有证据在 `.local/orca-handoff/P61/`（README、inventory、logs、reports、screenshots、manifests）。

### 交回单与本地提交

| 线 | 分支 / worktree（保留） | 交回 SHA | 合入 Lab 本地 main |
| --- | --- | --- | --- |
| A 首页/共享页头 | `p6-fix-home` / `.worktrees/p6-fix-home` | `ab2eb0180eb7c31f46d428d0a38b00fcec223ddf` | `7943c36384db7a18c7a1624e8b365ef31d93d021` |
| B 训练校准 | `p6-fix-session` / `.worktrees/p6-fix-session` | `8c7417e793bfa6e06f6cd18ce2247c71488d04d6` | `04bda154195ce039b4dcedf76f31494413a6b43a` |
| C 画廊 | `p61-lab-gallery-c` / `.worktrees/p61-lab-gallery-c` | `5f46f86dff12d58c99ed10dee44bf946050b0a66` | `cc083dd5e0f44cb86cc5fb2cf1b8026f4af5c237` |
| D 构建/门禁 | `p6-fix-gates` / `.worktrees/p6-fix-gates` | `d32e057ff99a40d0178d40ea41e84e824193f3b9` | `5cf58ef0ed08805e2240bb16fd12d13364c57d46` |

主对话自有提交 `f831227027e40e233691f50085556296d8ab0be4`（历史趋势窄屏与配置拒绝焦点/上下界）、`7d469f1241df1827283b0759751530c8aa1d6881`（密集趋势点标签抽稀），最终本地集成提交 `73aa49b2cb973a1695546d815756cfe5d8279db2`（19 文件，+280/−177）。

### 集成要点

- **历史趋势窄屏**：单点图按容器适宽（最大 560px）、图外摘要含精确阈值/单位与数据表入口；多点图横向滚动容器可聚焦并支持 ←/→/Home/End，图外有滚动提示；密集点标签相邻 `<76` 抽稀；阈值表格数值列不拆行。
- **配置拒绝**：按当前 min/max 实时给出允许范围；`SaveAndOpen` 被拒时聚焦首个错误字段并展开其 details；其它拒绝聚焦 `#config-apply-error`；错误概要为 `ul > li[data-field]`。
- **B 接线与旧测试适配**：`main.mbt` 接入 `training_task_card`、折叠 `training_links(slot=, current=)`（按当前槽生成链接）、`training_config_panel`、`session_history`（新会话紧凑空态 id `session-empty-state`、导出面板、存储阻断态）与独立 `stop_control`。适配仅按新语义调整选择器/等待，不删除断言：`single-demo.mbtx` 展开详情计数新 UI 10/7（旧构建 8/5）；`triplet-browser.mbtx` 通过折叠训练导航/首页协议组导航、按需显式切槽，并在「退出全屏查看历史与导出」后等待 `#session-result` 取得焦点（B 的异步退出聚焦）；`clear_demo.py` 打开模式时展开目标所在 `details`、按需切槽，并将停止退出焦点轮廓断言改到 `#session-result`。
- **D 门禁**：`visual_audit_gate.py` 选择器与训练状态检查随新首页/折叠导航/空态更新；修前红线为新脚本基线 107 硬失败/748 advisory（旧脚本 0/399），合入未配套时 40 硬失败/114 advisory，修后 **0 硬失败 / 254 advisory / 329 exceptions**（advisory = small-target 217 + link-wall 37）。

### 验证

- Windows Lab：`moon fmt --check`（含 mbtx 脚本）、`moon check --deny-warn`、`moon build`、`moon test --deny-warn` 105/105、`moon test scripts/build-site.mbtx --target wasm --deny-warn` 4/4。
- WSL 隔离无头 Chromium：`public_demo.py`（287 请求与历史导航诊断）、`home_fix_browser.py` 6/6、`home_browser.py` 10 项、`training_b_fix.py`、`ui_controls.py`、`gallery_site.py`、`config_browser.py`、`build_site_allowlist.py`、`single-demo.mbtx`、`modes-browser.mbtx`、`triplet-browser.mbtx`、`clear_demo.py --combined`（三视口）、`full_modes.py`、`full_mode_edges.py` 全部通过；`quality_all.py --groups all --parallel 2` 十组全部 exit 0（268.21s）；四项下载复算（单图/模式/三图/清晰演示）exit 0。
- 实际查看截图：`390/720` 趋势单点与多点、`1440/1920` 配置拒绝（见 `.local/orca-handoff/P61/screenshots/`）。
- 未验证与限制：真实读屏、实体显示器亮度/时序/物理多窗口焦点、第三方采用、长期训练/临床效果；WSL 本地 `moonx` 使用私有固定 Science 戳，真实 registry stamp 由 CI 执行。等待复核与推送/部署授权；在此之前公开站点仍展示 P6 的 `dc51642`。
