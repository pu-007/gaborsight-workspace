# 02 · 四题答完了，能报告阈值吗？

[应用反馈](README.md) · [演示与复算](../../tasks/active/GS-012.md#从练习到分频结果)

**2026-12-23，源码预演发现需求，未计入已完成轮次。** [Lab c02fb9a](https://github.com/pu-007/gaborsight-lab/tree/c02fb9a292b865c7e898b58174b88975799c51f0) 可以记录呈现对比度和作答，但不知道什么时候数据足以估计阈值。用尽预设的四道题，只能说明没有下一题。

在 [Science a7e2eb6](https://github.com/pu-007/gaborsight-science/tree/a7e2eb67f425977c47166d312fecab11138bbc31) 中，种子 1 生成首题，后继状态是 48271。从零次连对开始，首次答对后得到一次连对和保持难度。检查 [staircase 公开接口](https://github.com/pu-007/gaborsight-science/blob/a7e2eb67f425977c47166d312fecab11138bbc31/staircase/pkg.generated.mbti) 可见，单步计数不接收整组观测，也不返回停止判断或估计值。作者对假设接口的调用报 4021；这不是已有函数运行错误。

12 月 28 日，Lab 接入 Science 0.1.0 后独立复算原输入的两组下载，分别得到 `estimator_unavailable` 和 `no_valid_attempts`，两组均无阈值。后续先确定测量方法、停止依据、适用范围和算法版本，再约定逐频率输入的实际呈现对比度、有效应答和试次顺序。用已知轨迹检查何时继续、何时停止、何时证据不足。零有效不能报告数值，末次对比度不能代替阈值。用户主动结束仍由 Lab 记录。[接包复验](../../tasks/active/GS-014.md#lab-接包与单图复验) · [多模式阶段计划](../../GOALS.md#后续规划)。

**完成条件。** Science 有可独立运行的实现和对照算例，Lab 用相同的 2 cpd、4 cpd 记录复测，再增加满足估计条件的合成会话；逐条核对导出、无效尝试、重试及重放结果。补上两仓提交和独立结论后才更新计数。
