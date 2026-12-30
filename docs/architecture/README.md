# 系统设计导航

[文档地图](../README.md) · [系统设计与旧版问题](../architecture.md) · [跨仓契约](contracts.md) · [科学库组合设计](https://github.com/pu-007/gaborsight-science/blob/main/docs/composition.md)

| 需要改什么 | 所属仓 | 禁止反向依赖 |
|---|---|---|
| 公式、间距、刺激、阈值或确定性状态 | Science | 不引入 Lab、设备数据库或 UI |
| 页面、校准向导、帧捕获、持久化、成长报告 | Lab | 不复制 Science 源码或在页面重新实现算法 |
| 版本配对、任务、跨仓决策、公开审查过程 | Workspace | 不成为下游的构建前提 |
| 旧训练需求的历史解释 | 读 Archive，在新仓记录取舍 | 不修改归档或恢复第三方教程 |

拆包的理由是调用者可以只使用一部分。已有 WebGL 实验可以仅用角距换算，听觉任务也可以提交布尔应答复用强度方向规则。无头模拟与浏览器应用共享方法而使用不同输入。证明这一点的办法是分别构建单用途示例，并检查 `moon tree --package` 没有导入无关依赖。现在已有间距示例与独立阶梯包，完整试次引擎仍在设计中。

## 组合架构

![组合架构：Workspace 记录决策与证据；Lab 通过已发布的 Mooncakes 包依赖 Science；Science 提供独立科学计算；Archive 只读历史。](../images/architecture.svg)

*图注：依赖方向为 Lab → 已发布的 Science；Workspace 不参与构建，Archive 只作历史参照。Science 0.6.0 与 Lab 0.6.0 均已发布，Lab 通过公开包调用 Science 0.6.0（含 `photometry.contrast_sensitivity`），公开在线 Demo 部署在 GitHub Pages（<https://pu-007.github.io/gaborsight-lab/>）。*

## 刺激生成与实验数据流

![刺激生成与实验数据流：Lab 校准与呈现作答、Science 几何/刺激/阶梯/估计，最终保存历史与可独立复算的 JSON/CSV。](../images/data-flow.svg)

*图注：左侧是设备、交互与记录，右侧是科学计算与状态。每次尝试关联当时的校准与条件；无效尝试不推进阶梯，证据不足时保留空阈值与原因。* 详细的契约与生命周期见[跨仓接口与数据流](contracts.md)。
