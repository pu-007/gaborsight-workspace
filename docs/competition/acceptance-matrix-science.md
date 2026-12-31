# GaborSight Science · 赛事验收矩阵

[申报与验收清单](checklist.md) · [Lab 验收矩阵](acceptance-matrix-lab.md) · [项目进度](../../PROGRESS.md) · [Science 仓库](https://github.com/pu-007/gaborsight-science)

2026-12-31 独立复验的公开主线为 [`28e1445ff5a4e4ab8091cda8f16daba34616f307`](https://github.com/pu-007/gaborsight-science/tree/28e1445ff5a4e4ab8091cda8f16daba34616f307)。第 8 项核对注册表 `0.6.0`。下表记录项目自查，赛事终验待确认。[三仓起点](../../tasks/history/GS-021.md) · [安装勘误](../releases/README.md#安装勘误)

## 公开提交的九项核查

| 项目 | 结果 | 复跑方法与证据 |
| --- | --- | --- |
| 1. MoonBit 主实现与编译器 | 通过 | 光度换算、刺激生成和阶梯转移由 MoonBit 实现。`moon version --all` 在独立复验中报告 `moonc v1.0.0-rc3+59b6157b9`。[光度](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/photometry/contrast.mbt#L118) · [阶梯](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/staircase/rule.mbt#L28) · [同提交工作流](https://github.com/pu-007/gaborsight-science/actions/runs/52812847160) |
| 2. 公开仓库和历史 | 通过 | 可公开克隆。检出上列 SHA 后 `git rev-list --count HEAD` 得 96。[提交历史](https://github.com/pu-007/gaborsight-science/commits/28e1445ff5a4e4ab8091cda8f16daba34616f307) · [从发布源到复验提交](https://github.com/pu-007/gaborsight-science/compare/9687f4c82bc9e3dfa822293c0aaa899fa19de201...28e1445ff5a4e4ab8091cda8f16daba34616f307) |
| 3. 结构和核心功能 | 通过 | `moon tree` 无外部模块依赖。几何、光度、帧、试次、会话和拟合分包，可在四端运行。[模块](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/moon.mod) · [设计](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/design.md) · [独立对照](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/validation.md) |
| 4. README 的安装与示例 | 通过，归档有勘误 | GitHub 中英文入口可达。空消费者执行 `moon add pu-007/gaborsight-science@0.6.0`，按示例运行得到 `2`。包内第 11 行误荐 `0.5.0`，该版本缺少示例接口，报 E4021。[示例](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/README.md?plain=1#L17-L42) · [中文](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/README.zh-CN.md) · [原文](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/README.md?plain=1#L11) |
| 5. 同提交 CI | 通过 | push 的 verify 完成格式、严格检查、构建、默认和四端测试、接口差异、文档、默认证明、帧与数值参考、基准校验及消费者测试。手动 heavy 本轮未完整复验。[工作流](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/.github/workflows/ci.yml) · [作业](https://github.com/pu-007/gaborsight-science/actions/runs/52812847160/job/163478757317) · [heavy](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/.github/workflows/heavy.yml) |
| 6. 可运行示例 | 通过 | `moon run examples/spacing` 输出 6 cpd 下 3λ = 0.5°，将输出交给 `python3 validation/spacing.py`，4 例最大绝对误差 7.4×10⁻¹⁷°。项目自带消费者分别通过 7/7 与 6/6。[示例](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/examples/spacing/main.mbt) · [复算](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/validation/spacing.py) · [消费者](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/consumers/README.md) |
| 7. 核心测试与反例 | 通过 | `moon test --target all --deny-warn` 在 native、JS、wasm、wasm-gc 各 139/139。默认数学整数 22 项、附加机器整数 30 项均通过。覆盖非法阈值、六连对、无效应答、重复提交和重放。[阈值反例](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/photometry/contrast_test.mbt#L124) · [会话](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/staircase/session_test.mbt) · [提交与恢复](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/two_interval/commit.mbt.md) |
| 8. Mooncakes | 通过 | `moonx scripts/release.mbtx verify 0.6.0` 独立安装并运行。注册表 ZIP 362 文件、961,355 字节，SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`。[包](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) · [发布源 `9687f4c`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201) · [发布 CI](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) |
| 9. 许可和来源 | 仓库范围通过 | MIT。旧作原创范围、论文引用和实现来源可追。README 图由固定参数和合成输出重建。[许可](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/LICENSE) · [来源](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/provenance.md) · [生成器](https://github.com/pu-007/gaborsight-workspace/blob/6554ad25d21086a8f02c1b05bea257c63135a875/tools/readme/make-science-comparison.py) |

### 证明和数值边界

`28e1445` 在 `pixel_in_buffer` 增加下一行起点的等式断言。旧版 `b9a7f75` 机器整数全仓 65 个有效、2 个超时，本次在相同 RC3 与 Z3 4.15.4 下复现。下列图像对照来自 `b9a7f75`，两版运行代码相同。四端首帧各 42,461 字节一致，native 与 wasm 各 11 个 NumPy 场景，单像素突变及 Bayer 相位重置均被检出。[两种模型的复测命令](../moonbit/proof.md) · [帧审计](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/validation/frame_audit.py)

Lab `0.6.0` 和 [Pages 部署](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367117) 使用注册表 Science `0.6.0`。本次联验以 `28e1445` 独立验证两种证明模型。Lab `02cbff0` 画廊的 FIG.04 另取 Science `17e22c5`，按[固定教程](https://github.com/pu-007/gaborsight-science/blob/17e22c55bc4c6c2b14a7e6e4c665f49654579ce3/docs/tutorials/staircase-reliability.md#limits-version-notes-and-references)重建后与两仓图版逐字节相同。[下游核查](acceptance-matrix-lab.md)

### 语言统计

- **GitHub 实测**　12 月 31 日 10:54（北京时间），同一 GraphQL 查询返回 `main` 的 `28e1445` 与仓库语言字节数，MoonBit 395,662、Python 368,946、JavaScript 1,797。10:57 和 11:06 [Languages](https://api.github.com/repos/pu-007/gaborsight-science/languages) 读数一致。02:33 的历史读数依次为 352,533、363,834、1,797。
- **固定提交**　`git ls-tree -rl HEAD` 共 413 个文件、2,693,263 字节。95 个 `.mbt` 共 457,467 字节，其中 31 个库实现与规格文件 109,250 字节。3 个 `.mbtp` 证明文件 8,712 字节。4 个 `.mbtx` 脚本 43,129 字节。47 个 Python 文件 368,946 字节都在 `validation/`，负责独立参考、NumPy 帧审计、SciPy 拟合对照等。[历史清单口径](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/moonbit-first.md?plain=1#L68) · [历史文件明细](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/moonbit-first-inventory.tsv)
- **与实测对照**　457,467（`.mbt`）+ 7,356（清单）− 112,290（`examples/` 中两类文件）+ 43,129（`.mbtx`）= 395,662。`git check-attr linguist-language -- validation/prove.mbtx` 可核对脚本属性。只有 4 个 `.mbtx` 命中，合计与本次平台读数相符。[规则](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/.gitattributes) · [分账决策](../decisions/0003-moonbit-first.md)

## 历史阶段

12 月 29 日建立的矩阵从 `0.5.0` 起对照 P2 集成、P3 独立验收与 12 月 30 日的发布。原表保留了每轮的命令、读数、候选缺口和当时的工作流。

- [12 月 29–30 日阶段记录与旧版九项逐条核对](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/docs/competition/acceptance-matrix-science.md#历史阶段) · [季度四维证据](quarterly-evidence.md)
- [P2 分支与基准审计](../../tasks/history/GS-014.md#p2-集成与联合验收) · [P3 干净环境复验](../../tasks/history/GS-015.md) · [0.6.0 发布与消费者](../../tasks/history/GS-016.md)
- [12 月 31 日独立复验](../../tasks/history/GS-021.md) · [当日联验清单](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/repositories.tsv)

## 仍待负责人确认

多阶段步长、恒定刺激、拟合不确定度、部分专题及文献对照尚待补充。Windows 原生证明仍受工具链限制。赛事终验、申报承诺与外部采用证据待负责人核对。[未决事项](../../GOALS.md#后续规划)
