# 如何贡献

[项目说明](README.md) · [维护入口](AGENTS.md) · [阅读地图](docs/README.md)

先确定改动属于哪一个仓库。算法、验证和科学说明提交到 Science；训练体验、数据或浏览器交互提交到 Lab；跨仓接口、角色和开发流程提交到 Workspace。旧项目只查历史。

更新读者会直接使用的文档时，附上目标读者、能跑的例子和期望看到的结果。由 `gs-lead` [交 Writer 润色](docs/agents/writing.md)，原作者核对并写回。参与贡献无需安装编辑工具。

1. 阅读[当前任务](tasks/README.md)与目标仓说明。复用已有 Issue，或用最小输入说明要解决的实际问题。不要上传个人数据或商业教程。
2. 在独立分支或 [worktree](docs/agents/workflow.md) 写出预期、失败输入和判定方法。修改公开行为时同步更新示例和文档。
3. 按[验证矩阵](docs/verification/README.md)提供数据，视觉改动还要操作和看图。新增页面从父目录可达，并有返回链接。建议本地运行 `moonx scripts/docs.mbtx`。
4. 开发阶段，有写入权限的维护者验证后[直接推送到 main](docs/engineering/github-cli.md)，不用开 PR。记录提交、命令、实际结果和未覆盖条件。按[审核要求](docs/agents/review.md)处理反馈。CI 与独立审查分别记录。

提交内容需具备按项目 MIT 授权的权利。外部引用和依赖保留来源、版本和原有许可。工作区不会要求下游使用者安装 AI 工具。
