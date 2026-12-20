# 需求与顶层设计

[架构目录](architecture/README.md) · [数据与接口](architecture/contracts.md) · [五模式训练](project/training.md)

## 三种使用者如何验证价值

| 使用者 | 输入和操作 | 需要带走的结果 |
|---|---|---|
| 研究对比敏感度的实验开发者 | 固定显示条件，逐个空间频率运行无侧翼目标检测 | 带条件、有效数和估计状态的阈值表。能从原始记录重算 1/T |
| 研究空间相互作用的视觉科学团队 | 固定侧翼强度、方向和间距，交错呈现基线与多组侧翼条件 | 各条件中心目标阈值及比值，区分抑制和易化的可能性，不预设效果 |
| 验证实验算法的库作者 | 给定种子、观察者曲线、步长和停止规则，批量模拟并重放中断 | 相对已知目标的误差、有效率、边界命中和可复现失败样本 |

Lab 将前两个场景用于长期弱视训练，跨会话维护历史。第三个场景在无头环境中也能完成。以上均为预期用途，当前交付见 [PROGRESS](../PROGRESS.md)。

## 依赖方向

```text
Lab (MoonBit / Rabbita / JS target)        Headless examples
  ├─ browser events, drawing, storage              │
  └───────────────┐                               │
                  ▼                               ▼
              Science public API (Mooncakes)
             geometry → stimuli → trial plans
             responses → staircase → estimates
             audit + RNG state → replay / export
```

Science 持有科学语义和确定性状态，Lab 持有设备、输入、持久化与交互。正式依赖方向是 Lab → 已发布的 Science。开发预演可在独立副本固定源码提交，不能提交本地路径依赖。Workspace 与 Archive 均不参与构建。脚本 `verify.sh` 的两次独立构建只验证各自仓库，真正联调另留[使用证据](feedback/README.md)。

### 试次交接约定

1. Lab 交给库显示条件、几何测量和实验配置。物理距离与 CSS 像素分开，不合适的采样条件应说明原因并阻止开始。
2. Science 返回显式计划和可序列化状态。刺激参数包含角度、相位、载频、包络、间距单位、对比度、条件和时段。宿主先生成缓冲，计时期间避免分配和 I/O。
3. Lab 回传带时基的呈现和按键事件。实验规则必须覆盖失焦、迟帧、超时和无效按键。无效尝试也留痕，不能推进阶梯。记录软件帧时间，光学实测单列。
4. 原子保存事件、阶梯和随机状态。重复事件幂等，重试用新 attempt 标识。恢复必须核对版本和显示条件。JSON 可回放，CSV 用于分析。缺失数据不补 0。

[科学设计](https://github.com/pu-007/gaborsight-science/blob/main/docs/design.md) 定义库的约束，[应用流程](https://github.com/pu-007/gaborsight-lab/blob/main/docs/application.md) 定义用户操作和中断行为。改变契约时先更新拥有该契约的仓库，再更新使用方及本仓验证记录。

## 旧版问题的去向

- G0 已覆盖三连对清零、λ 和 σ 混用的最小反例。新版协议仍需验证传入和导出时单位不丢失。
- G1 对齐角度、相位、采样位置和多刺激合成。对照独立参考值，禁止把旧 GPU 输出直接当正确答案。
- G2 解决时序无效标志丢失、随机方位摘要不符、阶梯估计和置信度混淆。G3 解决恢复后重抽、全无效崩溃、汇总假零和单时段重复时间戳。
- 训练分数与跨会话升档归应用策略。未来恢复成长曲线前要验证单模式确实更新对应指标，不把经验分当临床量。

详见 [Science 迁移表](https://github.com/pu-007/gaborsight-science/blob/main/docs/provenance.md)。科研结果须能标明方法、软件版、条件和局限，无受试者隐私、商业教程或临床承诺。
