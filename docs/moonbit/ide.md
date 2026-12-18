# 让编译器回答 Agent 的问题

[MoonBit 目录](README.md) · [语言与诊断](language.md) · [官方工具链](https://docs.moonbitlang.com/en/latest/toolchain/index.html)

在 Science 根执行。先看结构，逐步把问题缩小到一个符号或一行。下例行号来自 `739eaa0`，修改后先重新取坐标。

```sh
moon ide --help
moon ide outline staircase
moon ide workspace-symbols 'Spacing' --json
moon ide doc 'Double::is_finite' --no-registry
moon ide peek-def 'Spacing::degrees' --json
moon ide hover --loc spacing.mbt:23:17 --json
moon ide find-references 'Spacing::degrees' --json
moon ide codelens spacing.mbt
moon ide analyze
moon ide rename degrees as_degrees --loc spacing.mbt:23
```

1. `outline` 列出顶层声明。`workspace-symbols` 查名称与范围。`doc` 查询公开 API，核心符号可排除远端索引。依赖包从目标项目查询，如 Lab 的 `moon ide doc '@rabbita.create_pure_state' --target js`。
2. `peek-def` 定位源码。`hover` 核实类型、文档和 `raise`。位置从 1 开始。局部变量或同名方法用 `--loc` 区分。`--json` 只对支持的子命令使用，自动化前先看帮助和实际返回。
3. `find-references` 返回生产与测试调用点，包括 `is_test`。`codelens` 提供当前文件的引用视图，`analyze` 汇总公开符号的本模块使用情况。单独的 Lab 仓库不在此索引中，需要检查已发布 API 和真实消费版本。
4. `rename` 默认打印补丁，读过声明、示例、文档和测试后再决定是否 `--apply`。语义重命名不会维护跨仓 URL 或用户代码。执行后必须检查 `moon info` 和文档链接。
5. `moon ide gen-symbols` 将当前包符号写入 `./symbols.jsonl`，用于离线检索。文件可能含路径，留在临时工作树。避免上传整份索引或将过期输出当最新接口。`--no-check` 仅在已经核对同一工作树的编译结果时使用。

交接给下个 Agent 的最小上下文包含目标包、符号路径、实际签名、关键调用、失败例和下一条复查命令。
