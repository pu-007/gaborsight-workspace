# 任务入口

[项目进度](../PROGRESS.md) · [分期目标](../GOALS.md) · [任务模板](TEMPLATE.md) · [12 月 18 日阶段快照](G1-2026-12-18.md) · [工作树与交接](../docs/agents/workflow.md)

下一轮从[阶段验收](../GOALS.md#当前阶段验收)进入。先查 [Lab 控制台报错](active/GS-002.md#键盘与读图复核)和[机器整数未证明目标](../docs/moonbit/proof.md)，同步建设[英文科学文档](../docs/project/science-docs.md)。单图打通后逐项扩展到五模式，记录[应用反馈](../docs/feedback/README.md)。阶段通过后由 `gs-lead` 按[材料清单](../docs/competition/brief.md)交 Writer 起草。

- [GS-000 工程基础](active/GS-000.md) 记录本轮验证与审查。由维护者验收后再归档。
- [GS-001 屏幕几何](active/GS-001.md) 负责显示模型及局部采样限制。
- [GS-002 桌面全屏校准](active/GS-002.md) 负责 Lab 设备输入和条件失效。
- [GS-003 光度](active/GS-003.md) 负责 Science 线性调制和 sRGB 编解码。
- [GS-004 四向 E 视标](active/GS-004.md) 负责独立参考掩码、旋转与视觉复核。
- [GS-005 Gabor 采样](active/GS-005.md) 负责角坐标采样和线性光对照。
- [GS-006 量化与抖动](active/GS-006.md) 负责 8 位 sRGB 码值与固定原点 4×4 Bayer 对照。
- [GS-007 单帧灰度缓冲](active/GS-007.md) 组合显示几何、单目标 Gabor 与量化，提供 `generate_stimulus` 示例。

常规开发依次为待认领、开发中、待复核、完成。验证后直接推送主线，按提交号复核。只有正式发布、改权限、删除历史或重大范围变更等需要本人决定的事项才标为“待本人确认”。阻塞时记录原因、可继续的部分和下次检查点。完成后保留最小复现、提交及结论。删除候选按[清理机制](../docs/agents/maintenance.md)处理。
