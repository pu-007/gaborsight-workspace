# 十二月项目申报书：填写格式与参考样本

[当月清单](checklist.md) · [Science 讨论草稿](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/docs/competition/science-discussion-draft.md) · [Lab 讨论草稿](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/docs/competition/lab-discussion-draft.md)

每个项目各写一页以内的 Markdown。**正式申报书须由参赛者本人独立撰写，不使用 AI 编写。** 两篇讨论稿只供核实事实和选择素材，不能直接提交。不要把真实联系方式写进公开仓库。

## 表单要求对照

以下按参赛者提供的十二月表单整理。表单列出八项内容，[Moon ELK 原文](#moon-elk-参考样本)展示一种写法。至少三个完整场景可以写在功能条目中，不必另设问答或场景章节。

| 表单项 | 写在哪里、写什么 |
| --- | --- |
| 1. 项目名称 | 标题与基本信息一致，写清是库还是应用。 |
| 2. 项目简介 | 谁遇到什么问题，项目怎样解决。用一个例子说明选 MoonBit 后有什么改变。 |
| 3. 项目方向与通用性 | 写明领域、其他使用者能复用的能力，以及需要自行提供的条件。 |
| 4. 至少三个完整预期场景 | 每个场景都写使用者、输入或条件、操作、可检查的输出。不能只列三个功能名。 |
| 5. 拟实现的核心功能 | 分开列出已有基础、本期计划和验证办法。未完成的功能不作现状陈述。 |
| 6. 项目性质 | 明确原创、移植或参考已有开源项目，划清自己实现的部分。 |
| 7. 移植来源 | 移植须列原项目名、来源链接和许可证；参考旧作也说明借鉴范围、改动和不复用的内容。 |
| 8. GitHub 仓库 | 每篇给出自己的公开仓库。表单原文要求不少于 10 个有效 commits，不得用无意义拆分、空提交或重复提交凑数。见[当月执行口径与提交记录](checklist.md#提交记录)。 |

## 一页 Markdown 结构

以下是 GaborSight 的填写提示，不是样本原文。写参考说明时，先交代原作和许可，再逐项对照原来的限制、MoonBit 的实现和可验证的改进。

~~~markdown
# 〈项目名称〉项目申报书

## 基本信息
- 项目名称：
- 参赛者：
- 联系方式：仅在报名表中填写
- GitHub 仓库链接：
- 项目方向：
- 项目性质及是否移植：

## 项目简介
〈实际问题、适用人群、通用性、MoonBit 带来的改进〉

## 核心功能范围
- 〈使用者、输入条件、操作与结果，至少写出三个完整场景〉
- （计划）〈拟实现的功能与边界〉

## 预期验收产物
- 〈可运行的包或应用、示例、对照方法与预期结果〉

## 移植或参考说明
- 原项目名称及用途：
- 原项目链接：
- 原项目许可证：
- 本项目许可证：

与原项目相比，本项目做了以下重新设计：
- 〈原来的限制、具体改动、使用者得到的好处和验证依据〉
~~~

## Moon ELK 参考样本

以下为参赛者提供的样本原文，保留原有措辞和排版。样本中的性能和兼容性目标属于 Moon ELK，不是赛事通用要求，也不是 GaborSight 的验收承诺。

~~~markdown
moon_elk 项目申报书
基本信息
- 项目名称：Moon ELK：Eclipse Layout Kernel 的 MoonBit 移植
- 参赛者：布丁大魔王
- 联系方式：1234567890
- GitHub 仓库链接：https://github.com/moonbit-community/moon_elk.git
- 项目方向：MoonBit 图布局基础库 / 可视化基础设施
- 是否为移植项目：是
项目简介
Moon ELK 计划将 Eclipse Layout Kernel（ELK）的核心图布局能力移植到 MoonBit 生态，为流程图、数据流图、状态机、建模工具、IDE 插件、低代码编辑器和可视化分析工具提供可复用的自动布局引擎。项目面向需要在 MoonBit 中构建或处理图结构的库作者、工具开发者和应用开发者，提供 ElkGraph 数据模型、JSON 导入导出、布局选项解析、布局算法调度以及多种常用布局算法的 MoonBit 实现。
这个排版引擎功能非常全面。传统的跨语言使用方法是在项目中嵌入一个 JS 虚拟机，然后在虚拟机中运行 ELK 的 JS 版本 elkjs。但这种方式非常昂贵，性能无法得到保障，还要处理跨语言数据验证问题。将这个项目移植到 MoonBit，利好所有需要使用排版引擎的软件开发，而且可以修复一些在 Java 或 JS 版本上难以修复的 bug，以及提供日后优化引擎本身的可能性。
核心功能范围
- 提供 ElkGraph 风格的图模型，支持节点、边、端口、标签、层级节点和布局属性；
- 支持 ELK JSON 格式的导入、导出和 pretty print，便于与前端渲染器或现有 ELK 工具链交换数据；
- 提供统一布局入口 new_elk_engine().layout(...)，支持按 elk.algorithm 分发算法；
- 支持 Layered、Force、Stress、Radial、MrTree、RectPacking、Spore、Fixed、Box、Random、Vertiflex 等布局能力；
- 支持基础布局选项解析，包括方向、间距、端口约束、节点尺寸、边路由和算法特定配置；
- 提供算法元数据、服务注册、布局校验和调试辅助模块；
- 提供 Graph Text / ELK Text 相关解析和转换能力的基础实现；
- 提供与 elkjs / ELK 参考实现对照的差异测试、随机用例和迁移记录；
- 提供 README 示例，覆盖 JSON 布局、图模型构建、JSON 导入导出和算法选择。
预期验收产物
- moonbit-community/moon_elk 库，可直接通过 moonx moonbit-community/moon_elk 使用 CLI，或者通过 moon add moonbit-community/moon_elk 在 MoonBit 项目中使用其 API；
- 支持完整的 ELK 功能。对于任意的 ELK JSON 输入，能输出和 ELK 0.12.0 完全一致的排版结果；
- 自带差分测试工具和测试记录报告；
- 性能优于 ELK，对于任意输入，排版时间均超过 ELK 0.12.0；
移植或参考说明
- 原项目名称：Eclipse Layout Kernel（ELK）
- 原项目链接：https://github.com/eclipse-elk/elk
- 原项目许可证：Eclipse Public License 2.0
- 本项目许可证：Eclipse Public License 2.0
与原项目相比，本项目会做以下简化和重新设计：
- 使用 MoonBit 原生包结构、类型系统和测试方式组织代码，而不是复刻 Java 插件工程结构；
- 优先实现可在 MoonBit 中独立运行的核心布局能力，弱化 Eclipse UI、OSGi、SWT/JFace 等桌面插件依赖；
- 对 Graphviz、libavoid、disco、topdownpacking 等当前暂不完整支持的算法保留兼容入口和错误行为，作为后续扩展范围；
- 对 Java 异常、集合类型、继承层级和服务发现机制进行 MoonBit 化改写；
- 以 JSON 输入输出和 MoonBit API 为主要交付接口，方便接入 Web、CLI、IDE 和可视化渲染场景。
~~~

---

[原 Science 单项目参考稿（历史版本）](https://github.com/pu-007/gaborsight-workspace/blob/983b0d0c8a2325801c79fdc2202f1761c8f54a18/docs/competition/proposal.md)仅用于追溯，现按两项分别准备。
