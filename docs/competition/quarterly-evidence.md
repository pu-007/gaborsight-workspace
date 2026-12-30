# 季度评选四维证据对照

[赛事目录](README.md) · [证据导航](evidence-navigation.md) ·
[验收矩阵 Science](acceptance-matrix-science.md) · [Lab](acceptance-matrix-lab.md) · [品牌与封面](../branding/README.md) · [发布与版本](../releases/README.md)

**口径说明（2026-12-30 复核补记）：** 以下四维（工程深度与实现强度、技术贡献与攻关、生态增量、开发与验证能力）按主办方 2026-11-13 官方站点固定源码所支持的历史口径呈现；未重新取得可公开引用的现行 12 月章程全文（匿名访问章程链接跳转飞书登录，当前公开站点只展示六条验收概述），因此不把历史各 25 分权重当作 12 月硬性规则，也不编造官方评分、最终验收、第三方采用或临床
有效性。Science 与 Lab 是两个独立申报项目，下面的贡献分开整理；每条都写出可复跑
入口和未解决限制。

> **2026-12-30 P5 更新：** Science `0.6.0` 与 Lab `0.6.0` 均已正式发布（Lab 发布源
> `12fa035`，注册表 206 文件、SHA-256 `4dcd82a0…`）；Lab 在线 Demo 已部署 GitHub Pages：
> <https://pu-007.github.io/gaborsight-lab/>（自动构建/部署门禁、公网 HTTPS 验证、首页
> 首次使用说明与版本页脚）。下方保留各阶段的方法、数值与限制；Lab 发布与在线 Demo
> 细节见 [GS-017](../../tasks/active/GS-017.md)。两个仓库并已由 P5-B 创建 annotated `v0.6.0` 标签与 GitHub Release（P5 主任务自身未执行 Release 创建），见[发布与版本](../releases/README.md)。

## 一、Science：工程深度与实现强度（25 分维度）

### S1. 单位、误差和抽象类型进入库边界

- **具体问题：** 同一数字在旧版中可能同时表示 λ、σ、度或像素；非法输入容易被
  静默裁剪，跨端浮点误差没有统一边界。
- **技术方案：** `Spacing` 用互斥构造函数区分 `Degrees`/`Wavelengths`/`Sigmas`；
  几何、光度与帧类型使用抽象类型和受检构造函数，错误用带原因的 `suberror`；
  所有输入域和错误在公开签名与文档中说明。
- **关键实现位置：** `spacing.mbt`、`geometry/display.mbt`、`geometry/sampling.mbt`、
  `photometry/contrast.mbt`、`frame/index.mbt`、各包 `*_spec.mbt` 与
  `pkg.generated.mbti`。
- **可复跑验证：** `moon run examples/spacing`；
  `moon test --target all --deny-warn`（四端各 139 项）；`moon test spacing --target all`。
- **实际结果：** 6 cpd 下 3λ = 0.5°、3σ = 2.1°；`spacing` 对照有理数参考最大绝对
  误差 7.4e-17°；非法尺寸、非有限值、不可表示结果返回错误。
- **相对已有方案增加：** 从“注释约定单位”变为编译期分支和受检构造，调用方不能
  把不同量纲混算；同一 API 在四端保持误差边界。
- **尚未解决：** 不证明实验协议或浮点实现的科学正确性；几何/采样只覆盖声明的
  输入域，外部显示设备校准仍需实测。

### S2. 4K 局部窗口、四端一致帧生成和独立帧审计

- **具体问题：** 旧接口为 4K 画布上的小目标请求整帧会超过 4,194,304 像素上限；
  重置局部绘制的 Bayer 原点会悄悄改变灰度；只看截图无法发现字节级差异。
- **技术方案：** 新增按全画布坐标计算的局部窗口 `generate_local_stimulus` 与
  多目标局部布局，保持线性光叠加、一次 sRGB 编码和 Nearest/Bayer 量化；用独立
  NumPy 实现逐像素审计并加入单像素/相位重置负对照。
- **关键实现位置：** `frame/local_frame.mbt`、`frame/index.mbt`、`frame/layout.mbt`、
  `quantization/gray8.mbt`、`examples/frame_audit/main.mbt`、
  `validation/frame_audit.py`、`validation/external_numpy_gabor.py`。
- **可复跑验证：** `moon run examples/generate_stimulus --target all | python validation/frame.py`；
  `python validation/frame_audit.py --target native --negative-controls`（及 `wasm`）；
  `python validation/external_numpy_gabor.py --target native`。
- **实际结果：** 七个合成场景四端逐字节 `Exact gray8 matches: 42461`；NumPy 审计
  11 个场景（native/wasm）max_linear ≤1e-12 且 gray8 零差异；单像素变异和 Bayer
  相位重置负对照分别检出 1 和 1,721 个差异；独立 NumPy 3 场景公式对照通过。
- **相对已有方案增加：** 把“整帧绘制”推进到可复用局部窗口并保留全局坐标语义；
  独立实现与负对照使字节级回归可审计，而不是只比较同实现输出。
- **尚未解决：** JS/Wasm GC 的文件级审计受 `async/fs` 限制，只有四端测试和
  42,461 字节生成器复算覆盖；NumPy 对照是公式/数组级，不是 PsychoPy 或实体
  显示时序测量。

### S3. 确定性试次、阶梯会话、模拟观察者与 Weibull 拟合

- **具体问题：** 旧应用宿主随机状态和部分恢复会丢失重试身份；4 题短阶梯在低
  试次下可能产生不可靠阈值；缺乏可独立复算的拟合和不确定度说明。
- **技术方案：** 显式两时段计划状态（重试复用原计划、重复提交幂等）；几何/线性
  `staircase.Session` 带停止原因和缺失阈值原因；确定性 MINSTD 模拟观察者与网格+
  模式搜索的 Weibull 似然拟合；Z3 证明离散转移和索引契约。
- **关键实现位置：** `two_interval/model.mbtp`/`plan.mbt`、`staircase/model.mbtp`/
  `session.mbt`/`estimate.mbt`、`observer/observer_spec.mbt`、`fit/fit_spec.mbt`、
  `frame/index.mbtp`、`validation/prove.mbtx`。
- **可复跑验证：** `moonx validation/prove.mbtx`；
  `moon run examples/psychometric --target js | python validation/psychometric.py`；
  `moon run examples/staircase_robustness --target all | python validation/staircase_robustness.py`；
  可选 `moon run examples/psychometric | python validation/external_scipy_fit.py`。
- **实际结果：** 四端各 139 项测试；22 个证明目标通过（frame 18、staircase 2、
  two_interval 2）；psychometric 输出 7 次模拟试次、192 条观测、阈值约 0.476011；
  稳健性模拟中基线短线性配置 158/200、RMSE 0.0667，research-linear-30 191/200、
  RMSE 0.0623，research-linear-60 199/200、RMSE 0.0420；SciPy 同一目标对照
  logL 差 2.94e-12、阈值差 9.62e-8。
- **相对已有方案增加：** 把“固定四题”变成可停止、可解释、可重放的会话接口；
  用已知观察者和独立优化器量化短协议的偏差，公开说明它不是可靠临床测量。
- **尚未解决：** 模拟观察者只描述给定 Weibull 模型，不代表真实被试；置信区间、
  多阶段自适应和长期宿主编排未实现；证明不覆盖浮点误差和科学假设。

### S4. 双语可验证文档、基准与独立消费者入口

- **具体问题：** 科学库常把示例、公式和性能数字散落在 README，版本升级后链接、
  表格和示例容易失真；外部使用者不知道公开 API 是否足够完成真实任务。
- **技术方案：** 以 Quickstart/User Guide/API Reference/Examples Gallery/Methods &
  Validation 五类任务组织英中文文档，建立链接/锚点/图/表格/代码块/翻译对校验；
  17 场景 benchmark + 内存探针；两个独立消费者模块已切到通过已发布 `0.6.0` 包构建（0.5.0 兼容记录保留）；
  heavy 工作流覆盖外部 NumPy/SciPy 和内存套件。
- **关键实现位置：** `scripts/docs.mbtx`、`docs/translations.tsv`、`docs/topics.md`、
  `validation/benchmark.py`/`benchmark_figures.py`、`validation/memory_suite.py`、
  `consumers/gabor-stimulus-cli/`、`consumers/psychophysics-sim/`、
  `.github/workflows/ci.yml` 与 `heavy.yml`。
- **可复跑验证：** `moonx scripts/docs.mbtx`；`python validation/benchmark_test.py`；
  `moon run examples/benchmark --target native --backend native | python validation/benchmark.py`；
  `P3` 干净环境 `moonx scripts/release.mbtx check`（本地，不上传）；消费者目录
  `moon test --deny-warn`。
- **实际结果：** 文档检查 0 错误（80 个 Markdown、1,633 条本地链接、57 张图、
  138 个锚点、84 张表、232 个代码块、27 对翻译）；benchmark 校验器 23 项正负例；
  四端 17 场景数据与探针一致；两个消费者分别通过 7/7 与 6/6 项自身测试；P3
  发现并修复 heavy 的 SciPy 输入管线和 Linux 内存探针产物名。
- **相对已有方案增加：** 读者可以从干净 Git 检出按文档跑通计算、视觉图和独立
  复算；性能和内存数字区分进程峰值、V8 堆与理论字节点载荷，不混写成一个“内存”。
- **尚未解决：** 消费者是项目自带示例，不是第三方采用；外部 SciPy/内存/扩展
  benchmark 在手动 heavy 工作流，不随每次 push；`photometry.contrast_sensitivity`
  已于 2026-12-30 随 `0.6.0` 正式发布并可由公开包调用。

## 二、Science：技术贡献与攻关（25 分维度）

### S5. 用独立参考和形式化契约把“看起来对”变成可审计

- **具体问题：** 科学软件容易只给演示图或自洽测试；离散规则和浮点/像素输出
  混在一起，错误很难定位，也不适合多模型协作。
- **技术方案：** 将规则分到证明契约（`*.mbtp`）和运行时状态机，浮点和像素对照
  独立 Python/NumPy 参考；每个验证器同时检查正例和负例/篡改；benchmark 校验器
  检查 schema、探针和统计一致性；在正确性之外记录性能/内存平台与限制。
- **关键实现位置：** `frame/index.mbtp`、`staircase/model.mbtp`、
  `two_interval/model.mbtp`、`validation/benchmark_test.py`、
  `validation/frame_audit.py`、`docs/proof.md`、`docs/benchmarks.md`。
- **可复跑验证：** `moonx validation/prove.mbtx`；
  `python validation/benchmark_test.py`；
  `python validation/frame_audit.py --target wasm --negative-controls`。
- **实际结果：** 22 个 Z3 目标通过；benchmark 23 项正负例通过；帧审计负对照
  检出单像素和 Bayer 相位错误；SciPy 同目标 logL 差 2.94e-12，满足 1e-9 容差。
- **相对已有方案增加：** 不是单一“测试数”堆叠，而是可分别复跑、可定位错误类型
  的多层证据；失败样本和旧基线保留在 Workspace，允许独立复核者先推导再读实现。
- **尚未解决：** 证明/参考仍受工具链（Windows `moon prove` harness 异常）和
  模型假设限制；外部参考不能替代显示设备和真实被试验证。

## 三、Science：生态增量（25 分维度）

### S6. 一个可独立接入、跨端且有真实下游的 MoonBit 科学库

- **具体问题：** MoonBit 生态有图像处理和信号变换包，但缺少从显示几何、物理
  单位到刺激生成、阶梯估计和拟合的完整视觉心理物理基础库。
- **技术方案：** 模块拆分为 `geometry`、`photometry`、`quantization`、`gabor`、
  `frame`、`tumbling_e`、`crowding`、`moving_gabor`、`two_interval`、`staircase`、
  `observer`、`fit`；根包保持零外部依赖；通过 Mooncakes 发布并提供中英文文档、
  示例和独立消费者；Lab 作为同一作者的真实下游按版本消费公开包。
- **关键实现位置：** 各根目录包与 `moon.pkg`、`moon.mod`、`docs/independent-consumers.md`、
  `consumers/`；Lab `moon.mod` 固定 `pu-007/gaborsight-science@0.6.0`，构建时用
  `scripts/science-stamp.mbtx` 核对 ZIP SHA-256。
- **可复跑验证：** 在临时消费者模块执行
  `moon add pu-007/gaborsight-science@0.6.0` 后运行间距示例；
  `moonx scripts/release.mbtx verify 0.6.0`（只读回查）；两个 `consumers/` 的
  `moon test --deny-warn`。
- **实际结果：** Mooncakes 已按版本发布 `0.1.0`→`0.6.0`（Science 0.6.0 源提交 `9687f4c`，ZIP SHA-256 `3d93a390…64ffc`，362 文件；Lab 0.6.0 源提交 `12fa035`，206 文件、SHA-256 `4dcd82a0…`；均独立 verify 与全新消费者安装通过）；
  已发布 Lab `0.6.0` 通过公开包运行五种模式、保留旧版本只读入口，并调用 `photometry.contrast_sensitivity`；
  在线 Demo <https://pu-007.github.io/gaborsight-lab/> 已部署 GitHub Pages 并通过公网浏览器验证；
  Science `0.6.0` 四端 139/139，两个消费者在注册表 `0.6.0` 上分别 7/7 与 6/6；WSL 独立来源戳复验 `3d93a390…64ffc`。
- **相对已有方案增加：** 提供的是可被其他 MoonBit 程序按需导入的库接口，不是只能
  在 Lab 内运行的一段页面代码；中英文文档、示例和两个独立消费者降低接入成本。
- **尚未解决：** 尚无外部第三方采用记录；Science 与 Lab `0.6.0` 已发布，在线 Demo 已部署，但真实第三方采用与实体显示器/临床验证仍需独立用户和实测；在线 Demo 为静态站点，不与源码包逐字节相同。

## 四、Science：开发与验证能力（25 分维度）

### S7. 多环境分层验证与 AI 协作可复算流程

- **具体问题：** 一个跨 native/JS/Wasm/Wasm GC 的库需要同时处理 Windows 原生
  编译、Linux 证明、浏览器/Node 运行时和外部优化器；单靠一个平台或一次 CI
  容易漏掉平台差异。
- **技术方案：** Windows MSVC 原生构建/测试、Linux/WSL RC3 四端与证明、CI 四端
  测试/帧/参考/消费者、手动 heavy 外部 NumPy/SciPy/内存、生成式 `.mbti` 检查；
  Workspace 记录固定 SHA、失败输入、命令、容差、未验证条件；AI Agent 分实现/
  复核/视觉/数值角色并限制唯一写入者。
- **关键实现位置：** `.github/workflows/ci.yml`、`heavy.yml`、`scripts/release.mbtx`、
  `docs/maintenance.md`、`docs/quickstart.md`、Workspace `AGENTS.md` 与
  `docs/collaboration.md`。
- **可复跑验证：** Windows MSVC `moon test --target native --deny-warn`；WSL
  `moon test --target all --deny-warn`；`moonx scripts/release.mbtx check`（P3
  本地，不上传）；`moonx scripts/docs.mbtx`；CI 对应提交运行记录。
- **实际结果：** P3 在全新克隆/全新 Moon home 下，WSL RC3 四端各 139/139、证明
  22 目标、23 项 benchmark 校验、六个教程和关键示例独立复算、两个消费者、帧审计
  与 heavy 管线复跑通过；Windows MSVC 复跑 139/139、帧 42,461 字节通过；本地
  候选 ZIP 检查见[发布检查记录](../../PROGRESS.md)（P3 实际结果在 Workspace
  `PROGRESS.md` / GS-015 记录）。
- **相对已有方案增加：** 验证不是只在一个开发目录里跑一次，而是可从公开 GitHub
  固定提交用全新环境和空缓存复现；失败后保留反例、修复提交和重跑证据。
- **尚未解决：** Windows 不能运行 `moon prove`；外部 SciPy/内存/扩展 benchmark
  不在默认 push CI；实机亮度/时序、真实读屏、外部第三方采用和 PsychoPy/
  Psychtoolbox 同口径对照仍未验证。

## 二、Lab：工程深度与实现强度（25 分维度）

### L1. 五种训练模式的统一宿主：校准、练习、正式作答和恢复

- **具体问题：** 旧版将五种训练、显示和存储混在一起；窗口失焦、超时、刷新、
  保存失败会被当成答错或丢失；4K 画布上只画局部但容易出现尺度错误。
- **技术方案：** 用 `Msg`/纯状态转移表达阶段与事件；全屏校准同时校验 CSS/缓冲
  尺寸、DPR、卡宽和视距；练习独立不写正式记录；每次尝试记录校准 epoch、计划、
  无效原因和阶梯转移；局部帧只生成 512×512；停止/刷新/失焦可恢复原计划。
- **关键实现位置：** `cmd/web/main.mbt`、`calibration.mbt`、`display.mbt`、
  `trial.mbt`、`trial_browser.mbt`、`trial_spec.mbt`、`single_training.mbt`、
  `triplet_training.mbt`、`clear_training.mbt`、`moving_training.mbt`、
  `crowding_training.mbt`、`protocol_copy.mbt`。
- **可复跑验证：** `moon test --deny-warn`（93 项 JS 测试）；
  `python tests/preview.py`；`tests/full_modes.py`（四完整模式×两档视口）、
  `tests/full_mode_edges.py`（中断/零有效/上限/重复按键）、
  `tests/quality_resilience.py`、`tests/clear_demo.py --combined`。
- **实际结果：** 五模式及方向识别可走完校准、练习、正式作答、失焦/超时/重载
  恢复、结果、历史和 JSON/CSV 下载；四完整模式在 1440×900 DPR1 与 1920×1080
  DPR2 完成 7 次有效到 2 次反转并独立复算；零有效/反转不足返回明确缺失原因而
  不伪造阈值；390×844 缓冲不足显示 ≥512 像素提示。
- **相对已有方案增加：** 把“训练页面”提升为可审计的试次宿主，记录观看条件与
  每次尝试，支持恢复而不重复计分；同一代码路径服务五种模式与完整实验。
- **尚未解决：** 短协议是流程/教学配置；侧翼间距为探索性估计；无头 Chromium
  不等于实体显示器，真实亮度、发光时序、读屏和临床效果未验证。

### L2. 配置、不可变快照和历史身份

- **具体问题：** 参数改动若覆盖旧记录会破坏历史可比性；自定义配置的存储键和
  历史身份若依赖当前草稿，会在重开页面或切换配置后读错记录；趋势可能把不可比
  条件合并。
- **技术方案：** 快速演示/标准练习/完整流程/自定义四类预设；输入校验不静默裁剪；
  非默认配置保存不可变 `config_snapshot` 并使用 `:cfg:<fingerprint>` 独立键；
  已有会话锁定快照，修改需显式新建配置并保留旧历史；历史从记录内快照和归档键
  重建配置身份，不读当前草稿；趋势按协议/版本/单位/频率/配置/校准/类型分组。
- **关键实现位置：** `cmd/web/experiment_config.mbt`、`experiment_config_view.mbt`、
  `persistence.mbt`、`history_normalize.mbt`、`history_analysis.mbt`、
  `history_store.mbt`。
- **可复跑验证：** `moon test --deny-warn`；
  `python -B tests/quality_all.py "$PWD" "$PWD/_build/config-all" --stamp stamp.json --groups config,history,integration`；
  `tests/integration_acceptance.py` 场景 A（配置→实验→历史→导出→改草稿）与
  B（多次趋势、缺失阈值、演示/探索性记录），`tests/config_browser.py`。
- **实际结果：** 自定义 3.5 cpd 单图记录产生独立 `:cfg:` 键和快照；改当前草稿
  后旧历史字节与阈值不变；趋势只连接同组记录、缺失阈值列入“未纳入趋势”而不
  补零；历史详情显示配置、校准和阶梯曲线；重导出与归档字段一致。
- **相对已有方案增加：** 配置不再是覆盖式全局表单，而是带身份和快照的数据；
  历史中心成为只读、可筛选、可解释的长期记录入口，并与备份/导入共享校验。
- **尚未解决：** 指纹是内容标识而非密码学真实性证明；仅当前浏览器本地存储，
  未实现跨设备同步或多用户数据库；真实长期训练和外部纵向数据未验证。

### L3. 历史归档、趋势与本地备份 v1 的事务/冲突语义

- **具体问题：** 双槽检查点不足以保留长期历史；备份导入若直接覆盖会破坏实时
  记录；损坏/不支持的记录若静默丢弃会丢失原件；多次导入和写失败可能造成半写入。
- **技术方案：** 不可变归档记录 + 派生索引，先记录后索引；索引损坏不覆盖并只读
  展示有效检查点；备份 v1 导出当前/归档/导入记录，导入前校验预览、可取消，只写
  只读导入命名空间；内容指纹 `record_id` 去重，同标识不同内容冲突不覆盖；未验证
  原件隔离到 `backup-opaque`；任意写失败逆序回滚并报告残留；独立参考重放导出。
- **关键实现位置：** `cmd/web/history_store.mbt`、`history_types.mbt`、
  `history_analysis.mbt`、`backup_format.mbt`、`backup_build.mbt`、
  `backup_import.mbt`、`backup_view.mbt`、`backup_store.mbt`。
- **可复跑验证：** `tests/backup_browser.py`、`tests/backup_reference.py`、
  `tests/history_browser.py`、`tests/integration_acceptance.py` 场景 C；
  P3 新增同内容标识不同内容冲突与隔离原件写入失败回滚浏览器用例。
- **实际结果：** 当前/旧版/不完整/演示记录在预览中分别标记可导入、已存在、重复、
  冲突、不支持或损坏；取消和重复导入不改变存储；中途配额失败回滚全部已写键，
  解除后可重试；隔离原件不进入历史/趋势；新上下文迁移导入 13 条并逐条保留。
- **相对已有方案增加：** 把一个浏览器演示升级为有明确测试/数据/恢复契约的本地
  备份系统；损坏和冲突不再被静默覆盖，所有恢复步骤有可复跑证据。
- **尚未解决：** 仅 localStorage、单浏览器配置；不提供加密、签名或云端保管；
  导入是整文件校验，不是大规模数据库事务；未做真实用户长期数据评估。

### L4. 跨标签保存协调与 P3 并发反例

- **具体问题：** 多标签打开同一会话时旧页可能覆盖新尝试、回滚结束状态或复活
  已结束会话；P3 还发现不同槽位并发归档时两个标签都读旧索引，导致历史索引
  丢失一条记录；页面卸载时又无法等待异步锁。
- **技术方案：** `LabSession` 保存 `base_raw`；`commit_trial_checkpoint` 在全局
  独占 Web Locks 内比较当前原文、写入、回读并调用归档回调，成功才更新索引；
  同值幂等、异值冲突；`storage` 事件冻结旧页并显示重载按钮；无 Web Locks 退化
  为同步比较/回读；`pagehide` 设卸载标志走同步比较写入以保留 `FocusLost`；
  归档索引 merge-before-write 在保存锁内执行。
- **关键实现位置：** `cmd/web/persistence.mbt`、`trial_browser.mbt`、`display.mbt`、
  `history_store.mbt`、`training_checkpoint.mbt`。
- **可复跑验证：** `python -B tests/quality_all.py "$PWD" "$PWD/_build/tabs-all" --stamp stamp.json --groups tabs`
  （自动加 `--expect-fixed`）；`tests/integration_acceptance.py` 场景 D；
  P3 新增 4 个反例：并发归档索引、`pagehide` 与延迟异步保存竞争、禁用 Web Locks、
  丢失 `storage` 事件。
- **实际结果：** 11 个跨标签场景全部通过：旧页不能覆盖/回滚/复活，重复保存幂等，
  异槽下载复算通过；强制旧索引屏障下两个归档条目都进入索引；`pagehide` 保留
  一条 `FocusLost` 且另一标签异步保存显示冲突；无 Web Locks 和丢失事件时仍拒绝
  旧页写入；P2 历史失败报告保留并按修复后契约断言。
- **相对已有方案增加：** 不重建存储架构，在最小写入点补齐跨标签一致性并让并发
  风险成为可强制复现的浏览器门禁；即使锁/事件/env 退化也不静默覆盖。
- **尚未解决：** 无头 Chromium 同上下文不能替代实体显示器上的物理多窗口焦点；
  无 Web Locks 降级不是真正原子 CAS，仍依赖存储事件与写后回读；未验证跨浏览器
  厂商差异和浏览器崩溃恢复。

## 三、Lab：技术贡献与攻关（25 分维度）

### L5. 可恢复试次状态机与“无效尝试不推进阶梯”

- **具体问题：** 用户刷新、失焦、超时、保存失败时，旧实现可能把无效呈现当成
  答错，或覆盖原题/重复计分；窗口切换会导致只看到两个时段之一。
- **技术方案：** 纯函数状态转移记录阶段、计划、尝试 id、校准 epoch、事件原因、
  阶梯转移和估计；无效回答单独保存，重试复用原计划但新尝试号；练习与正式隔离；
  保存失败保持 pending 并可键盘重试；失焦/全屏/DPR/视口变化使校准失效并明确
  记录。
- **关键实现位置：** `trial.mbt`、`trial_spec.mbt`、`trial_browser.mbt`、
  `single_session.mbt`、`session_history.mbt`、`training_checkpoint.mbt`。
- **可复跑验证：** `moon test --deny-warn`；
  `tests/full_mode_edges.py`；`tests/quality_resilience.py`；
  `tests/clear_demo.py --combined`；`tests/recompute_single_session.py`。
- **实际结果：** 零有效与反转不足会话停止后阈值缺失且导出原因正确；重复按键只
  提交一次；DPR/视口变化产生 `CalibrationChanged` 并重校准重试同计划；保存失败
  不修改旧记录，重试恰好写入一次；下载 JSON/CSV 被独立 Python 重放并通过单字段
  篡改负例。
- **相对已有方案增加：** 将“软件界面”变成可独立测试的试次状态契约；每条无效
  原因、恢复和保存失败都有代码路径和浏览器回归，而不是只靠人工体验。
- **尚未解决：** 真实浏览器/屏幕的发光时序、输入延迟和实体多窗口焦点未测；
  不能把软件事件时间当作显示测量。

## 四、Lab：生态增量（25 分维度）

### L6. 真实下游 + 可复用 Rabbita 工程样本

- **具体问题：** 一个库如果只有自测而没有真实应用消费，很难知道接口是否足够；
  MoonBit 生态也缺少带校准、恢复、持久化和可访问性证据的完整 Web 应用样本。
- **技术方案：** Lab 通过 Mooncakes 依赖 Science `0.6.0`，用来源戳核对实际 ZIP；
  只通过公开 API 调用几何、刺激、阶梯、拥挤/移图协议；保留旧会话只读入口和
  版本迁移；把配置、历史、备份、跨标签桥接拆为同包模块和独立测试；文档给出
  从构建、无头回归到下载复算的完整路径。
- **关键实现位置：** `gaborsight-lab/moon.mod`、`cmd/web/science_build.mbt`、
  `science_stamp.mbt`、`scripts/science-stamp.mbtx`、`docs/testing.md`、
  `docs/history.md`、`docs/backup-and-restore.md`、`docs/quality-matrix.md`。
- **可复跑验证：** `MOON_WORK=off moonx scripts/science-stamp.mbtx check-registry "$PWD" stamp.json`；
  干净环境 `moon update && moon check --deny-warn && moon test --deny-warn && moon build`；
  `python -B tests/quality_all.py ... --groups all`；发布脚本 `check`（不上传）。
- **实际结果：** P4 在 WSL 隔离环境解析注册表 Science `0.6.0`，ZIP SHA-256 为
  `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`（362 文件）；JS 98 项
  测试通过；质量组覆盖跨模式 13 路由、配置/历史/备份、跨标签 11 场景、
  可访问性/视觉/恢复，并复跑单图/三图/移图/清晰图像下载与对比敏感度字段；本地发布检查候选 ZIP 通过（206 文件、4,368,601 字节、SHA-256 `76d2a757…`，见 P4 记录）。
- **相对已有方案增加：** Lab 既是实际应用，也是可阅读的 Rabbita 工程范例：展示
  如何划分纯状态、浏览器适配器、持久化冲突和可验证恢复，而不是把逻辑堆在组件里。
- **尚未解决：** 是同一作者的下游，不等同外部第三方采用（P4 时点记录：站点未部署、候选未发布；P5 已发布并部署，见本节补充）；
  真实读屏和长期用户研究未做。

## 五、Lab：开发与验证能力（25 分维度）

### L7. 无头浏览器质量矩阵与失败驱动回归

- **具体问题：** 浏览器应用仅靠单测或 DOM 断言会漏掉焦点、下载、多视口、多标签
  和视觉回归；测试数字容易掩盖真实交互损坏。
- **技术方案：** 隔离 Linux 无头 Chromium 与临时上下文，键盘/鼠标真实操作并
  读取下载文件；独立 Python 参考逐字段重放 JSON/CSV 并拒绝单字段篡改；质量组
  按 smoke/tabs/integration/config/history/backup/visual/a11y/resilience/cross-mode
  分层，CI 分 job 并保留手动 full；实际查看关键截图，记录未见项。
- **关键实现位置：** `tests/quality_all.py`、`quality_tabs.py`、
  `quality_resilience.py`、`quality_a11y.py`、`quality_visual.py`、
  `quality_cross_mode.py`、`integration_acceptance.py`、`backup_browser.py`、
  `history_browser.py`、`full_modes.py`、`full_mode_edges.py`、CI `ci.yml`/`quality.yml`。
- **可复跑验证：** 干净环境 `python -B tests/quality_all.py "$PWD" "$PWD/_build/quality" --stamp stamp.json --groups all`；
  单独 `--groups tabs --expect-fixed`；P3 重跑全部质量组并补 4 个并发/降级反例和
  2 个备份冲突/隔离回滚反例。
- **实际结果：** 十组质量检查通过；13 路由跨模式下载/重启复算；11 场景并发；
  多视口/4K/200% 缩放/390 窄屏；备份冲突/配额回滚/迁移；损坏索引/损坏记录拒绝；
  实际查看窄屏提示、部分损坏预览和历史趋势图（截图在 `docs/images/history`、
  `docs/images/quality` 等）。CI 在最终提交的 push 工作流要求通过。
- **相对已有方案增加：** 把浏览器交互、数据契约、并发和视觉证据串成可重复门禁，
  失败样本保留为回归；P3 不是重复场景，而是用新反例找到了归档索引并发缺陷并修复。
- **尚未解决：** AX 自动检查不等于真实读屏；无头 Chromium 不等于实体显示器；
  手动 `full` 组和部分实机验证不随每次 push；没有真实用户长期训练数据。

## 五、Lab：验证与发布边界（补充）

P5 的 WSL 隔离环境结果：Lab `0.6.0` 已从授权源提交 `12fa035` 发布（206 文件、压缩 4,371,898 字节、SHA-256 `4dcd82a0…`、`created_at` `2026-12-30T05:08:54Z`、依赖 Science `0.6.0`），独立 verify 在全新 Moon home 通过，下载源码构建 `web.js` 3,411,260 字节，`science-stamp check-registry`、`preview.py`、两档 `single-demo` 与独立复算/篡改拒绝通过。GitHub Pages 在线 Demo 已部署至 <https://pu-007.github.io/gaborsight-lab/>（`build_type=workflow`、build/deploy 权限分离、main SHA 门禁、10 文件静态 allowlist、本地子路径/公网 HTTPS 完整浏览器回归；205 请求同源 GET、无上传；截图实际查看）。P4 的 JS 98/98、质量十组、十组质量矩阵、旧版本兼容与独立复算记录保留。跨标签浏览器证据限同一个隔离
Chromium 上下文；AX 报告明确 `screen_reader: NOT RUN`；所有夹具和截图为合成
数据。GitHub Pages 可能保留访问日志，同一 github.io 账号项目共享 origin；P5 主任务自身未创建 GitHub Release/标签，随后 P5-B 已创建两仓 annotated `v0.6.0` 标签与 GitHub Release（见[发布与版本](../releases/README.md)）；未改权限/可见性。
