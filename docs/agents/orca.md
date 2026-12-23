# 在 Orca 中建立四个角色

只有 Science、Lab、Workspace 三份根 README 和 Science、Lab 两份申报讨论稿由 `gs-lead` [集中交给 Writer](writing.md)。其余文档、图注、清单和报告均由原作者直接维护。不另建同名 Bot。

[协作目录](README.md) · [角色模板](../../bots/README.md) · [官方 Bots](https://orca.dev/docs/bots) · [CLI](https://orca.dev/docs/cli/reference)

本机 WSL 启动器为 `orca-ide` 1.4.310。其他平台通常用 `orca`。先运行 `orca-ide --version`、`orca-ide bot create --help`。从 UI 进入 Bots → + → New bot → Start from scratch。按模板目录命名，选好运行电脑与 Agent 后，在对应 Bot 的 `SOUL.md` 中使用模板正文。第一次运行先只读报告，确认它看到的路径和 SHA。

也可以在已有 Bot 的对话里按需逐条提出以下创建卡片。接受前确认运行环境和权限，避免重复创建同名角色。

```sh
orca-ide bot create --offer --name gs-lead --purpose '协调 GaborSight 跨仓任务，先读 Workspace 的 bots/gs-lead/SOUL.md。'
orca-ide bot create --offer --name gs-code --purpose '只在分配的 worktree 实现，先读 Workspace 的 bots/gs-code/SOUL.md。'
orca-ide bot create --offer --name gs-review --purpose '独立核对方法和代码，先读 Workspace 的 bots/gs-review/SOUL.md。'
orca-ide bot create --offer --name gs-visual --purpose '审查实际图像与交互，先读 Workspace 的 bots/gs-visual/SOUL.md。'
```

`--purpose` 只提供起始描述。所有者在 Orca 确认后才会创建，随后仍需补全对应的 Soul。`orca-ide worktree ps` 列出可选工作树。在确需接管时给命令加 `--worktree name:显示名`。先确认目标属于所需子仓和本次分支，不要默认接管活跃终端。

[Orca 的 Bot 主目录](https://github.com/stablyai/orca/blob/main/src/main/bots/bot-home.ts) 在运行电脑上管理。留给 Orca 生成 `bot.json` 和内部 Agent 指引。不要将本地记忆、会话或这些配置复制进 Git。修改角色时比较仓库模板与当前 Soul，保留所有者的定制。运行中的 Bot 需重新加载相关说明。只有实际完成首次只读交接后才能在进度中登记为已启用。
