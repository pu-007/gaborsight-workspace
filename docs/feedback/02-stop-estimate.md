# 02 · 四题答完了，能报告阈值吗？

[应用反馈](README.md) · [演示与复算](../../tasks/history/GS-012.md#从练习到分频结果)

**2026-12-23，源码预演发现需求，未计入已完成轮次。** [Lab c02fb9a](https://github.com/pu-007/gaborsight-lab/tree/c02fb9a292b865c7e898b58174b88975799c51f0) 可以记录呈现对比度和作答，但不知道什么时候数据足以估计阈值。用尽预设的四道题，只能说明没有下一题。

在 [Science a7e2eb6](https://github.com/pu-007/gaborsight-science/tree/a7e2eb67f425977c47166d312fecab11138bbc31) 中，种子 1 生成首题，后继状态是 48271。从零次连对开始，首次答对后得到一次连对和保持难度。检查 [staircase 公开接口](https://github.com/pu-007/gaborsight-science/blob/a7e2eb67f425977c47166d312fecab11138bbc31/staircase/pkg.generated.mbti) 可见，单步计数不接收整组观测，也不返回停止判断或估计值。作者对假设接口的调用报 4021；这不是已有函数运行错误。

12 月 28 日，Lab 接入 Science 0.1.0 后独立复算原输入的两组下载，分别得到 `estimator_unavailable` 和 `no_valid_attempts`，两组均无阈值。后续先确定测量方法、停止依据、适用范围和算法版本，再约定逐频率输入的实际呈现对比度、有效应答和试次顺序。用已知轨迹检查何时继续、何时停止、何时证据不足。零有效不能报告数值，末次对比度不能代替阈值。用户主动结束仍由 Lab 记录。[接包复验](../../tasks/history/GS-014.md#lab-接包与单图复验) · [多模式阶段计划](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/GOALS.md#后续规划)。

**完成条件。** Science 有可独立运行的实现和对照算例，Lab 用相同的 2 cpd、4 cpd 记录复测，再增加满足估计条件的合成会话；逐条核对导出、无效尝试、重试及重放结果。补上两仓提交和独立结论后才更新计数。

## 2026-12-29 发布包复测与闭环

- **Science 实现与发布。** 0.3.0 在源提交 `af3f6548466c13a05e175d522f3a68bdeac87b43` 发布（注册表摘要 `b2720daf8f7039d9089de9b42853895a8cc9546b0e77491ce6d83daa5cf19596`，173 个文件，MIT），提供 `staircase.Session`、`Transition`、`Estimate`、显式 `StopReason`/`EstimateReason` 与 `examples/staircase_session`；独立 Python 参考 `validation/staircase_session.py` 对 JS/native 示例复核（阈值 `0.3535533905932738`，log10 SD `0.2128603512745581`，最大绝对误差 `2.78e-17`）。语义与边界见 [GS-014 记录](../../tasks/history/GS-014.md#反馈-02-阶梯会话与阈值估计) 与 [Science 0.3.0 发布记录](../engineering/release.md#science-030-发布--2026-12-29)。
- **Lab 发布包接入。** 分支 `work/lab-science-030` 提交 `6c5286f`、`005bb76`、`77917bc`（接入与复核修复，主线 CI [52432718927](https://github.com/pu-007/gaborsight-lab/actions/runs/52432718927) 成功）以及发布补丁 `2d651a6`（依赖 `pu-007/gaborsight-science@0.3.0`，同提交 CI [52434373588](https://github.com/pu-007/gaborsight-lab/actions/runs/52434373588) 成功），把单图正式阶梯切换为 `@staircase.Session`，保存可重放的配置、有效应答序列、`Transition` 字段和估计结果；保留 0.1.0/0.2.0 记录只读入口并新增 `tests/legacy_registry.mbtx` 浏览器回归；旧线性阶梯仍用于旧记录和三图/清晰图像。随后 Lab `0.3.0` 发布（注册表摘要 `bed9a648…`，92 个文件），发布脚本在读回时安装并独立构建下载源码。独立只读复核检查接入与修复后未发现阻断，残余弱点记录在 GS-014。
- **同条件 2 cpd / 4 cpd 与合成估计会话。** 在 1440×900 DPR 1 和 1920×1080 DPR 2 的浏览器回归中，2 cpd 槽位 a 以合成作答序列 `T,T,T,F,T,T,T`（另一次因实际 `pagehide`/页面重启无效）得到 7 有效、1 无效，转移为 `Hold, Hold, Decrease, Increase(反转), Hold, Hold, Decrease(反转)`，按 `reversal_target` 停止；`Estimate` 给出阈值 `0.28284271247461906`、`log10_sd 0.21286035127455802`、使用 2 次反转、边界命中 0。4 cpd 槽位 b 无有效作答、用户结束，`user_stopped` 时估计为 `NoValidResponses`、`threshold=null`，界面显示“阈值缺失：没有有效作答”。独立 `tests/recompute_single_session.py` 逐行重放 JSON/CSV（15 个结果键、13 个追加列，216 个校准反例与 39+4 个会话/转移反例）通过。旧 0.1.0/0.2.0 记录仍以只读导出保留原结果（`estimator_unavailable`/`no_valid_attempts`），没有静默套用新规则。
- **残余风险。** 0.3.0 单图配置固定在当时的 Lab 常量（起始 0.4、范围 0.1–0.9、几何乘数 0.5/2.0、反转目标 2、有效上限 12、丢弃初始反转 0、至少使用 2 次反转）；改配置需要独立只读入口。该轮浏览器样本未覆盖边界主导、反转不足或不可表示阈值路径（这些由 Science 单元测试与估计原因映射覆盖，Lab 只直接测试 `Estimated`、`NoValidResponses`、`NotStopped`）；旧 0.1.0/0.2.0 清晰图像记录使用当时的 `ContrastPair` 校验，改变其数值规则需保留旧入口。实机亮度、发光时序和人体作答仍未验证。
- **结论。** 第二轮反馈满足完成条件：Science 可独立实现与对照算例、Lab 用同频率槽位复测并加入满足估计条件的合成会话、导出/无效尝试/重试/重放逐条核对且有独立结论。计数更新为 2/3。
