# 任务入口

[项目进度](../PROGRESS.md) · [分期目标](../GOALS.md) · [任务模板](TEMPLATE.md) · [12 月 18 日阶段快照](G1-2026-12-18.md) · [工作树与交接](../docs/agents/workflow.md)

## 当前队列

[GS-021 十二月月赛公开证据复核](active/GS-021.md) 记录 12 月 31 日公开快照、两仓九项核查与安装勘误。两仓九项自查在表列范围内通过，Lab 主 CI 第 24–31 步均成功。Lab `02cbff0` 两档均拒绝隐藏焦点轮廓的负例，画廊 FIG.04 重建与原图一致。

## 12 月 28 日至 30 日阶段记录

[GS-014 多模式阶段](active/GS-014.md#三模式候选与-windows-迁移)记录 Lab 正式接包单图、三模式候选和视觉合入阻断。2026-12-29 的 [P2 集成与联合验收](active/GS-014.md#p2-集成与联合验收) 记录配置/历史/备份/质量分支合并、跨标签与自定义配置修复、三仓最终提交与验证边界。2026-12-30 的 [GS-015 P3 发布前最终验收](active/GS-015.md) 记录干净环境 Science/Lab 复验、并发归档修复、发布脚本与包检查、首页/图示、赛事展示材料和工作树清点。随后 [GS-016 P4 Science 0.6.0 正式发布与 Lab 依赖升级](active/GS-016.md) 记录 Science `0.6.0` 正式发布、独立 verify 与两个消费者接包、Lab 升级到 Science `0.6.0` 并接入对比敏感度、完整复验与未授权的 Lab 发布范围。P5 的 [GS-017 正式发布、GitHub Pages 在线体验、开源展示与工作树整理](active/GS-017.md) 记录 Lab `0.6.0` 正式发布与独立 verify、Pages 自动构建部署与公网 HTTPS 验证、三仓 About/Website/Topics/README 更新，以及已合并工作树/临时分支/可重建缓存的安全清理。2026-12-30 的 [GS-018 P6 产品视觉升级与 Orca 验收交接](active/GS-018.md) 记录五项并行任务（Lab 首页、UI 设计系统、视觉科学画廊、独立视觉审计；Workspace 公开导航与 P5 分支整合）的最终提交、合入提交、冲突处理、验证与限制，并新增[当前开发状态索引](../docs/agents/development-status.md)与 [P6 Orca 交接文档](../docs/agents/handoffs/P6-orca-review.md)供独立验收；P6 已完成集成、联合测试、推送与 Pages 部署，等待 Orca gs-lead 复核。2026-12-30 的 [GS-019 P6.1 主对话本地集成](active/GS-019.md) 记录 A–D 交回单核验与合入、主对话历史趋势窄屏/配置拒绝焦点/Workspace 文档修订、旧测试适配、D 门禁修前红线/修后绿与完整回归；Lab 本地 `main` `73aa49b` 与 Workspace 本轮提交未推送、Pages 未部署、工作树与私有证据未清理。2026-12-30 的 [GS-020 P6.2 月赛快照收尾主对话本地集成](active/GS-020.md) 记录 A–E 五线并行（Lab 首页/训练/画廊/门禁与 Science 图源治理）的核验与本地集成、两仓 README 与专用配图、Lab 语言分账与 `.gitattributes`、决策 0003 定位调整、赛事九项矩阵与同 SHA 证据；不推送、不部署、不发布。[接手提示词](../docs/moonbit365-handoff.md#windows-原生开发环境) · [阶段计划](../GOALS.md#后续规划)。

## 12 月 23 日历史入口

- [单图源码演示](active/GS-012.md#从练习到分频结果)与[会话切换及重启](active/GS-012.md#双会话与浏览器重启)、[历史导出](active/GS-012.md#历史与导出复算)、[保存重试](active/GS-012.md#保存提示与键盘重试)各有固定版本。
- [Science 英文首页](https://github.com/pu-007/gaborsight-science) · [Lab 首页](https://github.com/pu-007/gaborsight-lab) · [Workspace 首页](../README.md) · [两份申报讨论稿](../docs/competition/README.md) · [样本格式](../docs/competition/proposal.md)

## 实现与复验记录

- [GS-008 英文首页和科学图版](active/GS-008.md) 从源码与实包重现同一张图。
- [GS-009 校准与首帧](active/GS-009.md) 定位控制台错误，在隔离副本调用 Science。
- [GS-010 索引证明](active/GS-010.md) 排查机器整数模式下的五项超时。
- [GS-011 控制台和画面对照](active/GS-011.md) 独立核对原始事件、截图和首键操作。
- [GS-012 单图试次](active/GS-012.md) 检查两时段作答、中断重试和重复按键。
- [GS-013 两时段计划](active/GS-013.md) 检查重试是否沿用原题、下一题的随机状态是否一致。

## 已有工作

- [GS-000 工程基础](active/GS-000.md) 记录本轮验证与审查。由维护者验收后再归档。
- [GS-001 屏幕几何](active/GS-001.md) 负责显示模型及局部采样限制。
- [GS-002 桌面全屏校准](active/GS-002.md) 负责 Lab 设备输入和条件失效。
- [GS-003 光度](active/GS-003.md) 负责 Science 线性调制和 sRGB 编解码。
- [GS-004 四向 E 视标](active/GS-004.md) 负责独立参考掩码、旋转与视觉复核。
- [GS-005 Gabor 采样](active/GS-005.md) 负责角坐标采样和线性光对照。
- [GS-006 量化与抖动](active/GS-006.md) 负责 8 位 sRGB 码值与固定原点 4×4 Bayer 对照。
- [GS-007 单帧灰度缓冲](active/GS-007.md) 组合显示几何、单目标 Gabor 与量化，提供 `generate_stimulus` 示例。

常规开发依次为待认领、开发中、待复核、完成。验证后直接推送主线，按提交号复核。只有正式发布、改权限、删除历史或重大范围变更等需要本人决定的事项才标为“待本人确认”。阻塞时记录原因、可继续的部分和下次检查点。完成后保留最小复现、提交及结论。删除候选按[清理机制](../docs/agents/maintenance.md)处理。
