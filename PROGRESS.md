# 进度 · 2026-12-23

[任务和待办](tasks/README.md) · [阶段验收](GOALS.md#当前阶段验收) · [申报清单](docs/competition/checklist.md)

**12:29 北京时间。** 先收尾单图流程，再完善三个仓库的文档。只有 [Science](https://github.com/pu-007/gaborsight-science) 申报。Lab 提供实际使用证据，Workspace 记录如何复现。其余四种模式暂缓。

## 现在能运行什么

| 入口 | 已核实的结果 | 限制 |
| --- | --- | --- |
| [Science a7e2eb6](https://github.com/pu-007/gaborsight-science/actions/runs/51145236326) | 四个后端各 93 项测试通过。可生成单目标灰度图、在 4K 画布上输出局部窗口、[重放同一题](tasks/active/GS-013.md#何时提交一次应答)并检查有效作答只推进一次 | 尚无完整阈值估计或模拟观察者流程 |
| [Lab c02fb9a](https://github.com/pu-007/gaborsight-lab/actions/runs/51246424329) 默认入口 | 可交换两个时段的预览图，进入全屏校准，确认卡宽与视距 | 预览不计时、不收集作答 |
| [此前的源码联调](tasks/active/GS-012.md) | 固定 Science `1c4b910`，分版验证四题阶梯、重启后重试、两会话历史和 JSON/CSV 实际下载 | 不是发布包接入。四题结束时的 0.4 是对比度，不是阈值；未验实机光度和发光时序 |

## 新增单图演示

[Lab `c02fb9a` × Science `a7e2eb6`](tasks/active/GS-012.md#从练习到分频结果) 可从两个 Git 仓库重建。作者从练习走到正式作答，下载两次会话的 JSON 和 CSV 并复算。2 cpd 用尽四题，没有可用的阈值估计器；4 cpd 主动结束，没有有效作答。两组均不报告阈值。主线 CI 已通过，演示的工程和视觉复验另列。

## 最近的复验

- [历史与下载](tasks/active/GS-012.md#历史与导出复算)：Lab `d334fd3`，两档共 8 个文件、18 条尝试逐条一致。重启前 500 mm 的记录没有被重试时的 550 mm 覆盖。
- [会话导航与重启](tasks/active/GS-012.md#双会话与浏览器重启)：在 Lab `4707aca`，双向键鼠切换由 8 次均被拦截变为 8 次均到达目标。刷新与进程重启的中断原因按实际保存顺序区分。
- [应用反馈](docs/feedback/01-frame-area.md#独立重跑) **1/3**：4K 画布只需 2×2 个像素时，Science 已支持按局部窗口输出，Lab 同条件复测通过。Lab 自身的链接和焦点问题不计入库反馈。

## 下一步与阻塞

1. 导航与[键盘重试](tasks/active/GS-012.md#保存提示与键盘重试)已通过视觉操作，待工程复核。新演示须独立核对练习不计入正式结果、重启恢复、按频率复算和全无效记录。
2. 三仓首页分别介绍另两仓。[申报参考稿](docs/competition/proposal.md)按[原作与重写的差别](docs/competition/brief.md)说明已有结果和预期场景，正式稿由参赛者本人撰写。
3. [发布](docs/engineering/release.md)需另行确认。未核实 Mooncakes 正式安装及 Lab 下游接入。[联合验证基线](repositories.tsv)不随单仓更新自动前移。

[历次任务与复验](tasks/README.md) · [回归与反例](docs/verification/incidents.md) · [整理前的时间线](https://github.com/pu-007/gaborsight-workspace/blob/aa43814a7e17f9080a6ea681609addff5fdbef8f/PROGRESS.md)
