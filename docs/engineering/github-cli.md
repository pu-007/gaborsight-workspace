# GitHub CLI 与分支操作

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
git push -u origin HEAD
gh pr create --base main --title 'Describe the verified change' --body-file /tmp/gs-pr-body.md
```

实际执行时填好 `.github/pull_request_template.md` 的副本，使用真实标题和文件路径。多个仓库分别开 PR，互链版本与依赖顺序。失败重试前先 `gh pr list --head 分支名`。

```sh
gh pr view --json url,headRefOid,baseRefName,mergeable,reviewDecision
gh pr diff
gh pr checks --watch
gh run list --limit 5
gh run view RUN_ID --log-failed
gh run download RUN_ID --dir .local/review
```

替换 `RUN_ID`。核对审核针对的提交与当前 head 一致。独立审核者才使用 `gh pr review`，不得自批。维护者确认合并时使用 `gh pr merge 编号 --merge --match-head-commit 完整SHA`，再 `git fetch origin main`、`git switch main`、`git merge --ff-only origin/main`。不要默认删除分支。遇到冲突或历史分叉先保留现场。
