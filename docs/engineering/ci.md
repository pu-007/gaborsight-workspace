# 持续集成的检查范围

[工程目录](README.md) · [构建](build.md) · [验证矩阵](../verification/README.md)

| 仓库 | 触发与证据 | 需要独立审核补充 |
|---|---|---|
| [Workspace](../../.github/workflows/docs.yml) | push / PR 检查脚本语法、技能安装幂等和本仓 Markdown 相对链接 | 外链、科学承诺、跨仓 SHA、Mermaid 可读性 |
| [Science](https://github.com/pu-007/gaborsight-science/blob/main/.github/workflows/ci.yml) | 默认检查、四端测试、`.mbti` 差异、Z3 证明、native / JS 有理数比较、打包、发布脚本离线回归 | 模型充分性、误差来源、上游许可、正式发布 |
| [Lab](https://github.com/pu-007/gaborsight-lab/blob/main/.github/workflows/ci.yml) | JS 检查/构建/测试、Chromium 交互、PNG 附件、发布脚本离线回归 | 逐图审查、显示条件、长期数据和设备验证 |

[发布脚本](release.md#固定脚本)的格式检查和离线测试不需要发布身份，也不运行 `dry-run` 或 `publish`。脚本回归数和产品测试数分列。首发 `0.1.0` 对应工作流早于这组检查，见[当时的固定版本](release.md#首次发布)。

2026-12-23，Science [首次脚本 CI](https://github.com/pu-007/gaborsight-science/actions/runs/51292184100) 在 RC3 的 `moon check --deny-warn` 遇到 `0102`：`Display` 和 `Gabor` 声明为公开结构体但所有字段私有。[修正后](https://github.com/pu-007/gaborsight-science/actions/runs/51294257299)以抽象类型暴露原有构造器和方法，保留严格检查。核对工具链升级时，先比较 `moon version --all` 和生成接口，再从包外检查合法调用与拒绝访问私有字段，不能只重跑旧任务。

[Lab 质量矩阵](https://github.com/pu-007/gaborsight-lab/blob/main/.github/workflows/quality.yml)和 [Pages](https://github.com/pu-007/gaborsight-lab/blob/main/.github/workflows/pages.yml) 单独报告。Pages 构建和公网检查使用 `contents: read`，部署作业使用 `pages: write` 与 `id-token: write`。[月赛同提交记录](../competition/acceptance-matrix-lab.md#同提交工作流)

PR 和分支 push 可能各触发一次，同一提交不能计为两份独立审核。记录运行链接和 SHA。安装器固定提交并打印实际工具链版本，默认获取最新稳定版，不能声称锁定 RC2。实验型证明失败时先比对版本、求解器和报告。重跑只适用于已定位的环境故障，不应以重跑掩盖随机失败。Mooncakes 发布使用独立脚本。
