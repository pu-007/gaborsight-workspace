# GaborSight Science · 赛事验收矩阵

[申报与验收清单](checklist.md) · [Lab 验收矩阵](acceptance-matrix-lab.md) · [项目进度](../../PROGRESS.md) · [Science 仓库](https://github.com/pu-007/gaborsight-science)

核对日期：2026-12-29。上一轮独立验收基线为 `c7e95499fd524537a6989d154699decd8213ceed`（0.5.0 已发布）；本轮主线提交 `409e63f` 增加 `photometry.contrast_sensitivity` 与 Windows 原生构建说明，`882e46898a677616893d545486d5465024bbb97b` 补 `staircase/README.md` 公式与限制，`4c899ea` / `378b190` 增加可重复的帧生成 benchmark、验证脚本与文档（`4c899ea` 的 CI 因生成头注释不一致失败，已在 `378b190` 修正并重新通过），`59d9beb` 增加 20 主题覆盖索引 `docs/topics.md`。后续提交 `b6b8f2ba88d71acccb74b33b1226956e84284794` 记录 Windows 原生 MSVC 验证（见第 7 项，CI [52501866598](https://github.com/pu-007/gaborsight-science/actions/runs/52501866598) 成功）；`f5c2f65` 补充 Windows 四端 benchmark 表（该提交误带入探针目录 `p1/`，已在 `284b576c13068450c96239e372fb14b1d5f79c07` 删除）。此后 P0 修复提交 `c6e90800bbd7d096e6ba40e305a2c97ae1a6a509`（CI [52532306645](https://github.com/pu-007/gaborsight-science/actions/runs/52532306645) 成功）加固 benchmark 校验并修复示例表格与链接；P1 提交 `ddcf32b159a00c14213122f7a21757ea053fb902`（当前 HEAD，同提交 CI [52537814982](https://github.com/pu-007/gaborsight-science/actions/runs/52537814982) 成功）新增侧向掩蔽解释、阶梯稳健性、外部 SciPy 对照、对比敏感度示例与教程。`moon.mod` 版本为未发布的 `0.6.0` 候选。已发布最新版本仍为 Mooncakes `0.5.0`。以上为 2026-12-29 核对基线；当前 0.6.0 已发布并已创建 GitHub `v0.6.0` Release，见下方 P5 更新。以下每条区分「当前状态 / 证据 / 提交 / 复现命令 / 公开链接 / 仍存问题 / 解决办法 / 验收条件」。

**P3 发布前最终验收更新（2026-12-30，历史记录）。** Science `main` 最终提交为 `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（[同提交 CI 52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) 成功）。从 GitHub 固定提交和全新 Moon 主目录复验：四端各 139/139、22 证明目标、23 项 benchmark 正负例、四端首帧 42,461 字节、NumPy 11 场景帧审计与负对照、六个教程/关键示例四端复算、两个消费者（已发布 0.5.0 上 7/7 与 6/6）、文档检查 0 错误（82 Markdown/1,650 链接/140 锚点）、heavy 全步骤（extended benchmark、外部 NumPy/SciPy、内存六场景四端）通过；Windows MSVC 最终提交复跑 139/139 与 42,461 帧参考通过。修复 heavy SciPy 输入管线、Linux 内存探针产物名、benchmark 内存图与阶梯稳健性图排版；本地 `release.mbtx check`（不上传）通过，候选 ZIP 362 条目、961,355 字节、SHA-256 `3d93a390…64ffc`。仍未发布 `0.6.0`；Lab 仍依赖注册表 Science `0.5.0`；详见 [GS-015](../../tasks/active/GS-015.md)。以下 P2 及更早条目保留历史记录。

**P6.2 赛事快照九项表（2026-12-30，本地候选 `b9a7f75949ed75535c64bcc38fb297b44d4dbb18`，未推送；按 SNAPSHOT.md 的九项口径）。** 本表记录候选本地事实；公开 main 仍为 `dc0dd313d01a21616919078bc8cda85b620ba326`，未推送的提交没有 GitHub CI 结论，也不作为公开 SHA 链接。现行官方九项全文与评分权重仍待核实，以下只列项目可复现证据。

| # | 项目 | 状态 | 提交 | 证据 URL（本地/公开） | 复跑步骤 | 实际输出与边界 |
|---|---|---|---|---|---|---|
| 1 | MoonBit 主要实现、moonc ≥ 1.0.0-rc3 | 已验证（本地工具链） | `ca0bfa3` / `b9a7f75`（实现继承 `dc0dd31`） | 本地 [moonbit-first.md](../../gaborsight-science/docs/moonbit-first.md) · 公开仓库 <https://github.com/pu-007/gaborsight-science> | 在 Science 根：`moon version --all`、`moon fmt --check`、`moon check --target all --deny-warn`、`moon test --target all --deny-warn`、`moon info --target all && git diff --exit-code -- '*.mbti'` | Windows `moon 0.1.20261218` / `moonc v1.0.0-rc3+59b6157b9` 全部 exit 0，`moon info` 无接口差异；四端各 139/139。分账（Git blob 字节）：MoonBit 家族 196 文件 580,038 字节（含 `.mbtx` 4 文件 43,129），Python 47 文件 368,946 字节；`.mbtx` 被 GitHub Linguist 漏计已在 `c2c074c` 用 `*.mbtx linguist-language=MoonBit` 最窄覆盖（API 数 352,533 = 464,823 − `examples/` 112,290），未推送前效果未远端复核。WSL 证明使用 RC2 `moon 0.1.20261207`，与 Windows RC3 分记。 |
| 2 | GitHub 公开可访问、历史清晰 | 部分（候选未推送） | 远端 main `dc0dd31`；本地 main `b9a7f75`（ahead 4） | <https://github.com/pu-007/gaborsight-science/commits/main> | `git ls-remote origin refs/heads/main`；`git log --oneline --decorate -6` | 远端 main 可访问且历史线性；本地新增 `17e22c5`（图源修正）、`ca0bfa3`（分账文档）、`c2c074c`（`.mbtx` 规则与分账勘误）、`b9a7f75`（README 与配图）未推送，不能声称公开可达。 |
| 3 | 声明功能与实现一致 | 已验证（软件范围） | `17e22c5` / `b9a7f75` | 本地 [README.md](../../gaborsight-science/README.md) · [生成图对比](../../gaborsight-science/docs/images/readme-comparison.webp) | `moon run examples/gabor --target native`；干净使用方模块按 README 编译 | 公开 `photometry.contrast_sensitivity(threshold=0.5)` 在干净消费者输出 `2`；`examples/gabor` 66,564 采样点与独立参考一致；`examples/generate_stimulus` 42,461 灰度字节精确匹配；阶梯稳健性图刻度改为 1–60 同一映射（1/10/60 → x=560.0/618.0/940.0，试次 11=624.4 与 10 分开）。边界：短协议/模拟观察者非临床，侧翼间距探索性，物理亮度与时序未验。 |
| 4 | README 目标、安装、使用和示例 | 已验证（本地 GFM 预览，未在真实 GitHub 复核） | `b9a7f75`（图源 `c2c074c`） | 本地 [README.md](../../gaborsight-science/README.md) · [README.zh-CN.md](../../gaborsight-science/README.zh-CN.md) · [README.en.md](../../gaborsight-science/README.en.md) · 本地预览摘要 `.local/orca-handoff/P62/` | `python3 -B tools/readme/render-readme-preview.py gaborsight-science README.md <out> science-en`（900px/390px 浅深色）；清洁消费者 `moon add pu-007/gaborsight-science@0.6.0` + 示例 `main.mbt` | 三个入口第一屏同序（标题、1 句定位、Quickstart/Examples/简体中文、固定示例对比图、安装与可运行输出 `2`）；本地 GFM 桌面 900px 与移动 390px 浅深色无横向溢出、仓库图片全部加载（外部 CI 徽章受本机网络影响，移动/深色/中文全载；英文桌面浅色一次 `ERR_NETWORK_CHANGED` 重跑核验）；图注保留源示例、真实候选提交、参数、灰度方法与无损 WebP。真实 GitHub 页面渲染须推送后检查，本地预览不称远端已验证。 |
| 5 | 同 SHA CI 确实跑 check/build/test | 未验（候选未推送） | 远端 `dc0dd31` 的 CI [52688191281](https://github.com/pu-007/gaborsight-science/actions/runs/52688191281) 为旧 SHA；候选 `b9a7f75` 无远端 CI | <https://github.com/pu-007/gaborsight-science/actions> | 推送后核对 `.github/workflows/ci.yml`（含新增 `validation/staircase_robustness_figure_test.py` 步骤）与同 SHA 运行 | 本地仅能提供 Windows RC3/ WSL RC2 复跑结果；不把旧 SHA 绿灯或本地运行写成同 SHA CI 通过。 |
| 6 | 至少一个真实可跑示例 | 已验证 | `17e22c5` / `ca0bfa3` | 本地 [示例与图版](../../gaborsight-science/docs/examples.md) · [readme-comparison.webp](../../gaborsight-science/docs/images/readme-comparison.webp) | `moon run examples/generate_stimulus --target native \| python3 validation/frame.py`；`python validation/benchmark_test.py`；`python validation/staircase_robustness_figure_test.py`；`moonx scripts/docs.mbtx` | 末行 `Exact gray8 matches: 42461`；benchmark 校验 23 项 OK；图源坐标回归 2 项 OK；文档检查 0 错误（重构 README 后 82 Markdown / 1624 本地链接 / 59 图 / 140 锚点 / 88 表 / 27 翻译对；Linux 干净检出不计符号链接 `AGENT.md`，Windows 主树因符号链接检出为普通文件计数 83）。边界：本地 Python 3.14 合成数据，未跑 heavy（本地缺 SciPy）。 |
| 7 | 核心测试含正例、负例和恢复 | 已验证（软件范围，heavy 未跑） | `ca0bfa3` / `b9a7f75` | 本地 [moonbit-first.md](../../gaborsight-science/docs/moonbit-first.md) · [验证矩阵](../../gaborsight-science/docs/validation.md) | `moon test --target all --deny-warn`；`moonx validation/prove.mbtx`（WSL）；`python validation/frame_audit.py --target native --negative-controls`；`python validation/staircase_robustness_figure_test.py` | 四端各 139/139；Z3 4.15.4 证明 3/3 包 22/22 目标（frame 18、staircase 2、two_interval 2）；frame audit 11 场景含负对照通过（E 记录）；图源回归 2/2；独立参考覆盖帧、阶梯模拟与拟合。边界：证明不含浮点/临床；heavy 外部 NumPy/SciPy 与内存套件未跑；未运行真实读屏/实体显示。 |
| 8 | Mooncakes 正式包 0.6.0 | 已验证（只读；不重发） | 发布源 `9687f4c`；当前候选 `b9a7f75` 不属于 0.6.0 包 | <https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0> · [发布记录](../../docs/releases/README.md) | `moon add pu-007/gaborsight-science@0.6.0` 在干净消费者解析并运行 `contrast_sensitivity(0.5)` | 注册表 0.6.0：362 文件、961,355 字节、SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`；干净消费者输出 `2`。候选的 README、图源修正与 `.gitattributes` 未进入 0.6.0 包，未重新发布、未移动 `v0.6.0` 标签/Release。 |
| 9 | MIT LICENSE 与第三方来源/依赖/图片许可 | 已验证（仓库范围） | 继承 `dc0dd31`；候选 `b9a7f75` 未改许可 | [LICENSE](../../gaborsight-science/LICENSE) · [provenance](../../gaborsight-science/docs/provenance.md) | 查看 `LICENSE`、`moon.mod`、`docs/provenance.md` 与图源脚本 | 根 `LICENSE` 为 MIT；库仅依赖 MoonBit core；新增 `readme-comparison.webp` 由项目固定示例输出用 `tools/readme/make-science-comparison.py` 生成，不含第三方素材；旧作仅原创 MIT 范围参考，不分发旧 UI/教程。边界：外部文献仅引用，未声称已完成全部第三方再分发审计。 |

**P5 在线体验与开源展示更新（2026-12-30，历史记录，已被 P6.2 九项表更新取代）。** Science `0.6.0` 保持正式发布状态（发布源 `9687f4c`，362 文件、961,355 字节、SHA-256 `3d93a390…64ffc`），本轮未重复发布、未创建新版本；P5 主任务自身未创建 Git 标签/GitHub Release，随后 P5-B 已创建 annotated `v0.6.0` 标签与 GitHub Release，见[发布与版本](../releases/README.md)；中英文 README 加入 Lab 在线 Demo 入口与 0.6.0 安装/示例/消费者说明，最终 Science main 为 `dc0dd313d01a21616919078bc8cda85b620ba326`（CI [52688191281](https://github.com/pu-007/gaborsight-science/actions/runs/52688191281) 成功）。下游 Lab `0.6.0` 已正式发布并运行注册表 Science 0.6.0；Lab 在线 Demo 已部署到 GitHub Pages：<https://pu-007.github.io/gaborsight-lab/>（页脚与 `version.json` 显示实际部署提交和 Science ZIP 摘要；静态站点，不与 Lab 0.6.0 源码包逐字节相同）。三仓 About/Website/Topics 已更新并回读，跨仓发布/Pages/清理详见 [GS-017](../../tasks/active/GS-017.md)；证据边界不变。P4 及更早条目保留历史记录，与本节不一致处以本节为准。

**P4 Science 0.6.0 正式发布更新（2026-12-30，历史记录，已被 P5 更新取代）。** Science `0.6.0` 已由授权从发布源提交 `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（同提交 CI [52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) 成功）正式发布到 [Mooncakes](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0)（发布时间 `2026-12-30T03:27:32Z`，362 文件、961,355 字节、SHA-256 `3d93a390…64ffc`，MIT、未弃用、`latest_version=0.6.0`）。check 后 dry-run 返回 HTTP 202，publish 返回 HTTP 200，独立只读 `verify 0.6.0` 在全新 Moon home 通过；`moon view`、registry 缓存 ZIP 与文档页核对一致；全新 API 冒烟消费者实际运行 `contrast_sensitivity(0.5)=2` 及 geometry/frame/staircase/observer/fit 断言；两个项目自带消费者切到注册表 `0.6.0` 后分别为 7/7 与 6/6，PGM/CSV 逐字节与样例一致（`summary.json` 仅版本字段和路径归一差异）。发布后文档/消费者提交 `14b5a68`（CI [52672502642](https://github.com/pu-007/gaborsight-science/actions/runs/52672502642) 成功）记录 0.6.0 发布证据。Lab `0.6.0` 候选 `12fa035` 已依赖注册表 Science `0.6.0` 并接入对比敏感度，Lab 尚未发布。详见 [GS-016](../../tasks/active/GS-016.md)；P3 及更早条目保留历史记录，与本节不一致处以本节为准。

**P2 集成更新（2026-12-29，历史记录）。** Science `main` 由 8 个 P2 分支中的三个 Science 分支（benchmark/内存、双语文档/教程、独立消费者示例）加集成修复更新到 `8f8d24c37073edb30a62f2be5a947d1752fa401d`（先 `6206eea`，再修复消费者 CI 步骤为 `8f8d24c`）。当前 0.6.0 候选：WSL RC3 四端各 139/139，22 个证明目标，`validation/benchmark_test.py` 23 项正负例，17 场景性能/内存（进程工作集、JS 堆/分配、理论载荷分开），NumPy 文件级 11 场景审计（native/wasm 含负例）与 3 场景公式对照（非 PsychoPy/Psychtoolbox），两个项目自带消费者模块（非第三方采用）；`moonx scripts/docs.mbtx` 0 错误（80 文件/1633 链接/57 图/138 锚点/84 表/232 代码块/27 翻译对）。CI 新增四端首帧、frame audit、文档校验与 0.6.0 候选源码消费者测试，并新增手动 `heavy.yml`。同提交 CI [52577638069](https://github.com/pu-007/gaborsight-science/actions/runs/52577638069) 成功。Windows native 本轮未重跑，保留此前 MSVC 137/137 记录；0.6.0 仍未发布，未执行 release check/dry-run/publish，Lab 主线仍依赖注册表 0.5.0。以下较早条目保留历史记录，与本节不一致处以本节为准。

## 阶段三九项标准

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
