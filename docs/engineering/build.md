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

## 单图下载复算

这组命令复跑 Lab 0.6.1 的固定合成会话。按[首页的 Lab 本地构建步骤](../../README.md#快速运行与复现)检出 `6ef8536578fad01eb49dfc6f2eae13748e142f9d`，运行到 `moon build --target js` 即可。脚本会启动自己的回环服务。使用同一套 MoonBit RC3 工具链和注册表缓存，准备 Bash、Python 3.10+、`unzip`、`diff` 和 `sha256sum`。来源戳检查会联网查询 Mooncakes。

### 准备无头浏览器

在 WSL Linux 的 Lab 根目录打开 Bash，激活已装 Playwright 的 Python 虚拟环境。首次使用可在仓库外创建环境，安装配套的 Chromium Headless Shell。

```sh
qa=$(mktemp -d /var/tmp/gs-qa.XXXXXXXX)
python3 -m venv "$qa/venv"
source "$qa/venv/bin/activate"
python -m pip install playwright==1.66.1
python -m playwright install --only-shell chromium
```

在同一个终端设置两个绝对路径。下面的 `CHROMIUM` 采用 Playwright 1.66.1 默认的 Linux x86_64 安装位置。自定义缓存时，按 `python -m playwright install --list` 列出的目录改到实际的 Linux 可执行文件。

```sh
export PYTHON="$(command -v python)"
export CHROMIUM=~/.cache/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell
"$PYTHON" -I -c 'import playwright.sync_api'
"$CHROMIUM" --version
```

### 重放两档单图

下面的命令从已构建的 Lab 0.6.1 根目录运行。`MOON_WORK=off` 让 Lab 解析注册表依赖。校验脚本在私有 `TMPDIR` 中解压 Science，与安装目录逐项比较。先确认来源戳为注册表 `0.6.1`，再用隔离的无头浏览器下载记录并独立重放。

```sh
export MOON_WORK=off
TMPDIR=$(mktemp -d /var/tmp/gs.XXXXXXXX)
export TMPDIR
stamp="$TMPDIR/science-stamp.json"
evidence="$TMPDIR/evidence"
moonx scripts/science-stamp.mbtx check-registry "$PWD" "$stamp"
moonx tests/single-demo.mbtx "$PWD" "$evidence" "$PYTHON" "$CHROMIUM" "$stamp"
"$PYTHON" -B tests/recompute_single_session.py \
  "$evidence/1440x900-dpr1" "$evidence/1920x1080-dpr2" --stamp "$stamp" --mutations
```

两档的 `a.json` 和 `a.csv` 各有 7 次有效作答、1 次中断。两次反转前的对比度为 0.2 和 0.4。会话 b 没有有效作答，`b.json` 的阈值为 `null`，`b.csv` 的 `threshold` 为空字段，`threshold_reason` 均为 `no_valid_responses`。

在 `$evidence` 下按视口查看下载文件、截图和 `frames.json`。首题只生成居中的 512×512 局部帧。在偶数宽高的缓冲上，中心读点沿两轴各偏半个像素。1440×900、DPR 1 的目标读数为 217，1920×1080、DPR 2 为 218，灰底均为 188。[固定版本的复算判据与反例](https://github.com/pu-007/gaborsight-lab/blob/6ef8536578fad01eb49dfc6f2eae13748e142f9d/docs/testing.md#复跑与下载复算)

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
