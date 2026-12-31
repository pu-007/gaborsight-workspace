# 进度 · 2026-12-31

[首页](README.md) · [任务索引](tasks/README.md) · [当前目标](GOALS.md) · [路线图](ROADMAP.md) · [发布与安装](docs/releases/README.md)

## 跨后端复现页上线 · 12 月 31 日

Lab 0.6.1 发布后，[Gabor 跨平台复现](https://pu-007.github.io/gaborsight-lab/repro/)随提交 `7bd555108aa2d87c48dfe6f19957be2a11a655a5` 上线，使用注册表 Science 0.6.1。[Pages 部署记录](https://github.com/pu-007/gaborsight-lab/actions/runs/52958319235)

北京时间 19:51，独立复核者在 WSL Linux 隔离无头 Chromium 中下载全部 12 个合成预设的 JSON。JavaScript、Wasm 和 Wasm GC 共 331,776 个灰度值均与独立运行的 Native 程序输出一致。页面上的 Native 参考在构建时生成。此次复核只覆盖该浏览器环境下的计算结果。

## 0.6.1 发布与联验 · 12 月 31 日

[Science 和 Lab 0.6.1](docs/releases/README.md#061-清洁修复) 均已发布。Science 的 364 个文件对应发布源 `248ecf9`，新模块中输入对比度阈值 `0.5`，首页示例输出对比敏感度 `2`。Lab 的 227 个文件对应 `6ef8536`，下载源码独立构建与 Git 检出的 `web.js` 一致。发包时的线上 [version.json](https://pu-007.github.io/gaborsight-lab/version.json) 与该提交构建的站点一致。

[联验清单](repositories.tsv) 采用 Science 发布后主线 `f28e559` 和 Lab `6ef8536`。Science 四端各 139/139，数学整数与机器整数分别通过 22、30 个证明目标。Lab 解析注册表 Science `0.6.1`，JS 115/115。本轮 Workspace 用 Linux 无头 Chromium 在 360 和 1200 两档宽度验证预览与校准，另做了站点冒烟检查。

发布执行者在下载包上复算两档单图，每档会话 a 有 7 次有效作答、1 次无效尝试。每档均拒绝 43 个会话反例和 216 个校准反例。兼容性复核覆盖 15 条合成旧记录的导入、重导出和回导。实机亮度、视距与发光时序待测。[证据出处](tasks/history/GS-022.md#lab-061-与三仓联验)

## 月赛公开快照复核 · 12 月 31 日

以下是当天较早的 `0.6.0` 快照。[Workspace `2bf2265`](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/docs/competition/evidence-navigation.md) 记录两仓九项自查，表列范围内均通过。[文档 CI](https://github.com/pu-007/gaborsight-workspace/actions/runs/52891414488) · [当日联验清单](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/repositories.tsv) · [GS-021 复跑步骤](tasks/history/GS-021.md#lab-最终提交的最小复验)

| 独立检出的源码 | WSL 联验与独立复核 |
| --- | --- |
| [Science `28e1445`](docs/competition/acceptance-matrix-science.md) | 四端各 139/139。默认数学整数与机器整数模型分别通过 22、30 个证明目标。[旧版超时](docs/moonbit/proof.md) |
| [Lab `02cbff0`](docs/competition/acceptance-matrix-lab.md) | JS 110/110。两档单图下载、复算和旧版兼容通过。`958fc06` 漏检隐藏轮廓，新版两档均拒绝五种负例。画廊六档通过，FIG.04 重建逐字节一致。 |

11:06（北京时间）核对 Science CI、Lab 主 CI、quality 与 Pages，均在对应提交上成功。Lab 主 CI 第 24–31 步全部通过。公网 `version.json` 与 Lab `02cbff0` 的本地构建一致。Lab 和 Pages 使用注册表 Science `0.6.0`。[工作流记录](tasks/history/GS-021.md#12-月-31-日--工作流收尾)

负责人于 12 月 24 日确认十二月申报已完成，12 月 28 日亲自确认 GaborSight 项目初审通过，并授权启动多模式训练阶段。两项的通知细节、赛事终验和奖励状态待确认。[申报与验收清单](docs/competition/checklist.md)。

## 历史复验

[任务时间线](tasks/README.md#历史任务) · [三轮应用反馈](docs/feedback/README.md) · [问题簿](docs/verification/incidents.md) · [整理前的逐轮进度](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/PROGRESS.md)

### Windows 原生 MSVC 验证 · 12 月 29 日

Science 在 Visual Studio Build Tools 2026、MSVC `14.52.37025` x64、Windows SDK `10.0.26100.0` 下通过原生 137/137 与 Python 复核。四端六场景探针均为 217/203。Windows `moon prove` 在 harness 创建目录时失败，0 目标。WSL RC3 复跑通过 22 项。[环境、各场景数据与 CI](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/PROGRESS.md#windows-原生-msvc-验证--12-月-29-日) · [证明范围](docs/moonbit/proof.md)

### 12 月 23 日验证记录

15:46 完成[单图源码演示](tasks/history/GS-012.md#从练习到分频结果)、三仓文档与原 Science 单项目稿复核。15:57 联验 Science `1c5ae77` 四端各 93 项、证明 22 项，Lab `3c6e4a7` JS 25 项。16:28 两仓首发 `0.1.0`。17:10 核对后补的固定发布脚本与同提交 CI。[原始核查](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/PROGRESS.md#12-月-23-日验证记录) · [首发与下载复验](docs/engineering/release.md#首次发布)
