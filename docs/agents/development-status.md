# 当前开发状态索引

[开发约定](../../AGENTS.md) · [任务索引](../../tasks/README.md) · [进度](../../PROGRESS.md) · [阶段目标](../../GOALS.md) · [复验基线](../../repositories.tsv) · [P6 任务记录](../../tasks/active/GS-018.md) · [工作树约定](workflow.md)

本页是给后续主对话/接手者的最短恢复入口，只记录当前事实、活动工作树、依赖与
下一步，不替代任务记录和证据。最后核对：2026-12-30（以 Workspace `3253e4a` 为
起点，三仓远端 `origin/main` 已核对）。

## 当前基线

| 仓库 | `main`（实时核对） | 发布状态 |
| --- | --- | --- |
| Workspace | `3253e4a03c42fd5b42a61eb0a92a28d3616bbbb2`（本次状态文档提交在其上） | 无软件版本；记录阶段证据 |
| Science | `dc0dd313d01a21616919078bc8cda85b620ba326` | `0.6.0` 发布源 `9687f4c`，Mooncakes ZIP SHA-256 `3d93a390…64ffc`，annotated `v0.6.0` + GitHub Release 已建 |
| Lab | `48de18a3a90efa7e776783b99bcbd5843ff641f4` | `0.6.0` 发布源 `12fa035`，Mooncakes ZIP SHA-256 `4dcd82a0…97ef5`，annotated `v0.6.0` + GitHub Release 已建；Pages 部署提交 `48de18a` |
| Archive | `4f2a8015618bddd58967801729bee731f097fd1a` | 只读历史 |

在线 Demo：<https://pu-007.github.io/gaborsight-lab/>（`/gaborsight-lab/` 子路径；
静态站点由发布后 `main` 构建，记录只保存在当前浏览器）。禁止再次发布 `0.6.0`、
移动既有标签或改写 Release。

## 当前阶段

- P0–P5 已完成并已推送；Science/Lab `0.6.0` 已发布并部署在线 Demo。
- **P6 产品视觉升级与集成准备进行中**：[GS-018](../../tasks/active/GS-018.md)
  记录任务清单、文件所有权、验收门槛和集成顺序；本轮不实现其他工作树的产品功能。
- 当前主对话职责：等待各任务回交，统一合并、解决冲突、公共路由/CSS/站点构建
  接线、复验、推送 `main`、更新进度/基线/公网验证。

## 活动工作树（逐一核对，状态会变化）

| 任务/分支 | 仓库 | 路径 | 分支 / HEAD | 当前实际状态 |
| --- | --- | --- | --- | --- |
| P5 品牌返工 | Workspace | `.worktrees/wt-17` | `p5-social-preview` / `cee3d93` | 未提交返工 4 文件；**禁止触碰/切换/清理**，等待最终提交 |
| P5 Release 记录 | Workspace | `.worktrees/wt-19` | `p5-github-release` / `c2a32ba` | 干净，待集成；新增 `docs/releases/github/*` |
| P6-A 首页 | Lab | `.worktrees/p6-lab-home` | `p6-lab-home` / `48de18a` | 开发中：改 `main.mbt`、`pkg.generated.mbti`、`index.html`，新增 `home_*.mbt`、`home.css`、`tests/home_browser.py`，未提交 |
| P6-B UI | Lab | `.worktrees/p6-lab-ui` | `p6-lab-ui` / `48de18a` | 干净，暂无改动/提交 |
| P6-C 画廊 | Lab | `.worktrees/p6-lab-gallery` | `p6-lab-gallery` / `48de18a` | 刚启动：未跟踪 `scripts/gallery-assets.py`，未提交 |
| P6-D 视觉审计 | Lab | `.worktrees/p6-lab-visual-qa` | `p6-lab-visual-qa` / `48de18a` | 仅未跟踪 `tests/visual_audit_capture.py`、`tests/visual_audit_gate.py` |
| P6-E 公开导航 | Workspace | `.worktrees/wt-24` | `p6-workspace-public` / `26f8f47` | 已提交 `26f8f47`（含 P5 两分支初版合并），工作树干净；待纳入品牌返工最终 SHA |
| 空闲占位 | Workspace | `.worktrees/wt-20`…`wt-23` | detached `3253e4a` | 干净，保留不动；`wt-1..3` 空目录保留 |

完整所有权与验收门槛见 [GS-018](../../tasks/active/GS-018.md)；各仓开发约定见
[Workspace AGENTS](../../AGENTS.md)、[Science AGENTS](https://github.com/pu-007/gaborsight-science/blob/main/AGENTS.md)、
[Lab AGENTS](https://github.com/pu-007/gaborsight-lab/blob/main/AGENTS.md)。

## 必须保持的边界

- 不修改测量像素、显示几何、校准、作答时序、随机种子、阶梯逻辑、旧存储协议、
  已验历史导入/导出语义。
- 不发布 Mooncakes、不移动标签/Release、不清理使用中的工作树、不操作本人桌面。
- 浏览器验证只用 WSL Linux 隔离无头 Chromium 临时环境；保留非临床、探索性侧翼
  间距、合成观察者、无头浏览器≠实体显示器、自动 a11y≠真实读屏等证据边界。
- Lab 静态站点只用 `/gaborsight-lab/` 子路径相对资源；新增文件必须进入
  `scripts/build-site.mbtx` 白名单并过 `tests/public_demo.py` 与 Pages 验证。
- 公开 `/gallery/` 链接只有在 Lab 部署并完成公网验证后才写入 Workspace 公开页。

## 集成队列（等待回交后）

1. **Lab**：P6-B（token/全局样式）→ P6-A（首页）→ P6-C（画廊）→ 主对话接线
   `index.html` CSS 顺序、`scripts/build-site.mbtx` 白名单、`tests/public_demo.py`
   与 `.github/workflows/pages.yml` → P6-D 最终视觉门禁 → 完整测试/质量矩阵 →
   普通快进推送 `main` → Pages 部署与公网 smoke。
2. **Workspace**：`p5-github-release` `c2a32ba` → `p5-social-preview` 返工最终提交 →
   `p6-workspace-public` 最终提交（含最新品牌 SHA 与文档一致性）→ 品牌重建与链接检查
   → 普通快进推送 `main` → 更新 `PROGRESS.md`、`GOALS.md`、`tasks/README.md`、
   `repositories.tsv` 与本索引。
3. 若主线前进：先核对远端差异、保护其他工作树未提交修改，禁止 force push。

## 下一步

等待负责人提供各并行任务最终提交与交付证据，再按 GS-018 的顺序集成；在此之前
不合并未完成分支，不修改 wt-17/wt-19/wt-24 与 Lab 四个工作树，不执行发布或清理。
