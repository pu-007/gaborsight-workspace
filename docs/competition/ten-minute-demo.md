# 十分钟现场演示路线

[赛事目录](README.md) · [三分钟介绍](three-minute-introduction.md) ·
[评审证据导航](evidence-navigation.md) · [Workspace 首页](../../README.md)

先打开[在线 Demo](https://pu-007.github.io/gaborsight-lab/)，在页脚核对部署版本。当前双仓版本为 0.6.1。复跑本页十二月自查时，使用下列固定提交和当时的注册表 Science 0.6.0。[现行安装方法](../releases/README.md#061-清洁修复)

**离线准备**　在 Linux / WSL 准备 MoonBit `0.1.20261218` / RC3、Python 3、Node.js、Linux Chromium Headless Shell 与已构建的 Lab 静态服务。记录当前完整 SHA 和工作树状态。按各节说明在 Science 或 Lab 根目录运行。用全新浏览器上下文导入 Lab 合成备份 `tests/fixtures/backup/current-backup.json`，便于展示多条历史。耗时较长或网络不可用时，改用各节给出的报告与截图。

**十二月演示快照**　12 月 31 日复核的 [Science `28e1445`](https://github.com/pu-007/gaborsight-science/tree/28e1445ff5a4e4ab8091cda8f16daba34616f307) 与 [Lab `02cbff0`](https://github.com/pu-007/gaborsight-lab/tree/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0) 是发布后的源码。现场以 [version.json](https://pu-007.github.io/gaborsight-lab/version.json) 为准。下文单图入口、配置和历史备用图来自 P6 `dc51642`，三图结果图来自 `a7c861e`。两档单图下载复算通过，两档均能检出隐藏结果焦点轮廓的负例。[Lab 反例](acceptance-matrix-lab.md#单图失败与工作流范围) · [0.6.0 安装勘误](../releases/README.md#安装勘误)

## 时间分配总览

| 时间 | 段落 | 打开/执行 | 备用证据 |
|---|---|---|---|
| 0:00–1:00 | 项目是什么 | Workspace 首页、架构图 | `docs/images/architecture.svg`、README |
| 1:00–2:30 | Science 第一张图 | Science 源码根运行 spacing、generate_stimulus | Quickstart 斜向 Gabor 图和预期输出 |
| 2:30–4:00 | 四端与局部渲染 | 换 target 运行 frame；看 benchmark/内存图 | [Science benchmarks](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/benchmarks.md)、benchmark-*.svg |
| 4:00–5:30 | Lab 五种模式与配置 | 打开 Lab 首页、配置页 | [Lab 单图入口图](https://github.com/pu-007/gaborsight-lab/blob/dc51642a6f02f0f83c5c0793de14243a4c234667/docs/images/quality/single-1440x900-dpr1-entry.webp)、[Lab 配置页图](https://github.com/pu-007/gaborsight-lab/blob/dc51642a6f02f0f83c5c0793de14243a4c234667/docs/images/config-page-default.webp) |
| 5:30–7:00 | 校准、作答、历史趋势 | Lab 训练入口或历史路由 | [Lab 历史详情图](https://github.com/pu-007/gaborsight-lab/blob/dc51642a6f02f0f83c5c0793de14243a4c234667/docs/images/history/history-detail-1440.webp)、[Workspace 三图结果图](../images/full-spacing-result.webp) |
| 7:00–8:30 | 备份恢复与下载复算 | `?mode=backup` 或本地 backup 回归 | [Lab 备份测试](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/docs/backup-and-restore.md)、[Lab 合成备份夹具](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests/fixtures/backup/current-backup.json) |
| 8:30–9:30 | MoonBit 类型、证明、AI 反例 | `moon test`/`moonx validation/prove.mbtx`/P3 反例 | proof 文档、质量矩阵、工程案例 |
| 9:30–10:00 | 两个独立消费者 | 运行 `consumers/` 两个模块测试 | [Science 独立消费者](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/independent-consumers.md) |

## 1. 0:00–1:00 项目定位（1 分钟）

从 [Workspace 首页](../../README.md)打开单图。说明 GaborSight 是基于 MoonBit 的跨平台视觉心理物理学实验工具链。Science 生成刺激并控制阶梯。Lab 收集应答，调用已发布的 Science 包更新阶梯，保存并导出实验记录。Workspace 提供路线和复现证据。

[架构图](../images/architecture.svg)保留 12 月 30 日发布的 0.6.0 组合。[当时的联验清单](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/repositories.tsv)与[当前联验清单](../../repositories.tsv)可分别核查。

## 2. 1:00–2:30 Science：从参数到真实 Gabor 图（1.5 分钟）

在 Science 源码根目录（干净克隆或当前工作树，固定 SHA）运行：

```sh
moon run examples/spacing
set -o pipefail
moon run examples/generate_stimulus --target native | python3 validation/frame.py
```

预期看到 `spacing` 第二行：

```text
3 wavelengths at 6 cpd = 0.5 deg
```

以及帧校验末行：

```text
Exact gray8 matches: 42461
```

讲解：同一个“3”在 `Wavelengths(3.0)` 和 `Sigmas(3.0)` 中走不同分支；七个合成
场景的 42,461 个 gray8 字节由独立 Python 参考逐字节匹配，比较的是原始缓冲而非
截图。打开 [Science Quickstart](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/quickstart.md#L56-L71)
里的 `oblique` 图，解释灰度码 `218` 和 `188`。

失败备用：直接打开 [Science 帧示例](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/frame/README.mbt.md) 的图与诊断，或
[Science Quickstart](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/quickstart.md)。

## 3. 2:30–4:00 四端与局部渲染（1.5 分钟）

运行 JS 目标作跨端展示（native 已跑过）：

```sh
moon run examples/generate_stimulus --target js | python3 validation/frame.py
```

预期仍为 `Exact gray8 matches: 42461`；说明 native、JS、Wasm、Wasm GC 共享同一
套测试和生成器契约（四端各 139 项测试）。若要现场展示局部窗口，可运行：

```sh
moon run examples/benchmark --target native --backend native | head -5
```

但该命令耗时较长，演示时优先展示已经生成的
[benchmark 图](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/benchmarks.md)：
`benchmark-backends.svg`、`benchmark-scaling.svg`、`benchmark-memory.svg`。讲解
4K 画布上只生成 512×512 局部窗口、Bayer 相位和局部/全帧一致性的独立审计；强调
这些是开发机性能/内存与公式级审计，不是屏幕发光时序测量。

失败备用：展示 [Science benchmarks](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/benchmarks.md) 的表格和负对照说明。

## 4. 4:00–5:30 Lab 五种模式和配置（1.5 分钟）

打开公开在线 Demo <https://pu-007.github.io/gaborsight-lab/>（首选）或本地已构建
Lab 的 `http://127.0.0.1:4178/`：指出「第一次使用？」说明与快速体验/配置/历史/备份入口、
版本页脚，以及单图、三图（演示与完整实验分开）、清晰图像（演示与完整）、移图、
拥挤中心存在性和拥挤方向识别的入口。
- 打开 `?mode=single&session=a&configure=1`：切换“快速演示 / 标准练习 / 完整流程 /
  自定义实验”，展示参数校验和配置摘要；说明非默认配置保存不可变
  `config_snapshot` 并使用 `:cfg:<fingerprint>` 独立存储键，不会覆盖旧历史。
- 若没有可用服务，打开固定截图：
  [Lab 单图入口图](https://github.com/pu-007/gaborsight-lab/blob/dc51642a6f02f0f83c5c0793de14243a4c234667/docs/images/quality/single-1440x900-dpr1-entry.webp) 和
  [Lab 配置页图](https://github.com/pu-007/gaborsight-lab/blob/dc51642a6f02f0f83c5c0793de14243a4c234667/docs/images/config-page-default.webp)（均在 Lab 仓，链接固定到 Lab `dc51642`）。

三图和清晰图像的演示与完整实验各有协议 ID、存储键和结果字段。短阶梯用于教学。三图调间距只提供探索性估计。

## 5. 5:30–7:00 校准、正式作答、结果、历史和趋势（1.5 分钟）

从 Lab 首页进入单图。合成演示可用卡宽 401 CSS px、视距 500 mm。练习后开始正式题，按 `1` 或 `2` 选择有条纹的时段。连对三次后看对比度变化。举例说明中断后为什么要重试原题。结束时查看阈值或缺失原因，再退出全屏打开历史。

`https://pu-007.github.io/gaborsight-lab/?view=history`（本地：`http://127.0.0.1:4178/?view=history`）

展示含有多条记录的历史中心：按模式/协议/类型/状态/日期筛选、单次详情与阶梯
曲线、趋势分组和条件对照。历史只读展示，不修改旧检查点；不同配置、单位、校准
或类型不会被强行合并为一条趋势。

演示时间不够时，直接打开：
[Lab 历史详情图](https://github.com/pu-007/gaborsight-lab/blob/dc51642a6f02f0f83c5c0793de14243a4c234667/docs/images/history/history-detail-1440.webp)、
[Lab 历史趋势图](https://github.com/pu-007/gaborsight-lab/blob/dc51642a6f02f0f83c5c0793de14243a4c234667/docs/images/history/history-trend-1440.webp)、
[Workspace 三图结果图](../images/full-spacing-result.webp)（三图完整实验 2.738613λ，7 次有效、0 次无效）。
预演准备：在 Lab 根打开 `tests/fixtures/backup/current-backup.json`（合成备份夹具）导入全新上下文，再查看历史趋势，避免现场因为冷缓存或空历史无法展示多条记录。

失败备用：用 `tests/full_modes.py`、`tests/integration_acceptance.py` 的记录和
[Lab 历史文档](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/docs/history.md)。

## 6. 7:00–8:30 备份恢复与下载复算（1.5 分钟）

打开 `https://pu-007.github.io/gaborsight-lab/?mode=backup`（本地：`http://127.0.0.1:4178/?mode=backup`），选择一个合成备份（例如 [Lab 合成备份夹具](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests/fixtures/backup/current-backup.json)；也可先用「备份本地记录」导出当前合成会话再在全新浏览器上下文导入）：

1. 预览显示记录总数、可导入/已存在/冲突/损坏计数；取消不修改任何键。
2. 确认后只写入只读导入命名空间，不覆盖实时训练槽位；再次导入幂等。
3. 在历史中心查看只读记录并导出。另打开 [0.6.1 固定单图下载样例](https://github.com/pu-007/gaborsight-lab/blob/6ef8536578fad01eb49dfc6f2eae13748e142f9d/docs/testing.md#复跑与下载复算)，按 0.2 和 0.4 两次反转手算几何平均，再核对独立重放结果约 0.282843。

命令行备用（在已构建的 Lab 源码根，使用 Linux 无头 Chromium 和 Playwright 1.66.0）：

```sh
moonx scripts/science-stamp.mbtx check-registry "$PWD" "$PWD/_build/science-stamp.json"
python -B tests/quality_all.py "$PWD" "$PWD/_build/backup-demo" \
  --stamp "$PWD/_build/science-stamp.json" --groups backup
```

结果预期：`backup: ok`。展示 [Workspace 备份预览图](../images/backup-preview.webp)（若现场无服务）；
说明导入失败会逆序回滚、隔离原件不进入趋势/恢复、同标识不同内容不覆盖。

## 7. 8:30–9:30 MoonBit 类型、证明和 AI 发现的反例（1 分钟）

在 Science 根运行（或展示已保存结果）：

```sh
moonx validation/prove.mbtx
```

默认数学整数模型的预期结果为 frame 18 + staircase 2 + two_interval 2 = 22 个目标通过。
附加机器整数模型为 19 + 2 + 9 = 30 个目标通过。[两种模型与复测步骤](../moonbit/proof.md)
证明限于前提内的离散规则。浮点精度另做数值对照，Windows 的 harness 异常另记。

再展示 P3 独立验收发现的两个真实问题：Lab 不同标签并发归档时历史索引丢失条目
（已用全局保存锁内归档修复并加入 `quality_tabs.py`）；Science heavy 工作流的
SciPy 管线缺少示例输入、内存探针名称与 Linux 产物不符（已修复并重跑）。强调
“先写失败反例、再修复、后独立复算”的流程，而不是只报测试数字。证据见
[工程案例](../cases/README.md)、[问题簿](../verification/incidents.md) 和
[质量矩阵](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/docs/quality-matrix.md)。

## 8. 9:30–10:00 两个独立消费者（0.5 分钟）

在 Science 的 `consumers/gabor-stimulus-cli` 和 `consumers/psychophysics-sim` 分别
运行（首次需 `moon update`）：

```sh
moon test --deny-warn
```

两个示例在十二月快照中解析注册表 `0.6.0`，分别通过 7 项和 6 项测试。发布后的 Science `f28e559` 将两个示例升级到 `0.6.1`，复跑同样通过。它们是项目自带的独立模块。[旧版记录](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/docs/independent-consumers.md) · [升级复测](https://github.com/pu-007/gaborsight-science/blob/f28e559aacc72cfc012bd106563d82be8cbfacdb/docs/independent-consumers.md)

## 结束口播

刚才我们从一张条纹图开始，选出它出现的时段，跟着每次作答看对比度怎样变化。拿到同一份记录，你也能复算最后的估计。要知道屏幕何时亮起、实际有多亮，还要在设备上测量。
