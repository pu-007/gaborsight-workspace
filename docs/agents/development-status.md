# 当前开发状态索引

[开发约定](../../AGENTS.md) · [任务索引](../../tasks/README.md) · [进度](../../PROGRESS.md) · [阶段目标](../../GOALS.md) · [复验基线](../../repositories.tsv) · [P6 任务记录](../../tasks/active/GS-018.md) · [P6.1 集成记录](../../tasks/active/GS-019.md) · [P6.2 集成记录](../../tasks/active/GS-020.md) · [P6 Orca 交接](handoffs/P6-orca-review.md) · [工作树约定](workflow.md)

本页是给后续主对话/接手者的最短恢复入口，只记录当前事实、活动工作树、依赖与下一步，不替代任务记录和证据。最后核对：2026-12-30。P6 已完成集成、联合验证、主线推送与 GitHub Pages 部署；P6.1 已在 Lab/Workspace **本地**完成集成与完整回归（Lab 本地 `main` `73aa49b`，未推送、未部署）；P6.2 已在 Lab/Science/Workspace **本地**完成五线集成、README 配图、语言审计与完整回归（Lab 本地 `1ad8a5e`、Science 本地 `b9a7f75`，均未推送、未部署），等待负责人复核与推送授权。

## 当前基线

| 仓库 | `main`（实时核对） | 发布状态 |
| --- | --- | --- |
| Workspace | 本地提交（基于 `b41627b94e144b9715649108292db9080771862c`；最终 SHA 见聊天回复；本地未推） | 无软件版本；记录阶段证据、交接与公开展示 |
| Science | 本地 `main` `b9a7f75949ed75535c64bcc38fb297b44d4dbb18`（**未推送**，领先 `origin/main` 4 个提交）；`origin/main` 仍为 `dc0dd313d01a21616919078bc8cda85b620ba326` | `0.6.0` 发布源 `9687f4c`，Mooncakes ZIP SHA-256 `3d93a390…64ffc`，annotated `v0.6.0` + GitHub Release 已建；P6.2 本地提交 `17e22c5`（图源修正）、`ca0bfa3`（分账文档）、`c2c074c`（`.mbtx` 语言规则）、`b9a7f75`（README 与对比配图），未发布/未移动标签 |
| Lab | 本地 `main` `1ad8a5e1b2f41801da48cb389101339a5d883318`（**未推送**，领先 `origin/main` 25 个提交）；`origin/main` 与 Pages 仍为 `dc51642a6f02f0f83c5c0793de14243a4c234667` | `0.6.0` 发布源 `12fa035`，注册表 ZIP SHA-256 `4dcd82a0…97ef5`（发布不变）；Pages 站点含 `/gaborsight-lab/gallery/`；P6.2 合入 A–E 与主对话提交 `15fadb6`、`3b30381`、`4061ad3`、`57bbbf8`、`0816af7`、`1ad8a5e`，未推/未部署（`/var/tmp/gs-p62-*` 与 `.local/orca-handoff/P62/` 留存证据） |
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
- **P6.1 主对话本地集成已完成（未推、未部署）**：见 [GS-019](../../tasks/active/GS-019.md) 与私有 `.local/orca-handoff/P61/`。
  - Lab 本地 `main` 合入 A 首页 `ab2eb01`（merge `7943c36`）、B 训练 `8c7417e`（merge `04bda15`）、C 画廊 `5f46f86`（merge `cc083dd`）、D 门禁 `d32e057`（merge `5cf58ef`），主对话自有提交 `f831227`（历史趋势/配置拒绝）、`7d469f1`（密集标签抽稀），最终本地集成提交 `73aa49b`。
  - 主对话完成 B 的 `main.mbt` 接线（`training_task_card`、折叠 `training_links`、`training_config_panel`、`session_history` 空态/导出/阻断态、`stop_control`）、旧测试对新首页/折叠导航/空态/退出结果区焦点的适配、D 门禁选择器更新、Workspace 交接命令/现网 SHA/§11.4 与发布验收文档同步。
  - 验证：Windows Lab 单测 105/105、build-site 4/4；WSL 完整质量矩阵十组 ok（268.21s）、`single-demo`/`modes-browser`/`triplet-browser`/`clear_demo --combined`/`full_modes`/`full_mode_edges`/`config_browser`/`build_site_allowlist`/`ui_controls`/`gallery_site`/`public_demo` 与四项下载复算通过；D 门禁 **0 硬失败/254 advisory/329 exceptions**（修前新脚本基线 107 硬失败/748 advisory）。
  - 边界：**未推 Lab/Workspace `main`、未部署 Pages、未发布/移动标签、未改 Science、未删除工作树/分支/私有证据**；`p6-fix-home`、`p6-fix-session`、`p61-lab-gallery-c`、`p6-fix-gates` 工作树与分支保留。
- **P6.2 月赛快照收尾已在本地完成（未推、未部署）**：见 [GS-020](../../tasks/active/GS-020.md) 与私有 `.local/orca-handoff/P62/`。
 - Lab 本地 `main` 合入 A `p62-home`（`517d8ca`→`0db2a58`）、B `p62-session`（`dec6411`→`1e10616`）、C `p62-gallery`（`5885a42`→`ced75a4`）、D `p62-gates`（`f3d6d56`→`ddaa670`），主对话自有提交 `15fadb6`（`.gitattributes`）、`3b30381`（`main.mbt` 接线）、`4061ad3`（Lab README 与配图）、`57bbbf8`（旧跨模式脚本适配）、`0816af7` 与 `1ad8a5e`（恢复固定旧构建 `f43a27ca` 的结果焦点，并让升级套件接受新 UI 紧凑空态，修复 `73aa49b` 后 CI 旧构建与升级步骤会失败的问题），最终本地提交 `1ad8a5e`。
 - Science 本地 `main` 快进合入 E `p62-science`（`ca0bfa3`，含 `17e22c5` 图源修正与审计），主对话自有提交 `c2c074c`（`.gitattributes` 与分账修订）、`b9a7f75`（README 中英文与对比配图），最终 `b9a7f75`。
 - 验证：Windows RC3 Lab 单测 110/110、Science 四端各 139/139，格式/检查/构建/接口无差异；WSL 隔离 Chromium 下 `preview`、`home_fix` 12/12、`home_browser`（10 项）、`ui_controls`、`training_b`、`config`、`gallery_site`、`public_demo`（280 请求）、`single-demo`、`modes-browser`、`triplet-browser`、`clear_demo --combined`、`full_modes`、`full_mode_edges` 与完整十组质量矩阵通过；`visual_audit_gate.py` 0 硬失败/287 advisory/326 exceptions；`gallery-assets.py --check` 17 资产/638,833 字节；同 SHA 干净副本各步骤 exit 0（`modes-browser` 一次拥挤导航 5s 超时，单独重跑、清单与两档复算通过；详见 GS-020）。
 - 边界：**未推 Lab/Science/Workspace `main`、未部署 Pages、未发布或移动标签/Release、未删工作树/分支/私有证据**；`p62-home`、`p62-session`、`p62-gallery`、`p62-gates`、`p62-science` 工作树与分支保留；真实 GitHub 渲染、同 SHA CI、真实读屏与实体显示器未验。
- 当前主对话职责：等待负责人复核 P6.2 本地集成（Lab `1ad8a5e`、Science `b9a7f75`、Workspace 本轮本地提交），并等待推送/部署/清理授权；未获授权前不推送、不部署、不发布、不清理工作树或删除原始证据。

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
| P6.1-A 首页 | Lab | `.worktrees/p6-fix-home` | `p6-fix-home` / `ab2eb01` | 已合入 Lab 本地 `main`（`7943c36`）；干净；**未推**；保留待负责人确认 |
| P6.1-B 训练 | Lab | `.worktrees/p6-fix-session` | `p6-fix-session` / `8c7417e` | 已合入 Lab 本地 `main`（`04bda15`）；干净；**未推**；保留待负责人确认 |
| P6.1-C 画廊 | Lab | `.worktrees/p61-lab-gallery-c` | `p61-lab-gallery-c` / `5f46f86` | 已合入 Lab 本地 `main`（`cc083dd`）；干净；**未推**；保留待负责人确认 |
| P6.1-D 门禁 | Lab | `.worktrees/p6-fix-gates` | `p6-fix-gates` / `d32e057` | 已合入 Lab 本地 `main`（`5cf58ef`）；干净；**未推**；保留待负责人确认 |
| P6.2-A 首页 | Lab | `.worktrees/p62-home` | `p62-home` / `517d8ca` | 已合入 Lab 本地 `main`（`0db2a58`）；干净；**未推**；保留待负责人确认 |
| P6.2-B 训练 | Lab | `.worktrees/p62-session` | `p62-session` / `dec6411` | 已合入 Lab 本地 `main`（`1e10616`）；干净；**未推**；保留待负责人确认 |
| P6.2-C 画廊 | Lab | `.worktrees/p62-gallery` | `p62-gallery` / `5885a42` | 已合入 Lab 本地 `main`（`ced75a4`）；干净；**未推**；保留待负责人确认 |
| P6.2-D 门禁 | Lab | `.worktrees/p62-gates` | `p62-gates` / `f3d6d56` | 已合入 Lab 本地 `main`（`ddaa670`）；干净；**未推**；保留待负责人确认 |
| P6.2-E Science | Science | `.worktrees/p62-science` | `p62-science` / `ca0bfa3` | 已快进合入 Science 本地 `main`；干净；**未推**；保留待负责人确认 |

其他保留分支：Science `preserved/wsl/feat/verify-streak`、`preserved/wsl/pu-007/package-triplet-check`；Lab `handoff/calibration-redacted`、`handoff/three-mode-redacted`、`preserved/wsl/*`；Workspace `preserved/wsl/*`。本次未删除任何工作树、分支或私有证据。

## 必须保持的边界

- 不修改测量像素、显示几何、校准、作答时序、随机种子、阶梯逻辑、旧存储协议与已验历史导入/导出语义；P6 未改动 Science 与 Lab 的数据/协议/Canvas 测量路径。
- 不发布 Mooncakes、不移动标签/Release、不清理使用中的工作树、不操作本人桌面。
- 浏览器验证只用 WSL Linux 隔离无头 Chromium 临时环境；保留非临床、探索性侧翼间距、合成观察者、无头浏览器≠实体显示器、自动 a11y≠真实读屏等证据边界。
- Lab 静态站点只使用 `/gaborsight-lab/` 子路径相对资源；新增文件必须进入 `scripts/build-site.mbtx` 白名单并通过 `tests/public_demo.py` 与 Pages 验证。
- P6.1 未改 Science 或测量像素/显示几何/校准/作答时序/随机种子/阶梯逻辑/旧存储与导出语义；本地 `main` 未推送前不得描述为已上线。
- P6.2 未改 Science 测量算法（仅阶梯稳健性图坐标映射、测试与文档）与 Lab 测量像素/显示几何/校准/作答时序/随机种子/阶梯逻辑/旧存储与导出语义；本地 `main` 未推送前不得描述为已上线。

## 下一步

等待负责人对 P6.2 本地集成的复核，以及推送 Lab/Science/Workspace `main`、触发 Pages 部署与后续清理的明确授权。若要继续，先读 [GS-020](../../tasks/active/GS-020.md)、[GS-019](../../tasks/active/GS-019.md)、[P6 Orca 交接](handoffs/P6-orca-review.md) 与私有交接目录 `.local/orca-handoff/P62/`、`.local/orca-handoff/P6/`、`.local/orca-handoff/P61/`，刷新三仓远端后核对本地内存差异；未获授权前不推送、不部署、不发布、不删除工作树/未合入分支/原始证据，不开始下一阶段。
