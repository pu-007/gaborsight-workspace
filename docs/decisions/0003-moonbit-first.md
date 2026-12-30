# 0003 · 用 MoonBit 描述、运行和验证实验

[决策索引](README.md) · [项目首页](../../README.md) · [开发约定](../../AGENTS.md) · [协作方式](../collaboration.md) · [阶段目标](../../GOALS.md) · [当前进度](../../PROGRESS.md)

2026-12-30 定位调整（P6.2，轮次 `P62-20261230-01`）。补充 [0001 项目边界](0001-scope.md) 与 [0002 验证方式](0002-evidence.md)；涉及产品范围、验证分层和协作表述，不改变版本、发布包或已发布行为。

## 定位

- **Science** 是可独立安装、跨端复现的 MoonBit 视觉心理物理工具箱：公式、单位、刺激、阶梯会话、模拟观察者与拟合在 native、JavaScript、Wasm 和 Wasm GC 上共享同一份 MoonBit 源码与检查。
- **Lab** 是使用已发布 Science 包并实际运行完整训练流程的 MoonBit + Rabbita 应用：配置、校准、练习与正式作答、恢复、历史/趋势、备份和 JSON/CSV 导出都由 MoonBit 状态与消息驱动，科学计算经 Mooncakes 公开 API 调用。
- **Workspace** 组织协议说明、复现方法、决策记录和跨仓证据，记录取舍与验证边界；它是导航与证据层，不成为下游构建前提。

**核心算法与业务规则优先用 MoonBit 表达；验证不能只让同一份实现证明自己。** 生产路径、开发工具与外部参考分层说明，不靠语言占比或代码行数打分；官方也没有声明百分比门槛。独立的 Python 参考实现不削弱这一定位。

## 真实例子：单位、快照与缺失理由

载频 6 cpd 时，侧翼间距“3”可以是 3 个波长（`3 ÷ 6 = 0.5°`），也可以是 3 个高斯包络标准差（σ = 0.7° 时为 `3 × 0.7 = 2.1°`）。`Spacing` 用 `Wavelengths` 与 `Sigmas` 两个分支表达单位，非法输入返回受检错误而不是静默换算。

Lab 的会话快照与尝试编号由 `staircase.Session` 返回的 `Transition` 和主机状态约束：无效尝试保留原因但不推进阶梯，重试沿用同一题计划，校准和配置快照随每次尝试保存。阈值缺失保留具体理由（如 `estimator_unavailable`、`no_valid_responses`、`user_stopped`），不写成 0 或空字符串。Lab 只调用已发布 Science `0.6.0` 的公开接口计算阈值与对比敏感度；导出后的 JSON/CSV 再由另一个独立 Python 实现重放抽题、阶梯、反转和阈值，注入的单字段篡改会被拒绝。

界面同样受这一规则约束：如果白盒格式测试能生成 `0.6°`（3σ）而页面没有显示它，组件测试通过不等于整页通过。P6.1 独立复验发现的训练入口缺题量、角度与探索性说明，以及配置拒绝焦点问题，都按真实浏览器页面修复并用浏览器断言回归，而不是用单元测试代替界面证据。

## 分层与首选做法

| 场景 | 首选做法 | 不得丢失的证据 |
| --- | --- | --- |
| 协议、类型和状态迁移 | MoonBit 原生类型、受检错误、黑盒规格测试，可行时 `moon prove` | 非法输入、中断、恢复和旧版本 |
| 构建、清单、链接、命令行 | 先复用现有 `.mbtx` 脚本；纯数据处理可逐个评估迁移 | 路径、退出码、空选择和同数替换反例 |
| JSON/CSV 契约 | MoonBit 校验产品边界，保留独立下载复算 | 损坏、缺字段、非法阈值、实际下载 |
| 科学数值、像素和拟合 | 保留独立 Python、NumPy、SciPy 参考 | 容差、逐像素核对和故意变异 |
| 浏览器与真实行为 | Playwright 留在测试边界，去重驱动胶水 | 焦点、触摸、导出、旧记录、视觉差异 |
| 生成图版 | 先试纯 SVG 或确定性汇总，不改数学来源 | 坐标、单位、计数守恒、图形实看 |
| 跨仓与一次性赛事任务 | 仅确为跨仓职责才评估归 Workspace | 产品单独 clone 可构建、验证、安装 |

**快照后的试点规则：** 只做有证据且可回退的小改动。选择稳定工具双跑时按相同输入 → 正负例对照 → 结果和退出码一致 → 成本复测 → 切换调用者 → 回归 → 退役旧入口；跨仓迁移或架构调整先报负责人。待实施事项写成计划，不写成成果。

## 语言分账口径（Git blob 字节，按固定提交）

- 以指定提交的 Git blob 为准，避免 Windows 换行扰动；每个文件只归一个主类别，未知单列；分开给出**全仓统计**与**生产路径分账**，列明分母和排除项。不把 Markdown、配置、Python 或生成物改算 MoonBit，不隐藏测试或修改原始记录。
- 与 GitHub Languages API 对照时同时记录读取时间和远端 SHA。2026-12-30 对 Lab 远端 `dc51642` 的 API 数字与本地 Git blob 精确相等：MoonBit `859,495` = `.mbt` 858,254 + `moon.mod`/`moon.pkg` 1,241；Python `863,882`、CSS `123,454`、HTML `62,213`；JavaScript `6,664`。其中 `.mbtx`（211,063 字节）未计入。
- 语法高亮与语言统计是两件事。上游 Linguist `languages.yml` 的 MoonBit 条目只列 `.mbt` 扩展与 `moon.mod`、`moon.pkg`、`pkg.generated.mbti` 文件名；整份文件没有 `.mbtx`。因此真实 MoonBit 脚本 `.mbtx` 漏判有直接证据。只有在这种证明存在时才考虑最窄路径覆盖：Lab 根 `.gitattributes` 使用 `*.mbtx linguist-language=MoonBit`（本地提交 `15fadb6`，`git check-attr` 只作用于 `.mbtx`），Science 按同一规则对齐。生成接口 `pkg.generated.mbti` 首行标明生成物，保持不计入。
- 本地无法运行 `github-linguist` 时不声称已完成本地前后对照；记录 API 和、定义、`git check-attr` 证据与未推送前无法远端复核的边界。推送后以 GitHub Languages API 回查，修正前后列出文件列表和真实效果。
- 历史记录中已发布的 `0.6.0` 仍以发布源与注册表 ZIP 摘要为准；本定位调整不重新发布、不移动标签，也不把本地候选写成已上线。

## 附：2026-12-30 分账摘要（固定提交）

**Lab `73aa49b`（P6.1 本地候选，336 文件 / 15,615,845 字节）：** MoonBit `.mbt` 903,533 字节 70 文件（生产应用 695,182 / 48，白盒测试 208,351 / 22）；`.mbtx` 218,326 / 16（tests 156,956 / 12、scripts 49,024 / 3、docs 12,346 / 1）；生成 `.mbti` 3,753 / 1；`moon.mod`+`moon.pkg` 1,241 / 2；Python 1,049,497 / 37（tests 36 个 1,031,535 + `scripts/gallery-assets.py` 17,962）；CSS 138,618 / 5；HTML 69,357 / 3；JavaScript 8,460 / 1；Markdown 398,044 / 24；JSON 683,981 / 19；光栅图 12,059,807 / 145；SVG 43,780 / 5；YAML 19,335 / 3。生产源码分账：MoonBit 696,423 vs 静态 UI（HTML/CSS/JS）213,058 = 909,481（MoonBit 76.6%）；若把画廊静态资产 654,778 计入分母 1,564,259 则 44.5%。GitHub API（远端 `dc51642`）与本地 blob 精确和：Python 863,882、MoonBit 859,495（`.mbt` 858,254 + 元数据 1,241）、CSS 123,454、HTML 62,213、JavaScript 6,664；`.mbtx` 211,063 未计。Lab 本地提交 `15fadb6` 加 `*.mbtx linguist-language=MoonBit` 后，`73aa49b` 预期 MoonBit 1,123,100（未推送，待远端复核）。

**Science `17e22c5`（E 分账审计点，见 [docs/moonbit-first.md](../../gaborsight-science/docs/moonbit-first.md) 与 [逐文件清单](../../gaborsight-science/docs/moonbit-first-inventory.tsv)）：** Python 47 文件 368,946 字节；MoonBit 家族 196 文件 580,038 字节（含 `.mbtx` 4 文件 43,129 字节、生成 `.mbti`、清单、示例、消费者与证明模型）。GitHub API（远端 `dc0dd31`）MoonBit 352,533 = 本地 `.mbt`/`moon.pkg`/`moon.mod` 464,823 − Linguist `documentation.yml` 排除的 `examples/` 112,290；`.mbtx` 43,129 未计。Science 集成提交 `c2c074c` 对齐同一最窄规则，`ca0bfa3` 预期 MoonBit 395,662、Python 368,946、JavaScript 1,797（未推送，待远端复核）。
