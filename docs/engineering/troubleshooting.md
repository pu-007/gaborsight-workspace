# 故障定位

[工程目录](README.md) · [复盘机制](../agents/maintenance.md)

| 现象 | 先查什么 | 恢复与记录 |
|---|---|---|
| `moon` 与编辑器行为不一致 | `moon version --all`、PATH、MOON_HOME、LSP 所在目录 | 对齐工具链、重开语言服务，记录原始版本 |
| `moon install` 需要 SOURCE | 是否在尝试解析项目依赖 | RC2 下用 `moon update` 和 `moon check`，再核对 `moon tree` |
| 找不到子仓或 origin 不匹配 | `scripts/status.sh`、子仓 `git remote -v` | 检查自定义远端，保留现有分支和修改，缺失时重新初始化 |
| 技能校验不一致 | 对照固定 SHA 和 `diff -qr` 输出 | 保留定制，人工核实后合并或恢复 |
| 证明失败或零目标 | `z3 --version`、包配置和 `.proof.json` | 检查实际命题，未证明不标通过，见[证明指南](../moonbit/proof.md) |
| Playwright 找不到浏览器 | Python 环境、Playwright 与浏览器版本 | 重新安装对应 Chromium 或指定 `CHROMIUM_PATH`，记录实际版本 |
| GitHub TLS 中断或超时 | `git ls-remote`、`gh pr list`、`gh run list` | 延时重试读取。写操作先确认远端结果和 SHA，仍受阻则记录下次检查时间，继续独立任务 |
| Mooncakes 预检被拒 | 登录名、版本是否占用、打包清单 | 由本人恢复登录或处理权限。区分本地打包、服务端预检和真实版本 |
