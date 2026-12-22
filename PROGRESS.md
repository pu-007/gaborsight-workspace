# 进度 · 2026-12-23

**12 月 23 日 07:41 北京时间。** [Lab 单图历史与导出](tasks/active/GS-012.md#历史与导出复算)通过独立复验。两档共下载 8 个 JSON、CSV 文件，18 条尝试与页面记录一致。重启前后的视距分别保留为 500 和 550 mm，没有重复计答。结果仅限隔离源码组合，四题不足以估计阈值。[会话切换修复](tasks/active/GS-012.md#双会话与浏览器重启)已上主线，正在复验；保存提示与键盘重试另验。

**12 月 23 日 06:51 北京时间。** [Lab 双会话复验](tasks/active/GS-012.md#双会话与浏览器重启)部分通过。隔离组合中，关闭浏览器再打开能继续原题，但用户点页面链接或按回车都无法切换会话。刷新和关闭浏览器也可能留下不同的中断原因，文档需更正。历史与导出正在核对每次尝试是否只计一次、是否使用当时的校准值。

**12 月 23 日 05:37 北京时间。** [Lab 四题阶梯](tasks/active/GS-012.md#四题阶梯)通过独立复验。第三题失焦不会消耗题目或改变难度，重新校准后可以继续答。两档共 24 帧与参考图逐像素一致。该结论只适用于隔离源码组合，默认预览不启动阶梯。[双会话恢复](tasks/active/GS-012.md#双会话与浏览器重启)已上主线，正在独立验证真实重启。历史和导出正在开发，单图模式尚未验收。

**12 月 23 日 03:30 北京时间。** [Science 双语指南](tasks/active/GS-013.md#何时提交一次应答)已通过工程复算和分版读图。中文示例现已明确：答错也是有效作答，重复投递才不再推进。两个首页的设计链接也已修正。[Lab 四题阶梯](tasks/active/GS-012.md#四题阶梯)已交独立复验，入口只在隔离源码组合中开启。双会话恢复正在开发，历史与导出尚未验收。

**12 月 23 日 01:35 北京时间。** [第一轮应用反馈](docs/feedback/01-frame-area.md#独立重跑)已完成，累计 **1/3**。Lab 在 4K 画布上只需四个像素，旧接口却按整帧检查面积。Science 增加局部输出后，Lab 用相同条件完成源码复测，工程复跑与此前静态读图结果一致。发布包接入和设备测量仍待验证。

**12 月 23 日 01:32 北京时间。** [单图一题](tasks/active/GS-012.md#单图一轮)通过独立工程复算和视觉操作。失焦后仍答原题，答对或答错都只提交一次；在确认按钮原处再点，48 次都保留了校准输入。22 例来自 Lab 8abc163 与 Science 1c4b910 的隔离源码组合。阶梯和跨会话恢复另行验收。

**12 月 23 日 00:35 北京时间。** [Science 三场景指南](tasks/active/GS-013.md#独立复算与读图)已在 `1c4b910` 补齐双语操作、示例和图示，同 SHA CI `51095529539` 通过。gs-review 和 gs-visual 正独立复核该提交。[Lab 单图一轮](tasks/active/GS-012.md#单图一轮) 已上主线 `8abc163`，同 SHA CI `51104881115` 通过；作者已交回两档 22 例及确认按钮连击的修复证据。完整单图流程尚未验收：阶梯、双会话恢复、历史与导出待做，另外四种模式未实现。本轮没有发现新的 Science API 问题；此前局部帧仍是源码预演，证据缺口未补，应用反馈维持 0/3。未发布，未验真实设备。

**12 月 22 日 01:49 北京时间。** [索引证明的五项超时](tasks/active/GS-010.md#独立复审结果)已解决。[两时段重放](tasks/active/GS-013.md#独立复算与读图)通过独立复算，双语图旁已补充重放步骤，排版待复验。[Lab 单图试次](tasks/active/GS-012.md#主线与预演的区别)的作答和重试逻辑已上主线，默认入口仍是预览。[局部帧源码复测](docs/feedback/01-frame-area.md#应用侧复测)已交回，待独立核对，未计入反馈。

**12 月 22 日 01:17 北京时间。** [单图试次的隔离预演](tasks/active/GS-012.md#隔离预演记录)中，第一遍失焦，重新校准后第二遍答对。同一道题留下两次尝试，只有一次有效回答。结果来自作者的未提交版本和 Science `1699c24` 源码，尚无 Lab 固定提交、主线 CI 或独立验收。它不验证新版计划生成器或局部帧接口。

**12 月 22 日 01:10 北京时间。** [Science 两时段计划](tasks/active/GS-013.md#从同一题重试)已上主线，四端各 92/92。示例展示了一个容易漏掉的错误：重试时重新抽题，目标可能仍在第一段，但下一题已经变了。已交独立复算和读图。Lab 仍在验证固定计划的交互，没有接入新生成器。

**12 月 22 日 00:46 北京时间。** [Science 双语局部帧示例](tasks/active/GS-009.md#局部输出主线交付)通过工程复核。接下来用两种方法检查中断重试：[Lab](tasks/active/GS-012.md)用固定题目核对按键只记一次，[Science](tasks/active/GS-013.md)核对重试不换题、下一题不受影响。两项尚未验收。

**12 月 22 日 00:34 北京时间。** [Science 局部输出](tasks/active/GS-009.md#局部输出主线交付)通过独立工程复核。[单图试次](tasks/active/GS-012.md#区分正式安装和源码预演)第一次尝试因找不到已发布的 Science 包而停止，未提交代码。已请原作者优先测试不依赖发布包的合成试次，再用固定源码预演。局部帧的 Lab 同条件复测由同一作者串行处理，两项均待回报，反馈仍为 0/3。

**12 月 22 日 00:12 北京时间。** [Science 局部输出](tasks/active/GS-009.md#局部输出主线交付)已上主线，四端各 87 项测试通过。现在可以在 4K 画布上只生成目标占用的四个像素，不必分配整帧。独立复算和读图已交接。[Lab 单图试次](tasks/active/GS-012.md)仍在开发，之后再用相同校准条件复测新接口。[应用反馈](docs/feedback/README.md)仍为 0/3，联合验证清单未变。

**12 月 21 日 23:58 北京时间。** [索引证明修复](tasks/active/GS-010.md)已交独立复算。Science 正在实现[局部输出](docs/feedback/01-frame-area.md)，Lab 分开验证[单图试次](tasks/active/GS-012.md)：中途失焦后再答，应该留下两次尝试、一个有效回答。两项均待交付，不计为已接入。

**12 月 21 日 23:24 北京时间。** Science 原作者将 GS-010 证明修复推送到 `1699c242e3352b6cfdbfc3a21ffe0d9c4e8771e9`；远端 `main` 与该 SHA 一致，push CI `50832993399` 成功。作者报告默认整数 frame 18 项、staircase 2 项和 machine frame 19 项非空目标全部通过，旧五项超时消失；双模型的两个越界破坏变体均非零退出并有 1×1 越界见证，四端边界测试各 3/3。辅助引理隔离验证和实包门禁通过。此处为作者报告和主线/CI核对，独立工程复核尚未完成；GS-010 原作者已串行接续局部帧实现，反馈仍为 0/3。

**12 月 21 日 23:11 北京时间。** GS-010 作者在未推送的候选中报告默认模型 frame 18、staircase 2 项及机器整数 frame 19 项原生证明通过，原来五项超时已消失；两个破坏变体非零退出并有 1×1 越界见证。边界白盒四端各 3/3。作者仍在核对辅助引理、实包和交付门禁，当前不能视为主线修复或最终验收。

**12 月 21 日 22:58 北京时间。** 局部帧候选在 Science `1f2ce7c` 的私有副本中通过独立工程评估：全画幅坐标、离轴 Bayer、面积错误和整幅裁切均符合设计，未发现阻断。原附件缺共享渲染 helper 抽离，直接落地不能编译；正式实现需补该重构并核对测试数差异。反馈仍为 0/3，等待 Science 主线实现和 Lab 同条件复测。机器整数原生证明修复由 GS-010 原作者继续处理。

**12 月 21 日 22:32 北京时间。** 固定 Workspace `6c3f46b`、Science `1f2ce7c`、Lab `3a73545` 的独立联合验证运行一次 `bash scripts/verify.sh --browser`，退出码为 0。Science 四端各 78/78，数学整数证明 9 项通过；Lab 8 项测试、82 组校准和 2 组预览通过。该次固定 Workspace 提交不是当时的远端 `main`（起止分别为 `2e1ebab`、`ebffd15`），其 `repositories.tsv` 仍指向更早的 Science/Lab 提交；脚本也不校验清单或远端 SHA。因此这是固定提交组合的本地验证，不等同于验证当时主线清单一致。版本清单记录本次实际验证的 Science 与 Lab SHA。未覆盖发布包接入、Lab 调用 Science、Workspace 文档检查、实机或临床。详见 [GS-009 固定提交联验](tasks/active/GS-009.md#固定提交联合验证)。

**12 月 21 日 22:22 北京时间。** [Science 英文指南和图版](tasks/active/GS-008.md)已通过源码、实包和 GitHub 双语读图复核。[Lab 文档采图修复](tasks/active/GS-009.md)已通过工程与视觉复核。隔离预演中，靠近采样界点的两帧几乎全灰；成功写入画布不足以说明条纹可辨。[局部输出候选](docs/feedback/01-frame-area.md)仍在临时副本中，[索引证明诊断](tasks/active/GS-010.md)已找到可验证的拆解方法。原生机器整数证明、主线联验和 Lab 接入分别跟踪。

**12 月 21 日 21:51 北京时间。** Lab 在隔离副本里用 Science 生成了第一张校准后的灰度图。作者发现，4K 画布即使只画 2×2 像素的目标，仍会超过整帧上限。现有[居中小帧对照](docs/feedback/01-frame-area.md)只覆盖就近量化。独立复算和读图已安排，应用反馈仍为 0/3。Lab 主线尚未接入 Science。

**12 月 21 日 21:44 北京时间。** [Science 英文首页和五张图版](tasks/active/GS-008.md)已推到主线（`1f2ce7c`），[Lab 预览脚本](tasks/active/GS-009.md)改用本机 HTTP（`3a73545`）。两仓主线 CI 已通过。[旧版对照](tasks/active/GS-011.md)在 Chromium 148 的静止页面上复现了字体诊断报错，无需按键。原记录缺少首帧和报错时间，无法据此判断首帧受影响。新提交的独立复核、Science 首帧接入和联合验证另记。

**12 月 21 日 21:25 北京时间，核对中断前的工作。** 三仓主线仍为 Workspace `d56fd28`、Science `eb4e1d1`、Lab `deb7b03`。英文指南和图版脚本保留在 [Science 原工作树](tasks/active/GS-008.md)，尚未提交。已要求接续 [Lab 首帧预演](tasks/active/GS-009.md)和[索引证明诊断](tasks/active/GS-010.md)。[独立读图](tasks/active/GS-011.md)的续接请求因额度限制排队。上次联验只覆盖已有版本，新一轮验收以实际提交和复测为准。

**12 月 20 日 18:16 北京时间，首帧联调启动。** 从 Workspace `7f68ee8` 和[已验证版本](repositories.tsv)出发，已分派 [Science 英文首页与首帧图版](tasks/active/GS-008.md)、[Lab 校准与首帧预演](tasks/active/GS-009.md)、[机器整数超时诊断](tasks/active/GS-010.md)和[控制台与画面独立对照](tasks/active/GS-011.md)。先核对 5×5 帧的中心灰度码 218，再检查同一张卡片在两种显示比例下分别占 428 和 856 个缓冲像素。新提交和接入结果待验。

**12 月 20 日上午，调整下一轮范围。** [当前阶段验收](GOALS.md#当前阶段验收)包括英文科学库文档、可复现实验和五模式 Demo。先查 Chromium 148 的 `file:` 报错和单帧索引的 5 项机器整数超时。当前可运行的是 Science 单帧示例与 Lab 预览、校准；[应用反馈](docs/feedback/README.md)仍为 0/3。下文保留改动前的复测记录。

**12 月 20 日 02:19 北京时间。** Lab 全屏校准通过工程和键盘复核。滑块刚获焦就按方向键，新版 40 次都调到了预期宽度。[三仓联验](tasks/active/GS-002.md#修复后的三仓联验)在上次出错的 Chromium 148 环境中一次通过，校准 82/82。[版本清单](repositories.tsv) 记录 Science `eb4e1d1` 和 Lab `deb7b03`。Chromium 148 在新旧两版页面上都出现了[控制台报错](tasks/active/GS-002.md#键盘与读图复核)，影响待查。

四个 PR 已合并。Science 能生成单目标灰度图。Lab 能预览和校准，尚未接入 Science。开发验证后[直接推送到主线](docs/engineering/github-cli.md)，`scripts/status.sh` 显示本地检出状态。上一轮见[阶段报告与恢复清单](tasks/G1-2026-12-18.md)。

| 仓库 | 已有结果 | 尚未交付 |
|---|---|---|
| Science | [4240144](https://github.com/pu-007/gaborsight-science/commit/4240144134aff6ce4a6b3f623fe8dc5b407380de) · [CI 通过](https://github.com/pu-007/gaborsight-science/actions/runs/50860369342)。间距、三下一上计数、四向 E 掩码、显示几何、局部采样、sRGB、Michelson 对比度、[Gabor 单帧图解](https://github.com/pu-007/gaborsight-science/blob/eb4e1d139105bd9a44e5cb1c2fec2a01187f93f5/frame/README.mbt.md)、8 位量化与 Bayer 抖动、局部帧与两时段计划 | 完整阶梯、观察者、试次引擎、导出及 Mooncakes 发布 |
| Lab | [c184f76](https://github.com/pu-007/gaborsight-lab/commit/c184f762140716461f1ecada74fd38b319846faa) · [CI 通过](https://github.com/pu-007/gaborsight-lab/actions/runs/50857750374)。单目标与侧翼预览、[全屏校准图解](https://github.com/pu-007/gaborsight-lab/blob/deb7b03bc81006f3920addb507ea4fb6cd202e9f/docs/training.md#全屏校准图解)、固定计划的作答与重试逻辑 | Science 正式接入、计分、保存与跨会话五模式训练。[反馈 0/3](docs/feedback/README.md) |
| Archive | [4f2a801](https://github.com/pu-007/gaborsight-archive/commit/4f2a8015618bddd58967801729bee731f097fd1a)。干净导出版本通过 149 项 Vitest 和生产构建。GitHub 已归档 | 旧代码保留历史行为，限制见归档 README。未改写历史 |
| Workspace | 从 GitHub 干净克隆后，执行初始化脚本、四端测试、打包与浏览器检查均通过。已有分期目标、评审设计和申报讨论稿 | 真实接入与正式申报尚未完成 |

## 已捕获的回归

1. 旧阶梯把六次连对变成四次下降。新计数规则清零，独立用例验证只下降两次。此处不涉及阈值精度。
2. 初版间距只在换算后判断非负，极小的负值乘法会得到负零。新增测试先复现失败，再验证输入与下溢检查。`moon -C gaborsight-science test --filter '*unrepresentable*'` 可重跑。

## 下一步与阻塞

- [GS-001](tasks/active/GS-001.md) [Science PR 2](https://github.com/pu-007/gaborsight-science/pull/2) 已于 09:02 合并，保留分支。主线 CI 和无头联验通过。
- [GS-002](tasks/active/GS-002.md) [Lab PR 2](https://github.com/pu-007/gaborsight-lab/pull/2) `ce7afbf` 修复了取消后立即重试时误开校准的问题。加上校准说明后，图形下移 13 px。[图库 PR 3](https://github.com/pu-007/gaborsight-lab/pull/3) `8863282` 改为按图形的实际位置截图。合并后已统一首页和训练页的校准说明，重建七张预览图和一张确认图。
- [GS-003](tasks/active/GS-003.md)、[GS-004](tasks/active/GS-004.md)、[GS-005](tasks/active/GS-005.md) 已合入 Science，均保留分支。
- [GS-006](tasks/active/GS-006.md) Science PR 6 `22f0232` 两项 CI 成功，09:12 视觉复核通过，09:13 独立复算通过，09:14 与 `11faeaf` 的本地组合四端各 66/66。09:52 已按确认合入 `d0e4b6b`，保留分支。
- [GS-007](tasks/active/GS-007.md) [Science PR 8](https://github.com/pu-007/gaborsight-science/pull/8) `e09da94` 更新了像素位置的计算和证明。七个示例场景里的 42,461 个灰度值都与参考结果相同。按数学整数检查时，7 项证明全部通过。按机器整数检查时，6 项通过，5 项超时。这 5 项还没有结论。
- 新增实现由 gs-code 负责，gs-review 按提交独立复算，界面和刺激由 gs-visual 操作和读图。gs-lead 维护任务边界、进度和验收记录。现有分支保留原写入者。
- Lab 训练目标为电脑宽屏全屏。自动化只用 WSL 内无头 Chromium，实机全屏另列未验证。验证须记录实际全屏状态、视口、设备缩放、绘图缓冲和键盘交互，退出全屏或缩放变化后检查校准有效性。历史窄屏截图仅作辅助回归，不能证明桌面全屏训练可用。
- [12 月 18 日预检](tasks/active/GS-000.md)在 Science `e91d2d3` 上运行 `moon publish --dry-run`，服务端返回 202。单帧示例已合入主线，尚未发布，Lab 还未接入发布包。[正式发布](docs/engineering/release.md)另行确认。
- [申报材料](docs/competition/proposal.md)保留为旧讨论稿。完成当前阶段验收后，按[交稿说明](docs/competition/brief.md)交 Writer 起草，参赛者本人撰写正式稿。三轮反馈是项目自定目标。

## 工程基础更新

- 12 月 20 日 02:04:27 至 02:05:48，独立副本使用 Workspace `a679a22` 的 `bash scripts/verify.sh --browser`，搭配 Science `eb4e1d1` 和 Lab `deb7b03`。Science 四端各 78/78，数学整数模型下单帧 7 项、阶梯 2 项有效。Lab JS 8/8、预览 2/2、校准 82/82。三个工作树均干净，接口无差异。此项联验分别检查两个项目，发布包安装和实际接入另验。

- 12 月 20 日 01:43，Science [eb4e1d1](https://github.com/pu-007/gaborsight-science/commit/eb4e1d139105bd9a44e5cb1c2fec2a01187f93f5) 仅改四份文档，[主线 CI](https://github.com/pu-007/gaborsight-science/actions/runs/50518184534) 和工程复核通过。双语首页增加原尺寸图入口，方法页用 5×5 示例解释像素索引。下述联验使用改稿前的 `6ba6cb7`。
- 12 月 20 日 01:35:55，联合验证退出 1。Science 四端各 78/78，数学整数帧索引 7 项、阶梯 2 项通过。Lab 的 JS 单测 7/7、预览 2/2，校准 11 项通过、第 12 项失败、余下 64 项未执行。正在对照 Chromium 148 和 160 的事件顺序。

- 12 月 20 日 01:33，Science `6ba6cb7` 已通过工程和读图复核。Lab `375f8df` 修复了按 Esc 后截图太早的问题，保留截图前后的状态检查。正在用 Workspace `f9a7587` 和上述两个版本的干净副本运行 `bash scripts/verify.sh --browser`。这一步检查两仓能否分别构建和测试，真实接入仍需先验证发布包。

- 12 月 20 日 00:32，Science 主线已包含单帧和双语说明，正在为帧证明报告补独立检查。[Lab 主线 f00b3d5](https://github.com/pu-007/gaborsight-lab/commit/f00b3d54a35ec865f3d81376f736e0076b33d2ff) 已包含图库和校准，但[主线 CI 失败](https://github.com/pu-007/gaborsight-lab/actions/runs/50511084644)。原 PR 的成功记录不能替代主线结果。待复测通过后再更新 Lab 的验证版本。

- 23:34，[Science PR 7](https://github.com/pu-007/gaborsight-science/pull/7) `26662be` 的工程和视觉复核均通过。独立文档分支不含量化示例，双语说明已指明需包含 `d0e4b6b` 的源码。分支包与组合包相对链接分别通过 170/170 和 175/175。中英文 896 和 358 px 离屏排版无裁字，未实测 GitHub 托管样式。
- 12 月 20 日 00:21，合并前四个 PR 的八项检查全部成功，当时没有未解决的审核讨论。账号与作者相同，未自批。负责人随后合并了四个 PR，合并后的主线检查另记。

- 13:51，Science PR 7 已更新到 `26662be`，两项 CI 成功。此前的图文复核针对 `39a74da`，新提交仍需核对量化示例的版本前提。Science PR 8 `1a518e6` 和 Lab PR 2 `ce7afbf` 均待工程复核结论，三项 PR 均未合并。

- 13:36，Science PR 7 `39a74da` 的视觉复核通过。两张 WebP 与原重建件一致，中英文各在 896、720、358 px 栏宽检查，未见裁字。线性灰度 128 与编码后 188 的说明清楚。量化示例依赖 `d0e4b6b` 的版本前提仍待原作者补充，下一次复核以新提交为准。

- 13:19，Science PR 7 `39a74da` 的工程复核发现量化说明缺少版本前提。单独检出文档分支时，81 项实包不含量化示例，`moon run examples/quantization --target native` 退出 255。与 `d0e4b6b` 合成的 `0f10f13` 实包有 91 项，同一示例经 `python3 validation/quantization.py` 核对，整数结果零差异。两版实包的相对链接分别通过 169/169、174/174。已请原作者在视觉复核完成后补充双语说明和 PR 描述，再按新提交复核。

- 13:12，[Science PR 7](https://github.com/pu-007/gaborsight-science/pull/7) 已更新到 `39a74da`。作者报告[分支检查](https://github.com/pu-007/gaborsight-science/actions/runs/50446741968)四端各 59/59，[与主线组合检查](https://github.com/pu-007/gaborsight-science/actions/runs/50446745355)四端各 66/66，两项均已核实成功。增量仅八份文档，原图不变。已请工程和视觉复核人核对实包链接及双语说明，重点区分线性光 0.5 直接映射的示意灰度 128 与一次 sRGB 编码后就近量化的 188。

- 13:03，`docs-science-gallery` 本地提交 `39a74da` 修改八份文档。此时 Science PR 7 仍为 `18a0dcb`，其 CI 和审查不覆盖本地修订。推送后按新提交核对双语说明、图注和实包链接。

- 12:58，Science PR 7 `18a0dcb` 的两张无损 WebP 共 15,856 字节，独立重建逐通道一致。斜向频谱峰连线约 33.69°，与设定的 30° 有限网格取样有关。四向 E 每向 17/25 黑格。原稿基于 `11faeaf`，已交原作者同步 `d0e4b6b` 的量化状态。Lab PR 3 `9a8b5e2` 与 Science PR 7 的现有提交各两项 CI 成功，均待合并决定。

- 09:53，Lab PR 3 `9a8b5e2` 已补齐公开复现入口，七张无损 WebP 共 80,226 字节。增量文档及四张变更图复核通过，与校准 `61d6435` 无合并冲突。PR 保持开放，暂停。

- 09:48，[Workspace PR 2](https://github.com/pu-007/gaborsight-workspace/pull/2) 按确认合入 `17e4511`，[主线检查](https://github.com/pu-007/gaborsight-workspace/actions/runs/50427581842) 通过，保留分支。Lab PR 3 的 `63117ac` 七图复核通过，含字图重拍有字体差异，待原作者补齐公开复现步骤。Science PR 7 `18a0dcb` 独立读图中。

- 09:41，[Science 文档 PR 7](https://github.com/pu-007/gaborsight-science/pull/7) `18a0dcb` 的双语说明与图源复核通过，独立读图另计。发布前需处理[实包内的两处 CI 链接](docs/engineering/release.md#预检)。

- 12 月 19 日 09:35，[Workspace PR 2](https://github.com/pu-007/gaborsight-workspace/pull/2) `15b6e0b` 已通过独立文档及图像复核，等待合并决定。[Science PR 7](https://github.com/pu-007/gaborsight-science/pull/7) `18a0dcb` 与 [Lab PR 3](https://github.com/pu-007/gaborsight-lab/pull/3) `63117ac` 均已通过两项 CI。Lab 配图的宽屏复现说明需修改，见 [I-16](docs/verification/incidents.md)。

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
