# 进度 · 2026-12-18

当前阶段 **G0 框架完成，G1 待开始**。下一项为 [GS-001 屏幕几何](tasks/active/GS-001.md)。本页由协调者在阶段切换、合并或阻塞变化时更新。[版本清单](repositories.tsv) 记录已核验的三个子仓提交，`scripts/status.sh` 查看实时本地状态。

| 仓库 | 已验证 | 尚未交付 |
|---|---|---|
| Science | [e91d2d3](https://github.com/pu-007/gaborsight-science/commit/e91d2d3c080bbd08e7fa9e08a1d544770de170e6) · [CI](https://github.com/pu-007/gaborsight-science/actions/runs/50244359684)。间距换算、三下一上计数、可执行文档、间距示例，7 个测试在四后端通过，2 个证明目标通过，Python 参考最大误差 7.4e-17 度，服务端预检 202 | 几何校准、光栅帧、完整阶梯、观察者、试次引擎、导出及 Mooncakes 发布 |
| Lab | [7d13bfc](https://github.com/pu-007/gaborsight-lab/commit/7d13bfc32299ba2c93044327cf60b8f85e7c260f) · [CI](https://github.com/pu-007/gaborsight-lab/actions/runs/50243903901)。Rabbita 单目标与侧翼预览，1 项状态单测，Chromium 360 / 1200 px 操作检查，[八图复核](docs/verification/visual.md) | 尚待真实刺激、计时、保存与跨会话五模式训练。[反馈 0/3](docs/feedback/README.md) |
| Archive | [4f2a801](https://github.com/pu-007/gaborsight-archive/commit/4f2a8015618bddd58967801729bee731f097fd1a)。干净导出版本通过 149 项 Vitest 和生产构建。GitHub 已归档 | 旧代码保留历史行为，限制见归档 README。未改写历史 |
| Workspace | 从 GitHub 干净克隆后，执行初始化脚本、四端测试、打包与浏览器检查均通过。已有分期目标、评审设计和申报讨论稿 | Orca 并行试点、Bot 审核与正式申报均未执行 |

## 已捕获的回归

1. 旧阶梯把六次连对变成四次下降。新计数规则清零，独立用例验证只下降两次。此处不涉及阈值精度。
2. 初版间距只在换算后判断非负，极小的负值乘法会得到负零。新增测试先复现失败，再验证输入与下溢检查。`moon -C gaborsight-science test --filter '*unrepresentable*'` 可重跑。

## 下一步与阻塞

- Science 先做几何模型，Lab 可并行设计卡片测量与缩放失效。第一轮反馈要等到可用包发布并真实接入。
- 本地 `moon package --list` 已检查。已登录，合并后服务端预检受理。0.1.0 尚待几何、光度和基础刺激交付，[正式发布](docs/engineering/release.md)另行确认。
- [申报材料](docs/competition/proposal.md) 仅为讨论稿。需本人撰写定稿，并核对 [当月清单](docs/competition/checklist.md)。三轮接入是项目自定目标。

## 工程基础更新

- [GS-000](tasks/active/GS-000.md) 已完成 Science [PR 1](https://github.com/pu-007/gaborsight-science/pull/1) 和 Lab [PR 1](https://github.com/pu-007/gaborsight-lab/pull/1) 的独立复核与合并。[问题簿](docs/verification/incidents.md) 记录反例、失败与修正。四份 [Orca 模板](bots/README.md) 已准备，未代替所有者注册 Bot。
- 下次从[文档地图](docs/README.md)和[阶段目标](GOALS.md)进入。验证状态有变化就更新对应任务，合并后同步清单，保留旧证据直到人工确认清理。
