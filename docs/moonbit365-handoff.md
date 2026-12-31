# Windows 与 MoonBit 365 接手

[开发交接](agents/development-status.md) · [任务队列](../tasks/README.md) · [构建环境](engineering/build.md)

## Windows 原生开发环境

在 Windows 原生 PowerShell 中用 Git for Windows 和 MoonBit 365 核对各仓。以下路径按默认目录举例。遇到 `AGENT.md` 检出为单行目标名时直接读 `AGENTS.md`。

```powershell
$ErrorActionPreference = 'Stop'
$Workspace = Join-Path $env:USERPROFILE 'gabor-sight-workspace'
Get-Command git.exe, moon.exe, moonc.exe -ErrorAction Stop | Select-Object Name, Source
git.exe --version
moon.exe version --all
if (-not (Test-Path -LiteralPath $Workspace)) { throw 'Workspace is missing' }
foreach ($Repo in @($Workspace, (Join-Path $Workspace 'gaborsight-science'), (Join-Path $Workspace 'gaborsight-lab'))) {
    git.exe -C $Repo rev-parse --show-toplevel
    git.exe -C $Repo status --short --branch
    git.exe -C $Repo worktree list --porcelain
    git.exe -C $Repo fetch origin main
    git.exe -C $Repo rev-parse HEAD origin/main
}
```

在各自独占树核对未提交改动和主线差异后，按[构建说明](engineering/build.md)执行。Science 原生测试需要 x64 MSVC 开发环境。形式化证明和隔离无头 Chromium 验收在 Linux / WSL 运行。[MSVC 实测](../PROGRESS.md#windows-原生-msvc-验证--12-月-29-日) · [复现环境](engineering/build.md#wsl-无头全量复现)

## 交接快照 · 2026-12-28

[当日原始交接](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/docs/moonbit365-handoff.md)保留脱敏 bundle 摘要、候选分支和复现顺序。三模式焦点阻断与恢复验收见 [GS-014](../tasks/history/GS-014.md#独立复核恢复验收与-science-020-候选--12-月-28-日)。
