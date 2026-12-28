# 在 Orca 中配置 GaborSight

[协作目录](README.md) · [常驻协调者](../../bots/README.md) · [官方 Bots](https://orca.dev/docs/bots) · [CLI](https://orca.dev/docs/cli/reference)

GaborSight 只注册 `gs-lead`。已有 Bot 直接在客户端核对项目绑定及主目录。新环境中，从 Bots → + → New bot → Start from scratch 创建，选定运行电脑、Agent 和 Workspace 项目，使用[角色说明](../../bots/gs-lead/SOUL.md)。首次运行先只读报告路径和 SHA。

运行 `orca worktree ps` 查看现有工作树。本机启动器也可能是 `orca-ide`，以当前会话提供的命令为准。新任务与已有执行者的交接见[直接分派](workflow.md#直接分派)。

[Orca 的 Bot 主目录](https://github.com/stablyai/orca/blob/main/src/main/bots/bot-home.ts)由运行电脑管理。`bot.json` 和内部 Agent 指引由 Orca 生成，本地记忆、会话与运行配置留在本机。更新角色时保留负责人的定制，运行会话按需重新加载角色说明。
