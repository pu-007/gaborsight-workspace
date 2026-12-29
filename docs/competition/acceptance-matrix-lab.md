# GaborSight Lab · 赛事验收矩阵

[申报与验收清单](checklist.md) · [Science 验收矩阵](acceptance-matrix-science.md) · [项目进度](../../PROGRESS.md) · [Lab 仓库](https://github.com/pu-007/gaborsight-lab)

核对日期：2026-12-29。上一轮独立验收基线为 `6a0af3a53544777565f03f71097143f8ec5e6a0e`（0.5.0 已发布）；本轮主线提交 `7f79b5ec87d79484625a5f257cc7ad316442d492` 修复单图/移图题量说明并由协议配置统一生成说明，新增三图与清晰图像完整自适应实验模式（与四题演示隔离）；后续 `c31eab0` / `d6de0f9f3047cf93292082915211d1dbbbfbb128` 把完整模式两档视口无头流程、实际下载、独立复算、篡改拒绝与截图纳入仓库脚本和 CI。`moon.mod` 版本为未发布的 `0.6.0` 候选。已发布最新版本仍为 Mooncakes `0.5.0`。以下每条区分「当前状态 / 证据 / 提交 / 复现命令 / 公开链接 / 仍存问题 / 解决办法 / 验收条件」。

## 阶段三九项标准

### 1. 以 MoonBit 为主要实现语言

- **状态**：满足。
- **证据**：应用代码在 `cmd/web/*.mbt` 以 MoonBit + Rabbita 0.18.0 编写；JS FFI 仅限 Canvas、全屏、帧调度、本地存储等平台能力，边界写入 `docs/application.md`；科学计算全部经 Mooncakes Science 0.5.0 公共 API 调用，不在前端复制算法。
- **提交**：`7f79b5ec87d79484625a5f257cc7ad316442d492`。
- **复现命令**：`moon check --deny-warn --target js`、`moon build --target js`。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab>。
- **仍存问题**：无。
- **验收条件**：CI 与发布构建均由 MoonBit 源码生成 `web.js`。

### 2. GitHub 仓库公开可访问，提交记录清晰

- **状态**：满足。
- **证据**：公开 main 可克隆；本轮提交将协议文案配置、完整模式、测试和文档集中记录，历史中保留失败样本与修正提交。
- **提交**：`d6de0f9f3047cf93292082915211d1dbbbfbb128`（含前序 `7f79b5e`、`c31eab0`）。
- **复现命令**：`git clone https://github.com/pu-007/gaborsight-lab.git`、`git log --oneline -10`。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/commits/main>。
- **仍存问题**：无。
- **验收条件**：提交历史可对应到源码、测试与文档。

### 3. 源代码结构清晰，能够完成声明的核心功能

- **状态**：基本满足，长期功能仍有缺口。
- **证据**：单图、三图（两协议与无侧翼对照）、清晰图像、移图、拥挤、拥挤方向识别均有校准→练习→正式→反馈→中断/恢复→历史→JSON/CSV 导出路径；三图/清晰图像的演示与完整实验使用独立协议 ID、存储键、会话配置和导出字段；协议文案与停止条件从同一 `SessionConfigRecord` 生成，避免再次出现「四题」文案漂移。
- **提交**：`7f79b5ec87d79484625a5f257cc7ad316442d492`。
- **复现命令**：`moon test --target js --deny-warn`（57 项）、`moon build --target js`。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/blob/main/docs/training.md>。
- **仍存问题**：多会话筛选/日期筛选/趋势图/阶梯轨迹/JSON 导入/备份恢复尚未实现；完整模式截图与流程图尚未补齐；长期报告仍需区分不可比协议。
- **解决办法**：在下一阶段扩展本地历史模型与导出复算，并为每种模式补真实截图、图注与重建步骤。
- **验收条件**：声明的模式、状态和导出均可复现；未实现能力明确标为规划。

### 4. README 包含目标、安装、使用和可复现示例

- **状态**：基本满足，配图仍有缺口。
- **证据**：README 说明项目范围、预览与校准、五模式与方向协议、演示/完整模式区别、键盘路径、恢复、历史、阈值与缺失原因、本地运行、MoonBit/Rabbita 分工、许可与非医疗器械声明；本轮更新模式表、完整实验章节和发布包说明。
- **提交**：`7f79b5ec87d79484625a5f257cc7ad316442d492`。
- **复现命令**：按 README 运行 `moon update && moon check --deny-warn && moon test --deny-warn && moon build`，再用 `python3 -m http.server 4178 --bind 127.0.0.1` 打开页面。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab#readme>。
- **仍存问题**：首页及完整实验模式尚缺新截图；用户手册可继续补充 FAQ 与各模式真实流程图片。
- **解决办法**：用合成数据与隔离无头 Chromium 采集截图，保留脚本、参数与图注后入库。
- **验收条件**：首次用户按 README 与用户手册可完成一次训练并理解结果与限制。

### 5. 持续集成覆盖检查、构建和测试

- **状态**：满足基础要求，完整模式浏览器步骤待加入 CI。
- **证据**：`.github/workflows/ci.yml` 包含 `moon fmt --check`、脚本格式检查、`moon check --deny-warn`、`moon build`、`moon test --deny-warn`、released Science 归档来源核验、`tests/preview.py`、单图/移图/拥挤/旧版本/三图/清晰图像浏览器回归与复算、证据清单与发布脚本测试。本轮两提交 push CI 均成功：[7f79b5e](https://github.com/pu-007/gaborsight-lab/actions/runs/52484692079) 与 [c31eab0](https://github.com/pu-007/gaborsight-lab/actions/runs/52488113517)（含新的完整模式浏览器、下载复算与篡改拒绝步骤）。
- **提交**：`7f79b5ec87d79484625a5f257cc7ad316442d492`。
- **复现命令**：见 workflow；本地对应 `moon fmt --check && moon check --deny-warn && moon build && moon test --deny-warn` 与 WSL `python3 tests/preview.py`。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/blob/main/.github/workflows/ci.yml>。
- **仍存问题**：完整模式浏览器脚本已在 1440×900 DPR 1 与 1920×1080 DPR 2 通过并加入 CI；CI 尚未包含文档链接检查。
- **解决办法**：加入跨模式完整故障矩阵与文档链接检查。
- **验收条件**：CI 覆盖格式、检查、构建、测试、浏览器回归、复算和文档检查，且无跳过步骤被当成通过。

### 6. 至少一个可运行示例或最小使用样例

- **状态**：满足。
- **证据**：`index.html` + `lab.css` + MoonBit 前端可从源码本地运行；`tests/preview.py` 与 `tests/clear_demo.py` 提供可复跑的合成流程；本轮依赖校验后的完整模式可从 `?mode=triplet&protocol=spacing-full&session=a` 与 `?mode=clear-full&session=a` 进入并完成练习与正式作答。
- **提交**：`7f79b5ec87d79484625a5f257cc7ad316442d492`。
- **复现命令**：`moon build && python3 -m http.server 4178 --bind 127.0.0.1`；或 `python3 tests/preview.py`（Linux/WSL 无头 Chromium）。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab>。
- **仍存问题**：尚无已部署公开演示站点（本会话不部署公开服务）。
- **解决办法**：由负责人决定是否部署；当前以源码运行与合成回归为可复现样例。
- **验收条件**：干净检出按文档可构建并完成至少一个完整模式流程。

### 7. 完整测试覆盖核心功能路径

- **状态**：基本满足，仍有未覆盖矩阵。
- **证据**：Windows 原生 JS `moon test --deny-warn` 57/57 通过（原 49 + 协议文案 3 + 完整模式 5 及 1 项新增覆盖）；WSL 隔离无头 Chromium 通过 `tests/preview.py`（预览与校准）和本轮完整模式 smoke（同源入口文本、校准、练习不落盘、首次正式作答写入 `gabor-sight:clear:full:v1:a:registry:<SHA>` 与 `gabor-sight:triplet_flanker_spacing_2ifc_full_v1:v1:a:registry:<SHA>`、阶梯配置与刺激条件字段）。本轮新增 `tests/full_modes.py` 在两模式、两档视口（1440×900 DPR 1 与 1920×1080 DPR 2）中完成 7 次合成作答至 2 次反转停止、退出全屏、实际下载 JSON/CSV、独立 Python 重算阶梯/阈值/\(log10_sd\)/单位/校准与 CSV 行，并拒绝阈值与估计原因篡改；截图（1440×900 DPR 1，`docs/images/full-*.webp`）已由本地实际查看。既有单图/移图/拥挤/三图/清晰图像演示浏览器与复算基线保留在 CI；Lab CI [52488113517](https://github.com/pu-007/gaborsight-lab/actions/runs/52488113517)（c31eab0）与 [52492592752](https://github.com/pu-007/gaborsight-lab/actions/runs/52492592752)（d6de0f9，完整模式两档视口）均成功。
- **提交**：`7f79b5ec87d79484625a5f257cc7ad316442d492`。
- **复现命令**：`moon test --target js --deny-warn`；WSL `tests/preview.py`；CI 中的 `tests/single-demo.mbtx`、`tests/modes-browser.mbtx`、`tests/triplet-browser.mbtx`、`tests/clear_demo.py` 等。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/blob/main/docs/testing.md>。
- **仍存问题**：跨模式完整故障矩阵（六入口同源切换、多槽并发、练习/正式隔离、跨标签并发、存储失败、旧版本迁移、非法校准、不完整历史、可访问性与键盘焦点）尚未全部自动化；完整模式浏览器脚本目前只覆盖 1440×900 DPR 1；读屏、实体设备亮度/视距/发光时间未验证。
- **解决办法**：扩展组合脚本覆盖两档视口与其余故障场景并保存证据清单；未覆盖条件继续标为未验证。
- **验收条件**：核心故障矩阵都有可复跑测试与最小失败样本记录，不把未验证写成通过。

### 8. 发布到 Mooncakes

- **状态**：已发布 0.5.0；0.6.0 候选待授权。
- **证据**：`pu-007/gaborsight-lab@0.5.0` 已发布（100 文件，SHA-256 `657243c7…`）；本轮 main 版本 `0.6.0` 尚未发布，未执行 dry-run/publish。0.5.0 包依赖 Science 0.5.0，不含本轮完整实验模式。
- **提交**：已发布源 `6a0af3a`；候选 `7f79b5e`。
- **复现命令**：`moonx scripts/release.mbtx verify 0.5.0`；发布前 `moonx scripts/release.mbtx check`（需授权后）。
- **公开链接**：<https://mooncakes.io/docs/pu-007/gaborsight-lab>。
- **仍存问题**：候选包尚未发布，公开安装包不包含本轮新增模式；发布前需核对包内容、依赖仍为已发布 Science 0.5.0 与完整 SHA。
- **解决办法**：完成浏览器矩阵与文档截图后，由负责人明确授权发布 0.6.0；不擅自上传。
- **验收条件**：授权后 publish 成功、新消费者独立构建并核对版本。

### 9. 使用 OSI 认可的许可证，符合参考项目与依赖许可要求

- **状态**：满足。
- **证据**：仓库 `LICENSE` 为 MIT；旧 Vue 原作原创代码采用 MIT，未复用第三方素材；Rabbita 为 Apache-2.0，README 说明分发构建包时应附许可与版权声明。
- **提交**：`7f79b5ec87d79484625a5f257cc7ad316442d492`。
- **复现命令**：查看 `LICENSE`、`moon.mod`、README 许可段。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/blob/main/LICENSE>。
- **仍存问题**：发布 ZIP 的分发许可声明核对需在下次发布时复核。
- **验收条件**：源码包与任何静态构建产物均附正确许可与第三方声明。

## 季度社区项目四项维度

### 工程深度与实现强度（25 分）

- **已有证据**：五模式和独立方向协议均有完整会话状态机、校准、练习隔离、失败恢复、重放校验、本地历史和 JSON/CSV 导出；本轮把三图和清晰图像从四题演示推进为独立完整自适应测量，同时保留演示并分离协议标识；完整模式实际下载、独立复算和篡改拒绝已进入 CI，截图已人工读图。
- **缺口与计划**：长期历史筛选/趋势图、JSON 导入、跨会话可比性提示、UI 精修尚未完成；按真实用户流程补本地数据模型与可复算导出。

### 技术贡献与攻关（25 分）

- **已有证据**：MoonBit 枚举表达阶段与中断原因、纯函数更新与命令/订阅边界、校准批次与来源戳校验、保存前写盘、暂停/失焦/超时失败样本、历史焦点裁切修复与自动断言；本轮新增协议文案与配置同源、完整模式可重放会话与跨协议存储隔离。
- **缺口与计划**：未做浏览器性能或内存基准；未与成熟 Web 实验框架对比；下一步建立可重复测量并如实报告环境与结果。

### 生态增量（25 分）

- **下游使用关系**：Lab 是 Science 的真实下游应用，依赖已发布 `pu-007/gaborsight-science@0.5.0` 调用 `staircase.Session`、`ContrastPair`、`frame.generate_local_layout`、`crowding`、`moving_gabor` 等；这是本项目内部采用，不当作外部第三方采用。
- **2026-12-29 Mooncakes 搜索**：`vision training` 等关键词见游戏/神经网络项目，未见同一定位（弱视训练实验流程 + 可复算导出）的成熟 MoonBit 应用；不能据此宣称唯一。
- **缺口与计划**：尚无外部第三方采用记录；下一步提供独立使用案例与可复现文档，区分内部与外部。

### 开发与验证能力（25 分）

- **已有证据**：本轮由 Orca 验收发现的「单图/移图题量说明与实际 12 次/2 反转不符」出发，建立统一 `ProtocolConfig` 文案生成、回归测试（检查 12/2 与演示 4 次分离）并同步文档；完整模式增加测试与 WSL 无头 smoke，保留旧演示兼容；CI 覆盖格式、严格检查、构建、测试、浏览器回归与复算。
- **缺口与计划**：将完整模式无头流程并入 CI、补下载复算与故障矩阵、文档链接检查与截图；Windows native 不适用（Lab 只支持 JS），Science native 的 MSVC 限制在 Science 矩阵单列。

## 仍待负责人确认

- 0.6.0 候选是否发布、发布说明与版本范围。
- 是否部署公开演示站点。
- 完整模式截图采集与用户手册扩展的优先级。
- 赛事终验材料、外部采用证据与任何申报承诺需本人核对。
