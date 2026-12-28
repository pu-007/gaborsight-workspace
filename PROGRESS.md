# 进度 · 2026-12-28

[任务和待办](tasks/README.md) · [阶段验收](GOALS.md#当前阶段验收) · [申报清单](docs/competition/checklist.md)

`gs-lead` 现为唯一常驻协调者，直接按任务分派 Orca worker。[分派规则](docs/agents/workflow.md) · [阶段交接](docs/agents/maintenance.md#12-月-28-日阶段交接)。

负责人于 12 月 24 日确认十二月申报已完成，12 月 28 日亲自确认 GaborSight 项目初审通过，并授权启动多模式训练阶段。两项的通知细节、赛事终验和奖励状态待确认。[申报与验收清单](docs/competition/checklist.md)。

## 多模式阶段进展

- Lab `dc345df` 的 Git 构建已接入 Mooncakes 上的 Science `0.1.0`。后续 `1a09fca` 修订校准重入的监听断言和首帧 Enter 焦点交接。两版主线 CI 均通过。修订版 27 项 JS 测试通过，独立复核覆盖两档宽屏的下载复算、288 个校准反例和 4K 局部帧。Mooncakes 上的 Lab 首发版仍提供预览。[接包复验与命令](tasks/active/GS-014.md#lab-接包与单图复验)。
- Science `db05214` 已在主线提供三图布局与刺激，主线 CI 与独立读图通过。布局 API 可用固定源码重建，已发 Science `0.1.0` 提供单图所需接口。Science 独立工程复核与 Lab 三图浏览器联调在途。[三图源码复验](tasks/active/GS-014.md#science-三图源码与读图)。
- 应用反馈仍为 1/3。第二轮已在正式接包后复现估计缺口，等待 Science 修订及 Lab 复测。第三轮从三图联调采集恢复与导出证据。[后续规划](GOALS.md#后续规划) · [反馈记录](docs/feedback/README.md)。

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
| [Science 三图示例](https://github.com/pu-007/gaborsight-science/blob/db05214ff70e81e715b5ec2ae1057fed5aa64835/docs/zh-CN/triplet.md) | 从固定源码生成两时段灰度帧，核对侧翼位置、中心的出现时段和 4K 局部输出 | Lab 的作答、恢复与导出仍待联调 |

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
3. [联合验证基线](repositories.tsv)保留首发联验提交。Lab 接包所验证的组合为 `1a09fca` × Science 已发 `0.1.0`，三图主线组合待联调。[固定版本与验证范围](tasks/active/GS-014.md#lab-接包与单图复验)。

[历次任务与复验](tasks/README.md) · [回归与反例](docs/verification/incidents.md) · [整理前的时间线](https://github.com/pu-007/gaborsight-workspace/blob/aa43814a7e17f9080a6ea681609addff5fdbef8f/PROGRESS.md)
