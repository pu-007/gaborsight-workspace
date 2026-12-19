# 形式化证明的入口、报告与边界

[MoonBit 目录](README.md) · [验证矩阵](../verification/README.md) · [实际契约与引理](https://github.com/pu-007/gaborsight-science/blob/main/docs/proof.md) · [官方说明](https://docs.moonbitlang.com/en/latest/language/verification.html)

先选一条可能出错的运行路径。例如对行优先索引，除了证明最后一个合法像素落在缓冲内，还要检查调用者怎样排除空尺寸、越界行列和乘法溢出。把最后一列误写成 `column + 1`，用末行末列验证错误会被发现。记录生产函数、调用前提、有效目标数、反例结果与未证部分。只有模型通过时，单列模型与实现之间尚未验证的对应关系。

在 Science 根用 `moonbit-proof`。先确认目标包的 `moon.pkg` 有 `proof_enabled = true`，`z3 --version` 能找到求解器。使用 `uv tool install z3-solver==4.15.4.0` 或在虚拟环境用 pip 安装相同版本。缺失求解器时编译仍可能通过。

```sh
moon check staircase --deny-warn
moon prove staircase --deny-warn
cat _build/verif/staircase/staircase.proof.json
moonx validation/prove.mbtx
moon test staircase --filter '*six*' --deny-warn
```

先对单包迭代，最终在隔离输出目录验证全模块。`moon prove` 是实验功能。检查摘要中实际出现 `staircase`，报告为 `success`，没有失败，校验现有两个目标。证明模型位于 `model.mbtp`，运行实现的 `proof_ensure` 连接单步关系。六次转移的引理从该关系推出完整动作序列。确认没有把结论写进前提，没有不必要的 `proof_axiomatized`。目标数量无法说明命题的强弱。

新增证明时依次写出状态域、不变量、可执行函数的前后条件、可复现反例。循环注明不变量，缺少中间事实时局部使用 `proof_assert`。诊断先区分类型失败、表达式无法转译、超时、未知和反例。对照 `_build/verif/` 的 `.mlw` 与 JSON，保留能复现的最小程序。模型变更后重跑依赖包及运行测试。

适合扩展到计数、无效尝试、恢复去重和 Tumbling E 离散旋转。整数建模要核对溢出前提，浮点误差另做数值验证。求解器没有测量屏幕，也没有估算人群分布。
