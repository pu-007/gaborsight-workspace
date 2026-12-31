# GaborSight Science · 赛事验收矩阵

[申报与验收清单](checklist.md) · [Lab 验收矩阵](acceptance-matrix-lab.md) · [项目进度](../../PROGRESS.md) · [Science 仓库](https://github.com/pu-007/gaborsight-science)

2026-12-31 独立复验的公开主线为 [`28e1445ff5a4e4ab8091cda8f16daba34616f307`](https://github.com/pu-007/gaborsight-science/tree/28e1445ff5a4e4ab8091cda8f16daba34616f307)。第 8 项核对注册表 `0.6.0`。下表记录项目自查，赛事终验待确认。[三仓起点](../../tasks/active/GS-021.md) · [安装勘误](../releases/README.md#安装勘误)

## 公开提交的九项核查

| 项目 | 结果 | 复跑方法与证据 |
| --- | --- | --- |
| 1. MoonBit 主实现与编译器 | 通过 | 光度换算、刺激生成和阶梯转移由 MoonBit 实现。`moon version --all` 在独立复验中报告 `moonc v1.0.0-rc3+59b6157b9`。[光度](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/photometry/contrast.mbt#L118) · [阶梯](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/staircase/rule.mbt#L28) · [同提交工作流](https://github.com/pu-007/gaborsight-science/actions/runs/52812847160) |
| 2. 公开仓库和历史 | 通过 | 可公开克隆。检出上列 SHA 后 `git rev-list --count HEAD` 得 96。[提交历史](https://github.com/pu-007/gaborsight-science/commits/28e1445ff5a4e4ab8091cda8f16daba34616f307) · [从发布源到复验提交](https://github.com/pu-007/gaborsight-science/compare/9687f4c82bc9e3dfa822293c0aaa899fa19de201...28e1445ff5a4e4ab8091cda8f16daba34616f307) |
| 3. 结构和核心功能 | 通过 | `moon tree` 无外部模块依赖。几何、光度、帧、试次、会话和拟合分包，可在四端运行。[模块](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/moon.mod) · [设计](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/design.md) · [独立对照](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/validation.md) |
| 4. README 的安装与示例 | 通过，归档有勘误 | GitHub 中英文入口可达。空消费者执行 `moon add pu-007/gaborsight-science@0.6.0`，按示例运行得到 `2`。包内第 11 行误荐 `0.5.0`，该版本缺少示例接口，报 E4021。[示例](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/README.md#L17-L42) · [中文](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/README.zh-CN.md) · [原文](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/README.md#L11) |
| 5. 同提交 CI | 通过 | push 的 verify 完成格式、严格检查、构建、默认和四端测试、接口差异、文档、默认证明、帧与数值参考、基准校验及消费者测试。手动 heavy 本轮未完整复验。[工作流](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/.github/workflows/ci.yml) · [作业](https://github.com/pu-007/gaborsight-science/actions/runs/52812847160/job/163478757317) · [heavy](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/.github/workflows/heavy.yml) |
| 6. 可运行示例 | 通过 | `moon run examples/spacing` 输出 6 cpd 下 3λ = 0.5°，将输出交给 `python3 validation/spacing.py`，4 例最大绝对误差 7.4×10⁻¹⁷°。项目自带消费者分别通过 7/7 与 6/6。[示例](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/examples/spacing/main.mbt) · [复算](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/validation/spacing.py) · [消费者](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/consumers/README.md) |
| 7. 核心测试与反例 | 通过 | `moon test --target all --deny-warn` 在 native、JS、wasm、wasm-gc 各 139/139。默认数学整数 22 项、附加机器整数 30 项均通过。覆盖非法阈值、六连对、无效应答、重复提交和重放。[阈值反例](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/photometry/contrast_test.mbt#L124) · [会话](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/staircase/session_test.mbt) · [提交与恢复](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/two_interval/commit.mbt.md) |
| 8. Mooncakes | 通过 | `moonx scripts/release.mbtx verify 0.6.0` 独立安装并运行。注册表 ZIP 362 文件、961,355 字节，SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`。[包](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) · [发布源 `9687f4c`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201) · [发布 CI](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) |
| 9. 许可和来源 | 仓库范围通过 | MIT。旧作原创范围、论文引用和实现来源可追。README 图由固定参数和合成输出重建。[许可](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/LICENSE) · [来源](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/provenance.md) · [生成器](https://github.com/pu-007/gaborsight-workspace/blob/6554ad25d21086a8f02c1b05bea257c63135a875/tools/readme/make-science-comparison.py) |

### 证明和数值边界

`28e1445` 在 `pixel_in_buffer` 增加下一行起点的等式断言。旧版 `b9a7f75` 机器整数全仓 65 个有效、2 个超时，本次在相同 RC3 与 Z3 4.15.4 下复现。下列图像对照来自 `b9a7f75`，两版运行代码相同。四端首帧各 42,461 字节一致，native 与 wasm 各 11 个 NumPy 场景，单像素突变及 Bayer 相位重置均被检出。[两种模型的复测命令](../moonbit/proof.md) · [帧审计](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/validation/frame_audit.py)

Lab `0.6.0` 和 [Pages 部署](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367117) 使用注册表 Science `0.6.0`。本次联验以 `28e1445` 独立验证两种证明模型。Lab `02cbff0` 画廊的 FIG.04 另取 Science `17e22c5`，按[固定教程](https://github.com/pu-007/gaborsight-science/blob/17e22c55bc4c6c2b14a7e6e4c665f49654579ce3/docs/tutorials/staircase-reliability.md#limits-version-notes-and-references)重建后与两仓图版逐字节相同。[下游核查](acceptance-matrix-lab.md)

### 语言统计

- **GitHub 实测**　12 月 31 日 10:54（北京时间），同一 GraphQL 查询返回 `main` 的 `28e1445` 与仓库语言字节数，MoonBit 395,662、Python 368,946、JavaScript 1,797。10:57 和 11:06 [Languages](https://api.github.com/repos/pu-007/gaborsight-science/languages) 读数一致。02:33 的历史读数依次为 352,533、363,834、1,797。
- **固定提交**　`git ls-tree -rl HEAD` 共 413 个文件、2,693,263 字节。95 个 `.mbt` 共 457,467 字节，其中 31 个库实现与规格文件 109,250 字节。3 个 `.mbtp` 证明文件 8,712 字节。4 个 `.mbtx` 脚本 43,129 字节。47 个 Python 文件 368,946 字节都在 `validation/`，负责独立参考、NumPy 帧审计、SciPy 拟合对照等。[历史清单口径](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/moonbit-first.md#L68) · [历史文件明细](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/moonbit-first-inventory.tsv)
- **与实测对照**　457,467（`.mbt`）+ 7,356（清单）− 112,290（`examples/` 中两类文件）+ 43,129（`.mbtx`）= 395,662。`git check-attr linguist-language -- validation/prove.mbtx` 可核对脚本属性。只有 4 个 `.mbtx` 命中，合计与本次平台读数相符。[规则](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/.gitattributes) · [分账决策](../decisions/0003-moonbit-first.md)

## 历史阶段

以下条目按当时的版本和验收范围保留。12 月 30 日 P6.2 本地集成见 [GS-020](../../tasks/active/GS-020.md)，公开复验见页首。

核对日期：2026-12-29。上一轮独立验收基线为 `c7e95499fd524537a6989d154699decd8213ceed`（0.5.0 已发布）；本轮主线提交 `409e63f` 增加 `photometry.contrast_sensitivity` 与 Windows 原生构建说明，`882e46898a677616893d545486d5465024bbb97b` 补 `staircase/README.md` 公式与限制，`4c899ea` / `378b190` 增加可重复的帧生成 benchmark、验证脚本与文档（`4c899ea` 的 CI 因生成头注释不一致失败，已在 `378b190` 修正并重新通过），`59d9beb` 增加 20 主题覆盖索引 `docs/topics.md`。后续提交 `b6b8f2ba88d71acccb74b33b1226956e84284794` 记录 Windows 原生 MSVC 验证（见第 7 项，CI [52501866598](https://github.com/pu-007/gaborsight-science/actions/runs/52501866598) 成功）；`f5c2f65` 补充 Windows 四端 benchmark 表（该提交误带入探针目录 `p1/`，已在 `284b576c13068450c96239e372fb14b1d5f79c07` 删除）。此后 P0 修复提交 `c6e90800bbd7d096e6ba40e305a2c97ae1a6a509`（CI [52532306645](https://github.com/pu-007/gaborsight-science/actions/runs/52532306645) 成功）加固 benchmark 校验并修复示例表格与链接；P1 提交 `ddcf32b159a00c14213122f7a21757ea053fb902`（当前 HEAD，同提交 CI [52537814982](https://github.com/pu-007/gaborsight-science/actions/runs/52537814982) 成功）新增侧向掩蔽解释、阶梯稳健性、外部 SciPy 对照、对比敏感度示例与教程。`moon.mod` 版本为未发布的 `0.6.0` 候选。已发布最新版本仍为 Mooncakes `0.5.0`。以上为 2026-12-29 核对基线；当前 0.6.0 已发布并已创建 GitHub `v0.6.0` Release，见下方 P5 更新。以下每条区分「当前状态 / 证据 / 提交 / 复现命令 / 公开链接 / 仍存问题 / 解决办法 / 验收条件」。

**P3 发布前最终验收更新（2026-12-30，历史记录）。** Science `main` 最终提交为 `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（[同提交 CI 52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) 成功）。从 GitHub 固定提交和全新 Moon 主目录复验：四端各 139/139、22 证明目标、23 项 benchmark 正负例、四端首帧 42,461 字节、NumPy 11 场景帧审计与负对照、六个教程/关键示例四端复算、两个消费者（已发布 0.5.0 上 7/7 与 6/6）、文档检查 0 错误（82 Markdown/1,650 链接/140 锚点）、heavy 全步骤（extended benchmark、外部 NumPy/SciPy、内存六场景四端）通过；Windows MSVC 最终提交复跑 139/139 与 42,461 帧参考通过。修复 heavy SciPy 输入管线、Linux 内存探针产物名、benchmark 内存图与阶梯稳健性图排版；本地 `release.mbtx check`（不上传）通过，候选 ZIP 362 条目、961,355 字节、SHA-256 `3d93a390…64ffc`。仍未发布 `0.6.0`；Lab 仍依赖注册表 Science `0.5.0`；详见 [GS-015](../../tasks/active/GS-015.md)。以下 P2 及更早条目保留历史记录。

**P5 在线体验与开源展示更新（2026-12-30，历史记录，已被 P6.2 九项表更新取代）。** Science `0.6.0` 保持正式发布状态（发布源 `9687f4c`，362 文件、961,355 字节、SHA-256 `3d93a390…64ffc`），本轮未重复发布、未创建新版本；P5 主任务自身未创建 Git 标签/GitHub Release，随后 P5-B 已创建 annotated `v0.6.0` 标签与 GitHub Release，见[发布与版本](../releases/README.md)；中英文 README 加入 Lab 在线 Demo 入口与 0.6.0 安装/示例/消费者说明，最终 Science main 为 `dc0dd313d01a21616919078bc8cda85b620ba326`（CI [52688191281](https://github.com/pu-007/gaborsight-science/actions/runs/52688191281) 成功）。下游 Lab `0.6.0` 已正式发布并运行注册表 Science 0.6.0；Lab 在线 Demo 已部署到 GitHub Pages：<https://pu-007.github.io/gaborsight-lab/>（页脚与 `version.json` 显示实际部署提交和 Science ZIP 摘要；静态站点，不与 Lab 0.6.0 源码包逐字节相同）。三仓 About/Website/Topics 已更新并回读，跨仓发布/Pages/清理详见 [GS-017](../../tasks/active/GS-017.md)；证据边界不变。P4 及更早条目保留历史记录，与本节不一致处以本节为准。

**P4 Science 0.6.0 正式发布更新（2026-12-30，历史记录，已被 P5 更新取代）。** Science `0.6.0` 已由授权从发布源提交 `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（同提交 CI [52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) 成功）正式发布到 [Mooncakes](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0)（发布时间 `2026-12-30T03:27:32Z`，362 文件、961,355 字节、SHA-256 `3d93a390…64ffc`，MIT、未弃用、`latest_version=0.6.0`）。check 后 dry-run 返回 HTTP 202，publish 返回 HTTP 200，独立只读 `verify 0.6.0` 在全新 Moon home 通过；`moon view`、registry 缓存 ZIP 与文档页核对一致；全新 API 冒烟消费者实际运行 `contrast_sensitivity(0.5)=2` 及 geometry/frame/staircase/observer/fit 断言；两个项目自带消费者切到注册表 `0.6.0` 后分别为 7/7 与 6/6，PGM/CSV 逐字节与样例一致（`summary.json` 仅版本字段和路径归一差异）。发布后文档/消费者提交 `14b5a68`（CI [52672502642](https://github.com/pu-007/gaborsight-science/actions/runs/52672502642) 成功）记录 0.6.0 发布证据。Lab `0.6.0` 候选 `12fa035` 已依赖注册表 Science `0.6.0` 并接入对比敏感度，Lab 尚未发布。详见 [GS-016](../../tasks/active/GS-016.md)；P3 及更早条目保留历史记录，与本节不一致处以本节为准。

**P2 集成更新（2026-12-29，历史记录）。** Science `main` 由 8 个 P2 分支中的三个 Science 分支（benchmark/内存、双语文档/教程、独立消费者示例）加集成修复更新到 `8f8d24c37073edb30a62f2be5a947d1752fa401d`（先 `6206eea`，再修复消费者 CI 步骤为 `8f8d24c`）。当前 0.6.0 候选：WSL RC3 四端各 139/139，22 个证明目标，`validation/benchmark_test.py` 23 项正负例，17 场景性能/内存（进程工作集、JS 堆/分配、理论载荷分开），NumPy 文件级 11 场景审计（native/wasm 含负例）与 3 场景公式对照（非 PsychoPy/Psychtoolbox），两个项目自带消费者模块（非第三方采用）；`moonx scripts/docs.mbtx` 0 错误（80 文件/1633 链接/57 图/138 锚点/84 表/232 代码块/27 翻译对）。CI 新增四端首帧、frame audit、文档校验与 0.6.0 候选源码消费者测试，并新增手动 `heavy.yml`。同提交 CI [52577638069](https://github.com/pu-007/gaborsight-science/actions/runs/52577638069) 成功。Windows native 本轮未重跑，保留此前 MSVC 137/137 记录；0.6.0 仍未发布，未执行 release check/dry-run/publish，Lab 主线仍依赖注册表 0.5.0。以下较早条目保留历史记录，与本节不一致处以本节为准。

## 阶段三九项标准

下列分项保留 12 月 29 日至 30 日的测试条件、问题与补充记录。[12 月 31 日九项核查](#公开提交的九项核查)

### 1. 以 MoonBit 为主要实现语言

- **状态**：满足。
- **证据**：核心包（根间距、`geometry`、`photometry`、`gabor`、`frame`、`quantization`、`tumbling_e`、`crowding`、`moving_gabor`、`two_interval`、`staircase`、`observer`、`fit`）均为 MoonBit；无外部运行时依赖，JS/Wasm/Wasm GC/Native 均由同一源码编译。
- **提交**：`ddcf32b159a00c14213122f7a21757ea053fb902`。
- **复现命令**：`moon check --deny-warn`、`moon build`、`moon test --target all --deny-warn`。
- **公开链接**：<https://github.com/pu-007/gaborsight-science>。
- **仍存问题**：无。
- **验收条件**：CI 在 main 通过且包清单无外部运行时语言依赖。

### 2. GitHub 仓库公开可访问，提交记录清晰

- **状态**：满足。
- **证据**：公开仓库 main 可克隆；每个发布版本有证据提交；本轮提交单独说明 API 与文档改动。
- **提交**：`409e63fac3c1c53fc80f54db123434420b019700`。
- **复现命令**：`git clone https://github.com/pu-007/gaborsight-science.git`、`git log --oneline --decorate -10`。
- **公开链接**：<https://github.com/pu-007/gaborsight-science/commits/main>。
- **仍存问题**：无。
- **验收条件**：提交历史可对应到源码与验证证据。

### 3. 源代码结构清晰，能够完成声明的核心功能

- **状态**：基本满足，有明确待补项。
- **证据**：每个计算包独立可导入；`staircase.Session` 提供几何/线性步长、反转停止和阈值估计，并有专门的 `staircase/README.md` 说明公式、边界与未知区间；`observer` 与 `fit` 提供 Weibull 模拟与最大似然拟合；本轮新增 `photometry.contrast_sensitivity`（检测阈值倒数）、四个后端的帧生成 benchmark 与验证脚本，以及映射 20 个常见心理物理主题到权威文档与已知缺口的 `docs/topics.md`。
- **提交**：`ddcf32b159a00c14213122f7a21757ea053fb902`。
- **复现命令**：`moon tree`、`moon ide outline staircase`、`moon test photometry --target all --deny-warn`。
- **公开链接**：<https://github.com/pu-007/gaborsight-science/tree/main>。
- **仍存问题**：多阶段步长、恒定刺激法、拟合不确定度/拟合质量指标尚未实现；20 篇专题文档未全部独立成篇；已有 NumPy 帧审计、内存指标与四端 benchmark；已有 SciPy 同一似然目标的外部拟合对照，但仍未与 PsychoPy/Psychtoolbox 或外部性能实现做同口径运行对照。
- **解决办法**：按 Lab 真实需求逐项提取反例后再加通用 API；为已有包补齐专题页和可重复 benchmark，不先扩 API 数量。
- **验收条件**：声明的每项能力都有独立测试、文档入口和示例或明确标为规划。

### 4. README 包含目标、安装、使用和可复现示例

- **状态**：满足基础要求，专题仍有扩展空间。
- **证据**：英文 README 说明问题、安装 `moon add pu-007/gaborsight-science@0.6.0`、第一帧 `generate_stimulus` 与 42,461 灰度码复算、API 表和验证摘要；中文入口 `README.zh-CN.md`；发布后 README/Quickstart/API/方法/维护记录与消费者依赖同步到 0.6.0。
- **提交**：`ddcf32b159a00c14213122f7a21757ea053fb902`。
- **复现命令**：`moon run examples/generate_stimulus --target native | python3 validation/frame.py`（Linux/Native；Windows 需在 Developer Command Prompt / `vcvars64.bat` 环境中运行，见第 7 项）。
- **公开链接**：<https://github.com/pu-007/gaborsight-science#readme>。
- **仍存问题**：README 与专题已新增侧向掩蔽、对比敏感度、阶梯稳健性页面，但 20 个专题仍有空白；已有性能/内存与独立 NumPy 审计说明，尚无 PsychoPy/Psychtoolbox 同口径对照。
- **解决办法**：沿用现有入口补专题，不建重复入口；每篇附可运行代码、预期输出与测试入口。
- **验收条件**：首次接触项目者能按 README 与 Quickstart 安装、生成首帧并复算示例。

### 5. 持续集成覆盖检查、构建和测试

- **状态**：满足基础要求。
- **证据**：`.github/workflows/ci.yml` 执行 `moon fmt --check`、`moon check --deny-warn`、`moon build`、`moon test --deny-warn`、`moon test --target all --deny-warn`、`moon info --target all && git diff --exit-code -- '*.mbti'`、发布脚本测试、Z3 证明和 Python 独立数值复算、示例跨端对照及 `moon package --list`。
- **提交**：`ddcf32b159a00c14213122f7a21757ea053fb902`；P0/P1 同提交 CI [52532306645](https://github.com/pu-007/gaborsight-science/actions/runs/52532306645)（c6e9080）与 [52537814982](https://github.com/pu-007/gaborsight-science/actions/runs/52537814982)（ddcf32b）均成功。
- **复现命令**：见上述 CI 步骤；本地对照 `moon fmt --check && moon check --deny-warn && moon test --target all --deny-warn`。
- **公开链接**：<https://github.com/pu-007/gaborsight-science/blob/main/.github/workflows/ci.yml>。
- **仍存问题**：CI 已含 benchmark 校验测试、四端 benchmark/robustness/contrast_sensitivity 独立复算与证明脚本，并含文档校验（`moonx scripts/docs.mbtx`）、四端首帧、frame audit 与 0.6.0 源码消费者测试；extended benchmark、外部 NumPy/SciPy 与内存套件在手动 `heavy.yml`，不随每次 push；不设性能计时硬阈值。
- **解决办法**：补文档链接检查；性能计时保持可复现基准而非硬阈值。
- **验收条件**：main 提交所有 CI 步骤真实执行并通过。

### 6. 至少一个可运行示例或最小使用样例

- **状态**：满足。
- **证据**：`examples/` 下 17 组示例（含 `generate_stimulus`、`benchmark`、`staircase_session`、`psychometric`、`staircase_robustness`、`contrast_sensitivity`、`crowding_array`、`moving`、`triplet`）；`contrast_sensitivity` 有独立 CLI 边界示例（15 用例）与独立 Python 参考，`staircase_robustness` 有 32 组×200 种子独立重放与 SVG 图，`validation/benchmark.py` 验证 6 场景 schema、backend、统计约束与跨端 probe 字节。
- **提交**：`ddcf32b159a00c14213122f7a21757ea053fb902`。
- **复现命令**：`moon run examples/spacing`、`moon run examples/staircase_session`、`moon test photometry --target all --deny-warn`。
- **公开链接**：<https://github.com/pu-007/gaborsight-science/tree/main/examples>。
- **仍存问题**：新增示例已覆盖对比敏感度与阶梯稳健性；示例运行依赖本地工具链与 Python 标准库，外部 SciPy 对照需可选 SciPy 环境。
- **解决办法**：在下一个示例批次中接入 Lab 结果展示或最小示例，避免凭空增加示例。
- **验收条件**：每个示例在文档声明后端上可直接运行并给出预期输出。

### 7. 完整测试覆盖核心功能路径

- **状态**：满足，四端（含 Windows native）已有记录。
- **证据**：2026-12-29 在本轮 Windows 原生环境运行 `moon test --target js|wasm|wasm-gc --deny-warn`，三端各 137 项通过（原 134 项加本轮 3 项/文档测试）；安装 Visual Studio Build Tools 2026（`18.13.2`、MSVC `14.52.37025` x64、Windows SDK `10.0.26100.0`）后在 `vcvars64.bat` 环境运行 `moon fmt --check`、`moon check --deny-warn`、`moon build --target native`、`moon test --target native --deny-warn`，137/137 通过；全部示例的独立 Python 复核流水线（`frame`、`geometry`、`gabor`、`photometry`、`quantization`、`spacing`、`tumbling_e`、`two_interval`、`contrast_pair`、`triplet`、`crowding`、`moving_gabor`、`staircase_session`、`psychometric`、`benchmark`）通过，Windows 四端（native/js/wasm/wasm-gc，js 用 Node `v26.15.1`）benchmark 6 场景 probe 仍为 217/203，均值写入 Science `docs/benchmarks.md`。Linux CI 四端 `--target all` 通过。证明基线 22 目标。独立 Python 数值复算覆盖 frame、spacing、triplet、crowding、moving_gabor、photometry、staircase_session、psychometric；WSL 四端 benchmark 的 6 场景 probe 字节均为 217（单目标）与 203（多目标）。
- **P2 集成后（2026-12-29）**：WSL RC3 `moon test --target all --deny-warn` 四端各 139/139；`moonx validation/prove.mbtx` 22 目标；`validation/benchmark_test.py` 23 项；四端首帧 42,461 灰色字节；`frame_audit.py --target native|wasm --negative-controls` 通过；`external_numpy_gabor.py --target native` 通过；benchmark core 与 extended（5 runs）四端及校验器通过；六个教程示例四端独立复算；`moon package --list` 无 `consumers/`；干净 0.5.0 注册表消费者 7/7 与 6/6，候选源码 workspace 各 152/152。Windows native 137/137 为前次记录，本轮未重跑。
- **提交**：`8f8d24c37073edb30a62f2be5a947d1752fa401d`。
- **复现命令**：`moon test --target js --deny-warn`、`moon test --target all --deny-warn`（Linux WSL/CI）；Windows 在 `vcvars64.bat` 环境执行 `moon build --target native`、`moon test --target native --deny-warn`、`moon run examples/generate_stimulus --target native | python validation/frame.py`；`moonx validation/prove.mbtx`（Linux/WSL）；`python validation/benchmark_test.py`；`for t in native js wasm wasm-gc; do moon run examples/benchmark --target $t --backend $t | python3 validation/benchmark.py --backend $t; done`；`moon run examples/staircase_robustness --target js | python3 validation/staircase_robustness.py`。
- **P0/P1 新增验证（2026-12-29）**：`validation/benchmark_test.py` 19 项结构化正/负例通过，修复字符串 `variance` 曾被接受的漏检；`validation/contrast_sensitivity.py` 复算 15 个边界用例（最大相对误差 0）；`examples/staircase_robustness` 的 32 组×200 种子与 114 行轨迹由独立 Python 逐项重放；外部 SciPy 1.18.1 L-BFGS-B 在同一 Weibull 似然上得到 logL 差 `2.94e-12`、阈值差 `9.62e-8`、斜率差 `1.6e-6`（可选脚本，未默认 CI）；`docs/lateral-masking.md` 与 `validation/lateral_masking.py` 量化 2–4λ 支持重叠与相位变化。Science CI 已运行新示例与校验脚本。
- **公开链接**：<https://github.com/pu-007/gaborsight-science/actions>。
- **仍存问题**：证明按设计在 Linux/WSL 与 CI 运行（2026-12-29 WSL RC3 `moonx validation/prove.mbtx` 22 目标通过）；Windows 原生 `moon prove` 在当前工具链上于目标开始前报 harness 异常 `Unix.Unix_error(Unix.EINVAL, "mkdir", "\\\\?")`（报告 `result=harness_error`、0 目标；换短目标目录同样），不作为 Windows 验收要求。对比敏感度、阶梯稳健性与 benchmark 已加入独立 Python 对照；外部 SciPy 对照为可选脚本，不替代真实设备或临床验证。
- **解决办法**：Windows native 已安装 MSVC（Visual Studio Build Tools 2026 / MSVC `14.52.37025` / Windows SDK `10.0.26100.0`）复跑通过；`moon prove` 等待工具链修复或继续在 Linux/WSL/CI 执行；在 CI 同提交核对四端。
- **验收条件**：目标平台上 `moon test --target all --deny-warn` 与证明、Python 复算全部通过并留下记录。

### 8. 发布到 Mooncakes

- **状态**：Science 0.6.0 已发布（2026-12-30，并已创建 annotated `v0.6.0` 标签与 GitHub Release）；此前 0.5.0 仍可安装。
- **证据**：`pu-007/gaborsight-science@0.6.0` 已于 2026-12-30 正式发布（362 文件、961,355 字节、SHA-256 `3d93a390…64ffc`，源提交 `9687f4c`，独立 verify 通过）；GitHub [Release v0.6.0](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0) 与标签指向同一发布源；此前 `0.5.0`（205 文件，SHA-256 `44739b47…`）仍可安装。
- **提交**：0.6.0 发布源 `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（tag `v0.6.0` 目标）；发布后 `main` 为 `dc0dd313d01a21616919078bc8cda85b620ba326`；0.5.0 源 `5422784` / 证据 `c7e9549`。
- **复现命令**：`moonx scripts/release.mbtx verify 0.6.0`；`moonx scripts/release.mbtx verify 0.5.0`；发布前 `moonx scripts/release.mbtx check`（后续版本仍需负责人授权后执行 dry-run/publish）。
- **公开链接**：<https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0> · <https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0>。
- **仍存问题**：无发布阻塞；Lab `0.6.0` 已发布并依赖注册表 Science `0.6.0`，通过公开 API 调用 `photometry.contrast_sensitivity`，在线 Demo 已部署。
- **解决办法**：后续版本待负责人明确授权后按发布手册执行；GitHub 正式标签与 Release 已由 P5-B 完成。
- **验收条件**：授权后发布返回成功、新空消费者安装与 `moon view` 回查通过。

### 9. 使用 OSI 认可的许可证，符合参考项目与依赖许可要求

- **状态**：满足。
- **证据**：根目录 `LICENSE` 为 MIT；`docs/provenance.md` 记录旧作原创代码的 MIT 范围与排除资产；无第三方源码搬运；依赖为 MoonBit core 标准库。
- **提交**：`409e63fac3c1c53fc80f54db123434420b019700`。
- **复现命令**：查看 `LICENSE`、`moon.mod`、`docs/provenance.md`。
- **公开链接**：<https://github.com/pu-007/gaborsight-science/blob/main/LICENSE>。
- **仍存问题**：外部参考文献的引用清单可继续补齐到专题页。
- **验收条件**：发布包、README 与来源说明保持一致且不包含受限素材。

## 季度社区项目四项维度

沿用早期季度材料的维度和权重。各项分值表示当时的权重，十二月官方评分待确认。[口径说明](checklist.md#交付核查)

### 工程深度与实现强度（25 分）

- **已有证据**：从显示几何、光度、Gabor 采样、局部帧、多目标布局、Tumbling E、拥挤阵列、移图协议、可重放计划、几何/线性阶梯会话、阈值估计到模拟观察者与 Weibull 拟合形成可独立使用的库；文档测试与跨端测试覆盖核心路径。
- **缺口与计划**：恒定刺激法、多阶段步长与拟合不确定度尚未实现；本轮已补 32 组×200 种子模拟观察者稳健性与同一似然的外部 SciPy 对照，下一步按 Lab 真实需求提取规格和反例再扩 API。

### 技术贡献与攻关（25 分）

- **已有证据**：数值上以独立 Python 参考和 42,461 灰度字节/多组布局/阵列、跨端 `1e-12` 线性光与 sRGB 容差复核；MoonBit 类型表达单位与状态；Z3 证明 22 个目标（frame 18、staircase 2、two_interval 2）；帧面积上限与局部 4K 窗口问题闭环；本轮补充对比敏感度错误边界与四端帧生成 benchmark（平台、工具链、重复次数、probe 与已知限制写入 `docs/benchmarks.md`）。
- **缺口与计划**：已完成 SciPy 1.18.1 在同一 Weibull 目标上的外部拟合对照（logL 差 `2.94e-12`）；尚未与 PsychoPy/Psychtoolbox 或外部性能实现做同口径运行对照，也未测内存分配；不可声称更快或更准。

### 生态增量（25 分）

- **2026-12-29 重新核对 Mooncakes**：`moon search psychophysics --limit 5` 仅返回本项目模块；`staircase` 返回本项目及其示例；`visual acuity` 无结果；`gabor` 另见图像处理/信号变换类项目（`walkzzz/image.process`、`hwlxmm/dsp`）但无相同视觉心理物理实验流程；`vision training` 返回游戏与脉冲神经网络等项目。结论只能表述为「在这些搜索结果中未见覆盖相同实验流程的成熟项目」，不宣称绝对首创或生态唯一。
- **下游采用**：已发布 Lab 0.6.0 正式依赖并调用注册表 Science 0.6.0 的 `photometry.contrast_sensitivity` 等公开 API（内部采用，不等同外部第三方）；Lab 在线 Demo 亦通过注册表 Science 0.6.0 构建；两个项目自带消费者在注册表 0.6.0 上分别 7/7 与 6/6（仍是项目示例）。尚无记录的外部第三方采用；未发现其他独立使用者。
- **缺口与计划**：本轮新增自包含示例（`contrast_sensitivity`、`staircase_robustness` 等），但它们属于项目提供的示例，不是第三方采用；已提供 `consumers/gabor-stimulus-cli` 与 `consumers/psychophysics-sim` 两个项目自带独立模块示例（分别 7/7、6/6；候选源码 workspace 各 152/152），但仍不是第三方采用，继续区分内部/项目示例与外部使用。

### 开发与验证能力（25 分）

- **已有证据**：以反例驱动修正（帧面积与局部窗口、半格下溢、单位混淆、会话重放），每个修正含最小反例、测试、独立复算与 CI；本轮新增对比敏感度测试含非法阈值与倒数溢出反例；Windows 原生曾因无 MSVC 被如实记录，安装 MSVC 后复测通过，`moon prove` 的 Windows 工具链异常单独记录为未覆盖。
- **缺口与计划**：性能基准、SciPy 外部拟合对照、benchmark 负例测试与对比敏感度边界验证已完成；文档链接检查、四端首帧、frame audit 与候选源码消费者已入 CI；extended benchmark/NumPy/SciPy/内存套件在手动 heavy 工作流。Windows native 已复现（本轮未重跑），`moon prove` 仍限 Linux/WSL。

## 仍待负责人确认

- 0.6.0 已发布并创建 GitHub `v0.6.0` Release；后续版本范围与发布待负责人确认。
- 负责人已安装 Windows MSVC（Visual Studio Build Tools 2026）；本会话未修改系统配置，结果已记录。
- 赛事终验状态、外部采用证据与申报材料内容需本人核对。
