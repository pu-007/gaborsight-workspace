# 开发阶段直接推送到 main

[工程目录](README.md) · [独立审核](../agents/review.md) · [CI](ci.md) · [gh 手册](https://cli.github.com/manual/)

在目标仓执行，跨仓查询显式 `-R pu-007/gaborsight-science` 等。`gh auth status` 只在本地核对账号，勿把完整输出贴进公开记录。写操作在任务已授权的仓库范围内执行。下列分组按需操作。

```sh
git rev-parse --show-toplevel
git status -sb
gh repo view --json nameWithOwner,defaultBranchRef,isArchived,viewerPermission
gh issue list --state open
gh label list
gh api 'repos/{owner}/{repo}/milestones' --jq '.[].title'
gh pr list --state open
```

优先复用已有任务。新工单写清可复现输入、期望、版本和完成条件。先用 `gh issue create --help` 查看模板及可用字段。仓库维护者决定里程碑、标签和权限变化。使用 `git fetch origin main`，从 `origin/main` 创建 `feat/GS-001` 等独立任务分支。完成验证，逐文件暂存并审查 `git diff --cached --check` 和 `git diff --cached`，再提交。

```sh
git fetch origin main
git log --oneline origin/main..HEAD
git merge-base --is-ancestor origin/main HEAD && git push origin HEAD:refs/heads/main
```

每仓同一时间由一位作者推送。如果主线多了本地没有的提交，最后一行会停在推送之前。核对差异，在新主线上重新验证改动。遇到保护规则或权限限制，保留提交并报告原因，不强推、不改权限。网络中断时先查远端是否已收到提交。

```sh
git rev-parse HEAD
git ls-remote origin refs/heads/main
gh run list --branch main --commit "$(git rev-parse HEAD)" --event push
gh run view RUN_ID --log-failed
gh run download RUN_ID --dir .local/review
```

前两个命令用于核对提交号。检查失败时，把 `RUN_ID` 换成对应的运行编号。记录失败输入并交原作者修复，追加提交后重新核查。向复核者提供完整提交号、命令和结果；界面、刺激和图表另交视觉复核。发布软件包需另行确认。
