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

## GitHub Pages 与仓库展示信息（P5，需单独授权）

- Pages 使用官方 Actions 工作流部署（`build_type=workflow`）。P5 在
  `pu-007/gaborsight-lab` 通过 REST API 启用并回读：
  `gh api --method POST repos/pu-007/gaborsight-lab/pages -f build_type=workflow`，
  随后 `gh api repos/pu-007/gaborsight-lab/pages` 核对 `html_url` 与 `https_enforced`。
  可见性、Pages 源、分支保护或全局 Actions 策略不在常规开发中修改。
- 部署由 Lab `.github/workflows/pages.yml` 负责；`build` 仅 `contents: read`，
  `deploy` 仅 `pages: write` 与 `id-token: write` 且部署前复查主线 SHA；PR 不部署。
  部署失败或需要回退时，在 `main` 上 revert 后普通快进推送，或修正后对 `main`
  执行 `workflow_dispatch`；不要强推或重跑旧提交部署。记录部署提交、CI 与公网验证
  结果到任务与进度。[GS-017](../../tasks/history/GS-017.md)
- 仓库 About/Website/Topics 用 `gh repo edit <repo> --description ... --homepage ... --add-topic ...`
  更新，并用 `gh repo view --json description,homepageUrl,repositoryTopics` 回读确认；
  保留合理已有标签，不添加没有实际依据的标签。[P5 展示记录](../../tasks/history/GS-017.md#仓库展示与文档)
