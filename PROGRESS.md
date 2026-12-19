# 进度 · 2026-12-19

**G1 进行中，12 月 19 日恢复。** 上一轮见[阶段报告与恢复清单](tasks/G1-2026-12-18.md)。Science 已合入显示几何、光度、四向 E 和 Gabor 角坐标采样。共享接口的后续工作按依赖串行接入。本页由协调者在阶段切换、合并或阻塞变化时更新。[版本清单](repositories.tsv) 记录已核验的三个子仓提交，`scripts/status.sh` 查看实时本地状态。

| 仓库 | 已验证 | 尚未交付 |
|---|---|---|
| Science | [11faeaf](https://github.com/pu-007/gaborsight-science/commit/11faeaf4ce55bccee7a2555382edfe8ab77e2633) · [CI](https://github.com/pu-007/gaborsight-science/actions/runs/50422411788)。间距、三下一上计数、四向 E 掩码、sRGB、Michelson 对比度和 Gabor 角坐标采样。显示几何及局部采样边界。四端各 59 项测试通过，阶梯证明 2 项，每端几何示例复算 36 项通过 | 量化、光栅帧、完整阶梯、观察者、试次引擎、导出及 Mooncakes 发布 |
| Lab | [7d13bfc](https://github.com/pu-007/gaborsight-lab/commit/7d13bfc32299ba2c93044327cf60b8f85e7c260f) · [CI](https://github.com/pu-007/gaborsight-lab/actions/runs/50243903901)。Rabbita 单目标与侧翼预览，1 项状态单测，Chromium 360 / 1200 px 操作检查，[八图复核](docs/verification/visual.md) | 尚待真实刺激、计时、保存与跨会话五模式训练。[反馈 0/3](docs/feedback/README.md) |
| Archive | [4f2a801](https://github.com/pu-007/gaborsight-archive/commit/4f2a8015618bddd58967801729bee731f097fd1a)。干净导出版本通过 149 项 Vitest 和生产构建。GitHub 已归档 | 旧代码保留历史行为，限制见归档 README。未改写历史 |
| Workspace | 从 GitHub 干净克隆后，执行初始化脚本、四端测试、打包与浏览器检查均通过。已有分期目标、评审设计和申报讨论稿 | 真实接入与正式申报尚未完成 |

## 已捕获的回归

1. 旧阶梯把六次连对变成四次下降。新计数规则清零，独立用例验证只下降两次。此处不涉及阈值精度。
2. 初版间距只在换算后判断非负，极小的负值乘法会得到负零。新增测试先复现失败，再验证输入与下溢检查。`moon -C gaborsight-science test --filter '*unrepresentable*'` 可重跑。

## 下一步与阻塞

- [GS-001](tasks/active/GS-001.md) [Science PR 2](https://github.com/pu-007/gaborsight-science/pull/2) 已于 09:02 合并，保留分支。主线 CI 和无头联验通过。
- [GS-002](tasks/active/GS-002.md) Lab PR 2 `b4bff05` 修复已推送，两项 CI 成功。09:10 工程复审发现进入全屏时可能漏掉首次 Esc。I-12 已交原作者修复，稳定态退出、瞬态尺寸及快速输入已通过工程复测。视觉结论另计。
- [GS-003](tasks/active/GS-003.md)、[GS-004](tasks/active/GS-004.md)、[GS-005](tasks/active/GS-005.md) 已合入 Science，均保留分支。
- [GS-006](tasks/active/GS-006.md) Science PR 6 `22f0232` 两项 CI 成功，09:12 视觉复核通过，09:13 独立复算通过，09:14 与 `11faeaf` 的本地组合四端各 66/66。待维护者确认合并。量化接口合入后再实现单帧缓冲和 `generate_stimulus`。
- 新增实现由 gs-code 负责，gs-review 按提交独立复算，界面和刺激由 gs-visual 操作和读图。gs-lead 维护任务边界、进度和验收记录。现有分支保留原写入者。
- Lab 训练目标为电脑宽屏全屏。自动化只用 WSL 内无头 Chromium，实机全屏另列未验证。验证须记录实际全屏状态、视口、设备缩放、绘图缓冲和键盘交互，退出全屏或缩放变化后检查校准有效性。历史窄屏截图仅作辅助回归，不能证明桌面全屏训练可用。
- [12 月 18 日预检](tasks/active/GS-000.md)在 Science `e91d2d3` 上运行 `moon publish --dry-run`，服务端返回 202。当前 `11faeaf` 已检查包清单，尚未发布。0.1.0 尚待量化和单帧示例交付，[正式发布](docs/engineering/release.md)另行确认。
- [申报材料](docs/competition/proposal.md) 仅为讨论稿。需本人撰写定稿，并核对 [当月清单](docs/competition/checklist.md)。三轮接入是项目自定目标。

## 工程基础更新

- 12 月 19 日，[项目图解](docs/project/README.md)加入三向 Gabor 样本和侧翼间距图。图源为 Science `11faeaf` 的合成样本和方法算例。两个 WebP 分别为 1440×728（61,808 字节）和 1440×468（11,400 字节），渲染 PNG 原为 101,490 和 31,485 字节。比较解码后的 RGB，差异像素均为零。图中伪彩仅作讲解，原始数值保留在独立验证流程中。

- [GS-000](tasks/active/GS-000.md) 已完成 Science [PR 1](https://github.com/pu-007/gaborsight-science/pull/1) 和 Lab [PR 1](https://github.com/pu-007/gaborsight-lab/pull/1) 的独立复核与合并。[问题簿](docs/verification/incidents.md) 记录反例、失败与修正。四份 [Orca 模板](bots/README.md) 已准备，未代替所有者注册 Bot。
- 下次从[文档地图](docs/README.md)和[阶段目标](GOALS.md)进入。验证状态有变化就更新对应任务，合并后同步清单，保留旧证据直到人工确认清理。

## G1 交付顺序 · 12/19–21

以下保留 12 月 18 日的启动记录。最新状态见上表。

2026-12-18 15:36（北京时间），gs-lead 复查 G0。Workspace `cd814b3`、Science `e91d2d3`、Lab `7d13bfc` 均在 `main`，本地与远端一致。三仓 PR 1 已合并，对应 `main` 的 CI 均通过（[Workspace](https://github.com/pu-007/gaborsight-workspace/actions/runs/50245617723)、[Science](https://github.com/pu-007/gaborsight-science/actions/runs/50244359684)、[Lab](https://github.com/pu-007/gaborsight-lab/actions/runs/50243903901)）。本次只更新准备记录，未开始功能开发。

本地执行 `CHROMIUM_PATH=$(command -v chromium) scripts/verify.sh --browser` 成功。Science 四端各 7 项、2 个证明目标通过，两端间距参考各 4 例，最大绝对误差 `7.4e-17` 度。Lab 通过 1 项单测，Chromium 159 在 360×820 和 1200×820、DPR 1 下生成 8 张图，两份错误列表均为空。本次自动化结果不含独立读图结论，两种视口宽度不能替代两种显示比例。

15:37，Orca 已列出 gs-code、gs-review 和 gs-visual。通过官方 orchestration 分别发起只读交接，核对开发边界、独立复算依据及读图能力。角色创建与验收分开记录。

15:38，三方均已按仓库角色模板完成首次只读交接。开发与独立复算使用同一 Science 基线，视觉角色能读取 Lab 本轮合成截图。后续分派继续引用完整模板。尚未进行 GS-001 实现审核或本轮八图独立复核。

| 工作 | 前置条件 | 交付判据 |
|---|---|---|
| Science [GS-001](tasks/active/GS-001.md) | 核定基线，先约定单位、容差和非法输入 | 解析值、往返、离轴和采样边界可复现，独立调用示例和四端验证通过 |
| Lab 测量输入，可与 GS-001 并行 | 独立 worktree，只负责设备与交互 | 区分 CSS 和缓冲区像素，记录卡片与视距，缩放或换屏后校准失效，未接包时不启动正式试次 |
| Science 光度与采样 | sRGB 与 Michelson 参考可先准备，实际采样依赖几何接口 | Gabor 单帧、`generate_stimulus` 示例、小图对照及量化误差。优先验证 Tumbling E 四向、1/5 笔画与 5×5 掩码 |
| 独立审核与候选包 | 同一提交完成科学复算、原始帧读图、CI 和包内容检查 | 本人确认版本和提交后发布候选 `0.1.0`，空项目从 Mooncakes 安装并运行示例 |
| Lab 真实接入与[反馈 1](docs/feedback/README.md) | 以上发布包可安装，Lab 固定版本 | 两种显示比例下复测校准、首帧和超限提示，记录实际问题、修改及应用复测，证据完整后计数 |

`moon whoami` 已确认登录。`moon view pu-007/gaborsight-science --versions` 返回 HTTP 404，当前没有可核验的发布版。`moon tree` 显示 Lab 直接依赖 Rabbita 0.18.0，尚未接入 Science。发布受阻时继续独立适配，反馈保持 0/3。
