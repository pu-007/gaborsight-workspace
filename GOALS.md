# 阶段目标

[文档地图](docs/README.md) · [当前进度](PROGRESS.md) · [版本与发布](docs/engineering/release.md) · [五模式训练](docs/project/training.md)

## 当前阶段验收

12 月 31 日核对公开主线，Science `b9a7f75` 默认证明通过，附加机器整数模型仍有 2 个超时。Lab `1ad8a5e` 已部署，主 CI 在单图退出全屏时失败。下一步先复查证明超时和单图焦点反例，再按修复提交核对工作流和跨仓联验。[GS-021](tasks/active/GS-021.md) · [两仓九项核查](docs/competition/evidence-navigation.md)

## 12 月 23 日至 30 日阶段记录

12 月 23 日的单图源码演示、当时的三仓文档与原 Science 单项目参考稿已完成复核。两仓 `0.1.0` 已发布，下载后的独立安装也已验证。当时应用反馈完成 1/3，现已完成 3/3（详见下方及[应用反馈](docs/feedback/README.md)）。[历史验证](PROGRESS.md#12-月-23-日验证记录) · [原排期](https://github.com/pu-007/gaborsight-workspace/blob/b24bb88eeff9a2957300604ec50e99264b031fab/GOALS.md)

2026 年 12 月 28 日，负责人确认 GaborSight 项目初审通过，并授权启动多模式训练阶段。后续由仅可在 Windows 运行的 MoonBit 365 接手。赛事终验按[交付核查](docs/competition/checklist.md#交付核查)及正式承诺另行记录。

2026-12-30 定位调整（[决策 0003](docs/decisions/0003-moonbit-first.md)）：Science 是可独立安装、跨端复现的 MoonBit 视觉心理物理工具箱；Lab 是使用正式包并实际运行完整训练流程的 MoonBit + Rabbita 应用；Workspace 组织协议、复现、决策与跨仓证据。**核心算法与业务规则优先用 MoonBit 表达，验证不能只让同一份实现证明自己。** 生产路径、开发工具与外部参考分层说明，不靠语言占比或代码行数打分；独立 Python 参考不削弱这一定位。

本阶段让使用者在 Lab 逐个完成五种训练，从校准、练习和正式作答走到恢复、结果与导出。Science 按这些流程暴露的需要完善布局、刺激与测量。各项开工和验证见[任务记录](tasks/README.md)。

- Lab `dc345df` 已正式接入 Science `0.1.0`。修订版 `1a09fca` 通过单图、4K、两档下载复算及校准重入的复验。[Lab 接包与单图复验](tasks/active/GS-014.md#lab-接包与单图复验)。
- Science 三图与配对能力已有主线源码。Lab 联合候选通过独立工程复核，视觉发现停止会话后历史焦点在首屏外，修复和复验阻断合入。[候选证据](tasks/active/GS-014.md#三模式候选与-windows-迁移)。
- Windows 原生分支 `continue/lab-focus` 提交 `76f97a1` 已修复停止后历史焦点不可见，五模式两档与键盘历史/下载、返回隔离、普通单图及组合验收复算通过；已通过独立工程与视觉复核（无阻断），待与恢复验收分支一起合入。[复测记录](tasks/active/GS-014.md)。
- 恢复验收分支 `work/lab-recovery` 提交 `0404b84` 补齐五模式失败/恢复浏览器流程与两槽下载复算，Windows 原生与 WSL 复跑通过，并通过独立工程复核（无阻断）；已快进推送 Lab `main` 到 `0404b84`，同提交 CI [52332548603](https://github.com/pu-007/gaborsight-lab/actions/runs/52332548603) 成功。[复核与恢复验收](tasks/active/GS-014.md#独立复核恢复验收与-science-020-候选--12-月-28-日)。
- Science `0.2.0` 已发布（2026-12-29 01:38 北京时间）：源提交 `f2a2544`、同提交 CI [52346547076](https://github.com/pu-007/gaborsight-science/actions/runs/52346547076)、注册表摘要 `303d302d…`、166 个文件；预检 202、正式上传 200、临时消费者安装与独立 `moon view` 回查通过。[发布记录](docs/engineering/release.md#science-020-发布--2026-12-29)。
- Lab `b53ca07` 将依赖升级为 Science `0.2.0`，普通构建启用三图与清晰图像，五模式恢复/历史验收和独立复算通过，同提交 CI [52352107043](https://github.com/pu-007/gaborsight-lab/actions/runs/52352107043) 成功。[接入提交](tasks/active/GS-014.md#lab-接入-science-020)。
- Science `0.3.0` 已发布（2026-12-29 01:54 北京时间）：源提交 `af3f654`、同提交 CI [52351510576](https://github.com/pu-007/gaborsight-science/actions/runs/52351510576)、注册表摘要 `b2720daf…`、173 个文件；包含确定性几何阶梯会话、停止原因、阈值估计与示例，预检 202、正式上传 200、消费者安装回查通过。[发布记录](docs/engineering/release.md#science-030-发布--2026-12-29)。
- 反馈 02 已完成（2/3）：Lab `77917bc` 依赖 Science `0.3.0`，单图改用 `staircase.Session`/`Estimate`，保存配置、应答序列与 `Transition`，保留 0.1.0/0.2.0 只读入口并新增 0.2.0 浏览器回归；同条件 2 cpd/4 cpd 复测与满足估计条件的合成会话、独立重放和复核通过，同提交 CI [52432718927](https://github.com/pu-007/gaborsight-lab/actions/runs/52432718927) 成功。[反馈记录](docs/feedback/02-stop-estimate.md#2026-12-29-发布包复测与闭环)。
- Lab `0.3.0` 已发布（2026-12-29 10:46 北京时间）：源提交 `2d651a6`、同提交 CI [52434373588](https://github.com/pu-007/gaborsight-lab/actions/runs/52434373588)、92 个文件、SHA-256 `bed9a648…`；预检 202、正式上传 200、临时消费者安装与 `moon view` 回查通过。[发布记录](docs/engineering/release.md#lab-030-发布--2026-12-29)。
- 反馈 03 已完成（3/3）：三图多目标布局与 σ/λ 单位、五模式切换/恢复/重复提交、JSON/CSV 导出与独立回放均在 Science 0.2.0/0.3.0 与 Lab 0.3.0 发布包上通过，旧记录兼容。[反馈记录](docs/feedback/03-conditions-replay.md#03--多模式条件切换恢复与导出回放)。
- 移图与拥挤演示已接入 Lab `main`（`9ed3e77`、`ef2a7aa`，开发版本 0.4.0）：单时段三 Gabor 四向偏移（← 或 1 / → 或 2），两时段 5×5 Tumbling E 阵列中心存在性，独立存储、恢复重放、JSON/CSV 导出、单元与两档浏览器回归通过；独立只读复核无阻断，已修正 Michelson 对比度、频率字段、历史措辞等问题。[实现与残留](tasks/active/GS-014.md#移图与拥挤演示实现)。
- Science `0.4.0` 已发布（2026-12-29 12:19 北京时间）：源提交 `b7f30bc`、同提交 CI [52447443974](https://github.com/pu-007/gaborsight-science/actions/runs/52447443974)、注册表摘要 `f4b89570…`、191 个文件；新增 `crowding` 5×5 Tumbling E 阵列与 `moving_gabor` 三 Gabor 方向协议包、可运行示例和独立 Python 参考，四端各 126/126。[发布记录](docs/engineering/release.md#science-040-发布--2026-12-29)。
- Lab `0.4.0` 已发布（2026-12-29 12:53 北京时间）：源提交 `25ddfb8`、同提交 CI [52450852999](https://github.com/pu-007/gaborsight-lab/actions/runs/52450852999)、注册表摘要 `9b8d6237…`、99 个文件；依赖 Science 0.4.0，移图与拥挤改用 `moving_gabor`/`crowding` 协议包并保留显式错误，移图起始 1.0°、CSV 去重、0.3.0 单图/三图/清晰图像只读入口、槽 b 失焦/重载/超时回归与独立复算脚本完成；Windows RC3 46/46、WSL 完整回归全部通过。[发布记录](docs/engineering/release.md#lab-040-发布--2026-12-29)。
- Science `0.5.0` 已发布（2026-12-29 14:09 北京时间）：源提交 `5422784`、同提交 CI [52461557658](https://github.com/pu-007/gaborsight-science/actions/runs/52461557658)、证据提交 `c7e9549` CI [52462182595](https://github.com/pu-007/gaborsight-science/actions/runs/52462182595)、注册表摘要 `44739b47…`、205 个文件；新增线性阶梯步长域、`observer` 模拟观察者/会话模拟与 `fit` Weibull 拟合、示例和独立 Python 参考，四端各 134/134、证明 22 目标、预检 202/发布 200/消费者安装回查通过。[发布记录](docs/engineering/release.md#science-050-发布--2026-12-29)。
- Lab `0.5.0` 已发布（2026-12-29 14:54 北京时间）：源提交 `6a0af3a`、同提交 CI [52466398444](https://github.com/pu-007/gaborsight-lab/actions/runs/52466398444)、注册表摘要 `657243c7…`、100 个文件；依赖 Science 0.5.0，移图/拥挤接线性阶梯会话与阈值估计、拥挤开口方向识别独立 4AFC 协议与导出、0.4.0 旧会话只读入口、焦点裁切修复与截图清单自动登记完成；Windows RC3 49/49、WSL 全量回归与独立复算通过，预检 202/发布 200/消费者独立构建 `web.js` 2,077,385 字节。[发布记录](docs/engineering/release.md#lab-050-发布--2026-12-29)。

- 0.6.0 质量收尾已形成可独立验收节点（2026-12-29）：Lab P0 修复完整模式导出校验/三图文案/未校准阶段/校准批次语义（`3d923a5`，CI 52532320831），P1 扩展四模式两档正常路径与中断/零有效/最大有效/重复按键边界（`5564103`、`17271d4`，CI 52538611280 成功）；Science P0 加固 benchmark 校验、修复文档表格与链接、标注候选接口版本（`c6e9080`，CI 52532306645），P1 补侧向掩蔽边界、阶梯稳健性模拟、SciPy 外部拟合对照与对比敏感度示例教程（`ddcf32b`，CI 52537814982）。仍待推进长期历史/导入、可访问性、跨标签并发、内存指标、独立消费者示例与最终交付；两仓 0.6.0 发布待负责人授权。
- **P2 分支集成与联合验收完成（2026-12-29）。** Science `8f8d24c`、Lab `a7c861e` 与 Workspace 本提交由 8 个 P2 分支集成并普通快进推送：Science 统一 benchmark/内存/NumPy 审计、文档校验与两个项目自带消费者示例，WSL RC3 四端 139/139、22 证明目标、benchmark_test 23、文档检查 0 错误；Lab 集成配置预设与不可变快照、历史中心（筛选/详情/轨迹/趋势/归档/导入只读）、备份 v1（预览/幂等导入/隔离/回滚）并修复跨标签覆盖/回滚/复活与自定义配置历史/备份身份、缓冲不足提示和焦点/禁用控件，JS 93/93；WSL 无头质量组 a11y/smoke/config/backup/tabs/integration(A–E)/history/visual/resilience/cross-mode 全部通过，`clear_demo.py --combined` 三视口通过。证据边界：短协议非临床、侧翼间距探索性、模拟观察者非人类、NumPy/SciPy 仅公式/同目标对照、消费者非第三方采用；跨标签为无头上下文，实机显示/读屏/物理多窗口焦点未验证。两仓 `0.6.0` 仍未发布，Lab 主线仍依赖 Science `0.5.0`；发布与升级待负责人授权。[记录](tasks/active/GS-014.md#p2-集成与联合验收)

- **P3 发布前最终验收与开源质量完成（2026-12-30）。** Science `9687f4c` 与 Lab `0286a4f` 普通快进推送且同提交 CI 成功（Science [52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376)；Lab [52653819403](https://github.com/pu-007/gaborsight-lab/actions/runs/52653819403) 与 quality [52653819276](https://github.com/pu-007/gaborsight-lab/actions/runs/52653819276)）；Science 最终干净环境四端 139/139、22 证明目标、帧/Z 审计、教程/消费者/heavy 全过，Windows MSVC 139/139；Lab 最终干净环境 JS 93/93、十组质量矩阵全过，并修复并发归档索引丢失与发布脚本漏 `history.css`。本地发布检查无上传通过（Science ZIP 362 条目 961,355 字节；Lab ZIP 203 文件 4,361,237 字节）。首页/文档/图示、竞赛展示与 0.6.0 发布说明草稿补齐；工作树只清点未删除。两仓 `0.6.0` 仍为未发布候选，Science 正式发布、Lab 升级/回归/发布顺序待负责人授权。[P3 记录](tasks/active/GS-015.md)
- **P4 Science 0.6.0 正式发布与 Lab 依赖升级完成（2026-12-30）。** 授权后 Science `0.6.0`（源提交 `9687f4c`）完成 check → dry-run → publish → verify：注册表 [pu-007/gaborsight-science@0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) 为 362 文件、961,355 字节、SHA-256 `3d93a390…64ffc`、MIT、未弃用，独立只读 verify 与 API 冒烟通过，两个项目自带消费者在注册表 0.6.0 上 7/7 与 6/6；发布后文档/消费者提交 `14b5a68` CI [52672502642](https://github.com/pu-007/gaborsight-science/actions/runs/52672502642) 成功。Lab `0.6.0` 候选（最终提交 `12fa035`，依赖升级 `0b6db75`）升级到注册表 Science `0.6.0` 并接入 `photometry.contrast_sensitivity`（仅单图与三图无侧翼对照，保留原阈值/单位，不表示视力或临床结果），JS 98/98、十组质量矩阵与全部旧版本回归通过，本地发布检查候选 ZIP 206 文件、4,368,601 字节、SHA-256 `76d2a757…`；Lab 同提交 CI [52678934499](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934499) 与 [52678934533](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934533) 成功，首次 `0b6db75` CI 失败已由 `12fa035` 修复。Lab `0.6.0` 发布、GitHub Release、站点部署、清理与赛事材料均未授权。详见 [GS-016](tasks/active/GS-016.md)。

- **P5 正式发布、GitHub Pages 在线体验与工作树整理完成（2026-12-30）。** Lab `0.6.0` 已从授权固定源提交 `12fa035` 发布到 [Mooncakes](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0)（206 文件、压缩 4,371,898 字节、SHA-256 `4dcd82a0…`、`created_at` `2026-12-30T05:08:54Z`、依赖 Science 0.6.0，独立 verify/下载源码构建/预览/单图两档复算通过）；公开在线 Demo 已通过 GitHub Actions 启用并部署到 GitHub Pages：<https://pu-007.github.io/gaborsight-lab/>（`build_type=workflow`、最小权限 build/deploy 分离、main SHA 门禁、10 文件静态 allowlist、本地子路径与公网 HTTPS 完整浏览器验证、部署后 smoke；`48de18a` 为最终部署提交）。三仓 About/Website/Topics、README、文档与评审材料已更新，Science 当前 main `dc0dd31`、Lab `48de18a`、Workspace 本提交均普通快进；清理 30 个旧工作树、18 个已合并临时分支并释放约 2.3 GB，保留并行任务与未合入/保留分支。未创建 GitHub Release/标签，未改权限/可见性，未提交赛事材料。详见 [GS-017](tasks/active/GS-017.md)。

- **P6 产品视觉升级、视觉科学画廊与 Orca 验收交接完成（2026-12-30）。** Lab 合入 P6-B 设计系统（`3eb89ad`）、P6-A 首页（`9d21e6b`）、P6-C 视觉科学画廊（`a77b8dc`）、P6-D 独立视觉审计（`d777509`），主对话集成提交 `85dfdac`、single-demo 兼容提交 `24409af`、清晰演示首页导航适配 `5983b86` 与 clear-demo Tab 预算 `dc51642`；最终 Lab `main` 与 GitHub Pages 部署提交为 `dc51642a6f02f0f83c5c0793de14243a4c234667`，在线站点含 `/gaborsight-lab/gallery/`。静态站点 33 文件白名单（12 基础 + 画廊 21）；首页/设计系统/画廊/结果/历史/备份覆盖 1440×900、1920×1080 DPR2、390×844、200% 缩放与深浅色；Windows 单测 99/99、WSL 完整十组质量矩阵 263.4s 全过、`visual_audit_gate.py` 0 硬失败/399 advisory；同提交 Lab CI/quality/Pages 与公网验证见 [GS-018](tasks/active/GS-018.md) 与 [P6 Orca 交接](docs/agents/handoffs/P6-orca-review.md)。Workspace 合入 P5 两分支与 P6-E 公开展示文档，采纳 wt-17 未提交品牌返工到 `fe5ce38` 并重跑品牌重建；三张最终封面与画廊链接已公开。P6 未改 Science、测量像素/显示几何/校准/时序/随机种子/阶梯/旧存储/导出语义；未发布新版本、未移动标签、未清理工作树/分支/原始证据。等待 Orca gs-lead 独立验收；交接后不自行启动下一阶段。

- **P6.1 主对话本地集成（未推、未部署，2026-12-30）。** 核验并合入 A 首页 (`ab2eb01`)、B 训练 (`8c7417e`)、C 画廊 (`5f46f86`)、D 门禁 (`d32e057`) 四个交回单到 Lab 本地 `main`，主对话完成历史趋势窄屏、配置拒绝焦点/上下界、Workspace 文档勘误/现网 SHA/§11.4、B 接线与旧测试适配；Lab 本地最终提交 `73aa49b`（领先 `origin/main` `dc51642` 11 个提交，未推）。Windows 单测 105/105、build-site 4/4；WSL 完整质量矩阵十组 ok（268.21s）、单图/模式/三图/清晰演示/完整模式/边界/配置/站点回归与四项下载复算通过；D 门禁 0 硬失败/254 advisory（修前 107 硬失败/748 advisory）。未部署 Pages、未发布、未清理工作树或证据；证据见 [GS-019](tasks/active/GS-019.md)。

## 后续规划

12 月 31 日的复核目标见[当前阶段验收](#当前阶段验收)。下列规划按原阶段保留。

1. **完成三模式源码候选验收。** 焦点修订与恢复验收均通过独立复核，Lab `main` 已推送 `0404b84` 且同提交 CI 成功。
2. **接入三模式的正式依赖。** Lab `b53ca07` 已把依赖升级到 Science `0.2.0`，Lab `77917bc` 接入 Science `0.3.0` 并关闭反馈 02，Lab `0.3.0` 已发布（`2d651a6`）；Lab `ef2a7aa` 已加入移图与拥挤演示并关闭反馈 03 的导出回放验证。Science `0.4.0` 已新增 `crowding`/`moving_gabor` 协议包，Lab `0.4.0`（`25ddfb8`）已改用发布包并发布；后续补齐移图/拥挤阈值估计、拥挤方向识别协议与可配置阶梯/恒定刺激，再发布下一版本。Science 0.5.0 与 Lab 0.5.0 已补齐线性步长、移图/拥挤阈值估计和拥挤方向识别协议。
3. **按依赖扩展其余模式和测量。** 三图的多目标布局可复用于移图，增加垂直于排列轴的偏移变换与四向作答检查。清晰图像先固定明确来源的合成参考值，具备有效单图估计后再验证借用阈值的路径。拥挤依赖 Tumbling E 掩码、阵列布局及中心可选呈现，可独立验证。测量优先围绕第二轮的[停止规则与阈值估计](docs/feedback/02-stop-estimate.md)，之后按各协议需要扩展可配置阶梯、恒定刺激和分条件测量，用已知应答曲线与固定种子验证。按[反馈闭环](docs/feedback/README.md)记录库修订和 Lab 同条件复测，交付可独立运行的示例、回放、导出及[双语图版](docs/project/science-docs.md)。五种模式逐项验证后再推进长期训练编排和个人历史分析。移图/拥挤阈值估计、拥挤方向识别、模拟观察者与拟合已分别由 Science 0.5.0 与 Lab 0.5.0 实现；本地历史中心/趋势/备份已在已发布 Lab 0.6.0 中集成；Lab 0.6.0 已发布，GitHub Pages 在线 Demo 已上线（静态站点，记录仅保存在当前浏览器）；真实长期训练编排、外部纵向数据与临床解释仍未开始。

### 单图复验待核项

- 保留[快速调宽后立即确认](https://github.com/pu-007/gaborsight-lab/blob/1a09fcaf66540d7d7bb4d7c23921eb2a83b00aa8/docs/testing.md#快速调宽后立即确认)的历史首败。修订版已通过默认预览中的快速确认回归，仍可按旧版输入顺序核查首次确认时轮廓读值滞后的原因。默认预览用 428 CSS px，训练初次用 401 CSS px。
- 读屏和跨标签并发仍待验证。已复核的监听与焦点、下载和校准反例见[接包复验](tasks/active/GS-014.md#lab-接包与单图复验)。

### 三图待核项

- **已核对（12 月 28 日）。** 采样窗边缘在 1440×900 与 1920×1080 的中心/侧翼窗口上量得少量非背景像素（contrast 差值 1 为主）；原尺寸显示自然渐隐，放大差值后可见有限矩形边界，作为非阻断观感限制保留。公开图版图注已在 Science `d5bc4df` 补齐 0° 载波方向与 0° 相位，并随 `0.2.0` 主线 `f2a2544` 推送。[独立读图结果](tasks/active/GS-014.md#science-三图源码与读图) · [候选记录](tasks/active/GS-014.md#science-020-本地候选与三图图注)。

### 焦点修订后续小项

- **已在 Lab 0.5.0 修复并加入自动断言。** `lab.css` 增加 `scroll-margin-block` 与 `#session-result:focus` 轮廓，`focus_control` 聚焦后调用 `scrollIntoView`；浏览器回归的 `visible_focus_outline` 断言停止退出全屏后 `#enter`、首条历史摘要及自然完成后的 `#enter` 轮廓完整位于视口（1440/1920 两档通过）。新增 `tests/evidence_manifest.py` 扫描实际 PNG 写入每例 `case.json` 与根 `summary.json`，00/07/08 等晚出现截图自动登记（本次清单：单图 27、移图/拥挤/方向 18、组合 80、清晰 38、三图 29 张）。未重跑独立人工读图复核。

## 2026-12-29 续作进展

- **已交付（源码，未发布 0.6.0）。** Lab `7f79b5e` 修复单图/移图题量说明并由协议配置生成文案；新增三图三个完整实验协议与清晰图像完整实验模式（独立 ID/键/导出，线性或几何 `staircase.Session`，反转 2/有效 12），保留四题演示；JS 测试 57/57，WSL 无头 smoke 验证新入口、校准、练习与首次正式作答。Science `409e63f` 新增 `photometry.contrast_sensitivity` 与 Windows MSVC 构建说明，Windows JS/Wasm/Wasm GC 各 137/137。
- **验收矩阵。** [Science](docs/competition/acceptance-matrix-science.md) 与 [Lab](docs/competition/acceptance-matrix-lab.md) 已逐项记录证据与缺口。
- **后续补充。** Lab `c31eab0`/`d6de0f9` 新增完整模式两档视口无头下载与独立复算脚本并加入 CI，保存并人工查看 `docs/images/full-*.webp` 截图。Science `882e468`/`378b190` 补阶梯专题说明与四端帧生成 benchmark（`docs/benchmarks.md`，6 场景 probe 一致），CI 加入 schema/probe 回归。
- **Windows 原生。** 负责人安装 MSVC（Visual Studio Build Tools 2026、MSVC `14.52.37025`、Windows SDK `10.0.26100.0`）后，Science Windows native 构建、137/137 测试、全部示例 Python 复核通过；Windows 四端（native/js/wasm/wasm-gc，js 用 Node `v26.15.1`）6 场景 benchmark 全部重测且探针 217/203 与 Linux 一致，结果写入 `docs/quickstart.md`、`docs/benchmarks.md`；`moon prove` 在 Windows 上因工具链 harness 异常 `mkdir "\\\\?"` 停在目标前（换短目标目录同样），证明仍限 Linux/WSL。
- **待推进。** Lab 跨模式故障矩阵、长期历史筛选/趋势/导入；Science 20 篇专题、外部参考对照与内存指标；两仓 `0.6.0` 发布等待负责人授权。

## 另行安排

- **下次发版前**，用离线命令替身验证[固定脚本](docs/engineering/release.md#固定脚本)遇到脏树、错提交、错账号、主线 CI 未通过或版本不符时停止上传，并核对 Science 注册表地址和正式请求前的版本复查、Lab 的超时处理。
- **赛事终验**按正式承诺核对可运行示例、版本、限制、第三方许可与展示授权，检查实际发布状态和线上链接。待负责人确认终验结果后更新状态。
- **实机核验**单独测量显示亮度和发光时序。独立开口方向识别与 Weibull 拟合已由 Science 0.5.0 与 Lab 0.5.0 实现；贝叶斯方法和双眼实验另行研究。跨标签并发已在 Linux 无头 Chromium 中回归；真实屏幕阅读器与实体显示器上的多窗口焦点/键盘操作仍未验证。
