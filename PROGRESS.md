# 进度 · 2026-12-18

当前阶段 **G0 框架完成，G1 待开始**。下一项为 [GS-001 屏幕几何](tasks/active/GS-001.md)。本页由协调者在阶段切换、合并或阻塞变化时更新。[版本清单](repositories.tsv) 记录已核验的三个子仓提交，`scripts/status.sh` 查看实时本地状态。

| 仓库 | 已验证 | 尚未交付 |
|---|---|---|
| Science | [eec2f16](https://github.com/pu-007/gaborsight-science/commit/eec2f16995a9c82c2e4df10d9d924a3e24e1c679) · [CI](https://github.com/pu-007/gaborsight-science/actions/runs/50235952785)。间距换算、三下一上计数、可执行文档、间距示例，7 个测试在四后端通过，本地打包成功 | 几何校准、光栅帧、完整阶梯、观察者、试次引擎、导出及 Mooncakes 发布 |
| Lab | [039210c](https://github.com/pu-007/gaborsight-lab/commit/039210c69b906966acf572428b11650d7eba930d) · [CI](https://github.com/pu-007/gaborsight-lab/actions/runs/50236224817)。Rabbita 单目标与侧翼预览，1 项状态单测，Chromium 360 / 1200 px 检查 | 尚无科学库依赖、真实刺激、计时或保存。[反馈 0/3](docs/feedback/README.md) |
| Archive | [4f2a801](https://github.com/pu-007/gaborsight-archive/commit/4f2a8015618bddd58967801729bee731f097fd1a)。干净导出版本通过 149 项 Vitest 和生产构建。GitHub 已归档 | 旧代码保留历史行为，限制见归档 README。未改写历史 |
| Workspace | 从 GitHub 干净克隆后，执行初始化脚本、四端测试、打包与浏览器检查均通过。已有分期目标、评审设计和申报讨论稿 | Orca 并行试点、Bot 审核与正式申报均未执行 |

## 已捕获的回归

1. 旧阶梯把六次连对变成四次下降。新计数规则清零，独立用例验证只下降两次。此处不涉及阈值精度。
2. 初版间距只在换算后判断非负，极小的负值乘法会得到负零。新增测试先复现失败，再验证输入与下溢检查。`moon -C gaborsight-science test --filter '*unrepresentable*'` 可重跑。

## 下一步与阻塞

- Science 先做几何模型，Lab 可并行设计卡片测量与缩放失效。第一轮反馈要等到可用包发布并真实接入。
- 本地 `moon package --list` 已检查。发布预检需要本人完成 [Mooncakes 登录](docs/moonbit.md)，版本审查与正式发布另行进行。
- [申报材料](docs/competition/proposal.md) 仅为讨论稿。需本人撰写定稿，并核对 [当月清单](docs/competition/checklist.md)。三轮接入是项目自定目标。
