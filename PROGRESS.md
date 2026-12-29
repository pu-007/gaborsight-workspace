# 进度 · 2026-12-29

[任务和待办](tasks/README.md) · [阶段验收](GOALS.md#当前阶段验收) · [申报清单](docs/competition/checklist.md)

负责人于 12 月 24 日确认十二月申报已完成，12 月 28 日亲自确认 GaborSight 项目初审通过，并授权启动多模式训练阶段。两项的通知细节、赛事终验和奖励状态待确认。[申报与验收清单](docs/competition/checklist.md)。

## P2 分支集成与联合验收 · 12 月 29 日

- **三仓主线。** Science [8f8d24c](https://github.com/pu-007/gaborsight-science/commit/8f8d24c37073edb30a62f2be5a947d1752fa401d)（原 `ddcf32b`）、Lab [a7c861e](https://github.com/pu-007/gaborsight-lab/commit/a7c861e5abd56699b3a636c6a0e132dc7e7817a9)（原 `17271d4`）、Workspace 本提交（原 `aa48c42`）均由 8 个 P2 分支集成后普通快进推送；原分支与原工作树保留，不 squash、不重置、不强推。Science/Lab 仍为未发布的 `0.6.0` 候选，Lab 主线仍依赖已发布 Science `0.5.0`；未执行 Mooncakes dry-run/publish、未改版本号、未部署、未改权限、未提交赛事申报。[分支与证据](tasks/active/GS-014.md#p2-集成与联合验收) · [复验基线](repositories.tsv)
- **Science 集成与验证。** 合并 benchmark/内存与帧审计（S1）、双语教程与文档校验（S2）、独立消费者示例（S3）；统一文档中 139×4 测试、23 项 benchmark 正负例、17 场景与内存三类指标分开、NumPy 11 场景审计（native/wasm）与 3 场景公式对照范围、两个项目自带消费者非第三方采用。CI 新增 numpy、四端首帧、frame audit 与候选源码消费者测试；手动 heavy 工作流覆盖 extended benchmark、外部 NumPy/SciPy 与内存。首次推送 CI [52576723955](https://github.com/pu-007/gaborsight-science/actions/runs/52576723955) 暴露全新 runner 注册表索引为空导致消费者步骤失败，`8f8d24c` 在消费者步骤补 `moon update`，空注册表 home 复现通过（已发布 0.5.0：7/7 与 6/6；0.6.0 候选源码 workspace 各 152/152）。WSL RC3 四端各 139/139、证明 22 目标、benchmark_test 23 项、四端首帧 42,461 字节、四端 benchmark core/extended、六个教程示例四端独立复算、`moonx scripts/docs.mbtx` 0 错误（80 文件/1633 链接/57 图/138 锚点/84 表/232 代码块/27 翻译对）、`moon package --list` 无消费者泄漏；未运行发布检查或发布。同提交 CI [52577638069](https://github.com/pu-007/gaborsight-science/actions/runs/52577638069) 成功。
- **Lab 集成与缺陷修复。** 合并配置、长期历史、备份恢复与质量矩阵四个分支，并修复跨模块缺陷：跨标签并发覆盖/回滚/复活（`base_raw` + Web Locks 比较写入/幂等/冲突、`storage` 事件冻结与重载、索引 merge-before-write、`pagehide` 同步比较写回保 `FocusLost`）；异步保存完成后再起算首帧请求时间，避免锁等待挤占帧延迟上限或首帧被提前清理；自定义配置快照在历史与备份中的身份重建（动态 `:cfg:`、归档记录、导入只读、隔离原件不进入趋势/恢复）；390×844 缓冲不足给出可操作 512 像素提示；统一焦点/禁用控件与历史导入样式；修复合并后的符号/测试字段与生成接口差异。JS 测试 93/93，`moon check/build/info --target js` 与 Windows RC3 `moon fmt --check` 通过。WSL 无头 Chromium 质量组全部通过：a11y、smoke、config、backup、tabs（`--expect-fixed`）、integration（A–E）、history、visual（多模式×两档+窄屏+4K+200%）、resilience（含写失败、刷新恢复与运行时不一致）、cross-mode（13 路由两槽重启与复算）；`clear_demo.py --combined` 三视口通过（含旧提交构建的单图夹具历史块）；文档本地链接 12 文件/157 条缺失 0。CI 改为 `ci.yml` + 新 `quality.yml`（main push/PR 路径/手动，concurrency、integration、modules 矩阵与手动 full）。首次 Lab CI（52577712668）在 `tests/single-demo.mbtx` 因新增配置摘要 details（9 而非 8）和窄屏提示变化失败，`de82929` 使单图脚本兼容新旧界面并放宽 Tab 循环上限；下一次 CI（52579253278）在 `tests/triplet-browser.mbtx` 暴露异步停止保存竞态与 360 窄屏 512 提示差异，`f31dece` 等待保存落盘并兼容新旧提示；再下一次 CI（52581429244）又暴露异步保存延迟挤占首帧延迟上限的 `singleFrame` 竞争，`a7c861e` 在写成功后重置首帧请求时间。最终构建全量质量组与 `single-demo.mbtx`、`modes-browser.mbtx`、`triplet-browser.mbtx`+复算、`clear_demo.py --combined`（含旧单图夹具）、`full_modes`、`full_mode_edges`、`preview` 本地全部通过；同提交 CI：[Lab 52584560658](https://github.com/pu-007/gaborsight-lab/actions/runs/52584560658) 与 [Lab quality 52584560305](https://github.com/pu-007/gaborsight-lab/actions/runs/52584560305) 均成功。
- **Workspace 文档。** 合并 W1 故事/案例/协作指南并保留全部图示；更新首页功能/证据说明、文档地图、阶段目标、本进度、任务记录、两份验收矩阵、证据导航与 `repositories.tsv` 复验基线。Workspace 本地链接 71 份 Markdown 缺失 0。证据边界：12 有效/2 反转短协议为非临床演示流程；三图侧翼间距为探索性；模拟观察者非人类；NumPy/SciPy 仅公式/同目标拟合对照；消费者为项目自带示例非第三方采用；跨标签为无头 Chromium 并发上下文，实机亮度/发光时序/读屏/物理多窗口焦点未验证；未编造临床、采用或获奖信息。

## Workspace 文档接续 · 12 月 29 日

- 从 Workspace `bec8c3f49efcaf4267c9b47b15ec530be4834611` 所在的远端主线在独立 WSL 树起步。先运行 `scripts/status.sh` 和 Skills 校验，并用 Windows 原生 Git 只读核对工作树。范围为首页、开发约定和现行协作导航。[首页](README.md) · [开发约定](AGENTS.md)
- Windows MoonBit 365 继续主开发，WSL Orca 承接分派的工程、视觉和文档工作。复验基线为 Science `284b576`、Lab `d6de0f9`。这两个主线版本均为 0.6.0 候选，Mooncakes 最新均为 0.5.0，Lab 依赖 Science 0.5.0。[工作流](docs/agents/workflow.md#windows-开发与-wsl-复核) · [Science CI](https://github.com/pu-007/gaborsight-science/actions/runs/52503218646) · [Lab CI](https://github.com/pu-007/gaborsight-lab/actions/runs/52492592752) · [历史交接](docs/agents/maintenance.md#12-月-28-日阶段交接)
- 在 WSL RC3 复跑首页 Science JS 示例及独立 Python 参考（最大绝对误差 `7.22e-16`），Science 证明 22 个目标通过。Lab 构建和无头 `tests/preview.py` 通过，已查看交换时段后的预览图。此轮软件复现覆盖首页入口，实机测量仍另行安排。

## 0.6.0 质量收尾：P0 修复与 P1 科学验证 · 12 月 29 日

- **P0 独立验收修复。** Lab `3d923a58f32c97084dcc6354e58cfda80b2c5ad0`（同提交 CI [52532320831](https://github.com/pu-007/gaborsight-lab/actions/runs/52532320831) 成功）：完整模式 JSON/CSV 补齐 `reference_source`、首末对比度、参考对比度、相对增量/目标对比度、侧距与单位、`threshold`/`threshold_deg`、缺失原因、协议 ID 与来源字段的独立复算与单字段负例（`tests/full_mode_reference.py`）；三图协议文案与范围从配置同源生成（演示 0.1–0.6 / 2–6λ，完整 0.1–0.9 / 2–8λ），移除备用路径旧范围；新增页面阶段状态（等待校准/等待练习/尚未开始/正式训练中/已中断/等待恢复/已结束/历史只读），未校准页面显示等待校准、导出禁用及原因，补浏览器回归；文档与测试明确 `required_calibration_epoch` 为当前页面运行门槛、`calibration_epoch` 为历史事实，恢复重算不覆盖原检查点；禁用控件样式与可用按钮视觉区分。Science `c6e90800bbd7d096e6ba40e305a2c97ae1a6a509`（同提交 CI [52532306645](https://github.com/pu-007/gaborsight-science/actions/runs/52532306645) 成功）：`validation/benchmark.py` 改为结构化校验并新增 19 项正/负例 `validation/benchmark_test.py`（修复字符串 `variance` 曾被接受，覆盖布尔/非有限/负方差/统计量不一致/重复缺失场景/非法次数/后端不符）；benchmark 记录声明 backend 并在 CI 四端校验；修复 `docs/examples.md` 与中文版表格管道转义并用 `cmark-gfm -e table` 实际渲染核对为 4 列完整命令与输出；修复两处 Tumbling E 教程相对链接；在 README/Quickstart/API/方法/Photometry 文档明确 `contrast_sensitivity` 仅属 0.6.0 候选，已发布 0.5.0 调用会得到 `E4021`。
- **P1 科学依据与验证。** Science `ddcf32b159a00c14213122f7a21757ea053fb902`（同提交 CI [52537814982](https://github.com/pu-007/gaborsight-science/actions/runs/52537814982) 成功）：新增中英文 `docs/lateral-masking.md` 与 `validation/lateral_masking.py`，量化 6 cpd、σ=0.2°、支持半径 0.75° 下 2–4λ 支持重叠与 0.5λ 步长载波相位翻转（2λ 中心侧翼和约 +0.0997、2.5λ 约 -0.0457，固定 3σ=3.6λ 约 -0.0036），结论将三图自适应侧翼间距明确标为探索性估计并写入 Lab 文案/结果提示与文档，保存的协议 ID/记录不变；新增 `examples/staircase_robustness`（8 观察者 × 4 配置 × 200 种子 = 32 组）、独立 `validation/staircase_robustness.py` 与 SVG 图 `docs/images/staircase-robustness.svg`：基线短线性配置估计率 158/200、RMSE 0.0667，短几何 177/200、RMSE 0.1115，research-linear-30 191/200、RMSE 0.0623，research-linear-60 199/200、RMSE 0.0420，支持短配置用于演示/流程而非可靠测量；`validation/external_scipy_fit.py` 用 SciPy 1.18.1 L-BFGS-B 在同一 Weibull 似然上复核，与 MoonBit 确定性拟合 logL 差 `2.94e-12`、阈值差 `9.62e-8`、斜率差 `1.6e-6`（可选外部库对照，未加入默认 CI）；新增 `examples/contrast_sensitivity`、`validation/contrast_sensitivity.py`（15 用例，含 (0,1]、非正/非有限、`1e-309` 与最小次正规数 `OutOfRange`，最大相对误差 0）与中英文教程；Lab 评估仅单图/无侧翼对照可展示 `1/C`，因依赖仍为已发布 Science 0.5.0 未调用候选 API 或复制公式，记录于 `docs/application.md`。
- **P1 Lab 自动化矩阵。** Lab `55641036995fc7511dfeb637483b71d7754e5d2c` 与 `17271d44d1eca7e8c30133022195ef3247182ad2`（同提交 CI [52538611280](https://github.com/pu-007/gaborsight-lab/actions/runs/52538611280) 成功，11m11s）：`tests/full_modes.py` 扩为四完整模式（清晰、中心对比度、侧翼间距、无侧翼对照）× 两档视口（1440×900 DPR 1、1920×1080 DPR 2），覆盖等待校准阶段、入口范围、练习隔离、7 次作答到反转停止、实际 JSON/CSV 下载、逐字段独立复算与单字段负例；新增 `tests/full_mode_edges.py` 在 1440×900 下对四模式覆盖全屏中断→重试同计划（550 mm、尝试/epoch 前进）→再次中断后停止（`user_stopped`/`no_valid_responses`/空阈值）、12 次正确达有效上限（`ValidTrialLimit`/`insufficient_reversals`/空阈值）与同一应答重复按键只提交一次；实际查看未校准与反转不足结果截图，确认等待校准/已结束阶段、探索性说明、历史与禁用导出控件可见；`docs/testing.md` 增加跨模式故障矩阵，JS 测试 62/62。
- **文档与链接核对。** Science 49→53 份 Markdown（含新增教程/掩蔽/中文页）本地链接 960 条缺失 0；Lab 11 份 Markdown 本地链接 133 条缺失 0；Science 新表格管道检查 0 异常；`cmark-gfm` 验证三图示例表不再被拆列。Science CI 覆盖新示例独立复算；Lab CI 新增四模式两档与边界步骤并上传 `_build/full-modes-visual/`、`_build/full-mode-edges-visual/`。已记录限制：跨标签并发、读屏、实机亮度/视距/发光时序仍未验证，完整模式边界测试仅 1440×900，外部 SciPy 对照未进入默认 CI；两仓 `0.6.0` 仍为未发布候选，未执行 dry-run/publish。

## Windows 原生 MSVC 验证 · 12 月 29 日

- **环境。** 负责人安装 Visual Studio Build Tools 2026（`18.13.2`，MSVC `14.52.37025` x64，Windows SDK `10.0.26100.0`）；在 `vcvars64.bat` 环境下 `where cl.exe`/`link.exe` 可解析。
- **Science 原生验证。** `moon fmt --check`、`moon check --deny-warn`、`moon build --target native`（15 个示例）、`moon test --target native --deny-warn` 通过（137/137）；`frame`、`geometry`、`gabor`、`photometry`、`quantization`、`spacing`、`tumbling_e`、`two_interval`、`contrast_pair`、`triplet`、`crowding`、`moving_gabor`、`staircase_session`、`psychometric`、`benchmark` 的独立 Python 复核流水线全部通过。此前 Windows native 未运行的说明在 Quickstart/验收矩阵中改为已实测，并保留历史记录。
- **Windows benchmark（四端）。** 同一机器 development build，6 场景均值（`full_1080p` / `full_1440p` / `local_512_1080p` / `local_512_1440p` / `local_512_4k` / `multi_target_local_4k`，µs 与相对 sd）：native 686,800 / 1,150,816 / 163,790 / 163,389 / 162,251 / 396,476（1.2 / 0.6 / 1.9 / 1.5 / 1.8 / 0.6%）；js 247,721 / 388,188 / 65,486 / 64,034 / 63,765 / 170,854（8.4 / 7.6 / 7.1 / 6.0 / 8.9 / 5.7%，Node `v26.15.1`）；wasm 361,318 / 602,301 / 111,233 / 111,556 / 104,257 / 275,445（1.8 / 0.7 / 1.7 / 3.9 / 2.8 / 2.7%）；wasm-gc 319,037 / 544,944 / 76,434 / 99,795 / 93,432 / 227,894（7.0 / 12.4 / 5.5 / 20.3 / 4.9 / 2.6%）。四端探针均为 217/203，与 Linux 一致。与 WSL2 Linux 相比：native 1.4–1.8 倍，js 更低（如 `full_1080p` 247,721 vs 278,071），wasm 约在 10% 内，wasm-gc −5% 到 +22%；OS/运行时不同，不是受控对比。结果写入 Science `docs/benchmarks.md`，`docs/quickstart.md` 与中文版更新为已验证的 MSVC 步骤。
- **限制。** `moon prove` 在 Windows 工具链（`moon 0.1.20261218` / `moonc v1.0.0-rc3+59b6157b9`，Z3 4.15.4）上对每个包都在目标开始前报 harness 异常 `Unix.Unix_error(Unix.EINVAL, "mkdir", "\\\\?")`，报告 `result=harness_error`、0 目标；证明按设计在 Linux/WSL 与 CI 运行，不要求 Windows 原生；2026-12-29 在 WSL RC3（Z3 4.15.4）复跑 `moonx validation/prove.mbtx`，frame 18 + staircase 2 + two_interval 2 = 22 目标通过。已记入 `docs/moonbit/proof.md`。
- **提交。** Science `b6b8f2ba88d71acccb74b33b1226956e84284794`（MSVC 验证文档，CI [52501866598](https://github.com/pu-007/gaborsight-science/actions/runs/52501866598) 成功）；`f5c2f65` 记录 Windows 四端 benchmark，随后 `284b576c13068450c96239e372fb14b1d5f79c07` 删除误提交的临时证明目录 `p1/`，当前 HEAD 与 CI [52503218646](https://github.com/pu-007/gaborsight-science/actions/runs/52503218646)。

## 完整实验模式与验收整理 · 12 月 29 日

- **P0 题量与文案一致性。** Lab `7f79b5e` 新增 `cmd/web/protocol_copy.mbt`，单图/移图/拥挤/方向识别的「有效次数、反转停止、范围与步长」直接从 `SessionConfigRecord` 生成，三图与清晰图像四题演示统一显示「最多 4 次有效作答（演示协议）」。修复原 `main.mbt` 第 203、235 行附近单图/移图标成四道正式题的矛盾；新增 `protocol_copy_wbtest.mbt` 断言 12 次/2 反转与演示 4 次分离，JS 测试 52/52。历史证据保留，不重复修改旧焦点修复。
- **P1 三图与清晰图像完整实验。** Lab `7f79b5e` 新增三个三图实验协议（中心对比度、侧翼间距、无侧翼匹配对照）与清晰图像实验（`clear_image_2ifc_full_v1`）：独立协议 ID、存储键、几何/线性 `staircase.Session`、反转 2/有效 12、阈值与缺失原因、JSON/CSV 字段均与四题演示隔离；完整模式经 Science 0.5.0 公共 API（`staircase.Session`、`ContrastPair`、`frame.generate_local_layout`）调用。新增 `full_modes_wbtest.mbt` 覆盖配置/键/文案、反转停止与阈值（中心对比度 √0.12≈0.346410、侧翼间距 √7.5≈2.738613λ、清晰图像 √0.128≈0.357771）、导出单位、重启恢复、篡改拒绝和零有效作答缺失；Windows JS 测试 57/57。WSL 隔离无头 Chromium 复跑 `tests/preview.py` 通过，并完成同源完整模式 smoke：入口文本、校准（401 CSS px/500 mm）、练习不落盘、首次正式作答写入 `gabor-sight:clear:full:v1:a:registry:<SHA>` 与 `gabor-sight:triplet_flanker_spacing_2ifc_full_v1:v1:a:registry:<SHA>`。文档更新至 `README`、`docs/training.md`、`three-target.md`、`clear-image.md`、`application.md`、`testing.md`、`docs/README.md`，版本候选升至 `0.6.0`。后续 `c31eab0` / `d6de0f9` 新增 `tests/full_modes.py`：两模式各完成 7 次合成作答到 2 次反转停止、退出全屏、实际下载 JSON/CSV、独立 Python 重算阈值/`log10_sd`/单位/校准/CSV 行并拒绝篡改，覆盖 1440×900 DPR 1 与 1920×1080 DPR 2，加入 Lab CI；实际无头截图经人工查看后以 WebP 存入 `docs/images/full-*.webp`（46–103 KB），README、`clear-image.md`、`three-target.md`、`testing.md` 附参数、脚本入口和 ALT 文本。
- **Science 科学能力。** Science `409e63f` 新增 `@photometry.contrast_sensitivity(threshold~ C)`（检测阈值 `C∈(0,1]` 的 `1/C`，非法阈值 `InvalidContrast`、倒数溢出 `OutOfRange`），含文档测试、README 可执行示例与 API/方法/中文参考同步；Windows JS/Wasm/Wasm GC 各 137/137 通过，`moon fmt --check`、`moon check --deny-warn`、`moon info --target js` 通过。Quickstart 补 Windows 原生构建说明：需 MSVC（`cl.exe`、`link.exe`、Windows SDK）；本机只有 MinGW `gcc` 与 LLVM `clang`，无 `vswhere`/`cl`/`link`，因此 Windows native 仍未运行而非通过。`882e468` 补 `staircase/README.md`（公式、停止/估计原因、限制、参考文献与检查命令）；`4c899ea` / `378b190` 新增 `examples/benchmark` 与 `validation/benchmark.py`，在 WSL Linux 四端每场景 5 次测得 1080p/1440p 全帧、1080p/1440p/4K 512 局部窗口与 3 目标局部 4K 的均值与离散度，6 场景 probe 跨端一致（217/203），结果、平台/硬件/工具链、批次方式与未测项写入 `docs/benchmarks.md`，CI 加入 schema/probe 回归（`4c899ea` 因生成接口头注释不一致失败，`378b190` 同步后通过）。版本候选升至 `0.6.0`，未执行 dry-run/publish；`59d9beb` 增加 `docs/topics.md` 20 主题覆盖索引（CI [52493549310](https://github.com/pu-007/gaborsight-science/actions/runs/52493549310) 成功）。
- **验收矩阵与文档。** 新增 [Science 验收矩阵](docs/competition/acceptance-matrix-science.md) 与 [Lab 验收矩阵](docs/competition/acceptance-matrix-lab.md)，逐项记录九项阶段标准、四项季度维度、证据/提交/复现命令/公开链接/缺口/解决办法/验收条件，并更新 [申报清单](docs/competition/checklist.md)、[竞赛目录](docs/competition/README.md)和[文档地图](docs/README.md)。两仓 `main` 均为 `0.6.0` 候选，尚未发布；发布需负责人明确授权。
- **CI 核对。** 主线 CI 均成功：Science [52484570199](https://github.com/pu-007/gaborsight-science/actions/runs/52484570199)（409e63f）、[52492002887](https://github.com/pu-007/gaborsight-science/actions/runs/52492002887)（378b190，含四端 benchmark）；Lab [52484692079](https://github.com/pu-007/gaborsight-lab/actions/runs/52484692079)（7f79b5e）、[52488113517](https://github.com/pu-007/gaborsight-lab/actions/runs/52488113517)（c31eab0，含完整模式下载复算）。Lab `d6de0f9` 的两档视口回归在本地 WSL 与 CI [52492592752](https://github.com/pu-007/gaborsight-lab/actions/runs/52492592752) 均通过。
- **下一步。** 补 Lab 跨模式故障矩阵与长期历史/趋势/JSON 导入；补 Science 专题 20 篇、外部参考对照、内存指标与 MSVC 复现；两仓 `0.6.0` 发布等待负责人授权；核对 Lab `d6de0f9` CI 后更新版本清单。

## MoonBit 365 交接 · 12 月 28 日

后续规划交给 MoonBit 365。先解决三模式合入阻断，随后推进正式依赖与测量、五模式与剩余验收。[接手提示词](docs/moonbit365-handoff.md) · [阶段证据](tasks/active/GS-014.md#三模式候选与-windows-迁移) · [后续规划](GOALS.md#后续规划)

- Lab `4968899` 主线 CI 通过。普通构建解析 Science 0.1.0，正式单图与 4K 已在修订版 `1a09fca` 完成独立复验。Lab 已发布的 0.1.0 对应首发预览版。[主线 CI](https://github.com/pu-007/gaborsight-lab/actions/runs/52270236456) · [接包复验](tasks/active/GS-014.md#lab-接包与单图复验)
- Science `a7fe4328` 主线 CI 通过。三图布局及清晰图像配对能力已有源码和独立对照。Lab 联合候选锁定 `c1694687`。[主线 CI](https://github.com/pu-007/gaborsight-science/actions/runs/52276755819) · [源码证据](tasks/active/GS-014.md#三模式候选与-windows-迁移)
- Science `0.2.0` 已发布到 Mooncakes（2026-12-29 01:38 北京时间，源提交 `f2a2544`、主线 CI [52346547076](https://github.com/pu-007/gaborsight-science/actions/runs/52346547076)、166 个文件、SHA-256 `303d302d…`）：授权后 dry-run 返回 202，publish 返回 200，临时消费者安装与新消费者 `moon add`/`moon tree` 解析为 registry 0.2.0，`moon view` 核对 MIT、未弃用与摘要。本次未建 Git 标签、Release 或部署站点。[发布记录](docs/engineering/release.md#science-020-发布--2026-12-29)
- Lab `b53ca07` 将依赖升级为 Science `0.2.0`：普通构建启用三图与清晰图像，来源戳由 `scripts/science-stamp.mbtx` 核验；Windows RC3 单测 39/39，WSL 浏览器完成预览、单图、旧 0.1.0 记录升级、三图、清晰图像与五模式恢复/复算。同提交 CI [52352107043](https://github.com/pu-007/gaborsight-lab/actions/runs/52352107043) 成功。[接入记录](tasks/active/GS-014.md#lab-接入-science-020)
- Science `0.3.0` 已发布（2026-12-29 01:54 北京时间，源提交 `af3f654`、主线 CI [52351510576](https://github.com/pu-007/gaborsight-science/actions/runs/52351510576)、173 个文件、SHA-256 `b2720daf…`）：新增确定性几何阶梯会话、停止原因与阈值估计；四端各 116/116，RC3 + Z3 完整发布检查通过，预检 202、publish 200、消费者安装与 `moon view` 回查通过。[发布记录](docs/engineering/release.md#science-030-发布--2026-12-29)
- Lab `0.3.0` 已发布（2026-12-29 10:46 北京时间，源提交 `2d651a6`、主线 CI [52434373588](https://github.com/pu-007/gaborsight-lab/actions/runs/52434373588)、92 个文件、SHA-256 `bed9a648…`）：依赖 Science `0.3.0`，单图接入阶梯会话与阈值估计并保留 0.1.0/0.2.0 旧会话只读与 0.2.0 浏览器回归；预检 202、publish 200、临时消费者安装与 `moon view` 回查通过。发布前修复 `scripts/release.mbtx` 的 publish 预检去掉 `--frozen`，使解包源码校验能解析固定依赖。[发布记录](docs/engineering/release.md#lab-030-发布--2026-12-29)
- Lab `9ed3e77` / `ef2a7aa`（开发版本 0.4.0）加入移图与拥挤演示：移图单时段三 Gabor 四向偏移和左/右键映射，拥挤两时段 5×5 Tumbling E 中心存在性检测（Michelson 对比度）；独立存储、恢复重放、JSON/CSV 条件与转换字段、45/45 单元测试、WSL 两档浏览器回归（含像素统计）通过，独立复核无阻断并已修正 Major 发现；未接入阈值估计与拥挤方向识别协议。[实现记录](tasks/active/GS-014.md#移图与拥挤演示实现)
- Science `0.4.0` 已发布（2026-12-29 12:19 北京时间，源提交 `b7f30bc`、主线 CI [52447443974](https://github.com/pu-007/gaborsight-science/actions/runs/52447443974)、191 个文件、SHA-256 `f4b89570…`）：新增 `crowding` 5×5 Tumbling E 阵列与 `moving_gabor` 三 Gabor 方向协议包、受检布局与渲染、两个示例和独立 Python 参考，四端各 126/126，发布脚本复核两个示例并在临时消费者安装通过。[发布记录](docs/engineering/release.md#science-040-发布--2026-12-29)
- Lab `f95c523` / `25ddfb8` 接入 Science 0.4.0 并发布 `0.4.0`（2026-12-29 12:53 北京时间，源提交 `25ddfb8`、主线 CI [52450852999](https://github.com/pu-007/gaborsight-lab/actions/runs/52450852999)、99 个文件、SHA-256 `9b8d6237…`）：移图与拥挤条件/布局/帧渲染改调 `moving_gabor`/`crowding` 包，起始偏移 1.0°，CSV 去重，新增 0.3.0 旧会话只读入口、槽 b 失焦/重载/超时浏览器回归与独立 `recompute_modes_demo.py`。Windows RC3 46/46，WSL 完整回归（含旧 0.1/0.2/0.3 兼容与所有浏览器/复算）通过；发布检查 99 文件/578,279 字节，预检 202、正式 200、消费者安装与独立构建 `web.js` 1,965,526 字节。[发布记录](docs/engineering/release.md#lab-040-发布--2026-12-29)
- Science `0.5.0` 已发布（2026-12-29 14:09 北京时间，源提交 `5422784`、主线 CI [52461557658](https://github.com/pu-007/gaborsight-science/actions/runs/52461557658)、证据提交 `c7e9549` CI [52462182595](https://github.com/pu-007/gaborsight-science/actions/runs/52462182595)、205 个文件、SHA-256 `44739b47…`）：新增线性阶梯步长域 `StepDomain::Linear`、`observer` 模拟观察者与会话模拟（含 4 组×200 种子集合示例）、`fit` Weibull 最大似然拟合及独立 Python 参考；四端各 134/134、证明 22 目标，预检 202、publish 200、消费者安装与 `moon view` 回查通过。[发布记录](docs/engineering/release.md#science-050-发布--2026-12-29)
- Lab `6a0af3a` 接入 Science 0.5.0 并发布 `0.5.0`（2026-12-29 14:54 北京时间，主线 CI [52466398444](https://github.com/pu-007/gaborsight-lab/actions/runs/52466398444)、100 个文件、SHA-256 `657243c7…`）：单图改 `Geometric` 步长域，移图/拥挤中心存在性接入线性阶梯会话与阈值估计，新增拥挤开口方向识别独立协议 `crowding_opening_direction_4afc_v1`（4AFC、独立存储键/结果/CSV+JSON 开口字段与键位映射），保留 0.4.0 旧会话只读路由与旧固定逻辑校验；修复 `#enter` 与首条历史摘要焦点轮廓裁切并加入 `visible_focus_outline` 自动断言，新增 `tests/evidence_manifest.py` 自动登记全部 PNG（含 00/07/08）。Windows RC3 49/49，WSL RC3 全量浏览器/复算/清单通过，预检 202、publish 200、消费者安装并独立构建 `web.js` 2,077,385 字节；未建 Git 标签、Release 或部署站点。
- Lab 联合候选 `f22578c4` 独立工程复核通过。独立视觉在三模式停止会话后发现历史焦点落在首屏外，阻断合入。`f59a3693` 校准宽度冲突增量通过独立复核，十例中七例独立复跑、三例沿用作者证据。三模式仍需合入验收及真实发布包接入。
- Windows 分支 `continue/lab-focus` 基于 `f59a3693` 提交 `76f97a1`，修复停止会话后历史焦点越界。锁定 Science `c1694687` 的组合在两档覆盖单图、两套三图、匹配对照和清晰图像：停止后焦点可见，键盘进入历史与下载，返回不改记录；普通构建单图回归与已有组合验收、复算通过。独立工程与视觉复核均通过（无阻断，另有轮廓裁切小项）。`work/lab-recovery` 提交 `0404b84` 补五模式失败/恢复浏览器验收与两槽复算，Windows 原生和 WSL 复跑通过，独立工程复核也通过（无阻断）；已快进推送 Lab `main` 为 `0404b84`，主线 CI [52332548603](https://github.com/pu-007/gaborsight-lab/actions/runs/52332548603) 成功。[复核与恢复](tasks/active/GS-014.md)
- 应用反馈 3/3。反馈 02 关闭：Science `0.3.0` 发布后，Lab `77917bc`（`6c5286f`、`005bb76`）接入单图 `staircase.Session`/`Estimate`，保留 0.1.0/0.2.0 旧记录只读并新增 0.2.0 浏览器回归；2 cpd（7 有效/1 无效）达到反转目标，阈值 `0.28284271247461906`、log10 SD `0.21286035127455802`，4 cpd 无有效作答报 `no_valid_responses`；独立复算与复核通过，Windows RC3 42/42、WSL 全量浏览器回归和同提交 CI [52432718927](https://github.com/pu-007/gaborsight-lab/actions/runs/52432718927) 成功。反馈 03 关闭：Science 0.2.0/0.3.0 与 Lab 0.3.0 发布包上的三图两协议与 σ/λ 单位、五模式切换/恢复/重复提交、JSON/CSV 导出与独立回放全部通过，旧 0.1.0/0.2.0 记录保持只读；同提交 Lab CI [52434373588](https://github.com/pu-007/gaborsight-lab/actions/runs/52434373588) 与 Workspace CI 成功。[应用反馈](docs/feedback/README.md)

## Windows 原生迁移准备 · 12 月 28 日

MoonBit 365 后续开发限定 Windows 原生 PowerShell、Git for Windows 与 MoonBit 工具链，目标为 `%USERPROFILE%\gabor-sight-workspace`。WSL 源目录和各仓原树、候选分支保留原处。使用 Git for Windows 2.56.1 准备独立仓库并恢复原候选分支。Windows PowerShell 5.1 可用，原生 MoonBit 版本为 RC3。两仓原生严格检查通过，Lab 先刷新隔离注册表索引。跨环境浏览器调度和 MoonBit 365 实际启动待核。[Windows 交接说明](docs/moonbit365-handoff.md#windows-原生开发环境) · [候选与阻断](tasks/active/GS-014.md#三模式候选与-windows-迁移)

## 12 月 23 日验证记录
申报材料于 12 月 23 日改为两项分别准备。[Science](docs/competition/science-discussion-draft.md) 和 [Lab](docs/competition/lab-discussion-draft.md) 各有一份非提交草稿，附[填写格式与 Moon ELK 样本](docs/competition/proposal.md)。当时尚未报名。草稿按 A4、11 磅正文、18 mm 页边距排版，各一页，正式稿由参赛者本人独立撰写。

15:46（北京时间）结束的复核覆盖单图源码演示、三仓文档和[原 Science 单项目稿](https://github.com/pu-007/gaborsight-workspace/blob/983b0d0c8a2325801c79fdc2202f1761c8f54a18/docs/competition/proposal.md)，不包括后续两份草稿。其余四种模式和测量方法只列入[后续规划](GOALS.md#后续规划)。

## 两项首发与自查

12 月 23 日 16:28（北京时间），[Science](https://mooncakes.io/docs/pu-007/gaborsight-science) 与 [Lab](https://mooncakes.io/docs/pu-007/gaborsight-lab) 的 `0.1.0` 均已发布到 Mooncakes。新模块分别下载，144 和 54 个文件与首发源码逐一相符。Science 导入后可运行间距示例；Lab 下载后独立构建预览，不等于已经接入 Science 发布包。[首发证据](docs/engineering/release.md#首次发布) · [章程自查](docs/competition/checklist.md#12-月-23-日自查) · [待办](GOALS.md#后续规划)。

17:10（北京时间）核对两仓[固定发布脚本与主线 CI](docs/engineering/release.md#固定脚本)：Science `cc72a08`、Lab `096a769` 通过。发布脚本独立离线核对无阻断；两仓分别用脚本回查了已发版本，没有重新上传。Science 同步处理了 [RC3 严格检查告警](docs/engineering/ci.md)。此次分仓验证，保留下方首发联验基线。

## 主线核对与联合验证

12 月 23 日 15:57（北京时间），三个开发仓的 7 个 Git 工作树均无各自远端 `main` 之外的提交。Science 和 Lab 的本地主目录分别快进 22 和 29 个提交。两棵复核树保留原版本，Archive 只读。

运行 `scripts/verify.sh` 通过，已更新[联合验证基线](repositories.tsv)。Science `1c5ae77` 四端各通过 93 项测试，证明目标共 22 个（帧索引 18、阶梯 2、两时段计划 2）。Lab `3c6e4a7` 通过 25 项 JS 测试。这次分别构建和验证两仓，未重跑浏览器；单图联调仍以原固定版本为准。

## 可运行入口

| 入口 | 已核实的结果 | 限制 |
| --- | --- | --- |
| [Lab 单图训练](https://github.com/pu-007/gaborsight-lab/blob/1a09fcaf66540d7d7bb4d7c23921eb2a83b00aa8/README.md#单图训练) | Git 构建后从首页进入，走完校准、练习、正式作答、恢复、历史及 JSON/CSV 下载 | 四题计划结束时记录末次对比度；阈值为空并附原因 |
| [Science 三图示例](https://github.com/pu-007/gaborsight-science/blob/db05214ff70e81e715b5ec2ae1057fed5aa64835/docs/zh-CN/triplet.md) | 从固定源码生成两时段灰度帧，核对侧翼位置、中心的出现时段和 4K 局部输出 | 源码候选已联调，停止后焦点可见性待修复 |

## 12 月 23 日单图源码演示

[Lab `c02fb9a` × Science `a7e2eb6`](tasks/active/GS-012.md#从练习到分频结果) 可从两个 Git 仓库重建。[两档桌面操作](tasks/active/GS-012.md#桌面操作与下载)与[独立下载复算](tasks/active/GS-012.md#下载复算与校准字段)通过。2 cpd 用尽四题，没有可用的阈值估计器；4 cpd 主动结束，没有有效作答。两组均不报告阈值。当时仓内复算工具会漏检部分校准字段改动，后续覆盖见[接包复验](tasks/active/GS-014.md#lab-接包与单图复验)。

## 最近的复验

- [键盘重试](tasks/active/GS-012.md#保存提示与键盘重试)：Lab `adf7f16` 两档核实保存失败后按 Tab、Enter 只提交一次。父版已有该能力，新版修订提示并补回归。
- [历史与下载](tasks/active/GS-012.md#历史与导出复算)：Lab `d334fd3`，两档共 8 个文件、18 条尝试逐条一致。重启前 500 mm 的记录没有被重试时的 550 mm 覆盖。
- [会话导航与重启](tasks/active/GS-012.md#双会话与浏览器重启)：在 Lab `4707aca`，双向键鼠切换由 8 次均被拦截变为 8 次均到达目标。刷新与进程重启的中断原因按实际保存顺序区分。
- [应用反馈](docs/feedback/01-frame-area.md#独立重跑) **1/3**：4K 画布只需 2×2 个像素时，Science 已支持按局部窗口输出，Lab 同条件复测通过。Lab 自身的链接和焦点问题不计入库反馈。

## 文档交付与边界

独立工程复核未发现阻碍读者复现的问题。比对的是两仓文档增量和 Workspace `b24bb88` 的首页与参考稿；这两份文件到 `0c0c2f3` 未变。首图说明与既有结果一致：七个场景共 42,461 个灰度值匹配，5×5 示例中心为 218、背景为 188。此次核对沿用实验记录，未重跑实验。

独立读图在 WSL 无头 Chromium 159、1440×900、DPR 1 下离线完成。六条跨仓链接、Science 中英文往返、首图和参考稿入口均已核对。未验证 GitHub 在线渲染、重定向或其他外链可达性。

1. 12 月 23 日 13:01（北京时间），已核 [Science 1c5ae77](https://github.com/pu-007/gaborsight-science/actions/runs/51251706664) 和 [Lab 3c6e4a7](https://github.com/pu-007/gaborsight-lab/actions/runs/51251711306) 的远端主线与同提交 CI。两次提交分别只改 10 份和 5 份 Markdown，未改演示所用代码。三份首页的六条跨仓链接均附简介，Science 保留英文和中文入口。
2. [技术素材](docs/competition/brief.md)说明原作与重写的差别。Science `a7e2eb6` 是测试基线，`1c5ae77` 是后续文档版。Lab 的源码演示同样按固定版本核对，不代表已接入正式包。
3. [版本清单](repositories.tsv)当时保留首发联验提交；当前核对基线见顶部进度。Lab 接包所验证的组合为 `1a09fca` × Science 已发 `0.1.0`，三模式候选后来完成合入验收。[固定版本与验证范围](tasks/active/GS-014.md#lab-接包与单图复验)。

[历次任务与复验](tasks/README.md) · [回归与反例](docs/verification/incidents.md) · [整理前的时间线](https://github.com/pu-007/gaborsight-workspace/blob/aa43814a7e17f9080a6ea681609addff5fdbef8f/PROGRESS.md)
