# GaborSight Workspace

[现在能运行什么](PROGRESS.md) · [开发路线](GOALS.md) · [文档地图](docs/README.md) · [新 Agent 从这里开始](AGENTS.md) · [贡献指南](CONTRIBUTING.md)

GaborSight 把视觉实验里的三个问题放到一起检验：屏幕上的图案有多大？条纹的亮度怎样变化？答对一次后，下一次该有多难？本仓记录架构、验证方法、问题簿与跨仓决策，这里有两个可以动手试的项目：

- [gaborsight-science](https://github.com/pu-007/gaborsight-science)：用 MoonBit 生成视觉刺激，编排两时段试次，按作答调整难度。
- [gaborsight-lab](https://github.com/pu-007/gaborsight-lab)：基于 MoonBit 和 Rabbita 的实验性弱视训练 Web 应用，用来检验校准、中断、恢复和导出等环节。

![相同载频的三组 Gabor 样本，左为竖纹，中为横纹，右为斜纹。下方曲线沿各自中心行读取线性光。](docs/images/gabor.webp)

*同为每度两个周期，沿中心行看，竖纹有多个波峰，横纹只剩包络。颜色表示相对线性光，黄点标出中心。[查看参数与读图方法](docs/project/README.md#从条纹读出方向与相位)。*

## 为什么把实验方法单独做成库

我左眼弱视。最初是想自己做视觉训练，发现相关软件价格不低，就开始查资料，用 TypeScript + Vue 写了第一版 GaborSight。屏幕上闪两次，判断哪一次出现了条纹。看起来只要画个图、记个按键，写下去却发现，哪怕只想比较昨天和今天的结果，也得先知道两次到底看到了什么。

**同样填一个 3，画出来的间距可能差四倍多。** 论文里说侧翼距中心三个波长。光栅每度六个周期，三个波长就是 0.5°。如果把它读成三个高斯包络标准差，取 σ = 0.7°，间距就变成了 2.1°。只看画面，两边仍然各有一团条纹。[把两种间距标在同一根坐标轴上](docs/project/README.md#三个波长和三个标准差)，差别才明显。

在初版里，很多实验参数都是 TypeScript 的 `number`。给数字起一个类型别名，编译后并不会自动检查从 JSON 读来的单位。TypeScript 也能用带标签的联合类型和运行时校验解决这个问题。重写时，我让调用者在传参时就选定单位：[Science 的 `Spacing`](https://github.com/pu-007/gaborsight-science/blob/a7e2eb67f425977c47166d312fecab11138bbc31/spacing.mbt) 分开表示角度、波长倍数和标准差倍数，换算时再检查所需的频率或 σ。这样就能在画图前单独核算间距。

**只测到第三次答对，正好看不出错误。** 按三下一上规则，每连对三次，对比度就降一次。[旧版计数器](https://github.com/pu-007/gaborsight-archive/blob/4f2a8015618bddd58967801729bee731f097fd1a/src/core/staircase.ts#L74)到三次后没有清零，以后每次答对都满足“至少三次”。[原来的三连对测试](https://github.com/pu-007/gaborsight-archive/blob/4f2a8015618bddd58967801729bee731f097fd1a/tests/unit/staircase.spec.ts#L33)能通过，直到第四次答对，程序才多降了一次对比度。

| 连续答对 | 第 1 次 | 第 2 次 | 第 3 次 | 第 4 次 | 第 5 次 | 第 6 次 |
| --- | --- | --- | --- | --- | --- | --- |
| 初版动作 | 保持 | 保持 | 降低 | **降低** | **降低** | 降低 |
| 规则要求 | 保持 | 保持 | 降低 | 保持 | 保持 | 降低 |

新版 Lab 仍在浏览器里运行。变化在于，判断下一题该有多难，不必先打开页面。Science 用 MoonBit 枚举表示零次、一次、两次连对，逐一匹配应答后返回的新状态和动作。第三次答对时，降低对比度和归零是同一次转移。[黑盒测试](https://github.com/pu-007/gaborsight-science/blob/a7e2eb67f425977c47166d312fecab11138bbc31/staircase/rule_test.mbt)重放六次回答，[`moon prove` 与 Z3](https://github.com/pu-007/gaborsight-science/blob/a7e2eb67f425977c47166d312fecab11138bbc31/docs/proof.md)检查单步实现是否符合契约，以及六步组合的结果。

但计数正确，不能说明屏幕呈现正确。例如线性光强度 0.5 直接乘 255 取整会得到 128，按 sRGB 编码后却是 188。屏幕上都是灰色，截图本身说不清哪一个符合约定。我们用独立公式逐像素核对，再到 Lab 中实际操作，检查按键、失焦和保存。即使这些都通过，也不能据此判断显示器的实际亮度或训练效果。把这些问题拆开，已有实验界面的开发者就能只拿走需要的计算方法。

## 一个项目，两项软件，四个仓库

- **Science**：从源码[生成第一张单目标灰度图](https://github.com/pu-007/gaborsight-science/blob/main/frame/README.mbt.md)，也可从 Mooncakes 获取已发布的 [`0.5.0`](https://mooncakes.io/docs/pu-007/gaborsight-science@0.5.0)（当前 main 带未发布的 `0.6.0` 候选，如对比敏感度与帧生成 benchmark）。同一套方法可在 Native、JavaScript、Wasm 和 Wasm GC 上运行。
- **Lab**：Mooncakes 已发布的 [`0.5.0`](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.5.0) 与当前 main 提供全屏校准、练习、正式作答、历史、恢复与 JSON/CSV 导出；当前 main 的 `0.6.0` 候选新增三图与清晰图像完整自适应实验模式（与四题演示隔离），使用见 [Lab README](https://github.com/pu-007/gaborsight-lab#readme) 与[五种模式说明](https://github.com/pu-007/gaborsight-lab/blob/main/docs/training.md)。
- **Workspace**：本仓保存[应用反馈](docs/feedback/README.md)、[科学文档规划](docs/project/science-docs.md)和[多仓开发实例](docs/competition/brief.md)，便于从现象追到测试和修复。
- **[GaborSight Archive](https://github.com/pu-007/gaborsight-archive)**：只读保留 TypeScript + Vue 原作、五种训练模式和数据设计，原创代码采用 MIT 许可。

## 这个工作区也用来试验 AI 协作

有些错误需要对着公式查，有些在浏览器里按一次键才看得出来。比如检查侧向掩蔽时，数一数页面上有五个图标还不够。交换时段后，中心目标应该换边，两侧的干扰图形应该留在原位。现在脚本会模拟键盘操作，保存两种宽度下的八张图。审核者再打开图片，检查位置、文字和焦点。

我希望每次发现的问题都能让下一次开发少走一步弯路。第一次独立复核就发现，MoonBit 的进程接口默认会接受非零退出码。我们给脚本补了明确判断，又拿错误版本跑一遍，确认它会停下来。这条经验写进了[问题簿](docs/verification/incidents.md)和[脚本约定](docs/moonbit/language.md)。

```mermaid
flowchart TD
  A[训练与研究需求] --> B[定义输入与判据]
  B --> C[开发与测试]
  C --> D[执行专项验证]
  D --> E{独立复核通过吗？}
  E -->|未通过| F[保留失败反例]
  F --> B
  E -->|通过| G[记录提交与结论]
  G --> H[Lab 接入复测]
  H --> I[补回归与规范]
  I --> A
  I --> J[整理过期说明]
  J --> K[保留反例和复跑入口]
```

[gs-lead](bots/README.md) 负责协调，按任务直接安排实现、独立复核和视觉审查。[每周整理文档](docs/agents/maintenance.md#每周整理-markdown)，保留结论、失败反例和固定版本。删除旧分支、工作树或原始证据仍需本人确认。

第一次接触项目的读者可以照着示例做一遍，知道图中该看哪里，也能分清哪些结果只在模拟环境里验证过。[写作指南](docs/agents/writing.md)用一个校准例子说明怎么写清这些区别。

## 本地复现

需要 Git、[MoonBit](https://www.moonbitlang.com/download)、C 编译器、Node.js、Python 3.10+ 和 Z3 4.15.4。下列命令默认取主线，使用 [RC3 工具链](docs/engineering/build.md)（本机验证为 `moon 0.1.20261218` / `moonc v1.0.0-rc3`）。子仓核对提交见 [版本清单](repositories.tsv)；两仓 `0.1.0` 首发联验使用 `moon 0.1.20261207` / `moonc v1.0.0-rc2` 的历史记录保留在[发布记录](docs/engineering/release.md#首次发布)。

```sh
git clone https://github.com/pu-007/gaborsight-workspace.git
cd gaborsight-workspace
scripts/bootstrap.sh
scripts/status.sh
scripts/verify.sh
moon -C gaborsight-science run examples/spacing
moon -C gaborsight-science run examples/geometry
python3 -m http.server 4178 --bind 127.0.0.1 --directory gaborsight-lab
```

最后一条供手动预览，地址为 <http://127.0.0.1:4178/>。自动化按[无头构建指南](docs/engineering/build.md)配置 Linux Playwright 和 Chromium，测试只在隔离的无头浏览器中运行。

首次开发请按[构建指南](docs/engineering/build.md)准备 Z3。每次初始化和整体验证都会检查并补齐[七项官方技能](docs/moonbit/skills.md)。`bootstrap.sh` 只克隆缺失的开发仓库，保持已有分支和改动。需要历史参考时加 `--with-archive`，默认浅克隆归档最新版本。[清单](repositories.tsv) 中的提交是上次核验基线，脚本默认克隆 main。`status.sh` 离线显示差异，不自动拉取或重置。要复查特定提交，在相应子仓库用 `git worktree add --detach <新目录> <提交>`。

## 文档导航

- [当前进度](PROGRESS.md) · [阶段目标](GOALS.md) · [任务与待办](tasks/README.md)
- [产品需求和设计边界](docs/architecture.md) · [科学模型](https://github.com/pu-007/gaborsight-science/blob/main/docs/methods.md) · [迁移决策](docs/decisions/0001-scope.md)
- [Agent 入口](AGENTS.md) · [MoonBit 开发方法](docs/moonbit.md) · [Orca 与评审](docs/collaboration.md) · [三轮反馈](docs/feedback/README.md)
- [12 月申报与验收](docs/competition/checklist.md) · [填写格式与样本](docs/competition/proposal.md) · 非提交草稿：[Science](docs/competition/science-discussion-draft.md) / [Lab](docs/competition/lab-discussion-draft.md)

[MIT](LICENSE)。项目供视觉研究、教学和训练辅助，不能替代专业诊疗，未经临床有效性验证。实验记录与测试只用合成算例。
