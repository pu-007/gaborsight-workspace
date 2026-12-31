# GaborSight 路线图

[在线 Demo](https://pu-007.github.io/gaborsight-lab/) · [当前验收](GOALS.md) · [实施计划](docs/engineering/implementation-plan.md) · [English](#english)

GaborSight 是基于 MoonBit 的跨平台视觉心理物理学实验工具链。把一次条纹检测实验交给另一位开发者，对方能否还原每一题，解释条纹为什么变淡，再从导出的记录算出同一个结果？这是我们判断项目有没有进步的标准。

## 已有事实 · 0.6.1

在[单图实验](README.md#在线体验)中，Science 根据参数生成 Gabor 条纹。Lab 显示两个时段，问你哪一段有条纹。有效作答决定下一题的对比度。Lab 调用 Mooncakes 发布的 Science 包，把每次尝试、当时的校准和阶梯变化一起保存。两个仓库都已发布 0.6.1。[安装与联验](PROGRESS.md)

- **换后端，能重建同一幅图吗？** Science 的同一份 MoonBit 源码在 Native、JavaScript、Wasm 与 Wasm GC 上各通过 139 项测试。在十二月的专项复验中，独立 Python 参考逐字节核对过[七个场景的 42,461 个灰度码](tasks/history/GS-014.md#science-集成内容与验证)。三图另有 226,367 个灰度码的[复验记录](tasks/history/GS-014.md#science-三图源码与读图)。
- **能从导出文件查出哪次回答改变了结果吗？** 固定样例里有 1 次中断、7 次有效作答。独立脚本用已知输入核对 JSON 和 CSV，重放两次反转，得到对比度阈值约 0.282843。另一组没有有效作答，JSON 阈值为 `null`，CSV 对应字段留空。[单图复算](docs/engineering/build.md#单图下载复算)
- **哪些错误可以事先排除？** 在契约前提下，Science 用 Z3 检查帧索引、阶梯单步和两时段计划中的离散规则。数学整数和机器整数模型分别通过 22、30 个目标。浮点数和图像另做数值对照。[契约范围](docs/moonbit/proof.md) · [数值参考](docs/verification/numerical.md)

<a name="正在做--跨后端复现页"></a>

## 已上线 · 跨后端复现页

Lab 0.6.1 发布后，网站新增了 [Gabor 跨平台复现](https://pu-007.github.io/gaborsight-lab/repro/)。选定方向、频率和对比度，浏览器用 JavaScript、Wasm 和 Wasm GC 生成条纹，逐像素对照构建时生成的 Native 参考。可以看差异图，也可以下载 JSON 检查原始灰度值。

换一台设备或换一种浏览器，同一组参数还能得到相同结果吗？这一步仍待验证。屏幕亮度与发光时序还需仪器实测。[本次复验范围](PROGRESS.md#跨后端复现页上线--12-月-31-日)

## 与同类工具如何选择

**要搭一套实验，控制呈现与应答，先看 PsychoPy。** Builder 用 Routine 和 Flow 组织实验，Python 接口可用 `GratingStim` 生成带高斯掩模的光栅。`StairHandler`、QUEST 等适合按作答选下一刺激。若要用视角指定大小，先准备显示器尺寸、分辨率和视距，并明确采用哪种角度换算。要复核已有 PsychoPy 实验，可以保留原流程，另用 Science 检查选定的像素或阶梯轨迹。两套工具的相位、单位和默认步进规则需要逐项对齐。[Builder](https://psychopy.org/builder/index.html) · [光栅](https://psychopy.org/api/visual/gratingstim.html) · [单位](https://psychopy.org/general/units.html) · [自适应方法](https://psychopy.org/api/data.html)

**要在网页上组合材料、指令和按键任务，可选 jsPsych。** 它用时间线安排试次、嵌套条件和随机顺序，插件负责刺激呈现和应答。若需要关闭页面后继续取用数据，要设计持久化方式。要核对条纹采样和阈值算法，可以单独用 Science 生成参考值，再核对网页任务的输入与输出。[时间线](https://www.jspsych.org/v8/overview/timeline/) · [键盘应答插件](https://www.jspsych.org/v8/plugins/html-keyboard-response/) · [数据保存](https://www.jspsych.org/v8/overview/data/)

**要在命令行和浏览器里复用同一套 MoonBit 计算，先试 GaborSight。** 可以只引入 Science 的几何、刺激或阶梯包，也可以在 Lab 的[五种模式](docs/project/training.md#五种模式的完成条件)中演示。同一组作答可以逐步解释，适合课堂上追问“连续答对四次，第四次为什么保持原值”。Lab 提供现成协议。另有自定义实验流程时，可以在自己的程序里调用库。[两个项目自带的调用示例](https://github.com/pu-007/gaborsight-science/blob/f28e559aacc72cfc012bd106563d82be8cbfacdb/docs/independent-consumers.md)

## 下一步 · 怎样判断两次实验可比

先请外部试用者从公开说明复跑固定样例，找出还得向作者询问的条件。现有 NumPy 数组与 SciPy 拟合对照可以核对部分计算。计划中的 [PsychoPy 同条件对照](docs/engineering/implementation-plan.md#psychopy-同条件对照)要进一步查明，同一组参数经过两套程序后，差异最早出现在哪一步。

给定同一模拟观察者和试次预算，贝叶斯自适应方法与现有阶梯法各有多少次能给出估计，偏差多大？之后再设计能追到原始试次的报告，请独立复现者和教师核查。以上工作仍在规划中。

## 长期探索

- **科学可信度。** 对不同观察者和停止条件报告不确定度、失败比例和适用范围。短流程的演示结果能否支持更长的研究协议，需要新的对照。
- **协议扩展。** 先解决单位、停止和重放，再逐个评估多阶段步长、恒定刺激法及双眼任务。新协议能否读懂旧记录，是接入应用前要回答的问题。
- **生态复用。** 用独立项目检验公开包能否单独安装、升级和复算。项目内示例与外部使用者提供的复现记录分别留证。
- **实机验证。** 有设备后，将计算出的灰度、浏览器记录的帧时间分别与实测亮度、光学时序对照。现有软件证据只覆盖合成输入，无法据此判断疗效。

## English

GaborSight is a cross-platform toolkit for reproducible visual psychophysics in MoonBit. [Science](https://github.com/pu-007/gaborsight-science) provides the reusable computation library. [Lab](https://github.com/pu-007/gaborsight-lab) uses the published package for interactive experiments and teaching. Both are available at 0.6.1. The [cross-backend demo](https://pu-007.github.io/gaborsight-lab/repro/) went live after that release. It compares browser results with a build-time Native reference. Cross-device checks, a matched PsychoPy comparison, Bayesian adaptive methods and traceable reports are proposals. [Current examples](README.md#english) · [Verification records](PROGRESS.md)
