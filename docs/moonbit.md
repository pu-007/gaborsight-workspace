# MoonBit 工具链、依赖与 AI 工作方法

[文档地图](README.md) · [MoonBit 专项指南](moonbit/README.md) · [发布流程](engineering/release.md)

本页记录 2026-12-18 在 Linux 上实际验证的组合。后续版本以 `moon version --all`、目标仓的清单和本机 `moon ide` 查询为准。新机器按 [MoonBit 官方安装说明](https://www.moonbitlang.com/download) 安装。使用 `moon upgrade` 前确认其他项目的版本要求，升级后重开终端和编辑器语言服务。

| 组件 | 已核对版本与角色 |
|---|---|
| `moon`、`moonrun` | 0.1.20261207，默认 `~/.moon/bin`，本地脚本不覆盖 MOON_HOME |
| `moonc` | v1.0.0-rc2，附带核心库、`moon-ide`、`moon-lsp` 和 `moonfmt` |
| native / JS | GCC 16.2.1，Node.js 26.15.0，本地验证环境，不代表最低要求 |
| 浏览器回归 | Python 3.14、Playwright 1.66.0。可用 `CHROMIUM_PATH` 指向本机浏览器，CI 使用 Playwright 配套 Chromium |
| Science | 仅标准库，默认 native。`--target all` 测试 native、js、wasm、wasm-gc；不推断 LLVM 可用 |
| Lab | JS，直接依赖 `moonbit-community/rabbita@0.18.0`。解析到 `moonbitlang/async@0.22.10`、`moonbitlang/moonback@0.8.11`、`moonbitlang/x@0.5.9`。当日尚无 Science 依赖，后续[接包与复验](../tasks/history/GS-014.md#lab-接包与单图复验) |

## 查清依赖再修改

在模块目录执行 `moon update` 刷新索引，`moon tree --json` 查看解析版本。`moon tree --package --target js --json` 显示包级导入。`moon search rabbita --limit 5` 与 `moon view moonbit-community/rabbita --versions` 核对候选，阅读 Mooncakes 元数据、源码和许可证。`moon add` 会改变依赖，必须在负责的分支操作。当前 `moon install` 安装可执行工具，普通项目直接 `moon check` 即可解析依赖。缓存 `.mooncakes/`、`.repos/` 与 `_build/` 留在本机。

不要从旧博客照搬 `.json` 清单。RC2 用 `moon.mod` 和 `moon.pkg`。`name` 与导入路径相符，跨包用 `@别名`。可执行包用 `pkgtype(kind: "executable")`。依赖限制后端时在包中声明 `supported_targets`。用 `moon ide doc` 查询符号，`moon doc --serve` 才是预览生成文档的用途。

## 给 Agent 的最短复现路径

| 任务 | 操作与产出 |
|---|---|
| 找 API | `moon ide outline` 看包结构，再用 `moon ide doc` 和 `peek-def` 查签名。只转交有关的定义与调用点 |
| 核对影响范围 | `moon ide find-references ... --json` 区分测试和生产调用。`moon ide analyze` 只统计本模块可见的使用者，下游还需另查 |
| 修计算错误 | 写能失败的解析算例，保存失败位置。修正后跑窄测试及四端回归，补文档测试。例见 Science 的 `spacing_test.mbt`，极小负数乘法可能产生负零，需先查原值 |
| 修改公共接口 | 先写使用方期望调用，核对构造与可见性。`moon info --target all` 比较后端，生成文件使用规范目标。检查 `.mbti` 是否出现意外公开类型 |
| 验证与性能 | `moon coverage analyze` 找未覆盖行。独立报告 CLI、浏览器和设备测量。对热路径用 `moon bench`，报告后端、构建模式、数据规模、预热和多次运行离散度 |
| 自动化 | `moonx path/to/check.mbtx` 运行独立脚本，`----` 包围导入，`fn main` 自动推导异步与错误。子进程分开传可执行名和参数，限制文件和进程权限 |

经核对的[官方 Agent Skills](https://github.com/moonbitlang/skills/tree/964304f806ba0892f2df26bfa41259e1e8116ce4/skills) 可按仓库 README 安装。此工作区本地副本位于 `.agents/skills/`，每次初始化及整体验证都会自动安装缺失项，并核对已有副本。语法与诊断先看 `moonbit-orientation`，项目与命令看 `moonbit-agent-guide`，接口整理看 `moonbit-refactoring`，从规范设计测试看 `moonbit-spec-test-development`。在独立工作树显式传递必要文档，不依赖某个工具自动发现父仓规则。工具输出与实际测试是复核依据。

## 登录和发布

构建、测试、浏览公开包和本地 `moon package --list` 不需要登录。发布前由维护者本人在本机终端依次操作。

```sh
cd gaborsight-science
(umask 077 && moon login)
moon whoami
moon package --list
moon publish --dry-run
```

跟随官方 CLI 的交互完成登录，核对身份与 `pu-007` 命名空间。`moon whoami` 只报告本地登录信息，服务端发布检查以 dry-run 为准。默认凭据由 Moon 管理，见 [CLI 源码](https://github.com/moonbitlang/moon/blob/main/crates/moon/src/cli/whoami.rs)。限制凭据文件为本人可读写，不要把密钥放到仓库、Shell 启动文件、命令参数、工单或聊天中。任何误公开的令牌应立即由所有者在 Mooncakes 撤销。不要把登录或试发布视作正式发布授权。
