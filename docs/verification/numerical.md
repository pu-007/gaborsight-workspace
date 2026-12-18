# 数学、独立参考和模拟

[验证矩阵](README.md) · [Science 方法](https://github.com/pu-007/gaborsight-science/blob/main/docs/methods.md) · [参考脚本](https://github.com/pu-007/gaborsight-science/blob/main/validation/spacing.py)

## 已经能复算的量

从 Science 根运行。Python 3.10+ 标准库足够，和 MoonBit 没有共享实现。

```sh
set -o pipefail
moon run examples/spacing | python3 validation/spacing.py
moon run examples/spacing --target js | python3 validation/spacing.py
moon test --filter '*unrepresentable*' --deny-warn
```

`Fraction(n, 6)` 给出 2、3、4、8 波长在 6 cpd 时的精确有理数，逐行核对标签、个数和报告值。允许 1 ULP，只适用于此例的正数与最短往返表示。两端实测最大绝对误差均为 `7.4e-17` 度。其他算法的容差由其条件数、单位、精度和量化决定。靠近零时优先绝对误差，报告最大误差及其输入位置。

## 下一批独立判据

- 屏幕几何先测已知角度与正反换算。分别构造整宽和单侧坐标。DPR 与页面缩放用两组缓冲尺寸检查，防止重复转换。边界用小于、等于、大于 Nyquist 的三个样本。
- Gabor 验证中心、四分之一周期过零、零对比度背景和正交方向。先比较线性浮点场，再比较编码后的像素。将量化、抖动、边缘截断和叠加分别打开，定位误差来源。
- E 视标用独立绘制的 5×5 掩码，四个朝向各有 17 个着色单元。整数旋转四次回到起点。分开检查几何掩码、实际显示像素和拥挤阵列间距。
- 大数组或拟合可在独立环境引入 NumPy、SciPy、Matplotlib。先固定包版本、输入生成器和随机种子，再生成夹具与图。脚本、来源和复现命令随对应验证提交。运行库不引入 Python。

## 模拟观察者的实验设计

先写出心理测量曲线、自变量域、猜测率 γ 和上限失误率 δ。根据目标正确率反解参考阈值，先查目标是否在可达区间。每种步长、起始值和停止条件使用相同种子集合以配对比较。调试集与最终评估集分开。预先规定样本数或精度停止条件、排除规则和误差上限。

输出逐种子估计、偏差、中位绝对误差、分位区间、有效试次数、触边率与无法估计的比例。不能自动丢弃失败样本。异常种子存为回归，复核者能从事件流重放。模拟结果只描述给定模型。
