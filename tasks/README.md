# 任务入口

[项目进度](../PROGRESS.md) · [分期目标](../GOALS.md) · [任务模板](TEMPLATE.md) · [12 月 18 日阶段快照](G1-2026-12-18.md) · [工作树与交接](../docs/agents/workflow.md)

本轮先让读者从 Science 首页生成第一张图，再让 Lab 在校准后显示它。单图打通后逐项扩展到五模式，记录[应用反馈](../docs/feedback/README.md)。通过[阶段验收](../GOALS.md#当前阶段验收)后按[材料清单](../docs/competition/brief.md)交 Writer 起草。

- [GS-008 英文首页和科学图版](active/GS-008.md) 从源码与实包重现同一张图。
- [GS-009 校准与首帧](active/GS-009.md) 定位控制台错误，在隔离副本调用 Science。
- [GS-010 索引证明](active/GS-010.md) 排查机器整数模式下的五项超时。
- [GS-011 控制台和画面对照](active/GS-011.md) 独立核对原始事件、截图和首键操作。
- [GS-012 单图试次](active/GS-012.md) 检查两时段作答、中断重试和重复按键。
- [GS-013 两时段计划](active/GS-013.md) 检查重试是否沿用原题、下一题的随机状态是否一致。

## 已有工作

- [GS-000 工程基础](active/GS-000.md) 记录本轮验证与审查。由维护者验收后再归档。
- [GS-001 屏幕几何](active/GS-001.md) 负责显示模型及局部采样限制。
- [GS-002 桌面全屏校准](active/GS-002.md) 负责 Lab 设备输入和条件失效。
- [GS-003 光度](active/GS-003.md) 负责 Science 线性调制和 sRGB 编解码。
- [GS-004 四向 E 视标](active/GS-004.md) 负责独立参考掩码、旋转与视觉复核。
- [GS-005 Gabor 采样](active/GS-005.md) 负责角坐标采样和线性光对照。
- [GS-006 量化与抖动](active/GS-006.md) 负责 8 位 sRGB 码值与固定原点 4×4 Bayer 对照。
- [GS-007 单帧灰度缓冲](active/GS-007.md) 组合显示几何、单目标 Gabor 与量化，提供 `generate_stimulus` 示例。

常规开发依次为待认领、开发中、待复核、完成。验证后直接推送主线，按提交号复核。只有正式发布、改权限、删除历史或重大范围变更等需要本人决定的事项才标为“待本人确认”。阻塞时记录原因、可继续的部分和下次检查点。完成后保留最小复现、提交及结论。删除候选按[清理机制](../docs/agents/maintenance.md)处理。
