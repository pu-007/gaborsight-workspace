# GaborSight GitHub 正式版本发布溯源表

[发布说明目录](README.md) · [Science v0.6.0 Notes](science-v0.6.0.md) · [Lab v0.6.0 Notes](lab-v0.6.0.md) · [Workspace 发布与版本](../README.md)

[Science v0.6.1 发布溯源](../README.md#science-061) · [Lab v0.6.1 发布溯源](../README.md#lab-061)

本表记录 2026-12-30 由 P5-B 发布管理任务为 `pu-007/gaborsight-science` 与 `pu-007/gaborsight-lab` 创建的 GitHub 正式版本标签、Release、Mooncakes 注册表摘要、发布源提交与验证证据。P5 主任务（GS-017）自身未执行标签/Release 创建，这不表示项目尚无正式 Release。截至当日，两个仓库各有一个 `v0.6.0` 标签，Workspace 无软件版本标签。

## 正式标签与 Release

| 仓库 | 标签 | 标签对象（annotated tag） | 目标提交 | 标签创建者/时间 | Release ID | 发布时间（UTC） | 链接 |
|---|---|---|---|---|---|---|---|
| `pu-007/gaborsight-science` | `v0.6.0` | `1c6c81ec27ccb558967b002352142e4a51ee6ea9` | `9687f4c82bc9e3dfa822293c0aaa899fa19de201` | Zion Pu `<pu.007@qq.com>` · `2026-12-30T05:35:22Z` | `503476322` | `2026-12-30T05:36:07Z` | [Release](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0) |
| `pu-007/gaborsight-lab` | `v0.6.0` | `8cac9a605d60096620f883025a8248b8498953ae` | `12fa03529962718606214f534bcd47a3a263fad4` | Zion Pu `<pu.007@qq.com>` · `2026-12-30T05:36:32Z` | `503477067` | `2026-12-30T05:37:03Z` | [Release](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0) |

- **Science 标题：** `GaborSight Science v0.6.0 — Reproducible Visual Psychophysics`
- **Lab 标题：** `GaborSight Lab v0.6.0 — Configurable Visual Experiments and Training History`
- 两个 Release 均为正式版本（`draft=false`、`prerelease=false`），当日各自仓库均无更高版本，均标记为 `Latest`（`releases/latest` 已核对）。
- 两个 Release 正文与本地文件逐字一致（去尾随换行比较）：Science `20016` 字符（[science-v0.6.0.md](science-v0.6.0.md)）；Lab `24218` 字符（[lab-v0.6.0.md](lab-v0.6.0.md)）。
- 标签使用 GitHub Git Data REST API 创建 annotated tag 对象，再由 tag 对象创建 `refs/tags/v0.6.0`；未移动、删除或覆盖已有标签。创建前两仓 tags 与 releases 均为空。
- 独立回查：远端 `git/ref/tags/v0.6.0` 的 `object.type=tag`；在独立克隆 `git fetch` 后 `git cat-file -t v0.6.0` 为 `tag`，`git rev-parse v0.6.0^{commit}` 分别为上表目标提交；`git for-each-ref` 显示 `tag <tag-object> commit <target-commit>`。Release 使用 `gh release create v0.6.0 -R <repo> --verify-tag --latest --title ... --notes-file ...` 创建，未依赖默认 `target`。
- `target_commitish` 在 GitHub Release API 中显示为 `main`（GitHub 元数据字段），但标签已存在并经 `--verify-tag` 校验；Release 绑定的是已验证的 `v0.6.0` 标签及其目标提交，不是当前 `main`。

## Mooncakes 正式版本与注册表摘要

| 仓库/模块 | 版本 | 注册表 `created_at`（UTC） | 注册表归档 | SHA-256 | 许可 | 弃用/最新 | 依赖 | 文档页 |
|---|---|---|---|---|---|---|---|---|
| `pu-007/gaborsight-science` | `0.6.0` | `2026-12-30T03:27:32.621741+00:00` | 362 文件，961,355 字节 | `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc` | MIT | `yanked=false`，`latest_version=0.6.0`，`build_status=success` | 无外部依赖；`dependents` 含 Lab 0.6.0 | [mooncakes.io](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) |
| `pu-007/gaborsight-lab` | `0.6.0` | `2026-12-30T05:08:54.771532+00:00` | 206 文件，4,371,898 字节 | `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5` | MIT | `yanked=false`，`latest_version=0.6.0`，`build_status=success` | Rabbita `0.18.0`，Science `0.6.0` | [mooncakes.io](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0) |

- 注册表数据来自 `https://mooncakes.io/api/v0/manifest/<module>@0.6.0` 实时查询；两个模块文档页均返回 HTTP 200。
- 通过隔离 `MOON_HOME` 与公开注册表配置执行 `moon add` 实际下载两个归档，并用 SHA-256 复核：Science `961355` 字节与 `3d93a390…64ffc` 一致；Lab `4371898` 字节与 `4dcd82a0…97ef5` 一致。
- **来源内容核对：** Science 归档解包后的 362 个文件与发布源提交 `9687f4c` 的 Git 树逐文件一致（换行归一后；`.github`、`consumers/`、`.gitignore`、`.moonignore` 按打包规则排除，共 47 个源树文件不在包内）。Lab 归档解包后的 206 个文件与发布源提交 `12fa035` 的 Git 树逐文件一致（换行归一后；`.github` 与 `.gitignore` 按规则排除，`AGENT.md` 在包内为 `AGENTS.md` 副本）。

## 发布源提交、CI 与 12 月 30 日主线

### Science

- **发布源提交：** `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（`Fix heavy validation and refresh release figure/docs`），存在于远端且为当时 `main` 祖先；发布时 `main` 指向该提交。
- **同提交 CI：** [Science 52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) 成功（`event=push`，`headBranch=main`，`headSha=9687f4c…`）。
- **发布后 `main` 差异（截至本表记录的远端核对）：** 当时远端 `main` 为 `dc0dd313d01a21616919078bc8cda85b620ba326`，包含发布后文档/消费者更新 `14b5a68033bdd9eaa85b5d14ef9ef6cadb8faf5c`（51 文件 +209/−255）与 `dc0dd31`（README 链接在线演示）。这些是仓库文档/消费者/README 更新，**不属于** 0.6.0 发布包内容；`v0.6.0` 标签、Release 与 Mooncakes 归档内容固定在 `9687f4c`。
- **与 0.5.0 的比较基线：** 0.5.0 发布源提交 `542278472aa2fcfddd4bd92305ab70de95037bfb`（见 [release.md](../../engineering/release.md)），Release Notes 使用该 SHA 的实际 Git 差异整理；没有伪造 `v0.5.0` 标签。

### Lab

- **发布源提交：** `12fa03529962718606214f534bcd47a3a263fad4`（`Update legacy export checks for derived contrast fields`），存在于远端且为 `main` 祖先；正式发布发生在其仍为 `main` 时（注册表 `created_at` `05:08:54Z`，后续 `ede27eb` 提交时间 `05:23:25Z`）。
- **同提交 CI：** [Lab 52678934533](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934533) 与 [Lab quality 52678934499](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934499) 均成功（`event=push`，`headBranch=main`，`headSha=12fa035…`）。
- **发布后 `main` 差异（P6 集成更新核对）：** 当时远端 `main` 为 `dc51642a6f02f0f83c5c0793de14243a4c234667`（P5 最终 `48de18a`，其后 P6 分别合入 `p6-lab-ui`、`p6-lab-home`、`p6-lab-gallery`、`p6-lab-visual-qa` 与集成接线，见 Workspace P6 交接文档）。在 `12fa035` 之后包含 `ede27ebe1f4402471bf6168a051d51da2b0534a9`（GitHub Pages 站点构建与公开演示验证）、`61abee6`、`48de18a`（P5 文档/展示更新）以及 P6 视觉升级与画廊提交，均为站点/文档/界面/测试提交，**不属于** 0.6.0 发布包；已核对归档内不含新增的 `cmd/web/site_info.mbt`、`scripts/build-site.mbtx`、`tests/public_demo.py`、`gallery/` 等文件，发布包内容固定在 `12fa035`。在线演示与 `/gallery/` 部署自 `main`，GitHub Pages **实际部署提交为 `dc51642`**（页脚与 `version.json` 显示 `dc51642`；`lab_version=0.6.0`、`science_version=0.6.0`；此前 P6 部署为 `5983b86`/`24409af`）。原始记录中 `61abee6`、`48de18a` 为当时核对到的部署；P6 之后以 `dc51642` 为准。
- **与服务端发布状态核对：** Lab 0.6.0 已由主对话发布到 Mooncakes（未在本任务中执行任何 Mooncakes 发布操作）；本任务仅做只读注册表/归档核对。发布源确认为 `12fa035` 的依据：注册表版本/时间/依赖匹配、归档 206 个文件全部与 `12fa035` 树一致、后续 `ede27eb`/`61abee6` 新增或修改文件不在归档中、`12fa035` 是发布时唯一 `main` 提交且同提交 CI 成功。
- **与 0.5.0 的比较基线：** 0.5.0 发布源提交 `6a0af3a53544777565f03f71097143f8ec5e6a0e`（见 [release.md](../../engineering/release.md)），Release Notes 使用该 SHA 的实际 Git 差异；没有伪造 `v0.5.0` 标签。

### Lab 候选 ZIP 与注册表归档摘要差异说明

任务简报与 GS-016 记录的 Lab 本地候选 ZIP 为 206 文件、4,368,601 字节、SHA-256 `76d2a757aaa212b9f6fa27041e82f04d7cceea405a7ff2a898ce6a9031cfc053`；本次实测 Mooncakes 注册表归档为 206 文件、4,371,898 字节、SHA-256 `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5`。两者字节不同，差异来自 ZIP 打包环境/元数据与工作树换行（`moon package` 在 Windows CRLF 工作树重新打包得到 4,371,797 字节、SHA-256 `a297a3f7…c5ad`，同样与候选字节不同）。

本任务核对后的结论与处理：

1. 注册表归档下载后摘要与 Mooncakes 元数据完全一致；载荷 206/206 文件与发布源 `12fa035` 树逐文件一致，未包含任何发布后提交（`ede27eb`、`61abee6`、`48de18a`）的文件或改动。
2. 因而**发布源提交相同（`12fa035`）**，差异仅是归档容器字节/压缩元数据，不属于源提交或版本不一致；正式标签与 Release 已按授权创建并固定在 `12fa035`。
3. 唯一权威的 Mooncakes 发行摘要应记录为 `4dcd82a0…97ef5`（4,371,898 字节），不得把本地候选摘要 `76d2a757…c053` 或 GitHub 自动源码压缩包摘要写成注册表包摘要。建议主对话在发布记录中同步该注册表摘要与字节数。

## 工作流与额外副作用审查

创建标签/Release 前检查了两个仓库在发布源与当时主线上的全部 `.github/workflows`：

| 仓库 | 工作流 | 触发条件 | 权限/行为 | 创建 tag / Release 的影响 |
|---|---|---|---|---|
| Science | `ci.yml` | `push`、`pull_request` | `contents: read`；格式、四端测试、证明、数值校验、文档与消费者测试 | tag 引用创建触发了一次同提交只读 CI（[Science 52687901925](https://github.com/pu-007/gaborsight-science/actions/runs/52687901925)，已完成成功）；不发布、不部署 |
| Science | `heavy.yml` | 仅 `workflow_dispatch` | `contents: read`；上传临时验证 artifact | 不因 tag/Release 触发 |
| Lab | `ci.yml` | `push`、`pull_request` | `contents: read`；JS 检查/测试、Chromium 回归、上传 artifact | tag 引用创建触发了一次只读 CI（[Lab 52688049794](https://github.com/pu-007/gaborsight-lab/actions/runs/52688049794)，记录时进行中）；不发布、不部署 |
| Lab | `quality.yml` | `push` 仅 `branches: [main]`、PR 路径、`workflow_dispatch` | `contents: read`；质量矩阵与 artifact | tag 不是 `main` 分支，不触发 |
| Lab | `pages.yml` | `push` 仅 `branches: [main]`、`workflow_dispatch` | build 为只读；deploy `pages: write`/`id-token: write`；job 条件 `github.ref == 'refs/heads/main'` | tag/Release 不触发 Pages，不重复部署 |

- 两个仓库均**没有**监听 `release` 事件的工作流，也没有在 CI/工作流中自动执行 Mooncakes 发布或部署的步骤；发布脚本 `scripts/release.mbtx` 仅由维护者手动执行。
- Release 创建未上传任何自定义资产（两个 Release 的 `assets` 均为空）；GitHub 仅自动提供源码 ZIP/TAR，与 Mooncakes 归档是不同产物。
- 除上述只读 tag-ref CI 外，未观察到自动发布、自动部署或其他额外副作用。

## 资产与文件策略

- 默认使用 GitHub 自动生成的 `Source code (zip)` / `Source code (tar.gz)`；未上传本机候选 ZIP、原始验证日志、截图证据包、含私有路径的构建产物或未验证二进制文件。
- 两个 Release 的正式摘要只针对 Mooncakes 注册表归档，见上表；不把 GitHub 自动源码压缩包摘要写成 Mooncakes 发行包摘要。
- 本目录文件：[README.md](README.md)、[science-v0.6.0.md](science-v0.6.0.md)、[lab-v0.6.0.md](lab-v0.6.0.md)、`release-manifest.md`（本文件）。

## 集成更新记录

- 2026-12-30 P6 集成：补充 P5-B 的 Release 归属说明，Lab 发布后 `main` 与 GitHub Pages 实际部署提交更新为 `48de18a3a90efa7e776783b99bcbd5843ff641f4`；发布源 `12fa035` 与 Mooncakes 正式归档摘要 `4dcd82a0…97ef5` 保持不变。
- 2026-12-30 P6 视觉升级完成：Lab `main` 与 Pages 实际部署提交更新为 `dc51642a6f02f0f83c5c0793de14243a4c234667`（P5 之后 4 个 P6 任务分支 + `85dfdac` 集成 + `24409af` single-demo 适配 + `5983b86` clear-demo 新首页导航适配 + `dc51642` Tab 预算）；同时部署 `/gaborsight-lab/gallery/`。0.6.0 发布源 `12fa035`、annotated `v0.6.0`、GitHub Release ID 与 Mooncakes 归档摘要均未变动。

## 未做与边界

- 未发布 Mooncakes 包；未创建其他版本标签或 Release；未修改任何软件仓库 `main` 或产品代码；未修改 About/Website/Topics；未创建 Pages；未删除/移动已有标签；未强推；未覆盖已有 Release；未修改其他工作树；未改版本号或权限。
- 未补建 `0.1.0`–`0.5.0` 的历史标签与 Release。
- Workspace 的 `PROGRESS.md`、`GOALS.md`、`repositories.tsv`、`docs/engineering/release.md`、两份验收矩阵及根 README 由主对话维护，本任务未修改它们；P5-B 当时要求主对话把本目录链接、两个 GitHub Release 链接、Lab 注册表实际归档摘要（`4dcd82a0…97ef5`，4,371,898 字节）与上述 `main` 后续提交说明同步到相应文档入口。
