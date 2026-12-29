# 形式化证明的入口、报告与边界

[MoonBit 目录](README.md) · [验证矩阵](../verification/README.md) · [实际契约与引理](https://github.com/pu-007/gaborsight-science/blob/main/docs/proof.md) · [官方说明](https://docs.moonbitlang.com/en/latest/language/verification.html)

先选一条可能出错的运行路径。例如对行优先索引，除了证明最后一个合法像素落在缓冲内，还要检查调用者怎样排除空尺寸、越界行列和乘法溢出。把最后一列误写成 `column + 1`，用末行末列验证错误会被发现。记录生产函数、调用前提、有效目标数、反例结果与未证部分。只有模型通过时，单列模型与实现之间尚未验证的对应关系。

## 下一轮先查什么

按[单帧报告](../../tasks/active/GS-007.md)分别重跑两种整数模型。优先拆查 `pixel_in_buffer` 的 5 个超时目标：行起点、下一行起点、行末、下标与长度关系和最终后置条件。先排除工具链和环境问题，再检查极端尺寸、末行末列、乘法与加法溢出、前提是否能由调用者保证。能构造反例就先写黑盒失败用例再修实现。暂未找到反例时，拆解引理或补循环不变量，保留原契约强度。超时只说明未证成，不能直接归因为实现错误。

新增证明优先覆盖阶梯清零与反转、无效作答不改变状态、恢复后同一试次至多计分一次。用 `moon ide` 核对生产调用，按 `moonbit-spec-test-development` 先写可执行规格，再用 `moonbit-proof` 查非空目标、负对照和前提。浮点、图像、浏览器事件另测。Lab `deb7b03` 的 `moon prove` 退出 0 但没有证明目标，实际证据来自状态测试和浏览器操作。

## 复测入口

在 Science 根用 `moonbit-proof`。先确认目标包的 `moon.pkg` 有 `proof_enabled = true`，`z3 --version` 能找到求解器。使用 `uv tool install z3-solver==4.15.4.0` 或在虚拟环境用 pip 安装相同版本。缺失求解器时编译仍可能通过。

Windows 原生（2026-12-29，MSVC `14.52.37025`，Z3 `4.15.4`）：`moon test --target native --deny-warn` 已通过，但 `moon prove` 在 `moon 0.1.20261218` / `moonc v1.0.0-rc3+59b6157b9` 上对每个包都在开始目标前报 harness 异常 `Unix.Unix_error(Unix.EINVAL, "mkdir", "\\\\?")`，报告 `result=harness_error`、0 目标；改用相对短目标目录（`--target-dir p1`）结果相同。证明结果仍只来自 Linux/WSL 与 CI；形式化证明不要求 Windows 原生提供，Windows 上的构建与运行测试不依赖它。2026-12-29 在 WSL RC3（`moon 0.1.20261218` / `moonc v1.0.0-rc3+59b6157b9`，Z3 4.15.4）复跑 `moonx validation/prove.mbtx`：frame 18 + staircase 2 + two_interval 2 = 22 目标通过。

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
