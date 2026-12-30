# Science 英文首页与科学文档设计

[文档地图](../README.md) · [阶段验收](../../GOALS.md#当前阶段验收) · [Science 源码](https://github.com/pu-007/gaborsight-science)

这是给维护者的改版规格。Science 是可独立安装、跨端复现的 MoonBit 视觉心理物理工具箱；站点面向写实验程序的人，收录库的使用、原理和验证。独立 Python/NumPy/SciPy 参考用于外部数值核对，不削弱 MoonBit 定位（[决策 0003](../decisions/0003-moonbit-first.md)）。Lab 操作放在 Lab，协作、项目故事、比赛和内部进度留在 Workspace。

## 第一屏：先跑出一张图

`README.md` 和 `docs/` 默认英文，首屏有“简体中文”，中文页能回到英文对应章节。迁移时检查原 `README.en.md` 等已有链接，保留跳转。下面的开场示例只描述现有能力：

> **GaborSight Science** is a MoonBit library for visual psychophysics. Convert visual angles to screen pixels, generate Gabor stimuli, and use response rules to adjust stimulus intensity.
>
> When an experiment moves from a notebook to a browser, a change in how the two programs interpret pixel size or contrast can change the stimulus. Use the same calculations in native programs, JavaScript, and WebAssembly.

紧接一个最短的可运行例子、一张真实输出、预期值和下一步链接。在已包含 `frame` 的 Science 源码根运行 `moon run examples/generate_stimulus --target native | python3 validation/frame.py`。七个场景的预期末行是 `Exact gray8 matches: 42461`。从 `center` 开始解释：5×5 的中心行列均为 2，索引 `2 × 5 + 2 = 12`；线性光 0.7 经一次 sRGB 编码再就近量化为 218。示意图直接缩放线性光和输出灰度帧使用的编码不同。安装命令要等发布并通过空项目验证后再作为默认入口。

原首页的“为什么 0° 的光栅是竖纹”移到频率向量与条纹方向教程；“怎样读 Tumbling E 的方向”移到视标掩码教程。首页只保留引导读者完成第一个任务所需的概念。

## 按读者的任务分层

参考 [NumPy 用户指南](https://numpy.org/doc/stable/user/) 与 [API 参考](https://numpy.org/doc/stable/reference/)的阅读路径。每个例子只维护一个可运行来源，其他页面链接过去。

| 入口 | 读者应能完成 | 验收方法 |
|---|---|---|
| Quickstart | 从空环境得到第一张图 | 列依赖、版本、工作目录、命令和可核对的结果 |
| User Guide | 从屏幕尺度与视距推到视角、空间频率、对比度和试次 | 一个实验贯穿始终，区分度、cpd、毫米、CSS 与缓冲像素 |
| API Reference | 找到独立包和调用方式 | 对照公开接口写签名、输入域、默认值、单位、返回值、异常和可执行示例 |
| Examples Gallery | 生成刺激、模拟观察者、重放并导出会话 | 每例有参数、输出和重建命令；未实现的示例留在规划页 |
| Methods & Validation | 核对公式、文献、采样与误差 | 给定参考、容差、反例和证明边界，分清线性光、编码值与字节 |

## 图版与验收

首批按阅读顺序制作：屏幕尺度与视角几何、Gabor 方向与频谱、线性光与 sRGB 量化、两时段时间轴、阶梯轨迹与阈值、侧翼间距与拥挤视标。图注明确读者要比较哪两个量。频谱双峰只估计频率轴；阈值图同时标有效数、停止规则和未估计原因。时间轴区分计划时刻、软件回调与物理发光。

示意图优先矢量；精确像素图保留原始缓冲和无损图，提供可下载原尺寸图。所有图标明坐标、单位、图例、来源提交和重建入口。统一字体与配色，避免只靠颜色传达差异。按[读图规范](../verification/visual.md)核对原图、桌面及窄栏，检查替代文本、换行、长命令、裁切和图文一致性。源码和解包后的相对链接都要跑。两种语言共用参数与图源，核实版本、术语和示例输出一致。
