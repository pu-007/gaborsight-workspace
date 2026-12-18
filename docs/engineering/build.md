# 从干净目录初始化与构建

[工程目录](README.md) · [环境与依赖](../moonbit.md) · [故障处理](troubleshooting.md)

以 Linux / WSL 为基线。需要 Git、Bash、MoonBit RC2、C 编译器、Node.js、Python 3.10+ 和 Z3。仅使用库可直接运行 [Science 快速开始](https://github.com/pu-007/gaborsight-science#readme)。新开发环境在 Workspace 根执行以下步骤。

```sh
moon version --all
scripts/bootstrap.sh
scripts/status.sh
uv tool install z3-solver==4.15.4.0
z3 --version
scripts/verify.sh
```

已有 Z3 时跳过安装。初始化自动核对官方技能，克隆两个独立的 main，默认不拉 Archive。需要历史参照用 `scripts/bootstrap.sh --with-archive`。已有目录若 origin 不匹配会停止，脚本不切分支、不拉取已有仓。`repositories.tsv` 记录联验 SHA，`scripts/status.sh` 显示是否偏离。离线开发在已有完整依赖和技能缓存时可直接使用各仓命令。

## 开发时选择最小运行路径

```sh
moon -C gaborsight-science test staircase --deny-warn
moon -C gaborsight-science run examples/spacing
moon -C gaborsight-lab build
python3 -m http.server 4178 --bind 127.0.0.1 --directory gaborsight-lab
```

访问 <http://127.0.0.1:4178/>。Lab 入口引用 `_build/js/debug/build/cmd/web/web.js`。改 `.mbt` 后重新构建。停止服务用 Ctrl+C。该服务只用于本机，公开部署需独立打包静态文件并处理第三方许可。

## 全量复现

```sh
python3 -m venv .local/qa
source .local/qa/bin/activate
python -m pip install playwright==1.66.0
python -m playwright install chromium
scripts/verify.sh --browser
```

已有本机 Chromium 时可以跳过浏览器下载，执行 `CHROMIUM_PATH=$(command -v chromium) scripts/verify.sh --browser`。基础验证核查格式、构建、测试、Science 后端和接口、证明、独立数值参考、打包清单。`--browser` 另做真实浏览器操作。最后看 `scripts/status.sh`，确认接口差异、未跟踪文件和意外修改。通过此流程不代表已完成跨仓接入。
