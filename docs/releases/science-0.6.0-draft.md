# GaborSight Science 0.6.0 发布说明

> **状态：已于 2026-12-30 正式发布到 Mooncakes。** [pu-007/gaborsight-science@0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) 由发布源提交 `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（同提交 CI [52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376)）发布，注册表归档 362 文件、961,355 字节、SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`；发布时间 `2026-12-30T03:27:32Z`，`latest_version` 为 `0.6.0`。P4 发布任务本身未创建 Git 标签或 GitHub Release，也未改其他版本号；随后 P5-B 创建 annotated `v0.6.0` 标签与 [GitHub Release](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0)（标签指向本发布源）；P5 用它构建的 [GaborSight Lab 在线 Demo](https://pu-007.github.io/gaborsight-lab/) 已部署到 GitHub Pages（页面页脚与 `version.json` 显示部署提交和 Science 摘要）。发布记录见 [docs/engineering/release.md](../engineering/release.md#science-060-发布--2026-12-30)；发布后文档/消费者更新提交为 `14b5a68033bdd9eaa85b5d14ef9ef6cadb8faf5c`，P5 补充中英文 README 在线 Demo 入口后的最终 main 为 `dc0dd313d01a21616919078bc8cda85b620ba326`（CI [52688191281](https://github.com/pu-007/gaborsight-science/actions/runs/52688191281) 成功）。

## 版本定位

Science `0.6.0` 在 `0.5.0` 基础上补齐视觉心理物理实验所需的对比敏感度接口、
更完整的教程与独立验证，以及可重复的性能/内存证据。核心定位仍是：不依赖
浏览器、DOM、数据库或宿主时钟的 MoonBit 库，同一套公开接口在 native、JavaScript、
Wasm 与 Wasm GC 四端运行。

## 新增内容

- **新增公开接口 `photometry.contrast_sensitivity(threshold~)`**：对检测阈值
  `C ∈ (0, 1]` 返回 `1/C`，使用受检错误处理非法/非有限阈值和倒数溢出。该接口
  自 `0.6.0` 起可用；已发布 `0.5.0` 不导出它。
- **验证与教程**：增加并同步中英文的六个教程示例（Weibull 曲线、恒定刺激、
  似然诊断、交错条件、采样极限、多频率），每个示例有独立 Python 参考；新增
  20 主题文档索引与文档链接/锚点/表格/代码块/翻译对检查。
- **性能与独立审计**：17 场景帧生成 benchmark、进程内存/JS 堆/理论载荷分离的
  内存套件、NumPy 11 场景帧审计与负对照、可选 SciPy 同目标似然对照；新增
  `validation/benchmark_test.py` 的 23 项正负例 schema/探针校验。
- **独立消费者**：`consumers/gabor-stimulus-cli` 与 `consumers/psychophysics-sim`
  两个独立 MoonBit 模块，已切换为通过注册表 `0.6.0` 包构建和测试（WSL Linux 2026-12-30：分别为 7/7 与 6/6，样例子集字节/清单一致），并从库发布包排除；它们是项目自带示例，不是第三方采用。
- **工作流修复**：heavy 工作流的 SciPy 对照现从 `examples/psychometric` 读取
  输出；内存套件按实际产物选择 native 可执行文件名，并修正内存图在长标签和
  指标混合时的可读性。

## 兼容性

- 已发布 `0.5.0` 的现有公开 API、示例参数和数据/CLI 输出格式保持兼容；`0.6.0`
  相对 `0.5.0` 的公开 `.mbti` 差异主要是 `photometry` 新增 `contrast_sensitivity`，没有删除
  或重命名已有公开符号。
- 新接口是追加式的；继续固定 `0.5.0` 的下游项目不受影响。`photometry.contrast_sensitivity`
  可通过已发布 `0.6.0` 安装使用（`moon add pu-007/gaborsight-science@0.6.0`）。
- 生成接口、示例和文档用 RC3 `moon info` 生成/检查；发布包不包含 `consumers/`
  与 `_build/`、缓存、临时脚本或未引用日志。发布源提交为
  `9687f4c82bc9e3dfa822293c0aaa899fa19de201`；P3 在全新克隆/全新 Moon 主目录执行
  `moonx scripts/release.mbtx check`（本地，不上传），实际 ZIP 为 362 个条目、
  961,355 字节、SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`，
  解压约 2.2 MB；发布后独立只读 `verify 0.6.0` 与全新临时消费者安装复核同一摘要；内容含源码、文档/教程、示例、验证脚本及作为可复现证据的
  `validation/results/` 记录，不含 `consumers/`、`_build/`、`.github` 或缓存。

## 性能与验证依据

- 四端共享测试在 P3 干净环境为 native、js、wasm、wasm-gc 各 139 项通过；
  benchmark 校验器 23 项通过；22 个 Z3 证明目标通过（frame 18、staircase 2、
  two_interval 2；证明仅 Linux/WSL）。
- 七个合成场景的 gray8 字节四端逐字节匹配 `42,461`；独立 NumPy 帧审计 11 场景
  （native/wasm）最大线性误差不超过 `1e-12` 且 gray8 零差异，负对照检出单像素
  和 Bayer 相位重置。
- 可选 SciPy L-BFGS-B 在同一 Weibull 似然上对照：192 条观测，log-likelihood
  差 `2.94e-12`、阈值差 `9.62e-8`、斜率差 `1.6e-6`（容差内；不是 PsychoPy/
  Psychtoolbox 完整验证）。
- Windows MSVC native 在 P3 最终版本复跑：`moon fmt --check`、`check`、
  `build --target native`、`test --target native --deny-warn` 通过 139 项，第一帧
  参考 `42,461` 字节匹配；Windows `moon prove` 因工具链 harness 异常仍限 Linux/WSL。
- 干净环境还验证了四端 tutorial/step/benchmark 独立复算、两个消费者（注册表 `0.6.0` 上分别 7/7 与 6/6，`0.5.0` 兼容记录保留）、`moonx scripts/docs.mbtx`（82 Markdown、
  1,650 本地链接、140 锚点、0 错误）以及 heavy 外部 NumPy/SciPy/内存套件；P3
  修复了 heavy 工作流的 SciPy 输入管线与 Linux 内存探针产物名。以上为发布前后的
  源码与发布包检查结果。
- 详细数字、平台、CPU、构建类型与限制见
  [docs/benchmarks.md](https://github.com/pu-007/gaborsight-science/blob/main/docs/benchmarks.md)、
  [docs/methods-and-validation.md](https://github.com/pu-007/gaborsight-science/blob/main/docs/methods-and-validation.md)。

## 数据迁移与安装

- 库本身没有持久化数据格式或用户数据迁移；下游可更新依赖版本到已发布的 `0.6.0` 并重跑自己的示例/测试。
- 安装方式：

  ```sh
  moon add pu-007/gaborsight-science@0.6.0
  ```

  发布状态、源提交、文件数、ZIP SHA-256、临时消费者安装与 `verify` 记录已写入
  [维护记录](https://github.com/pu-007/gaborsight-science/blob/main/docs/maintenance.md#060-release-evidence)（[中文](https://github.com/pu-007/gaborsight-science/blob/main/docs/zh-CN/maintenance.md#060-发布证据)）
  与 [Workspace 发布记录](../engineering/release.md#science-060-发布--2026-12-30)。

## 已知限制

- 形式化证明只覆盖声明的离散规则和前提，不证明浮点数值精度或实验方案的科学
  有效性；Windows 当前不能运行 `moon prove`。
- NumPy/SciPy 是公式/同目标拟合对照，不是 PsychoPy/Psychtoolbox 同口径运行对照；
  JS/Wasm GC 文件级审计受 `async/fs` 限制，由四端测试和生成器契约覆盖。
- 模拟观察者使用合成 Weibull 响应；真实显示亮度、视距、发光时序和临床结果需要
  独立测量。`0.6.0` 为当前已发布版本，不含置信区间等后续测量方法。
