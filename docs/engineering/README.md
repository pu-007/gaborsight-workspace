# 工程手册

[文档地图](../README.md) · [贡献入口](../../CONTRIBUTING.md)

- [实验复现实施计划](implementation-plan.md)说明拟议的 PsychoPy 对照、算法比较和独立验收。
- 工程定位与分层（MoonBit 优先、独立验证、工具边界与语言分账口径）见[决策 0003 · 用 MoonBit 描述、运行和验证实验](../decisions/0003-moonbit-first.md)。
- 新环境与本机复现从[初始化和构建](build.md)开始。测试方法见[验证矩阵](../verification/README.md)。
- 提交与审阅使用 [GitHub CLI](github-cli.md)，检查[持续集成](ci.md)的具体范围。
- 查询[发布与安装](../releases/README.md)和[首发下载验证](release.md#首次发布)，后续发布按[版本与发布手册](release.md)执行，失败时查[故障排查](troubleshooting.md)。
- 性能与覆盖率在[基准记录](../verification/benchmarks.md)单独解释。
- 真实工程案例与从失败到回归的流程见[案例集](../cases/README.md)。
