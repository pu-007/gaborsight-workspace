# 任务索引

[进度](../PROGRESS.md) · [当前目标](../GOALS.md) · [任务模板](TEMPLATE.md) · [工作树与交接](../docs/agents/workflow.md)

## 当前队列

### 12 月 31 日 · Workspace 读者入口与路线

WSL 文档作者在独立目录 `vision-docs-workspace/`（分支 `pu-007/vision-docs-workspace`）从 `9f546b7264c67c7bc705a03c0982d64f9dcec7e5` 接手。先用 `scripts/status.sh` 和远端 `main` 核对三仓。此树仅检出父仓，Science 与 Lab 远端均匹配[联验清单](../repositories.tsv)。

整理首页、目标、进度、本文及 `docs/` 下的现行说明、演进与展示入口。用单图下载样例解释阈值，标清十二月快照和双仓 0.6.1 的证据范围。新增[路线图](../ROADMAP.md)与[实施计划](../docs/engineering/implementation-plan.md)。

WSL Linux，MoonBit RC2。`git diff --check`、`moonx scripts/docs.mbtx` 与 remark 本地链接、标题和配图检查通过。逐项核对历史提交链接与 PsychoPy、jsPsych 官方说明，保留原有标题、配图和示例代码块。软件结果沿用各自的复验记录。候选交由 gs-lead 独立复核。

**RC3 复跑。** 从候选 `adb103779ddea6fde5201a77fd02257f1d42444e` 续查。先在空环境复现缺少 `MOON_WORK=off` 和私有 `TMPDIR` 的失败，再补齐[单图复算](../docs/engineering/build.md#单图下载复算)和[十分钟备用步骤](../docs/competition/ten-minute-demo.md)。独立目录中按固定提交构建，WSL Linux 隔离无头 Chromium 通过 0.6.1 两档合成会话重放与 0.6.0 备份回归。Science 帧、拟合和十二月演示的两种证明模型均通过。复查 GitHub 跳转、图例与阈值。PsychoPy 对照只核对一手文档与条件，实验待做。

**上线回查。** 在同一 Workspace 树从 `a63ec32684d909083e324861b698f43f4afafc63` 续查，先核对正式站点与 Pages 提交。由 Lab 首页进入复现页，逐组下载 JSON，与独立复核留存的 Native 输出比对。同步首页、路线图、目标、进度和实施计划中的[演示状态](../PROGRESS.md#跨后端复现页上线--12-月-31-日)。

## 历史任务

日期和结论按当时提交理解。查找旧版的失败输入、复跑命令和独立复核结果时，按下表进入原记录。正式包另见[发布手册](../docs/engineering/release.md)。

| 2026 年 12 月 | 记录 |
| --- | --- |
| 31 日 · 0.6.1 | [GS-022 清洁修复、独立安装与三仓联验](history/GS-022.md) · [双仓正式发布](../docs/releases/README.md#061-清洁修复) |
| 31 日 · 月赛公开快照 | [GS-021 三仓联验、两仓九项自查与 CI 收尾](history/GS-021.md) · [固定提交及复跑](history/GS-021.md#lab-最终提交的最小复验) |
| 30 日 · 视觉与画廊 | [GS-018 P6 首页与画廊](history/GS-018.md) · [GS-019 P6.1 焦点与窄屏](history/GS-019.md) · [GS-020 P6.2 图源、语言统计和本地集成](history/GS-020.md) |
| 30 日 · 0.6.0 | [GS-015 干净环境、并发与打包](history/GS-015.md) · [GS-016 Science 发布与 Lab 接包](history/GS-016.md) · [GS-017 Lab 发布、Pages 与清理](history/GS-017.md) · [标签与 Release](../docs/releases/github/README.md) |
| 28–29 日 · 五模式 | [GS-014 单图接包与三模式焦点阻断](history/GS-014.md) · [完整协议](history/GS-014.md#2026-12-29-完整实验模式与验收矩阵windows-365-续作) · [配置、历史、备份与跨标签回归](history/GS-014.md#p2-集成与联合验收) |
| 单图与重放 | [GS-012 练习、正式作答](history/GS-012.md#从练习到分频结果) · [重启](history/GS-012.md#双会话与浏览器重启) · [下载复算](history/GS-012.md#历史与导出复算) · [保存重试](history/GS-012.md#保存提示与键盘重试) · [GS-013 两时段计划](history/GS-013.md) |
| 图版与首帧复核 | [GS-008 英文首页和科学图版](history/GS-008.md) · [GS-009 校准与首帧](history/GS-009.md) · [GS-010 索引证明超时](history/GS-010.md) · [GS-011 控制台与画面](history/GS-011.md) |
| 刺激生成 | [GS-004 四向 E 视标](history/GS-004.md) · [GS-005 Gabor 采样](history/GS-005.md) · [GS-006 量化与抖动](history/GS-006.md) · [GS-007 单帧灰度缓冲](history/GS-007.md) |
| 工程与显示 | [GS-000 工程基线](history/GS-000.md) · [GS-001 屏幕几何](history/GS-001.md) · [GS-002 全屏校准](history/GS-002.md) · [GS-003 光度](history/GS-003.md) · [18 日 G1 快照](G1-2026-12-18.md) |

GS-000 的独立审查已完成，维护者归档确认仍待记录。历次任务的原目录见[整理前的任务索引](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/tasks/README.md)。[清理规则](../docs/agents/maintenance.md#何时建议清理)
