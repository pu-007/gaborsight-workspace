# GaborSight Workspace

[现在能运行什么](PROGRESS.md) · [开发路线](GOALS.md) · [文档地图](docs/README.md) · [新 Agent 从这里开始](AGENTS.md) · [贡献指南](CONTRIBUTING.md)

GaborSight 把视觉实验中的三个问题放到一起检验。屏幕上的图案有多大？条纹的亮度怎样变化？答对一次后，下一次该有多难？[Science](https://github.com/pu-007/gaborsight-science) 提供可复算的方法，[Lab](https://github.com/pu-007/gaborsight-lab) 展示浏览器里的任务流程，本仓记录两者如何验证和接入。

![相同载频的三组 Gabor 样本，左为竖纹，中为横纹，右为斜纹。下方曲线沿各自中心行读取线性光。](docs/images/gabor.webp)

*同为每度两个周期，沿中心行看，竖纹有多个波峰，横纹只剩包络。颜色表示相对线性光，黄点标出中心。[查看参数与读图方法](docs/project/README.md#从条纹读出方向与相位)。*

## 为什么把实验方法单独做成库

我左眼弱视。最初是想自己做视觉训练，发现相关软件价格不低，就开始查资料，试着用浏览器写一个。后来有了第一版 GaborSight。屏幕上闪两次，判断哪一次出现了条纹。看起来只要画个图、记个按键，写下去却发现，哪怕只想比较昨天和今天的结果，也得先知道两次到底看到了什么。

举个例子。同一张图换了屏幕，像素数没变，眼睛看到的大小可能已经变了。再比如论文里写侧翼间距是三个波长。光栅每度六个周期，三个波长就是 0.5°。如果把它读成三个高斯包络标准差，取 σ = 0.7°，间距就变成了 2.1°。只看画面，两边仍然各有一团条纹，很难知道是哪一步出了问题。

我在旧代码里还碰到一个更容易复现的例子。按原先的设计，每连续答对三次，对比度就降一次。连对六次应该降两次，程序却降了四次。第三次答对后计数器没清零，旧测试恰好只检查到第三次。

现在可以在 [Science 的黑盒测试](https://github.com/pu-007/gaborsight-science/blob/main/staircase/rule_test.mbt)里重放这六次回答，也可以读[形式化契约](https://github.com/pu-007/gaborsight-science/blob/main/docs/proof.md)，看程序对每种输入应该怎么走。把错误重新放进临时副本，运行测试会指出第四、第五次多降了两次。这样的例子正是我决定把实验方法单独做成库的原因。

## 一个项目，两项软件，四个仓库

| 从哪里开始 | 它承担什么 | 当前能看到什么 |
|---|---|---|
| [GaborSight Science](https://github.com/pu-007/gaborsight-science) | 面向视觉心理物理研究的 MoonBit 库，也是 12 月唯一参赛主体 | 屏幕视角与采样检查、线性光、Gabor 采样、四向 E 掩码和带证明的三下一上计数 |
| [GaborSight Lab](https://github.com/pu-007/gaborsight-lab) | 用 MoonBit 和 Rabbita 开发的实验性弱视训练应用 | 可切换单图和侧翼示意图，交换时段。当前不计时、不采集作答 |
| [GaborSight Archive](https://github.com/pu-007/gaborsight-archive) | 本人原来的 Vue 和 TypeScript 应用 | 五种训练模式、数据设计、旧行为和方法局限，已只读归档 |
| [GaborSight Workspace](https://github.com/pu-007/gaborsight-workspace) | 本仓记录架构、开发方法、任务、证据与跨仓决策 | 可复现的构建入口、角色模板、问题簿和审查流程 |

Science 已能从源码[生成一张单目标 Gabor 灰度图](https://github.com/pu-007/gaborsight-science/blob/6ba6cb7cce5685acb8ab9277780dc7fea4b28caf/frame/README.mbt.md)，也能单独换算间距、检查局部采样或计算单点线性光。想知道同一数字怎样因单位不同改变画面，参见[侧翼间距图解](docs/project/README.md#三个波长和三个标准差)。Science 尚未正式发布，Lab 还没接入发布包。多刺激布局和完整的自适应测量仍在开发。

本阶段要做出能从校准走到结果的[五模式 Demo](docs/project/training.md)：单图、三图、清晰图像、移图和拥挤。先打通单图，再复用呈现、作答、保存与恢复流程。隔天打开程序，使用者能接着做，还能回查每次刺激、作答和无效原因。

当前 Lab 能预览和全屏校准，Science 尚未发布。开发中用隔离副本预演，正式接入使用 Mooncakes 包。[三轮反馈](docs/feedback/README.md)记录 Lab 使用时碰到了什么困难、Science 怎样改、改后是否解决。[英文科学库文档规划](docs/project/science-docs.md)和[多仓开发实例](docs/competition/brief.md)说明如何复现和核对结果。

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
  E -->|通过| G[合并并记录版本]
  G --> H[Lab 接入复测]
  H --> I[补回归与规范]
  I --> A
  I --> J[列出清理建议]
  J --> K[本人确认后再清理]
```

[四个角色模板](bots/README.md)分别负责协调、实现、独立复核和多模态视觉审查，按任务选用。模板可供 Orca 使用，创建角色仍需在 Orca 确认。公开记录保留方法、样本和判断依据。长期维护时，旧分支、重复说明与失效基线先进入清理建议，确认无需保留后再处理。

我们希望第一次接触项目的读者能照着示例做一遍，知道图中该看哪里，也能分清哪些结果只在模拟环境里验证过。[写作指南](docs/agents/writing.md)用一个校准例子说明怎么写清这些区别。

## 本地复现

需要 Git、[MoonBit](https://www.moonbitlang.com/download)、C 编译器、Node.js、Python 3.10+ 和 Z3 4.15.4。当前验证基线为 `moon 0.1.20261207` 与 `moonc v1.0.0-rc2`。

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

- [当前进度](PROGRESS.md) · [阶段目标](GOALS.md) · [第一项任务](tasks/active/GS-001.md)
- [产品需求和设计边界](docs/architecture.md) · [科学模型](https://github.com/pu-007/gaborsight-science/blob/main/docs/methods.md) · [迁移决策](docs/decisions/0001-scope.md)
- [Agent 入口](AGENTS.md) · [MoonBit 开发方法](docs/moonbit.md) · [Orca 与评审](docs/collaboration.md) · [三轮反馈](docs/feedback/README.md)
- [12 月申报与验收](docs/competition/checklist.md) · [一页申报书草稿](docs/competition/proposal.md)

[MIT](LICENSE)。项目供视觉研究、教学和训练辅助，不能替代专业诊疗。实验记录与测试只用合成算例。
