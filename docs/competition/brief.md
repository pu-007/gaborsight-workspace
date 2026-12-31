# 同一次视觉实验，库和应用各解决什么问题

[阶段验收](../../GOALS.md#当前阶段验收) · [申报清单](checklist.md) · [两份讨论稿](README.md) · [实验场景](../architecture.md)

[Science](https://github.com/pu-007/gaborsight-science) 要回答“给定条件和作答，科学计算应该输出什么”。[Lab](https://github.com/pu-007/gaborsight-lab) 要回答“使用者真的完成了哪些操作，中断后记录还对不对”。两项分别准备，Workspace 和 Archive 不参赛。

## 为什么从 TypeScript + Vue 中抽出实验方法

[初版 GaborSight](https://github.com/pu-007/gaborsight-archive) 用 TypeScript + Vue 实现交互。新版 Lab 也运行在浏览器里。重写的关键问题是：如果不启动页面，只给出显示条件、题目和一串作答，别人能否判断看到了什么、下一步应当怎样变化？

**同样是 3，单位不同，实验就变了。** 普通 TypeScript `number` 不能区分波长倍数和包络标准差倍数。类型别名在编译后也不会替 JSON 校验单位。每度 6 个周期时，3 个波长是 0.5°；若 σ 为 0.7°，3σ 却是 2.1°。两张图都能正常显示，比较的却不是同一个间距。Science 用带单位的间距表示和显式换算，让调用者在计算前作选择。TypeScript 也能用判别联合和运行时校验做到这一点，重点是把这条约束放进每个调用方都会使用的接口。

**能显示下一题，不代表下一题的难度正确。** 按三下一上规则，连对六次只应在第 3、6 次降低对比度。初版第三次答对后未清零，实际在第 3、4、5、6 次都降了。检查前三次，两个程序给出的动作完全一样。把状态拆成零、一次、两次连对，单独计算每次应答后的新状态与动作，就能逐步检验第四次是否保持。见[故障与反例](../verification/incidents.md)及[证明范围](../moonbit/proof.md)。

**科学验证分层做。** MoonBit 的模式匹配让遗漏的状态分支更容易暴露；原生契约和 Z3 检查单步规则与六次连对引理。再用同一套代码在 Native、JS、Wasm 和 Wasm GC 对照刺激数值。前者不能证明测量方案有效，后者不能测出显示器发光的时刻。浏览器事件、失焦和存储由 Lab 实测。这样，已有实验前端的人也能单独使用算法，无需迁移界面。

## 参考 BioSeqs 的讲法

参考[《全球 AI 生物智药大赛赛道冠军团队，为什么选择用 MoonBit 做生物计算？》](https://mp.weixin.qq.com/s/0FwWlzBBIAltYjNv5Kh_Cg)（本地阅读副本 `moonbit-bioseq.htm`）。文章用从读段到变异注释的流程说明，同一对象经过多种工具时，坐标、字段和参考版本需要反复核对。借鉴这条叙述线，不搬用原文、图或性能结论。

视觉实验也有同样的衔接问题。研究者在笔记本里设计刺激，交给浏览器显示，再把结果送到服务端分析。若把 CSS 像素当成绘图像素，428 在两倍比例下会被误当成 428 而非 856；若把线性光直接当显示码，背景 0.5 会得到 128 而非经一次 sRGB 编码后的 188。库要让同一组参数、单位和状态在这些步骤里含义一致。

其他语言已有成熟的实验工具。申报前按当月指南复查 Mooncakes 同类项目，记录查询日期、用途与重叠范围。重点说明在 MoonBit 中怎样独立组合刺激、测量和实验，不宣称其他生态没有心理物理库。

## 可以核实的技术亮点

| 要说明的能力 | 可复查的例子 | 写作边界 |
|---|---|---|
| 同一套 MoonBit 计算用于本地和 Web | [单帧示例](../../tasks/history/GS-007.md)在 Native、JS、Wasm 和 Wasm GC 上分别核对七个场景，42,461 个灰度码吻合 | 服务端批量模拟、云部署和性能优势须有实测才列成果 |
| AI 辅助开发有明确的检查方法 | `moonbit-agent-guide` 配合 `moon ide` 查真实接口，`moonbit-spec-test-development` 从黑盒反例写规格，`moonbit-proof` 验证生产函数和引理。交换索引的商和余数后，亮点从 218 错成 188，四端可检出 | [证明范围](../moonbit/proof.md)分清数学整数、机器整数与未证的外层调用，不能用工具退出码替代有效目标 |
| Orca 协调多个仓库 | 在独立工作树上分别开发、复算和读图。Workspace 锁定两仓提交，保存[原失败与修复后联验](../../tasks/history/GS-002.md#修复后的三仓联验)。主线检查通过后，独立环境仍发现快速重入全屏失败 | 联验不代表 Lab 已安装发布包；浏览器焦点修复也不算 Science 的应用反馈 |
| Lab 重写的改进 | 准备原作和新版相同任务的授权截图、同一作答序列的阶梯轨迹、重放与导出结果，以及同一问题修复涉及的模块和回归用例 | 用对照说明界面可读性、科学规则和维护成本。没有对照的部分写作目标，不推断临床效果 |

## 12 月 23 日讨论稿

12 月 23 日，在[前一轮 Science 单项目稿](https://github.com/pu-007/gaborsight-workspace/blob/983b0d0c8a2325801c79fdc2202f1761c8f54a18/docs/competition/proposal.md)基础上，按[表单和 Moon ELK 样本](proposal.md)分别准备两项。

- [Science 草稿](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/docs/competition/science-discussion-draft.md)：对比敏感度、侧向掩蔽、模拟观察者。当时将已有的单步规则和计划与尚缺的估计、布局、模拟分开。
- [Lab 草稿](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/docs/competition/lab-discussion-draft.md)：校准与练习、中断恢复、两会话下载。以[实际下载和独立复算](../../tasks/history/GS-012.md#下载复算与校准字段)解释两种无阈值结果。当时仓内工具未逐项核对校准字段，不能宣称任意篡改都能检出。
讨论稿使用脱敏技术素材，保留原作许可和验证边界。正式稿由参赛者本人独立撰写并提交。申报状态见[进度](../../PROGRESS.md)。
