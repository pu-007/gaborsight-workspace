# 包设计、错误与自动化

[MoonBit 目录](README.md) · [语义导航](ide.md) · [官方测试说明](https://docs.moonbitlang.com/en/latest/language/tests.html)

模块在 `moon.mod` 声明版本、仓库、许可证和依赖。含 `moon.pkg` 的目录为编译单元。`.mbt` 文件组织代码，同包共享名字。导入完整包路径，在包配置指定别名，测试依赖用 `for "test"`。启动包用 `pkgtype(kind: "executable")`。RC2 使用文本清单，遇到老项目先在独立分支检查 `moon fmt` 的迁移差异。

- 每个顶层声明用 `///|` 分隔。公开接口的 `///` 用英文写清输入域、单位、返回值、错误和副作用。可运行例子用 `mbt check`。文档示例与 `.mbt.md` 也要经过严格检查。
- 用枚举表示互斥状态。`Spacing` 的构造保留 λ、σ、度，`Streak` 排除了负计数。只在外部可以任意构造时使用 `pub(all)`。需要跨字段约束时隐藏表示并提供检查过的构造函数。
- 用 `let mut` 表示重新赋值。记录的可变字段显式声明。共享数组或 Map 会使旧快照受后续修改影响，保存时验证所有权或复制。状态机通过显式输入推进，不在纯逻辑内部读时间和随机数。
- `Option` 表示正常缺测，非法配置用受检错误和 `raise`，在边界保留失败原因。错误测试必须覆盖意外成功。`moon check --explain` 和 `moon explain --diagnostic 0025` 可定位黑盒测试隐式导入等问题。
- 公开行为优先 `*_test.mbt`，需要访问私有状态再用 `*_wbtest.mbt`。修复先复现失败，再改最小逻辑。`moon test --update` 只在预期快照变化时使用，逐项解释差异。禁止手改 `.mbti` 或直接修改 `.mooncakes`。

## 原生脚本

新工程自动化使用 `.mbtx`。以 `----` 包围包导入，在 `fn main` 调用 `@fs` 与 `@process`。异步和错误由入口推导。`moonx scripts/docs.mbtx` 检查当前 Git 索引，先暂存新增文档。子仓根可执行 `moonx ../scripts/docs.mbtx`。

- 子进程用 `@process.run` 传程序名与参数数组。避免将路径拼成 shell 命令。RC2 默认接受非零退出码。必须显式传入 `accepted_exit_code=code => code == 0` 或检查 `ProcessResult.exit_code`。只对明确可重试的下载接收错误码，并限制重试次数。
- 需要读取输出用 `stdout=Collect` 和 `stdout_text()`。确认所在仓库和临时目标，只回收本次主动创建的临时文件。
- [链接检查](../../scripts/docs.mbtx) 扫描普通行内相对链接，不核实外链、锚点、Mermaid 或所有复杂 Markdown。另在 GitHub 预览核对导航和图。
- 科学独立参考与浏览器自动化保留 Python，以获得独立数值路径和 Playwright。Bash 沿用已有初始化和验证入口。不要把开发工具依赖带进 Science 的运行路径。
