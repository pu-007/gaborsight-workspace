# 持续集成的检查范围

[工程目录](README.md) · [构建](build.md) · [验证矩阵](../verification/README.md)

| 仓库 | 触发与证据 | 需要独立审核补充 |
|---|---|---|
| [Workspace](../../.github/workflows/docs.yml) | push / PR 检查脚本语法、技能安装幂等和本仓 Markdown 相对链接 | 外链、科学承诺、跨仓 SHA、Mermaid 可读性 |
| [Science](https://github.com/pu-007/gaborsight-science/blob/main/.github/workflows/ci.yml) | 默认检查、四端测试、`.mbti` 差异、Z3 证明、native / JS 有理数比较、打包 | 模型充分性、误差来源、上游许可、正式发布 |
| [Lab](https://github.com/pu-007/gaborsight-lab/blob/main/.github/workflows/ci.yml) | JS 检查/构建/测试、Chromium 交互和 PNG 附件 | 逐图审查、显示条件、长期数据和设备验证 |

工作流只需 `contents: read`。PR 和分支 push 可能各触发一次，同一提交不能计为两份独立审核。记录运行链接和 SHA。安装器固定提交并打印实际工具链版本，默认获取最新稳定版，不能声称锁定 RC2。实验型证明失败时先比对版本、求解器和报告。重跑只适用于已定位的环境故障，不应以重跑掩盖随机失败。没有配置自动发布或服务端强制审批。
