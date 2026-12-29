# 从干净目录初始化与构建

[工程目录](README.md) · [环境与依赖](../moonbit.md) · [故障处理](troubleshooting.md)

Linux / WSL 联验需要 Git、Bash、MoonBit、C 编译器、Node.js、Python 3.10+ 和 Z3。当前[联验基线](../../repositories.tsv)使用 `moon 0.1.20261218`、`moonc v1.0.0-rc3`。复现[历史首发](release.md#首次发布)时，用对应记录的工具版本；RC2 和 RC3 生成的 `.mbti` 文件头有差异。仅使用库可直接运行 [Science 快速开始](https://github.com/pu-007/gaborsight-science#readme)。WSL 新开发环境在 Workspace 根执行以下步骤。

```sh
moon version --all
scripts/bootstrap.sh
scripts/status.sh
uv tool install z3-solver==4.15.4.0
z3 --version
scripts/verify.sh
```

已有 Z3 时跳过安装。初始化自动核对官方技能，克隆两个独立的 main，默认不拉 Archive。需要历史参照用 `scripts/bootstrap.sh --with-archive`。已有目录若 origin 不匹配会停止，脚本不切分支、不拉取已有仓。`repositories.tsv` 记录联验 SHA，`scripts/status.sh` 显示是否偏离。离线开发在已有完整依赖和技能缓存时可直接使用各仓命令。

Windows 上用 Git for Windows 和原生 MoonBit 开发。Science 的 native 构建和测试从 MSVC x64 开发环境执行，先确认 `where.exe cl.exe` 和 `where.exe link.exe`，再运行 `moon build --target native` 与 `moon test --target native --deny-warn`。原生实测范围见[进度记录](../../PROGRESS.md#windows-原生-msvc-验证--12-月-29-日)。证明和无头浏览器验收在 Linux / WSL 做。[Science Windows 快速开始](https://github.com/pu-007/gaborsight-science/blob/main/docs/quickstart.md) · [证明](../moonbit/proof.md)

## 开发时选择最小运行路径

```sh
moon -C gaborsight-science test staircase --deny-warn
moon -C gaborsight-science run examples/spacing
moon -C gaborsight-lab build
python3 -m http.server 4178 --bind 127.0.0.1 --directory gaborsight-lab
```

访问 <http://127.0.0.1:4178/>。Lab 入口引用 `_build/js/debug/build/cmd/web/web.js`。改 `.mbt` 后重新构建。停止服务用 Ctrl+C。该服务只用于本机，公开部署需独立打包静态文件并处理第三方许可。

## WSL 无头全量复现

上述本地服务仅供手动预览。自动化在 WSL 内使用 Linux 浏览器，直接运行测试，无需打开个人浏览器或显示窗口。首次安装时在 Workspace 根目录执行以下命令。已有兼容的 Linux Chromium 时可跳过最后一行。

```sh
python3 -m venv .local/qa
source .local/qa/bin/activate
python -m pip install playwright==1.66.0
python -m playwright install chromium
```

使用 Playwright 配套 Chromium 时执行第一条。使用 WSL 发行版安装的 Chromium 时先用 `command -v chromium` 确认路径属于 Linux，再执行第二条。不要指定 Windows 的 `.exe`。变量移除只对本次测试进程生效。

```sh
env -u DISPLAY -u WAYLAND_DISPLAY -u WAYLAND_SOCKET -u XAUTHORITY -u XDG_RUNTIME_DIR -u DBUS_SESSION_BUS_ADDRESS -u MIR_SOCKET -u PWDEBUG -u BROWSER -u CHROMIUM_PATH scripts/verify.sh --browser

env -u DISPLAY -u WAYLAND_DISPLAY -u WAYLAND_SOCKET -u XAUTHORITY -u XDG_RUNTIME_DIR -u DBUS_SESSION_BUS_ADDRESS -u MIR_SOCKET -u PWDEBUG -u BROWSER CHROMIUM_PATH="$(command -v chromium)" scripts/verify.sh --browser
```

仅复现 Lab 预览时，从 Lab 根目录执行 `moon build` 后将上述命令末尾的 `scripts/verify.sh --browser` 换为 `python3 tests/preview.py`。校准测试按该提交的 `docs/testing.md` 运行，同样隔离环境。无头启动失败时记录错误，不切换为有界面模式。

基础验证核查格式、构建、测试、Science 后端和接口、证明、独立数值参考、打包清单。`--browser` 增加无头浏览器操作，仍须按[视觉审核规范](../verification/visual.md)检查截图与元数据。最后看 `scripts/status.sh`，确认接口差异、未跟踪文件和意外修改。真实接入和实机测量分别留证。
