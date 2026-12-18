# GaborSight Workspace

GaborSight 起初是我写给自己用的视觉感知训练程序。市面上的训练软件价格不低，我想弄清楚屏幕上那几条忽明忽暗的条纹是怎么生成的，以及程序凭什么决定下一次该调高还是调低对比度。

重新检查旧程序时，我发现连续答对六次，程序会降低四次刺激强度。按原本想实现的三下一上规则，应该只降两次。旧测试检查了第三次答对后的变化，却没检查继续答对会怎样。现在，这六次应答成了 [Science 的回归测试](https://github.com/pu-007/gaborsight-science/blob/main/staircase/rule_test.mbt)。这个教训决定了后续的做法。先把测量方法写清楚，让代码、实验和数据都能单独复核，再把它放进应用。

## 一个项目，两项软件，四个仓库

| 仓库 | 去哪里看 | 当前用途 |
|---|---|---|
| [GaborSight Science](https://github.com/pu-007/gaborsight-science) | 视觉心理物理研究者和 MoonBit 开发者从这里开始 | 通用库，12 月唯一申报主体。方法、接口、测试和示例可独立阅读和运行 |
| [GaborSight Lab](https://github.com/pu-007/gaborsight-lab) | 想在浏览器里直观看到任务差异 | 专为检验库的可用性开发的 Rabbita 应用，目前可操作协议预览 |
| [GaborSight Archive](https://github.com/pu-007/gaborsight-archive) | 核对 Vue / TypeScript 的原始实现 | 已归档，记录迁移起点与已知局限 |
| [GaborSight Workspace](https://github.com/pu-007/gaborsight-workspace) | 了解开发方法、计划和证据 | 这里管理跨仓库决策、实验设计讨论和多 Agent 协作 |

四个仓库均公开、独立提交。父目录忽略子仓库，没有 Git submodule。Lab 将从 Mooncakes 安装 Science。当前尚未发布，预览图只说明刺激的位置。

## 本地复现

需要 Git、[MoonBit](https://www.moonbitlang.com/download)、C 编译器和 Node.js。当前验证基线为 `moon 0.1.20261207` 与 `moonc v1.0.0-rc2`。

```sh
git clone https://github.com/pu-007/gaborsight-workspace.git
cd gaborsight-workspace
scripts/bootstrap.sh
scripts/status.sh
scripts/verify.sh
moon -C gaborsight-science run examples/spacing
python3 -m http.server 4178 --bind 127.0.0.1 --directory gaborsight-lab
```

最后一条启动本地预览，打开 <http://127.0.0.1:4178/>。完整浏览器测试按 [Lab 的安装说明](https://github.com/pu-007/gaborsight-lab#readme) 配置 Playwright 后运行 `scripts/verify.sh --browser`。

`bootstrap.sh` 只克隆缺失的开发仓库，保持已有分支和改动。需要历史参考时加 `--with-archive`，默认浅克隆归档最新版本。[清单](repositories.tsv) 中的提交是上次核验基线，脚本默认克隆 main。`status.sh` 离线显示差异，不自动拉取或重置。要复查特定提交，在相应子仓库用 `git worktree add --detach <新目录> <提交>`。

## 文档导航

- [当前进度](PROGRESS.md) · [阶段目标](GOALS.md) · [第一项任务](tasks/active/GS-001.md)
- [产品需求和设计边界](docs/architecture.md) · [科学模型](https://github.com/pu-007/gaborsight-science/blob/main/docs/methods.md) · [迁移决策](docs/decisions/0001-scope.md)
- [Agent 入口](AGENTS.md) · [MoonBit 开发方法](docs/moonbit.md) · [Orca 与评审](docs/collaboration.md) · [三轮反馈](docs/feedback/README.md)
- [12 月申报与验收](docs/competition/checklist.md) · [一页申报书草稿](docs/competition/proposal.md)

[MIT](LICENSE)。项目供视觉研究、教学和训练辅助，不能替代专业诊疗。公开记录只用合成算例。
