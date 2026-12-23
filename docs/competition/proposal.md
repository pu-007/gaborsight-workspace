# 十二月项目申报书：填写格式与参考样本

[当月清单](checklist.md) · [Science 讨论草稿](science-discussion-draft.md) · [Lab 讨论草稿](lab-discussion-draft.md)

每个项目各写一页以内的 Markdown。**正式申报书须由参赛者本人独立撰写，不使用 AI 编写。** 两篇讨论稿只供核实事实和选择素材，不能直接提交。不要把真实联系方式写进公开仓库。

## 表单要求对照

以下按参赛者提供的十二月表单和 Moon ELK 样本整理。表单列出八项内容，样本给出排版示例。样本没有单列三个完整场景，填写时要补上。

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

## 预期使用场景
1. 〈谁在什么条件下做什么，得到什么〉
2. 〈另一项完整任务及结果〉
3. 〈第三项完整任务及结果〉

## 核心功能范围
- 已有基础：
- 拟实现功能及验证方式：

## 移植或参考说明
〈原作名称、链接、许可、参考范围、独立贡献、本项目许可〉
~~~

## Moon ELK 参考样本

下列内容摘编自参赛者提供的 `moon_elk 项目申报书` 样本，省略个人信息。它不是 GaborSight 的上游，也不是赛事对所有项目的功能要求。

**基本信息**

- 项目名称：Moon ELK：Eclipse Layout Kernel 的 MoonBit 移植
- 参赛者、联系方式：略
- GitHub 仓库链接：<https://github.com/moonbit-community/moon_elk.git>
- 项目方向：MoonBit 图布局基础库 / 可视化基础设施
- 是否为移植项目：是

**项目简介**

把 Eclipse Layout Kernel 的核心图布局能力移植到 MoonBit。流程图、数据流图、建模工具和 IDE 插件的开发者可以复用同一套自动布局引擎。

**核心功能范围**

- 用 ElkGraph 表达节点、边、端口、标签、层级和布局属性，支持 ELK JSON 的导入、导出和格式化。
- 通过 `new_elk_engine().layout(...)` 调度算法，配置方向、间距、尺寸和路由。样本列举了 Layered、Force、Stress 等布局算法。
- 提供算法元数据、校验与调试辅助，部分支持 Graph Text / ELK Text；用 elkjs 做差异测试，记录迁移结果。样本提出至少 300 个 MoonBit 测试及可运行的 README 示例。

**移植或参考说明**

原项目 [Eclipse Layout Kernel（ELK）](https://github.com/eclipse-elk/elk) 与样本项目均标注 Eclipse Public License 2.0。样本保留图模型和布局能力，以 MoonBit 包、类型、测试和 JSON 接口重做组织方式，减少对 Eclipse UI、OSGi、SWT/JFace 的依赖，并交代 Graphviz、libavoid、spore 等未完全支持的部分。

---

[原 Science 单项目参考稿（历史版本）](https://github.com/pu-007/gaborsight-workspace/blob/983b0d0c8a2325801c79fdc2202f1761c8f54a18/docs/competition/proposal.md)仅用于追溯，现按两项分别准备。
