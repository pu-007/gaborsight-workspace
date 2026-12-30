# 当前开发状态索引

[开发约定](../../AGENTS.md) · [任务索引](../../tasks/README.md) · [进度](../../PROGRESS.md) · [阶段目标](../../GOALS.md) · [复验基线](../../repositories.tsv) · [P6 任务记录](../../tasks/active/GS-018.md) · [P6 Orca 交接](handoffs/P6-orca-review.md) · [工作树约定](workflow.md)

本页是给后续主对话/接手者的最短恢复入口，只记录当前事实、活动工作树、依赖与下一步，不替代任务记录和证据。最后核对：2026-12-30。P6 已完成集成、联合验证、主线推送与 GitHub Pages 部署，等待 Orca gs-lead 独立验收。

## 当前基线

| 仓库 | `main`（实时核对） | 发布状态 |
| --- | --- | --- |
| Workspace | 本状态文档所在提交（父提交 `fe5ce38ae3fc571dcd7c3940836025141f62fc70`；最终提交 SHA 见聊天回复与 `repositories.tsv`） | 无软件版本；记录阶段证据、交接与公开展示 |
| Science | `dc0dd313d01a21616919078bc8cda85b620ba326` | P6 未修改；`0.6.0` 发布源 `9687f4c`，Mooncakes ZIP SHA-256 `3d93a390…64ffc`，annotated `v0.6.0` + GitHub Release 已建；同提交 CI [52688191281](https://github.com/pu-007/gaborsight-science/actions/runs/52688191281) 成功 |
| Lab | `dc51642a6f02f0f83c5c0793de14243a4c234667` | `0.6.0` 发布源 `12fa035`，注册表 ZIP SHA-256 `4dcd82a0…97ef5`（发布不变）；P6 视觉升级后的 main 与 GitHub Pages 部署提交（`85dfdac` 集成 → `24409af` single-demo 适配 → `5983b86` clear-demo 新首页导航适配 → `dc51642` clear-demo Tab 预算）；Pages 站点含 `/gaborsight-lab/gallery/` |
| Archive | `4f2a8015618bddd58967801729bee731f097fd1a` | 只读历史 |

- 在线体验：<https://pu-007.github.io/gaborsight-lab/>（页脚与 `version.json` 显示实际部署提交）。
- 视觉科学画廊：<https://pu-007.github.io/gaborsight-lab/gallery/>。
- 版本信息：<https://pu-007.github.io/gaborsight-lab/version.json>。
- 禁止再次发布 `0.6.0`、移动既有 `v0.6.0` 标签/Release 或把 P6 提交写成 0.6.0 发布包内容。

## 当前阶段

- P0–P6 已完成并推送；Science/Lab `0.6.0` 已发布并创建 annotated `v0.6.0` 与 GitHub Release。
- **P6 产品视觉升级、品牌整合与独立视觉审计已完成**：见 [GS-018](../../tasks/active/GS-018.md) 与 [P6 Orca 交接](handoffs/P6-orca-review.md)。
  - Lab 合入 P6-B 设计系统（`3eb89ad`）、P6-A 首页（`9d21e6b`）、P6-C 视觉科学画廊（`a77b8dc`）、P6-D 独立视觉审计（`d777509`），主对话集成提交 `85dfdac`，single-demo 兼容提交 `24409af`，`clear_demo` 新首页导航适配 `5983b86`，clear-demo Tab 预算 `dc51642`。
  - Workspace 合入 P5 两分支与 P6-E 公开展示文档（`c2a32ba`、`cee3d93`、`26f8f47`、`97ff1d7`），采纳 wt-17 未提交品牌返工到 `fe5ce38` 并重跑品牌重建。
  - 静态站点白名单扩展为 33 文件（12 基础 + `gallery/` 21）；新增 `ui-tokens.css`、`home.css`、`gallery/`；`tests/gallery_site.py` 纳入 Pages 工作流。
- 当前主对话职责：等待 Orca gs-lead 独立验收反馈；在反馈前不启动下一阶段，不清理工作树或删除原始证据。

## 工作树最终状态

| 身份 | 仓库 | 路径 | 分支 / HEAD | 状态与清理建议 |
| --- | --- | --- | --- | --- |
| P6-A 首页 | Lab | `.worktrees/p6-lab-home` | `p6-lab-home` / `9d21e6b` | 已合入 Lab main；工作树干净；可安全清理候选（需负责人确认） |
| P6-B UI | Lab | `.worktrees/p6-lab-ui` | `p6-lab-ui` / `3eb89ad` | 已合入 Lab main；干净；可安全清理候选 |
| P6-C 画廊 | Lab | `.worktrees/p6-lab-gallery` | `p6-lab-gallery` / `a77b8dc` | 已合入 Lab main；干净；可安全清理候选 |
| P6-D 审计 | Lab | `.worktrees/p6-lab-visual-qa` | `p6-lab-visual-qa` / `d777509` | 已合入 Lab main；干净；可安全清理候选 |
| P5 品牌返工 | Workspace | `.worktrees/wt-17` | `p5-social-preview` / `cee3d93` + 4 项未提交返工 | 返工文件已复制采纳到 Workspace `fe5ce38`；wt-17 本身未修改、未清理，保留原始未提交证据；**未获负责人确认前不删除/不重置** |
| P5 Release 记录 | Workspace | `.worktrees/wt-19` | `p5-github-release` / `c2a32ba` | 已通过 `p6-workspace-public` 合并进 Workspace main；干净；可安全清理候选 |
| P6-E 公开导航 | Workspace | `.worktrees/wt-24` | `p6-workspace-public` / `97ff1d7` | 已通过 main 快进合入，后由 Workspace 文档提交更新；干净；可安全清理候选 |
| 空闲占位 | Workspace | `.worktrees/wt-20`…`wt-23` | detached `3253e4a` | 干净、无独立成果；保留待负责人确认 |
| 空目录 | Workspace | `.worktrees/wt-1`…`wt-3` | 未注册 | 空目录保留不动 |

其他保留分支：Science `preserved/wsl/feat/verify-streak`、`preserved/wsl/pu-007/package-triplet-check`；Lab `handoff/calibration-redacted`、`handoff/three-mode-redacted`、`preserved/wsl/*`；Workspace `preserved/wsl/*`。本次未删除任何工作树、分支或私有证据。

## 必须保持的边界

- 不修改测量像素、显示几何、校准、作答时序、随机种子、阶梯逻辑、旧存储协议与已验历史导入/导出语义；P6 未改动 Science 与 Lab 的数据/协议/Canvas 测量路径。
- 不发布 Mooncakes、不移动标签/Release、不清理使用中的工作树、不操作本人桌面。
- 浏览器验证只用 WSL Linux 隔离无头 Chromium 临时环境；保留非临床、探索性侧翼间距、合成观察者、无头浏览器≠实体显示器、自动 a11y≠真实读屏等证据边界。
- Lab 静态站点只使用 `/gaborsight-lab/` 子路径相对资源；新增文件必须进入 `scripts/build-site.mbtx` 白名单并通过 `tests/public_demo.py` 与 Pages 验证。

## 下一步

等待 Orca gs-lead 的独立工程/产品体验/视觉审美/赛事复核反馈。若要继续开发，先读 [P6 Orca 交接](handoffs/P6-orca-review.md) 与私有交接目录 `.local/orca-handoff/P6/`，刷新三仓远端后重启计划；未获负责人另行确认前不删除工作树、未合入分支或原始证据，不开始下一阶段。
