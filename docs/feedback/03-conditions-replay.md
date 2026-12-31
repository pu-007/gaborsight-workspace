# 03 · 多模式条件、切换、恢复与导出回放

[应用反馈](README.md) · [三图协议](../../tasks/history/GS-014.md#science-三图源码与读图) · [五模式完成条件](../project/training.md#五种模式的完成条件)

**2026-12-28 至 2026-12-29，发布包复测。** 本轮的验证问题来自三图两协议与五模式联合使用：同一页面上切换单图、三图两协议、无侧翼对照和清晰图像时，各条件是否各自保存、失败后是否能沿用原计划恢复、真实下载的 JSON/CSV 是否能按协议和条件重放，以及同数值的 σ 和 λ 是否按各自单位换算。表中不预设必然有缺陷；本轮按实际结果记录。

## 环境与版本

- 环境：WSL2 Arch Linux 无头 Chromium（Playwright 1.66.x）、Linux Python 3.14、MoonBit `0.1.20261207` / `moonc v1.0.0-rc2+ca74ebe6d`（Lab 发布检查），GitHub CI 用 MoonBit RC3 / Playwright 1.66.0。
- Science 前后：`0.1.0` 首发源码 `1c5ae7764b2d479d2c2916fbb76e544935b936f0` → `0.2.0` 源提交 `f2a2544f77ebb99cfb21debd5b038f1bfaa41a6a`（注册表摘要 `303d302d0f223dbb4fcb281a8a37b4fec3660b8e5371053ef3f9a33703cde689`）→ `0.3.0` 源提交 `af3f6548466c13a05e175d522f3a68bdeac87b43`（摘要 `b2720daf8f7039d9089de9b42853895a8cc9546b0e77491ce6d83daa5cf19596`）。0.2.0 的发布内容包含多目标局部布局与对比度配对；0.3.0 增加单图阶梯会话与阈值估计，不改变三图/清晰图像协议。
- Lab 前后：`0404b84`（依赖 Science 0.1.0 的恢复验收基线）→ `b53ca0753d02493b6e5fa8f0fd63778a1ec78308`（依赖升级到 Science 0.2.0，普通构建启用三图与清晰图像，来源戳与旧会话入口）→ `2d651a6cb8f7ec3ee373fc2278a9259f64e94546`（依赖 Science 0.3.0 并发布 Lab 0.3.0，注册表摘要 `bed9a648…`）。
- 发布记录：[Science 0.2.0](../engineering/release.md#science-020-发布--2026-12-29) · [Science 0.3.0](../engineering/release.md#science-030-发布--2026-12-29) · [Lab 0.3.0](../engineering/release.md#lab-030-发布--2026-12-29)。

## 场景与观察

### 三图多目标布局与两个协议

- 固定输入：6 cpd、沿排列轴 σ = 0.2°、两翼名义对比度 0.2、支持半径 ±0.75°、水平布局，中心分别在第一或第二时段出现。Science `frame.generate_local_layout`/`PlacedTarget` 与 `Spacing::degrees` 生成实际角度和向外取整的缓冲像素矩形；Lab 在共享背景上叠加并记录每次尝试的 `layout_json`、`condition_json` 与 `plan_json`。
- 预期：交换中心时段时两翼布局与调制保持不变；3σ 与 3λ 使用同一数值 3 但换算为不同角度（0.6° 与 0.5°，双翼跨度 1.2° 与 1.0°）；局部帧不越界，越界或采样不足显式拒绝。
- 观察：`tests/triplet-browser.mbtx` 与 `tests/recompute-triplet.mbtx` 检查两档的真实帧字节、局部矩形坐标、中心/侧翼布局、两条间距单位与槽位隔离；`cmd/web/triplet_training_wbtest.mbt` 的同一数值检查通过（`unit=sigma` → 0.6°，`unit=lambda` → 0.5°）。未发现 Science 单位或布局输出偏差；本轮的库侧接口由已发布的 Science 0.2.0 提供。

### 五模式切换、失败恢复与重复提交

- 操作：`tests/clear_demo.py --combined` 在同一持久浏览器配置内依次操作单图、三图固定间距测对比度、三图固定对比度调间距、无侧翼对照和清晰图像；两类宽屏（1440×900 DPR 1、1920×1080 DPR 2）与 390×844 DPR 1 窄屏入口分别验证。
- 预期与观察：每个模式与协议使用独立存储键；练习不写正式记录；槽 a 首次尝试退出全屏后记为 `FullscreenExit`，重新校准 550 mm 后沿用原计划、原阶梯和随机状态，再次作答只推进一次；槽 b 覆盖窗口失焦（单图与三图间距）、应答超时（三图对比度与清晰图像）、页面重启（无侧翼对照）、保存失败后键盘重试、刷新保留 `FocusLost`、全无效应答后主动停止以及切换协议后新会话为空；切换和返回不写回、不重复计分。全部断言通过。
- 预期与观察：失焦、退出全屏、超时和重启在 JSON 中保留 `invalid_reason`，重试使用新的尝试号与校准 epoch，`staircase`/计划来源保持；`tests/recompute_clear_demo.py --combined` 对两档各 5 模式 × 2 槽逐条重放尝试、校准、计划、条件布局、停止原因与全部 CSV 列，`tests/recompute-triplet.mbtx` 重放三图两槽记录，`cmd/web/science_history_wbtest.mbt` 与 `tests/legacy_registry.mbtx` 检查 0.1.0/0.2.0/0.3.0 键隔离及旧会话只读入口。全部通过。

### 导出与回放

- 预期：JSON 结果包含协议 ID、`threshold_unit`（对比度为 `michelson_ratio`、间距为 `lambda`）、`staircase_variable`/参考或条件字段；CSV 每行包含协议、单位、间距输入与角度、布局 JSON、计划 JSON、时序 JSON 及校准/来源字段，且与 JSON 内容一致。
- 观察：上述独立 Python/MoonBit 复算逐字段通过；旧 0.1.0/0.2.0 记录仍从原键以只读方式打开，导出保留原 `result` 与尝试，不被新协议或新阶梯规则静默覆盖。尚无新的三图/清晰图像阈值估计器，相关结果继续报告 `estimator_unavailable`（无有效作答时为 `no_valid_attempts`）。

## 修改与设计决定

- Science 0.2.0 将 Lab 需要的多目标局部布局、角度换算与 `ContrastPair` 纳入可发布注册表包；0.3.0 在其上增加单图阶梯会话。Lab `b53ca07` 直接改用注册表 API，并记录实际依赖版本、解析方式和 ZIP 摘要；Lab 0.3.0 保持协议、存储键与旧记录兼容。
- Lab 继续把三图/清晰图像的四题线性演示阶梯与单图 0.3.0 阶梯会话分开，避免在未定义估计方法前把旧演示结果解释为阈值。

## 回归与边界

- Windows 原生 RC3（Lab `005bb76` / `77917bc` 工作树）：`moon fmt --check`、`moon check --deny-warn`、`moon build --target js`、`moon test cmd/web --target js --deny-warn` 42/42。
- WSL Arch Linux RC2：`tests/legacy_registry.mbtx`、`tests/clear_demo.py --combined`、`tests/recompute_clear_demo.py --combined`、`tests/triplet-browser.mbtx`、`tests/recompute-triplet.mbtx`、单图 0.3.0 演示与 `tests/recompute_single_session.py`、旧 0.1.0 升级与复算均通过；Lab CI [52432718927](https://github.com/pu-007/gaborsight-lab/actions/runs/52432718927) 与发布提交 CI [52434373588](https://github.com/pu-007/gaborsight-lab/actions/runs/52434373588) 成功。
- 独立复核：Science 0.2.0 候选与 Lab 恢复/0.3.0 修复均有独立只读复核记录（见 [GS-014 记录](../../tasks/history/GS-014.md#独立复核恢复验收与-science-020-候选--12-月-28-日) 与[Lab 0.3.0 接入验证](../../tasks/history/GS-014.md#lab-030-接入验证与反馈-02-闭环)），本轮未发现阻断。
- 残余风险：本轮只验证合成数据与 Linux 无头 Chromium；实机亮度、发光时序、物理换屏/系统切窗、读屏、跨标签并发和真实人体作答未验证；当时尚缺移图与拥挤、三图与清晰图像的完整测量和跨条件汇总。后续实现与回归见 [0.4.0 协议](../../tasks/history/GS-014.md#science-040-协议包与-lab-接入)和 [0.6.0 发布说明](../releases/github/lab-v0.6.0.md)。

## 结论

第三轮反馈的验证问题在发布包接入后通过：三图两协议条件与单位、五模式切换/恢复/重复提交、JSON/CSV 导出与独立回放均有一致证据，旧记录兼容；计数更新为 3/3。
