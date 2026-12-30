# GaborSight Science 0.6.0 发布说明（草稿）

> **状态：仅草稿，尚未发布。** 当前 Mooncakes 最新版本为 `0.5.0`；本文件不是
> 已发布公告，不代表已执行 dry-run、publish、创建 GitHub Release 或部署。正式
> 发布必须获得维护者对版本和完整提交 SHA 的明确授权，并按
> [固定发布脚本与手册](../engineering/release.md) 执行。

## 版本定位

Science `0.6.0` 在 `0.5.0` 基础上补齐视觉心理物理实验所需的对比敏感度接口、
更完整的教程与独立验证，以及可重复的性能/内存证据。核心定位仍是：不依赖
浏览器、DOM、数据库或宿主时钟的 MoonBit 库，同一套公开接口在 native、JavaScript、
Wasm 与 Wasm GC 四端运行。

## 新增内容

- **新增公开接口 `photometry.contrast_sensitivity(threshold~)`**：对检测阈值
  `C ∈ (0, 1]` 返回 `1/C`，使用受检错误处理非法/非有限阈值和倒数溢出。该接口
  属于 `0.6.0` 候选，已发布 `0.5.0` 不导出它。
- **验证与教程**：增加并同步中英文的六个教程示例（Weibull 曲线、恒定刺激、
  似然诊断、交错条件、采样极限、多频率），每个示例有独立 Python 参考；新增
  20 主题文档索引与文档链接/锚点/表格/代码块/翻译对检查。
- **性能与独立审计**：17 场景帧生成 benchmark、进程内存/JS 堆/理论载荷分离的
  内存套件、NumPy 11 场景帧审计与负对照、可选 SciPy 同目标似然对照；新增
  `validation/benchmark_test.py` 的 23 项正负例 schema/探针校验。
- **独立消费者**：`consumers/gabor-stimulus-cli` 与 `consumers/psychophysics-sim`
  两个独立 MoonBit 模块，只通过已发布 `0.5.0` 包构建和测试，并从库发布包排除；
  它们是项目自带示例，不是第三方采用。
- **工作流修复**：heavy 工作流的 SciPy 对照现从 `examples/psychometric` 读取
  输出；内存套件按实际产物选择 native 可执行文件名，并修正内存图在长标签和
  指标混合时的可读性。

## 兼容性

- 已发布 `0.5.0` 的现有公开 API、示例参数和数据/CLI 输出格式保持兼容；本候选
  的公开 `.mbti` 差异主要是 `photometry` 新增 `contrast_sensitivity`，没有删除
  或重命名已有公开符号。
- 新接口是追加式的；继续固定 `0.5.0` 的下游项目不受影响。若要使用
  `photometry.contrast_sensitivity`，需安装包含它的已发布版本或从源码检出运行。
- 生成接口、示例和文档用 RC3 `moon info` 生成/检查；发布包不包含 `consumers/`
  与 `_build/`、缓存、临时脚本或未引用日志。候选源码提交为
  `9687f4c82bc9e3dfa822293c0aaa899fa19de201`；P3 在全新克隆/全新 Moon 主目录执行
  `moonx scripts/release.mbtx check`（本地，不上传），实际 ZIP 为 362 个条目、
  961,355 字节、SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`，
  解压约 2.2 MB；内容含源码、文档/教程、示例、验证脚本及作为可复现证据的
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
- 干净环境还验证了四端 tutorial/step/benchmark 独立复算、两个消费者（已发布
  `0.5.0` 上分别 7/7 与 6/6 自身测试）、`moonx scripts/docs.mbtx`（82 Markdown、
  1,650 本地链接、140 锚点、0 错误）以及 heavy 外部 NumPy/SciPy/内存套件；P3
  修复了 heavy 工作流的 SciPy 输入管线与 Linux 内存探针产物名。以上是候选源码
  检查，不代表已经发布。
- 详细数字、平台、CPU、构建类型与限制见
  [docs/benchmarks.md](https://github.com/pu-007/gaborsight-science/blob/main/docs/benchmarks.md)、
  [docs/methods-and-validation.md](https://github.com/pu-007/gaborsight-science/blob/main/docs/methods-and-validation.md)。

## 数据迁移与安装

- 库本身没有持久化数据格式或用户数据迁移；下游只需在授权的 `0.6.0` 发布后更新
  依赖版本并重跑自己的示例/测试。
- 正式发布后的安装方式：

  ```sh
  moon add pu-007/gaborsight-science@0.6.0
  ```

  在发布前请使用源码检出（`git clone` + `moon run examples/...`）。`0.6.0`
  发布状态、源提交、文件数、ZIP SHA-256、临时消费者安装与 `verify` 记录将在正式
  授权发布后写入[维护记录](https://github.com/pu-007/gaborsight-science/blob/main/docs/maintenance.md)。

## 已知限制

- 形式化证明只覆盖声明的离散规则和前提，不证明浮点数值精度或实验方案的科学
  有效性；Windows 当前不能运行 `moon prove`。
- NumPy/SciPy 是公式/同目标拟合对照，不是 PsychoPy/Psychtoolbox 同口径运行对照；
  JS/Wasm GC 文件级审计受 `async/fs` 限制，由四端测试和生成器契约覆盖。
- 模拟观察者使用合成 Weibull 响应；真实显示亮度、视距、发光时序和临床结果需要
  独立测量。`0.6.0` 仍是候选，不含置信区间等后续测量方法。
