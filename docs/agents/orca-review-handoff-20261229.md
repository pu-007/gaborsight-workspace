# GaborSight 0.5.0 交接记录 · 供 WSL Orca 审核

[文档地图](../README.md) · [当前进度](../../PROGRESS.md) · [阶段目标](../../GOALS.md) · [发布记录](../engineering/release.md) · [任务 GS-014](../../tasks/active/GS-014.md)

本文件给回到 WSL Orca 的原 `orca-bot` 使用，说明 2026-12-29 本轮完成的工作、开发方式、提交与文件位置，以及建议的独立审核入口。所有改动已提交并推送到各仓 `main`，工作树干净；未创建 Git 标签、GitHub Release，也未部署站点。本文件本身在 0.5.0 记录提交之后加入 Workspace `main`，审核时以 `git rev-parse HEAD` 为准。

## 1. 结论

本轮补齐并发布了 Science `0.5.0` 与 Lab `0.5.0`，同时在 Workspace 记录了证据与状态：

- **Science 0.5.0**：新增线性阶梯步长域 `StepDomain::Linear`、确定性的 `observer`（Weibull 曲线/显式种子观察者/会话模拟）与 `fit`（Weibull 网格 + 模式搜索拟合）包，附示例、独立 Python 参考、双语文档、CI 与发布检查。四端各 134/134 测试通过，22 个证明目标通过。
- **Lab 0.5.0**：升级到 Science 0.5.0；单图改用 `Geometric` 会话配置并兼容旧 `step_domain` 缺省记录；移图、拥挤中心存在性接入 `Linear` 阶梯会话和阈值估计；新增独立的拥挤开口方向识别 4AFC 协议（独立存储键、作答、结果和 CSV/JSON 字段）；保留 0.4.0 及更早会话只读入口；修复 `#enter` 与首条历史摘要的焦点轮廓裁切；新增证据清单脚本自动登记全部截图（含 `00-entry`、`07-history`、`08-all-invalid`）。
- **Workspace**：更新发布记录、阶段目标、进度、训练文档、任务 GS-014 与 `repositories.tsv`，文档本地链接检查通过。

两仓均已发布到 Mooncakes，版本均为 `0.5.0`。本轮未创建 Git 标签、GitHub Release，也未部署站点。

## 2. 位置与提交

### 2.1 当前开发树（Windows 工作区）

工作区根目录：`C:\Users\zion\gabor-sight-workspace`，对应 WSL 路径 `/mnt/c/Users/zion/gabor-sight-workspace`。

| 对象 | 工作目录 | 分支/HEAD | 状态 |
|---|---|---|---|
| Workspace | `C:\Users\zion\gabor-sight-workspace` | 0.5.0 记录提交 `7e49c76ed2f287b2377007708f368077d9c5acf3`，其后加入本交接文档 | 干净，已推送 |
| Science 开发工作树 | `C:\Users\zion\gabor-sight-workspace\.worktrees\science-estimate` | 分支 `work/science-estimate`，HEAD `c7e95499fd524537a6989d154699decd8213ceed` | 干净，已推送到远端 `main` |
| Lab 开发工作树 | `C:\Users\zion\gabor-sight-workspace\.worktrees\lab-modes` | 分支 `work/lab-modes`，HEAD `6a0af3a53544777565f03f71097143f8ec5e6a0e` | 干净，已推送到远端 `main` |

注意：工作区根目录里的顶层克隆 `gaborsight-science/`（旧 `f2a2544`）和 `gaborsight-lab/`（旧 `ef2a7aa`）仍是早期基线，不是本轮提交所在工作树。审核请使用上面的 `.worktrees/...` 或从远端重新克隆/检出。

### 2.2 远端提交与 CI

| 仓库 | 提交与角色 | 同提交 CI |
|---|---|---|
| Science | 发布源 `542278472aa2fcfddd4bd92305ab70de95037bfb`；证据提交 `c7e95499fd524537a6989d154699decd8213ceed`（当前 `main`） | 源 [52461557658](https://github.com/pu-007/gaborsight-science/actions/runs/52461557658) · 证据 [52462182595](https://github.com/pu-007/gaborsight-science/actions/runs/52462182595) 均成功 |
| Lab | 发布源兼当前 `main`：`6a0af3a53544777565f03f71097143f8ec5e6a0e` | [52466398444](https://github.com/pu-007/gaborsight-lab/actions/runs/52466398444) 成功 |
| Workspace | 当前 `main`：`7e49c76ed2f287b2377007708f368077d9c5acf3` | [52468767259](https://github.com/pu-007/gaborsight-workspace/actions/runs/52468767259) 成功 |

发布后的注册表摘要：

| 模块 | 文件数 | SHA-256 | 注册表 `created_at` |
|---|---:|---|---|
| `pu-007/gaborsight-science@0.5.0` | 205 | `44739b47b25f5a021ca83d9e1c8a21d313e17820ea76297964e2ee13eadfa869` | `2026-12-29T06:09:23.292605+00:00` |
| `pu-007/gaborsight-lab@0.5.0` | 100 | `657243c76165f92fb1f21b21c4ead87f80ad3ee724302d1a7ba25f6514f1646c` | `2026-12-29T06:54:37.589483+00:00` |

Lab 发布包依赖 `pu-007/gaborsight-science@0.5.0` 与 `moonbit-community/rabbita@0.18.0`；发布后临时消费者独立构建 `web.js` 为 2,077,385 字节。

### 2.3 WSL 旧目录（只读参考）

- `/home/pu/Source/gabor-sight-workspace` 是旧 WSL 工作区，当前 main 停在旧提交（Workspace `669ca4b`、Science `0b99240`、Lab `21268a5`，分别落后于远端 main），未包含本轮 0.5.0 提交；请在审核副本中 `git fetch origin main` 或重新克隆，不要直接把旧树当审核基线。
- `/home/pu/orca/workspaces/gabor-sight-workspace` 等目录保存旧 Orca 交接/阶段目录（例如 `moonbit365-handoff`、`phase-multimode`），不是当前 Git 工作树。
- 原始 Make/Orca 环境留在 `/home/pu/orca`；本轮没有改动这些旧目录，也没有改写 Archive 仓。

### 2.4 临时脚本与证据位置

本轮 Windows/WSL 临时脚本位于会话 scratch 目录：

Windows：`C:\Users\zion\gabor-sight-workspace\.openseek\sessions\desktop-20261228-135440-558-435246975\scratch`  
WSL：`/mnt/c/Users/zion/gabor-sight-workspace/.openseek/sessions/desktop-20261228-135440-558-435246975/scratch`

复用脚本（均在 WSL 中通过 `wsl.exe -d ArchLinux -- bash <script>` 运行）：

- Science 检查：`science_check_050.sh`
- Science 发布前检查/预检/发布：`science_release_check_050.sh`、`science_release_dry_run_050.sh`、`science_release_publish_050.sh`
- Lab 全量回归：`lab_modes_full_test_050.sh`；后续仅重跑组合/清晰图像：`lab_tail_test_050.sh`
- Lab 发布前检查/预检/发布：`lab_release_check_050.sh`、`lab_release_dry_run_050.sh`、`lab_release_publish_050.sh`
- 对应日志：同目录 `*.log`、`science_release_*.log`、`lab_release_*.log`

WSL 临时目录（`/var/tmp` 可能随时被清理，仅作当前现场参考）：

- `/var/tmp/moon-rc3-home`：隔离 RC3 MoonBit 工具链 home（含 `.moon/bin` 与 `.moon/lib/core`）
- `/var/tmp/science-release-050`、`/var/tmp/lab-release-050`：与发布提交一致的干净克隆
- `/var/tmp/lab-modes-src-050`：Lab 测试副本；`/var/tmp/lab-modes-out-050`：单图、移图/拥挤/方向、三图、组合、清晰图像等浏览器证据及所有 `case.json`/`summary.json`
- `/var/tmp/lab-accept-fixtures`：旧 0.1.0/0.4 等升级/组合测试夹具
- `/var/tmp/gs-tmp-20261228`：WSL 临时文件目录
- `/var/tmp/lab-release-050-stamp.json`、`/var/tmp/science-release-050-stamp.json` 等 stamp 文件

## 3. 本轮做了什么

### 3.1 Science 0.5.0

提交 `5422784`（代码/文档/CI/发布脚本）与证据提交 `c7e9549`。

- `staircase`：
  - `StepDomain` 改为 `Geometric(decrease_ratio~, increase_ratio~)` / `Linear(decrease_step~, increase_step~)`；`SessionConfig` 只保留水平、域与计数；`Session::respond` 按域乘法或加减并夹取，`StaircaseError` 增加 `InvalidDecreaseStep`/`InvalidIncreaseStep`。
  - `examples/staircase_session` 和 `validation/staircase_session.py` 改为显式几何域配置。
- 新包 `observer`：
  - Weibull 曲线 `p(x) = gamma + (1 - gamma - delta) * (1 - exp(-(x / threshold)^slope))`，支持 `probability` 与 `level_for_accuracy` 反解。
  - `Observer` 使用显式种子 `1..=2147483646`，每步用 `(48271 * state) mod 2147483647` 推进，不读取时钟或宿主随机数。
  - `simulate_session` 将 `staircase.Session` 跑到停止并保留逐试次水平、概率、uniform、转移与状态链；`algorithm_version = "observer-weibull-minstd-v1"`。
- 新包 `fit`：
  - 固定猜测/失误率，对阈值与斜率做 33×17 的 log10 网格粗搜，再用 8 邻域模式搜索（步长减半，≤1e-10 或 256 轮）；似然因子夹到 `[1e-15, 1-1e-15]`；`algorithm_version = "weibull-fit-grid-v1"`。
- 新示例 `examples/psychometric` 与独立 `validation/psychometric.py`：覆盖曲线/反解、线性阶梯模拟、192 条观测拟合，以及 4 组配置 × 200 种子的确定性集合统计（目标点、均值/偏差、样本标准差、平均 log10_sd、边界命中率、有效试次数、两类停止计数）。
- 新包 README：`observer/README.md`、`fit/README.md`；更新中英文 API 参考、方法、用户指南、验证矩阵、示例、README、quickstart、维护记录、CI 和 `scripts/release.mbtx`（校验两个新示例及 ZIP 必含文件）。
- 验证结果：WSL RC3 `moon test --deny-warn --target all` 四端各 134/134；`moonx validation/prove.mbtx` 22 个目标（frame 18、staircase 2、two_interval 2）；`staircase_session` 与 `psychometric` 在 native/js/wasm/wasm-gc 均通过独立 Python 复算；发布检查候选 ZIP 205 条目、551,222 字节。

### 3.2 Lab 0.5.0

提交 `6a0af3a`（当前 `main`）。

- 依赖：`moon.mod` 升至 `0.5.0` 并依赖 `pu-007/gaborsight-science@0.5.0`；`science_build.mbt` 新增 `science_050_build`，`science_stamp.mbt` 与 `scripts/science-stamp.mbtx` 指向 0.5.0 摘要。
- 会话配置兼容：
  - `SessionConfigRecord` 增加可选 `step_domain`、`decrease_step`、`increase_step`；旧记录缺少 `step_domain` 时按 `geometric` 归一化等价比较。
  - 单图配置改为显式 `geometric`（0.4 起始、0.1–0.9、0.5/2.0、反转目标 2、有效上限 12、丢弃 0、至少使用 2）。
  - 移图/拥挤/方向使用 `linear`（步长 0.1/0.1）；移图 1.0° 起、0.2–1.5°；拥挤/方向 Michelson 0.5 起、0.1–0.9；反转目标 2、有效上限 12。
- 阈值估计：
  - `single_session.mbt` 抽出 `config_domain_name`、`session_config_same`、`session_advance_with`、`new_session_record`、`trial_session_config`；
  - 移图、拥挤中心存在性各自新增 `*_session_initial`/`*_session_advance`，会话停止时不再生成下一计划；
  - JSON/CSV 输出 `staircase_config`、`estimate_reason`、`threshold`、`threshold_reason`、`log10_sd`、`reversal_count`、`used_reversal_count`、`bound_hit_count`、`staircase_stop_reason`、`staircase_algorithm_version`，`threshold_unit` 为移图 `deg`、拥挤/方向 `michelson_ratio`。
- 新协议 `crowding_opening_direction_4afc_v1`：
  - 新增 `TrainingMode::CrowdingDirection`，独立键 `gabor-sight:crowding-direction:v1:<slot>:registry:<SHA>`；
  - 单时段 5×5 Tumbling E 同向开口，答案用 `ValidOpening(CrowdingOpening)` 与 `selected_opening`；方向键 ←↓→↑ 分别对应左/下/右/上，数字键 1/2/3/4 对应右/下/左/上；
  - 计划带 `crowding_direction: true`、`gap_ms=0`，无第二时段字段；
  - JSON 结果含 `opening_key_mapping`、`response_definition`，CSV 追加 `response_opening`、`opening_key_mapping` 与全部会话估计列；
  - 首页新增「进入拥挤方向识别」，提示与结果文案独立，历史显示正确开口/作答开口；练习、正式、超时、重载恢复均测试。
- 旧记录与校验：
  - 新增「查看 0.4.0 旧会话」只读入口（单图/三图/清晰图像/移图/拥挤）；0.4.0 移图/拥挤按旧四题无会话固定逻辑重放校验，0.5.0 移图/拥挤/方向按线性会话校验；
  - `plan_session_config`/`plan_supports_session` 区分单图与 0.5.0 移图/拥挤/方向；
  - `training_checkpoint.mbt`、`persistence.mbt` 泛化会话期望、尝试字段、`ValidOpening` 与旧 build 分支。
- 视觉小项与证据登记：
  - `lab.css`：为 `button, input, summary, #session-result` 增加 `scroll-margin-block: 1rem`，新增 `#session-result:focus` 轮廓；
  - `cmd/web/display.mbt`：`focus_control` 聚焦后调用 `scrollIntoView({block:'nearest', inline:'nearest'})`；
  - `tests/clear_demo.py` 新增 `visible_focus_outline` 检查，并在停止退出全屏后断言 `#enter` 与首条历史摘要轮廓完整；`tests/single-demo.mbtx` 断言自然完成后 `#enter` 轮廓完整；
  - 新增 `tests/evidence_manifest.py`：扫描实际 PNG，写入每例 `case.json`（含 `screenshots`/`files`）及根 `summary.json`；本次清单登记单图 27、移图/拥挤/方向 18、组合 80、清晰 38、三图 29 张截图（覆盖 `00-entry`、`07-history`、`08-all-invalid`）。
- 测试与复算更新：
  - `moving_crowding_wbtest.mbt` 增加 0.5.0 会话、阈值、旧 0.4.0 路径、方向协议独立键/键位/篡改拒绝测试（JS 测试总数 49/49）；
  - `tests/recompute_modes_demo.py` 重写为按线性阶梯会话独立重放移图/拥挤/方向，校验全部 CSV 列、JSON 结果、12 类篡改拒绝；
  - `tests/recompute_single_session.py` 与 `tests/recompute_clear_demo.py` 补 `step_domain: geometric`；
  - `tests/modes-browser.mbtx` 扩展为移图/拥挤/方向各 7 次有效作答（`[对,对,对,错,对,对,对]`）到 `reversal_target`，含槽 b 失焦/超时/重载；
  - `.github/workflows/ci.yml` 加入证据清单生成步骤；更新 `README.md`、`docs/application.md`、`docs/testing.md`、`docs/training.md`、`docs/clear-image.md`、`docs/release.md`、`docs/three-target.md`。
- 验证：Windows RC3 `moon fmt --check`、`moon check --deny-warn`、`moon test cmd/web --target js --deny-warn` 49/49；WSL RC3 完整回归通过（单图、移图/拥挤/方向、旧 0.1/0.2/0.3/0.4 升级与只读、三图、五模式组合、清晰图像及全部复算；`recompute_modes_demo.py --mutations` 两档各拒绝 12 类）。发布检查 100 文件、589,275 字节，预检 HTTP 202，正式 HTTP 200，临时消费者安装与独立构建通过。

### 3.3 Workspace

提交 `7e49c76`：

- 更新 `GOALS.md`（增加两个 0.5.0 发布条目，标记焦点裁切/截图登记小项完成，更新后续规划与未验证项）。
- 更新 `PROGRESS.md`（增加 Science 0.5.0 与 Lab 0.5.0 记录）。
- 更新 `docs/engineering/release.md`（版本表加入 0.5.0，新增 Science 0.5.0 与 Lab 0.5.0 发布章节）。
- 更新 `docs/project/training.md`（Science 0.5.0、线性阈值估计、方向识别协议）。
- 更新 `tasks/active/GS-014.md`（新增 `### Science 0.5.0 与 Lab 0.5.0` 详细记录）。
- 更新 `repositories.tsv`（Science `c7e9549…`、Lab `6a0af3a…`、Archive 不变）。
- `moonx scripts/docs.mbtx`：73 篇 Markdown、626 条本地链接、0 缺失。

## 4. 现在怎么开发（环境、命令与注意点）

### 4.1 工具链

- Windows 原生 MoonBit 为 RC3（`moon 0.1.20261218` / `moonc v1.0.0-rc3`），用于代码编辑后的 `moon fmt`、`moon check --deny-warn`、`moon test --target js --deny-warn` 等快速检查。
- WSL Arch Linux 默认 `/home/pu/.moon/bin` 是 RC2，**本轮 0.5.0 全后端检查、证明、发布检查和浏览器回归使用隔离 RC3**：
  - `HOME=/var/tmp/moon-rc3-home`（或按脚本设置 `HOME=/home/pu` 保留 `pu-007` 登录，同时 PATH 指向 RC3 bin）；
  - `PATH=/var/tmp/moon-rc3-home/.moon/bin:/home/pu/.local/bin:/usr/local/bin:/usr/sbin:/usr/bin:/bin`
  - `TMPDIR=/var/tmp/gs-tmp-20261228`，`NO_COLOR=1`。
- WSL 浏览器回归使用 `/usr/bin/python3`、`CHROMIUM_PATH=/home/pu/.cache/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell`，并隔离掉 `DISPLAY`/Wayland 等变量（见 scratch 脚本）。
- 若隔离 RC3 home 不存在，可参考 scratch 中此前 `moon_rc3_*` 脚本重新准备（复制 `/home/pu/.moon/lib/core` 并保证 `.moon/bin/moonx` 指向 `moon`）。

### 4.2 常见陷阱

- 新版本 Science 刚发布时 Windows 本地注册表索引可能尚未更新；本轮在 Lab 升级前执行过 `moon update`。
- Windows `moon check` 会把 Lab 的 `cmd/web/pkg.generated.mbti` 首行从 `// Generated using ...` 改为 `// Generated file, DON'T EDIT IT`；提交前必须 `git checkout -- cmd/web/pkg.generated.mbti`，不要提交该首行变化。
- Windows 原生没有 MSVC，不能跑 native 测试；需要在 WSL 跑 `--target all` / native。Windows 上只跑 `--target js` 或 `--target wasm-gc`。
- `moon`/`moonx` 在 Windows 访问 NUL 等设备可能被 mbtx 沙箱拒绝，需要用 `escalated` 或直接在 WSL 中运行；WSL 脚本和命令输出可能含非 UTF-8，scratch 脚本统一通过 `tr -cd '\11\12\15\40-\176'` 过滤日志。
- 一树一写入者；只改对应工作树/路径；不改 Archive、旧 WSL 源树和主工作树；只用合成数据。
- 文档修改后运行 `moonx scripts/docs.mbtx`（Workspace 根）检查本地链接。
- 发布前必须工作树干净；`release.mbtx check` 使用干净克隆/提交，`dry-run` 会上传候选做服务端预检（返回 HTTP 202），`publish` 需 `--confirm-publish`（返回 HTTP 200）；响应不明确时只回查不重发。

## 5. 建议的审核步骤（orca-bot）

先核对远端提交与 CI，不要从旧 `/home/pu/Source` 树推断 0.5.0 内容。

```sh
# WSL 审核副本（示例，使用新目录避免污染原树）
git clone https://github.com/pu-007/gaborsight-science.git /var/tmp/review-science-050
git -C /var/tmp/review-science-050 checkout c7e95499fd524537a6989d154699decd8213ceed
git clone https://github.com/pu-007/gaborsight-lab.git /var/tmp/review-lab-050
git -C /var/tmp/review-lab-050 checkout 6a0af3a53544777565f03f71097143f8ec5e6a0e
git clone https://github.com/pu-007/gaborsight-workspace.git /var/tmp/review-workspace-050
git -C /var/tmp/review-workspace-050 checkout 7e49c76ed2f287b2377007708f368077d9c5acf3
```

### Science

重点看：

- `staircase/session.mbt`、`staircase/session_test.mbt`（线性步长、校验、估计不变）；
- `observer/observer_spec.mbt`、`observer/observer_test.mbt`、`observer/README.md`；
- `fit/fit_spec.mbt`、`fit/fit_test.mbt`、`fit/README.md`；
- `examples/psychometric/main.mbt`、`validation/psychometric.py`；
- 双语文档 API/方法/验证/示例、`.github/workflows/ci.yml`、`scripts/release.mbtx`。

在 RC3 环境（可用 `HOME=/var/tmp/moon-rc3-home` 与 RC3 PATH）执行：

```sh
moon test --deny-warn --target all
moon test scripts/release.mbtx --deny-warn
moonx validation/prove.mbtx
moon run examples/staircase_session --target js | python3 validation/staircase_session.py
moon run examples/psychometric --target js | python3 validation/psychometric.py
```

也可在干净克隆中运行 `HOME=/var/tmp/moon-rc3-home PATH=/var/tmp/moon-rc3-home/.moon/bin:$PATH moonx scripts/release.mbtx check`（需 `.moon/lib/core`，可参考 `science_release_check_050.sh`）。

### Lab

重点看：

- `cmd/web/single_session.mbt`（`SessionConfigRecord` 可选字段、`session_config_same`、`session_advance_with`）；
- `cmd/web/moving_training.mbt`、`crowding_training.mbt`（线性会话、`crowding_direction_plan`/`staircase`、4AFC）；
- `cmd/web/persistence.mbt`、`training_checkpoint.mbt`（0.4 旧固定逻辑与 0.5 会话路径、`ValidOpening`、旧 0.4.0 只读路由）；
- `cmd/web/session_history.mbt`、`trial.mbt`、`trial_spec.mbt`、`trial_browser.mbt`、`main.mbt`、`triplet_view.mbt`；
- `cmd/web/moving_crowding_wbtest.mbt`、`tests/recompute_modes_demo.py`、`tests/modes-browser.mbtx`、`tests/recompute_single_session.py`、`tests/recompute_clear_demo.py`、`tests/clear_demo.py`、`tests/single-demo.mbtx`、`tests/evidence_manifest.py`；
- `lab.css`、`docs/testing.md`、`README.md`、`docs/application.md`、`docs/training.md`。

在 RC3 环境执行：

```sh
moon fmt --check
moon fmt --check tests/single-demo.mbtx tests/recompute-single-demo.mbtx \
  tests/triplet-browser.mbtx tests/recompute-triplet.mbtx tests/science-upgrade.mbtx \
  tests/legacy_registry.mbtx tests/modes-browser.mbtx scripts/science-stamp.mbtx
moon fmt --check scripts/release.mbtx
moon check --deny-warn --target js
moon test cmd/web --target js --deny-warn
```

完整浏览器回归可直接参考 scratch 的 `lab_modes_full_test_050.sh`（会从工作树 tar 到 `/var/tmp/lab-modes-src-050` 并生成 `/var/tmp/lab-modes-out-050`，包含 `stamp`、`preview`、`single`、`modes`、`upgrade`、`legacy_registry`、`triplet`、`combined`、`clear` 以及全部独立复算和 `evidence_manifest.py`）。当前 `/var/tmp/lab-modes-out-050` 仍保留本次运行的浏览器输出与 `summary.json`，可查看 `modes/summary.json`（18 张，含 `direction-*.png`、`crowding-*.png`、`moving-*.png`）。

### 发布状态回查

```sh
moon view pu-007/gaborsight-science@0.5.0 --json
moon view pu-007/gaborsight-lab@0.5.0 --json
```

核对 `checksum`、`license=MIT`、`yanked=false`、`created_at`、依赖（Lab 依赖 Science 0.5.0 与 Rabbita 0.18.0）和版本列表。不要重新上传相同版本；标签、GitHub Release、部署站点本轮均未创建。

## 6. 未验证项与审核边界

- 实机物理亮度、实际发光时序、实体屏幕/视距/换卡、读屏语义和跨标签并发仍未验证；测试只使用合成数据和无头 Chromium 软件时间。
- 视觉小项已用自动断言（`visible_focus_outline`、自然完成后 `#enter` 边界）和截图清单扫描修复，但本轮没有重新执行独立人工读图复核；如需独立视觉结论，请基于新的 `case.json`/`summary.json` 和实际 PNG 复核。
- `/var/tmp` 下的脚本、证据、RC3 home 与 stamp 文件是本机临时现场，不是版本库内容，可能被清理；可复现性以 Git 提交、scratch 脚本和仓内测试/复算脚本为准。
- 工作区顶层克隆 `gaborsight-science/`、`gaborsight-lab/` 与 `/home/pu/Source/gabor-sight-workspace` 仍停在旧提交；审核前请 fetch/checkout 远端 `main` 或使用上面的新克隆，不要把旧工作树的状态当作 0.5.0 结果。
