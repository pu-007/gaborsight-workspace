# 官方技能的自动安装与使用

[MoonBit 目录](README.md) · [固定上游](https://github.com/moonbitlang/skills/tree/964304f806ba0892f2df26bfa41259e1e8116ce4/skills) · [安装实现](../../scripts/skills.mbtx)

`scripts/bootstrap.sh`、`scripts/verify.sh` 每次先运行 `moonx scripts/skills.mbtx`。新 Agent 进入父仓也先执行该命令。首次按完整 SHA 拉取官方仓库，失败最多尝试三次。后续使用 `.tools/skills-<SHA>` 校验本地副本。缺失目录复制到 `.agents/skills/`，已有目录逐文件比较。发现改动就停止并列出差异，不覆盖本地定制。Linux 需要 `git`、`mktemp`、`cp`、`diff`。通过后显示 `Verified 7 MoonBit skills`。客户端未重新发现技能时，重新载入会话或读取相应 `SKILL.md`。

| 任务 | 读取 `.agents/skills/<名称>/SKILL.md` | 留下的证据 |
|---|---|---|
| 查版本、API、后端与错误 | `moonbit-orientation` | 本机命令和确切结果 |
| 新包、示例、命令行与测试 | `moonbit-agent-guide` | 清单、可运行示例和测试 |
| 根据已有规范设计测试 | `moonbit-spec-test-development` | 定义、公开入口、反例与覆盖范围 |
| 从已有实现提取可观察行为 | `moonbit-extract-spec-test` | 测试边界与旧行为的取舍 |
| 形式化验证 | `moonbit-proof` | 已验证契约、目标数、失败或假设 |
| 重命名、拆包和接口迁移 | `moonbit-refactoring` | 调用点、前后 `.mbti`、兼容影响 |
| 独立 C 绑定评估 | `moonbit-c-binding` | ABI、内存所有权、错误、支持目标和授权 |

升级时检查上游提交与许可证、审查相关技能变化、在新工作树更改安装脚本的 SHA、同步文档链接、运行两次安装和仓库回归。冲突时先备份本地定制，由负责人确定替换范围。技能内容与 RC2 工具不一致时以当前编译器和验证过的配置为准。当前不迁移 OCaml，未安装对应技能。赛事指南独立维护。单独使用 Science 或 Lab 无需安装 Agent 技能。
