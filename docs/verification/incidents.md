# 问题簿与规则演进

[验证矩阵](README.md) · [维护与清理](../agents/maintenance.md)

同一类问题复发时补充原条目。每条给出可复现条件、影响、修复与复查方法。表内日期均为 2026-12-18。涉及网络或设备的证据注明环境，不公开完整日志。

| 编号 | 观察 | 修正或限制 | 防复发 |
|---|---|---|---|
| I-01 | 归档版第三次答对后未清零，连对六次下调四次 | Science 重置计数。错误变体得到四次下降，证明超时一项目标，运行测试提供具体反例 | `moon test staircase -f '*six*'` 与 `moonx validation/prove.mbtx` 一起运行 |
| I-02 | 先乘后验会把极小负数舍入成负零 | Science `eec2f16` 先验原值，再查非零转成零 | `moon test -f '*unrepresentable*'`，新单位换算都验输入与结果 |
| I-03 | RC2 元组直接相等与提前返回在本例无法转译 | `response_post` 改用匹配，运行函数用完整表达式 | 编译通过后仍需核查真实证明报告 |
| I-04 | 评审发现 `@process.run` 默认接受非零状态。可能漏掉其他包证明失败或技能不一致 | Science `40dceee` 和 Workspace 脚本显式检查退出码。错误变体退出 1 | 新增命令要检查返回值，允许重试时写出退出条件 |
| I-05 | Lab 上次 push 遇到 TLS 中断 | 核对远端后重试成功 | [GitHub 操作](../engineering/github-cli.md)，先查 SHA 和已有 PR |
| I-06 | Playwright 的配套 Chromium 未安装 | 本机显式选系统浏览器，CI 安装匹配版本 | 分开记录浏览器、视口、错误和图像结论 |
