# 从源代码到 Mooncakes 和 Lab

[工程目录](README.md) · [GitHub 操作](github-cli.md) · [反馈记录](../feedback/README.md) · [阶段目标](../../GOALS.md) · [发布与版本](../releases/README.md) · [GitHub Release 溯源](../releases/github/README.md)

## 首次发布

2026-12-23，维护者授权将两仓当前主线发布到 Mooncakes。本次使用月赛候选项目各自的模块名，均为公开 MIT 源码包。没有提交报名表、建立 GitHub Release、部署网站或修改依赖。首发使用下述人工流程，后补的脚本不在这两个归档内。

| 模块 | 首发源码与工作流 | 北京时间 | 新目录复验 |
| --- | --- | --- | --- |
| [pu-007/gaborsight-science@0.1.0](https://mooncakes.io/docs/pu-007/gaborsight-science) | [1c5ae77](https://github.com/pu-007/gaborsight-science/tree/1c5ae7764b2d479d2c2916fbb76e544935b936f0) · [CI](https://github.com/pu-007/gaborsight-science/actions/runs/51251706664) · [配置](https://github.com/pu-007/gaborsight-science/blob/1c5ae7764b2d479d2c2916fbb76e544935b936f0/.github/workflows/ci.yml) | 16:28:34 | 144 个文件与对应源码内容一致；依赖树解析到 0.1.0，原生间距示例四项通过 |
| [pu-007/gaborsight-lab@0.1.0](https://mooncakes.io/docs/pu-007/gaborsight-lab) | [3c6e4a7](https://github.com/pu-007/gaborsight-lab/tree/3c6e4a7c5fba1712310aa4761df337398a4d0837) · [CI](https://github.com/pu-007/gaborsight-lab/actions/runs/51251711306) · [配置](https://github.com/pu-007/gaborsight-lab/blob/3c6e4a7c5fba1712310aa4761df337398a4d0837/.github/workflows/ci.yml) | 16:28:55 | 54 个文件与对应源码内容一致；下载后独立 check、build、25 项 JS 测试通过 |

两个干净工作树均与公开 main 和该提交的成功 CI 一致。首发前查询两个模块均为 404。核对登录身份、包清单、归档内容及本地文档链接。两次服务端预检各返回 202，正式上传各返回 200。分别用 `moon view` 核对版本、仓库、许可和发布时间，再在两个临时模块中执行 `moon add` 固定版本，未用本地路径覆盖。

- **Science**：只取首发版 `examples/spacing` 的入口与包配置，在消费者项目中导入注册表依赖。每度 6 周期时 3 个波长为 0.5°，四项与有理数参考的最大绝对误差为 7.4 × 10⁻¹⁷ 度。
- **Lab**：它是可执行 Web 应用，不能把下载依赖当成上线。把下载源码复制到临时目录再构建。Playwright 1.66.1 配套 Chromium 161.0.8219.4 在 WSL 无头模式通过 `tests/preview.py`。系统 Chromium 159.0.8154.112 在首发前的解包副本通过，下载后复验在 `interrupted-retry` 观察到监听计数 `[1,0]` 而非 `[1,1]`，保留为[兼容性待办](../../GOALS.md#后续规划)。两个副本的文件内容一致，未定位原因。
- **接入边界**：Lab 0.1.0 直接依赖 Rabbita 0.18.0，不依赖 Science。默认入口是协议预览和全屏校准；练习、正式任务和导出见[固定源码演示](../../tasks/active/GS-012.md#从练习到分频结果)。

## 固定脚本

从要操作的仓库根目录执行：[Science 脚本](https://github.com/pu-007/gaborsight-science/blob/main/scripts/release.mbtx) · [Lab 脚本](https://github.com/pu-007/gaborsight-lab/blob/main/scripts/release.mbtx)。两仓各自维护 `AGENTS.md`，`AGENT.md` 是同一文件的链接。Workspace 不发包，也没有同时上传两个模块的快捷命令。

2026-12-23 首发后补入主线的脚本与回归记录如下。要运行脚本，请使用 **Git 仓库**，不要在下载的 0.1.0 里找这个文件。

| 仓库与脚本基线 | 同提交主线 CI | 本地候选 ZIP 与回查 |
| --- | --- | --- |
| [Science `cc72a08`](https://github.com/pu-007/gaborsight-science/blob/cc72a082c8cee9f8f29f6537acc09a51ae49a2e7/scripts/release.mbtx) | [51294257299](https://github.com/pu-007/gaborsight-science/actions/runs/51294257299) · 四端各 93 项，脚本 5 项 | 146 个归档条目；历史版本间距示例 4/4 |
| [Lab `096a769`](https://github.com/pu-007/gaborsight-lab/blob/096a769a7d820473e2b2b6c0e2749d97a4b3cc82/scripts/release.mbtx) | [51292306835](https://github.com/pu-007/gaborsight-lab/actions/runs/51292306835) · JS 25 项，脚本 7 项，预览通过 | 56 个文件；历史版本独立构建出 `web.js` |

先按[构建说明](build.md)准备依赖。Science 需要 Z3 和 Python 参考脚本；Lab 需要已安装的依赖与 WSL/Linux 无头 Chromium。详见 [Science 维护指南](https://github.com/pu-007/gaborsight-science/blob/main/docs/zh-CN/maintenance.md) 与 [Lab 发布指南](https://github.com/pu-007/gaborsight-lab/blob/main/docs/release.md)。平时只需以下两条，第一条检查当前检出，第二条回查注册表中的历史版本。两者都不会创建版本。

~~~sh
moonx scripts/release.mbtx check
moonx scripts/release.mbtx verify 0.1.0
~~~

| 操作 | 参数 | 作用和使用条件 |
| --- | --- | --- |
| `check` | 无 | 默认操作。运行本仓检查并审阅候选包。此步不代表注册表已接收包。 |
| `verify` | 已发布版本 | 只读回查并在临时目录安装。Science 用外部项目运行示例；Lab 单独构建下载的应用源码。 |
| `dry-run` | 候选版本、完整提交 SHA | **会上传候选内容**供服务端验证，不创建版本。只在内容和身份已确认后运行。 |
| `publish` | 候选版本、完整提交 SHA、`--confirm-publish` | **会公开发布**。每次只对获本人授权的一个模块执行；命令行开关不能代替授权。 |

以下是调用格式，不是要按顺序粘贴执行的清单。`VERSION` 是本仓 `moon.mod` 中尚未发布的版本，`SHA` 是已审核的 40 位提交号。执行 `dry-run` 或 `publish` 前须获本人对该操作、仓库、版本和提交的授权。**`publish` 自带服务端预检**，不必先单独上传一次 `dry-run`。已发的 `0.1.0` 只用 `verify` 回查。

~~~text
moonx scripts/release.mbtx dry-run VERSION SHA
moonx scripts/release.mbtx publish VERSION SHA --confirm-publish
moonx scripts/release.mbtx verify VERSION
~~~

单独回归发布逻辑时，Science 在仓根运行 `moon test scripts/release.mbtx --deny-warn`，Lab 运行 `moon test scripts/release.mbtx --target wasm --deny-warn`。用模拟响应检查拒绝与停止路径，不拿真实上传做测试。

**验证边界。** 首发后，两仓各自用 `verify 0.1.0` 回查。Science 在临时消费者中运行已安装包的间距示例，可能复用源码缓存；Lab 从空缓存安装，核对下载摘要后在独立目录构建 JS。两仓分别通过 5 项和 7 项离线回归，涵盖缺少确认、版本已存在、状态码不符及网络结果不明时停止。外部命令的每种失败尚未逐一模拟，见[后续规划](../../GOALS.md#后续规划)。脚本没有对已发布版本再次发起预检或上传。

## 版本计划

下表随已发布版本更新。Science `0.2.0` 已发布多目标布局与 `ContrastPair`，Lab `b53ca07` 已接入并在同提交 CI 中通过五模式浏览器回归；Science `0.3.0` 已发布确定性阶梯会话与阈值估计，Lab `77917bc` 已接入并通过反馈 02 复测与同提交 CI，Lab `0.3.0` 已发布（`2d651a6`）。Science `0.4.0` 已发布 `crowding` 与 `moving_gabor` 协议包，Lab `25ddfb8` 已接入并发布 `0.4.0`（`25ddfb8`）。Science `0.5.0` 已发布线性阶梯步长域、确定性模拟观察者与 Weibull 拟合，Lab `6a0af3a` 已接入并发布 `0.5.0`（`6a0af3a`），补齐移图/拥挤阈值估计、拥挤方向识别独立协议、焦点裁切修复与截图清单自动登记。P4 已于 2026-12-30 发布 Science `0.6.0`（源提交 `9687f4c`，ZIP SHA-256 `3d93a390…64ffc`），Lab `0.6.0` 候选 `12fa035` 已升级到注册表 Science `0.6.0` 并接入对比敏感度；P5（2026-12-30）又发布 Lab `0.6.0`（源提交 `12fa035`，ZIP SHA-256 `4dcd82a0…`）并部署 GitHub Pages 在线 Demo（<https://pu-007.github.io/gaborsight-lab/>，最终部署提交 `48de18a`）；P5-B 随后为两个仓库创建 annotated `v0.6.0` 标签与 GitHub Release（P5 主任务自身未执行 Release 创建）。后续按[阶段目标](../../GOALS.md#后续规划)推进。[P4 复验](../../tasks/active/GS-016.md) · [P5 记录](../../tasks/active/GS-017.md)。

| 候选版本 | 独立价值 | 下游验收 |
|---|---|---|
| 0.1.0（已发布） | 显示几何、对比度、基础刺激生成、阶梯单步与两时段计划 | Lab 0.1.0 提供首发预览。接包后的单图从 Lab Git 构建运行 |
| 0.2.0（已发布） | 多目标布局、局部布局与对比度配对 | Lab `b53ca07` 接入后以注册表依赖运行单图、三图与清晰图像，覆盖旧历史与失败恢复 |
| 0.3.0（已发布） | 确定性几何阶梯会话、显式停止原因与阈值估计 | Lab `77917bc` 单图阈值路径接入，反馈 02 同条件 2/4 cpd 复测与合成估计会话通过；Lab `0.3.0` 已发布 |
| 0.4.0（已发布） | Science `crowding` 5×5 Tumbling E 阵列与 `moving_gabor` 三 Gabor 方向协议包；Lab 移图/拥挤接入、独立复算与旧 0.3.0 只读入口 | Science `b7f30bc`（发布源，191 文件）、Lab `25ddfb8`（99 文件）均已发布并同提交 CI 成功；四端各 126/126，Lab 46/46 与 WSL 全量回归通过；待补阈值估计与拥挤方向识别 |
| 0.5.0（已发布） | Science 线性阶梯步长域、`observer` 模拟观察者与 `fit` Weibull 拟合；Lab 移图/拥挤线性阶梯阈值估计、拥挤方向识别 4AFC 独立协议、焦点裁切修复与证据清单 | Science `5422784`（发布源，205 文件，四端 134/134，证据提交 `c7e9549` CI [52462182595](https://github.com/pu-007/gaborsight-science/actions/runs/52462182595)）；Lab `6a0af3a`（100 文件，49/49，CI [52466398444](https://github.com/pu-007/gaborsight-lab/actions/runs/52466398444)，WSL 全量浏览器/复算/清单通过）均已发布并同提交 CI 成功 |
| 0.6.0（Science 与 Lab 均已发布） | Science：`photometry.contrast_sensitivity`、完整教程/文档索引、17 场景 benchmark 与内存/帧审计、项目自带消费者；Lab：完整实验模式、配置/历史/备份、跨标签协调、Science `0.6.0` 与对比敏感度，以及 GitHub Pages 在线 Demo | Science `9687f4c`（362 文件、SHA-256 `3d93a390…64ffc`，独立 verify、全新消费者 `contrast_sensitivity` 冒烟、两个消费者 7/7 与 6/6；文档提交 `14b5a68`/`dc0dd31`，CI [52688191281](https://github.com/pu-007/gaborsight-science/actions/runs/52688191281) 成功）；Lab `12fa035`（206 文件、SHA-256 `4dcd82a0…`，独立 verify/下载源码构建与单图两档复算通过，**已发布**；在线 Demo 最终部署 `48de18a`，[Lab Pages 52689093155](https://github.com/pu-007/gaborsight-lab/actions/runs/52689093155)） |
| 后续 | 汇总验证与接口整理 | 用新环境从发布包复现 |

`moon.mod` 中的版本是开发目标。每次升级独立决定是否需要更高版本。补丁用于兼容修复，0.x 的不兼容修改至少提高次版本并附迁移步骤。参数物理含义改变也算行为变化。数据格式和协议单独带版本。

## 预检

1. 在目标仓记录 `git status --short`、`git rev-parse HEAD`、`moon version --all`、`moon tree`。工作树必须干净，完整 SHA 与远端 `main` 一致，并有同一提交的主线 push CI 成功记录。
2. 运行本仓的 `check`，核对实包中的模块名、版本、MIT、README、示例、验证资料和排除项。Science 另核接口与证明模型，Lab 另核预览、浏览器测试和依赖声明。禁止引入旧媒体、缓存和私人样本。
3. 用 `moon whoami` 核对 `pu-007`。缺登录由本人交互执行 `moon login`。脚本须成功读到版本列表并确认目标不存在，已弃用版本也不可重发。服务端预检要求 HTTP 202，正式上传要求 HTTP 200；二者都不能代替安装复验。

**0.1.0 候选包检查**　[旧版 18a0dcb](https://github.com/pu-007/gaborsight-science/commit/18a0dcb2117a2343ad4c6a2985e7f4513236ffa6) 仓内相对链接 167/167 可达，解包后仅 165/167，因为实包不含工作流文件。到 `d3eff90`，`docs/README.md` 和 `docs/maintenance.md` 已改用指向 `blob/main` 的公开链接，内容会随主线变化。首发包中仍有指向主线的 CI 链接，核对历史证据请用本页首发表中的固定配置。后续发版应固定引用并在空目录检查实包。`6ba6cb7` 的本地相对链接检查结果为源码 225/225、实包 224/224，不包括外部网址。

## 正式发布和回退

先确认 `moon view 模块名 --versions` 中没有目标版本，按[固定脚本](#固定脚本)操作。正式上传只执行一次。收到成功响应后仍须核对 `moon view` 和 `verify`；若断网、响应不明或发布后验证失败，停止上传，先只读查询。版本已经存在时不再发同一版本；查不到也不要盲重发。保留脱敏日志和时间，确认注册表状态后由维护者决定下一步。Git 标签、GitHub Release 和部署另行授权。

记录模块、版本、源提交、CI、发布时间、安装结果、验证环境与限制。应用接入时再单独提交 Lab 的正式依赖，核对导出、恢复和测试；更新[联合验证基线](../../repositories.tsv)不等于修改下游依赖。发现问题时停止推广并准备更高版本，不覆盖历史。

## Science 0.2.0 发布 · 2026-12-29

| 项 | 记录 |
| --- | --- |
| 模块与版本 | [`pu-007/gaborsight-science@0.2.0`](https://mooncakes.io/docs/pu-007/gaborsight-science@0.2.0) |
| 源提交与 CI | [f2a2544f77ebb99cfb21debd5b038f1bfaa41a6a](https://github.com/pu-007/gaborsight-science/tree/f2a2544f77ebb99cfb21debd5b038f1bfaa41a6a) · [52346547076](https://github.com/pu-007/gaborsight-science/actions/runs/52346547076) |
| 发布时间 | 2026-12-29 01:38（北京时间；注册表 `created_at` 为 2026-12-28T17:38:15Z） |
| 注册表摘要 | 166 个文件，SHA-256 `303d302d0f223dbb4fcb281a8a37b4fec3660b8e5371053ef3f9a33703cde689`，MIT，未弃用；版本列表含 0.1.0 与 0.2.0 |
| 环境 | WSL Arch Linux，隔离 MoonBit RC3（`moon 0.1.20261218` / `moonc v1.0.0-rc3+59b6157b9`）与 Z3 4.15.4；`HOME=/home/pu` 保留 `pu-007` 登录，gh 与 `moon whoami` 身份一致 |

- 授权后先执行 `dry-run 0.2.0 f2a2544…`，输出 `Mooncakes preflight returned HTTP 202 Accepted.`；随后执行 `publish 0.2.0 f2a2544… --confirm-publish`，预检 202、正式响应 200、回查校验值与候选一致，脚本在临时消费者中安装并运行间距示例（4 行最大绝对误差 7.4e-17 度）。
- 发布后独立只读核对：`moon view pu-007/gaborsight-science --versions --json` 列出 0.2.0；`moon view …@0.2.0 --json` 的 checksum 与上述一致、`license=MIT`、`yanked=false`。新临时消费者执行 `moon add pu-007/gaborsight-science@0.2.0`、`moon tree --json` 解析为 registry 0.2.0，`.mooncakes` 下 166 个文件一致。
- 候选 ZIP 在两个平台字节数不同（Windows `moon package` 468,745 字节，RC3 Linux 472,833 字节），服务端回查摘要与 RC3 Linux 候选一致；这是平台打包差异，未改内容清单。
- 本次未创建 Git 标签、GitHub Release 或部署站点；Lab 正式依赖仍为 0.1.0，接入 0.2.0 需在 Lab 单独提交并验证。

## Science 0.3.0 发布 · 2026-12-29

| 项 | 记录 |
| --- | --- |
| 模块与版本 | [`pu-007/gaborsight-science@0.3.0`](https://mooncakes.io/docs/pu-007/gaborsight-science@0.3.0) |
| 源提交与 CI | [af3f6548466c13a05e175d522f3a68bdeac87b43](https://github.com/pu-007/gaborsight-science/tree/af3f6548466c13a05e175d522f3a68bdeac87b43) · [52351510576](https://github.com/pu-007/gaborsight-science/actions/runs/52351510576) |
| 发布时间 | 2026-12-29 01:54（北京时间；注册表 `created_at` 为 2026-12-28T17:54:14Z） |
| 注册表摘要 | 173 个文件，SHA-256 `b2720daf8f7039d9089de9b42853895a8cc9546b0e77491ce6d83daa5cf19596`，MIT，未弃用；版本列表含 0.1.0、0.2.0 与 0.3.0 |
| 环境 | WSL Arch Linux，隔离 MoonBit RC3 与 Z3 4.15.4；`HOME=/home/pu` 保留 `pu-007` 登录 |

- 候选从 `work/science-estimate` 线性合并到主线：包含 0.2.0 之后的阶梯会话与估计提交（`949f7fa`、`bfb6007`）、将数组/循环改为可翻译增量状态的证明修正 `1e73aeb`、版本与文档提交 `c33efc6` 和 `af3f654`。四端各 116/116，`examples/staircase_session` 经独立 Python 参考复核（阈值 `0.3535533905932738`，log10 SD `0.2128603512745581`，最大绝对误差 `2.78e-17`），RC3 + Z3 下完整 `moonx scripts/release.mbtx check` 退出码 0；候选 ZIP 173 条目、493,797 字节。
- 授权后运行 `dry-run 0.3.0 af3f654…` 返回 `Mooncakes preflight returned HTTP 202 Accepted.`，再执行 `publish 0.3.0 af3f654… --confirm-publish`：预检 202、正式响应 200、回查摘要与候选一致，脚本在临时消费者中安装并运行间距示例。
- 发布后 `moon view pu-007/gaborsight-science@0.3.0 --json` 核对 checksum `b2720daf…`、`license=MIT`、`yanked=false`、`created_at=2026-12-28T17:54:14.819682+00:00`；版本列表同时列出 0.1.0、0.2.0、0.3.0。
- 未创建 Git 标签、GitHub Release 或部署站点；原 Lab 0.3.0 依赖升级与反馈 02 复测随后完成，见下节 Lab 发布记录。

## Lab 0.3.0 发布 · 2026-12-29

| 项 | 记录 |
| --- | --- |
| 模块与版本 | [`pu-007/gaborsight-lab@0.3.0`](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.3.0) |
| 源提交与 CI | [2d651a6cb8f7ec3ee373fc2278a9259f64e94546](https://github.com/pu-007/gaborsight-lab/tree/2d651a6cb8f7ec3ee373fc2278a9259f64e94546) · [52434373588](https://github.com/pu-007/gaborsight-lab/actions/runs/52434373588) |
| 发布时间 | 2026-12-29 10:46（北京时间；注册表 `created_at` 为 2026-12-29T02:46:00Z） |
| 注册表摘要 | 92 个文件，SHA-256 `bed9a648be84b06a1b9c1c220f7a50430995158c7c6e666bf33dc79d57069ab2`，MIT，未弃用；依赖 `pu-007/gaborsight-science@0.3.0` 与 Rabbita `0.18.0`；版本列表含 0.1.0 与 0.3.0 |
| 环境 | WSL Arch Linux，MoonBit `0.1.20261207` / `moonc v1.0.0-rc2+ca74ebe6d`，无头 Chromium，`HOME=/home/pu` 保留 `pu-007` 登录 |

- 候选来自 Lab `main` `2d651a6`（含 `6c5286f` 单图 `staircase.Session`/`Estimate` 接入、`005bb76` 复核修复与 0.2.0 旧会话浏览器回归、`77917bc` 脚本格式化、`2d651a6` 修复发布脚本 `publish` 预检：移除 `--frozen` 使解包源码的依赖检查可从注册表解析固定依赖）。`moonx scripts/release.mbtx check` 与 `dry-run 0.3.0 2d651a6…` 通过（check 92 文件、556,303 字节候选；预检返回 HTTP 202）。
- 授权后执行 `publish 0.3.0 2d651a6… --confirm-publish`：预检 202、正式响应 200、回查摘要 `bed9a648…` 一致，脚本在临时消费者安装并独立构建下载源码（`web.js` 1,784,478 字节）。
- 发布后 `moon view pu-007/gaborsight-lab@0.3.0 --json` 核对 checksum `bed9a648…`、`license=MIT`、`yanked=false`、`created_at=2026-12-29T02:46:00.825716+00:00`、依赖 Science 0.3.0 与 Rabbita 0.18.0；版本列表同时列出 0.1.0 与 0.3.0。
- 未创建 Git 标签、GitHub Release 或部署站点；发布前 dry-run 曾因 `publish --frozen` 在解包校验时无法解析依赖而失败（当时注册表无 0.3.0 记录），修复后重跑 dry-run 与正式发布均通过。

## Science 0.4.0 发布 · 2026-12-29

| 项 | 记录 |
| --- | --- |
| 模块与版本 | [`pu-007/gaborsight-science@0.4.0`](https://mooncakes.io/docs/pu-007/gaborsight-science@0.4.0) |
| 源提交与 CI | [b7f30bc2f9174d14f38c116fab7249360beae834](https://github.com/pu-007/gaborsight-science/tree/b7f30bc2f9174d14f38c116fab7249360beae834) · [52447443974](https://github.com/pu-007/gaborsight-science/actions/runs/52447443974) |
| 发布时间 | 2026-12-29 12:19（北京时间；注册表 `created_at` 为 2026-12-29T04:19:32Z） |
| 注册表摘要 | 191 个文件，SHA-256 `f4b89570c5fea6a2f45fb04edc95724c27c3df6e3f1f67155501f0470b0404f6`，MIT，未弃用；版本列表含 0.1.0、0.2.0、0.3.0 与 0.4.0 |
| 环境 | WSL Arch Linux，隔离 MoonBit RC3（`moon 0.1.20261218` / `moonc v1.0.0-rc3+59b6157b9`）与 Z3 4.15.4；`HOME=/home/pu` 保留 `pu-007` 登录 |

- 候选包含 `f925a3a` 的 `crowding` 5×5 Tumbling E 阵列包与 `moving_gabor` 三 Gabor 方向包（受检条件、向外取整布局、帧渲染、两个可运行示例与独立 Python 参考），以及 `33ae2eb` 的 0.4.0 版本与文档准备和 `b7f30bc` 的发布校验修正（Python 调用设置 `PYTHONDONTWRITEBYTECODE=1`，`.gitignore` 忽略缓存）。四端各 126/126；RC3 + Z3 完整 `moonx scripts/release.mbtx check` 退出码 0，候选 ZIP 191 条目、522,594 字节、SHA-256 `f4b89570…`。
- 授权后执行 `dry-run 0.4.0 b7f30bc…` 返回 `Mooncakes preflight returned HTTP 202 Accepted.`；再执行 `publish 0.4.0 b7f30bc… --confirm-publish`：预检 202、正式响应 200、回查摘要与候选一致，脚本在临时消费者中安装并运行间距示例。
- 发布后 `moon view pu-007/gaborsight-science@0.4.0 --json` 核对 checksum `f4b89570…`、`license=MIT`、`yanked=false`、`created_at=2026-12-29T04:19:32.288693+00:00`；版本列表同时列出 0.1.0–0.4.0。
- 未创建 Git 标签、GitHub Release 或部署站点；Lab 正式依赖升级与移图/拥挤接入在 Lab 单独提交并验证。

## Lab 0.4.0 发布 · 2026-12-29

| 项 | 记录 |
| --- | --- |
| 模块与版本 | [`pu-007/gaborsight-lab@0.4.0`](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.4.0) |
| 源提交与 CI | [25ddfb89d4f300e33b4397740b694189d20b0edb](https://github.com/pu-007/gaborsight-lab/tree/25ddfb89d4f300e33b4397740b694189d20b0edb) · [52450852999](https://github.com/pu-007/gaborsight-lab/actions/runs/52450852999) |
| 发布时间 | 2026-12-29 12:53（北京时间；注册表 `created_at` 为 2026-12-29T04:53:19Z） |
| 注册表摘要 | 99 个文件，SHA-256 `9b8d623713b7bc5c17a0a109cf635641a40d43cf01a1317782acae1eb6edc975`，MIT，未弃用；依赖 `pu-007/gaborsight-science@0.4.0` 与 Rabbita `0.18.0`；版本列表含 0.1.0、0.3.0 与 0.4.0 |
| 环境 | WSL Arch Linux，MoonBit `0.1.20261207` / `moonc v1.0.0-rc2+ca74ebe6d`，无头 Chromium，`HOME=/home/pu` 保留 `pu-007` 登录 |

- 候选来自 Lab `main` `25ddfb8`：`f95c523` 将依赖升级为 Science 0.4.0，移图/拥挤的条件、布局与帧渲染改调 `moving_gabor`/`crowding` 包并传播显式错误，移图起始偏移改为 1.0°，CSV 去掉重复的 `shift_deg`/`crowding_contrast` 列，新增 0.3.0 单图/三图/清晰图像只读入口、槽 b 失焦/重载/超时浏览器回归与 `tests/recompute_modes_demo.py`；`25ddfb8` 澄清 0.4.0 依赖与旧记录范围文档。`moonx scripts/release.mbtx check` 通过（99 文件、578,279 字节候选），`science-stamp.mbtx check-registry` 核对 0.4.0 ZIP 摘要 `f4b89570…`。
- 授权后 `dry-run 0.4.0 25ddfb8…` 返回 HTTP 202；`publish 0.4.0 25ddfb8… --confirm-publish` 返回 HTTP 200，回查摘要 `9b8d6237…` 一致，脚本在临时消费者安装并单独构建下载源码（`web.js` 1,965,526 字节）。
- 发布后 `moon view pu-007/gaborsight-lab@0.4.0 --json` 核对 checksum `9b8d6237…`、`license=MIT`、`yanked=false`、`created_at=2026-12-29T04:53:19.276141+00:00`、依赖 Science 0.4.0 与 Rabbita 0.18.0；版本列表同时列出 0.1.0、0.3.0、0.4.0。
- 未创建 Git 标签、GitHub Release 或部署站点。

## Science 0.5.0 发布 · 2026-12-29

| 项 | 记录 |
| --- | --- |
| 模块与版本 | [`pu-007/gaborsight-science@0.5.0`](https://mooncakes.io/docs/pu-007/gaborsight-science@0.5.0) |
| 源提交与 CI | [542278472aa2fcfddd4bd92305ab70de95037bfb](https://github.com/pu-007/gaborsight-science/tree/542278472aa2fcfddd4bd92305ab70de95037bfb) · [52461557658](https://github.com/pu-007/gaborsight-science/actions/runs/52461557658) |
| 发布时间 | 2026-12-29 14:09（北京时间；注册表 `created_at` 为 2026-12-29T06:09:23Z） |
| 注册表摘要 | 205 个文件，SHA-256 `44739b47b25f5a021ca83d9e1c8a21d313e17820ea76297964e2ee13eadfa869`，MIT，未弃用；版本列表含 0.1.0–0.5.0 |
| 环境 | WSL Arch Linux，隔离 MoonBit RC3（`moon 0.1.20261218` / `moonc v1.0.0-rc3+59b6157b9`）与 Z3 4.15.4；`HOME=/home/pu` 保留 `pu-007` 登录 |

- 候选 `5422784` 新增 `StepDomain::Linear`（正加性步长、独立校验）、`observer` 包（Weibull 曲线、显式种子 minstd 观察者、会话模拟与 4 组×200 种子确定性集合示例）和 `fit` 包（33×17 log10 网格与 8 邻域模式搜索的最大似然拟合），并同步双语 API/方法/验证/示例文档、CI 四端示例校验与发布脚本检查。四端各 134/134；`moonx scripts/release.mbtx check` 退出码 0，默认证明 22 个目标通过；`staircase_session` 与 `psychometric` 经独立 Python 参考复核（最大误差 `2.78e-17` 与 `7.22e-16`）；候选 ZIP 205 条目、551,222 字节、SHA-256 `44739b47…`。
- 授权后 `dry-run 0.5.0 5422784…` 返回 `Mooncakes preflight returned HTTP 202 Accepted.`；`publish 0.5.0 5422784… --confirm-publish` 返回 HTTP 200，回查摘要与候选一致，并在临时消费者中安装、运行间距示例。
- 发布后 `moon view pu-007/gaborsight-science@0.5.0 --json` 核对 checksum `44739b47…`、`license=MIT`、`yanked=false`、`created_at=2026-12-29T06:09:23.292605+00:00`；证据提交 `c7e9549` 的同提交 CI [52462182595](https://github.com/pu-007/gaborsight-science/actions/runs/52462182595) 成功。未创建 Git 标签、GitHub Release 或部署站点。

## Lab 0.5.0 发布 · 2026-12-29

| 项 | 记录 |
| --- | --- |
| 模块与版本 | [`pu-007/gaborsight-lab@0.5.0`](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.5.0) |
| 源提交与 CI | [6a0af3a53544777565f03f71097143f8ec5e6a0e](https://github.com/pu-007/gaborsight-lab/tree/6a0af3a53544777565f03f71097143f8ec5e6a0e) · [52466398444](https://github.com/pu-007/gaborsight-lab/actions/runs/52466398444) |
| 发布时间 | 2026-12-29 14:54（北京时间；注册表 `created_at` 为 2026-12-29T06:54:37Z） |
| 注册表摘要 | 100 个文件，SHA-256 `657243c76165f92fb1f21b21c4ead87f80ad3ee724302d1a7ba25f6514f1646c`，MIT，未弃用；依赖 `pu-007/gaborsight-science@0.5.0` 与 Rabbita `0.18.0`；版本列表含 0.1.0、0.3.0、0.4.0、0.5.0 |
| 环境 | WSL Arch Linux，隔离 MoonBit RC3，无头 Chromium，`HOME=/home/pu` 保留 `pu-007` 登录 |

- 候选 `6a0af3a` 将依赖升级为 Science 0.5.0；`SessionConfigRecord` 增加可选 `step_domain`/线性步长并保留旧记录归一化兼容，单图改 `Geometric`，移图、拥挤中心存在性与新增拥挤方向识别（独立协议 `crowding_opening_direction_4afc_v1`、独立存储键、四向答案与导出、键位映射）接入 `Linear` 阶梯会话、阈值估计与独立复算；新增 0.4.0 旧会话只读路由，0.4.0 无会话固定逻辑继续用于旧记录校验；修复 `#enter` 与首条历史摘要焦点轮廓裁切并添加 `visible_focus_outline` 自动断言；新增 `tests/evidence_manifest.py` 扫描实际 PNG 写入每例 `case.json` 与根 `summary.json`（含 00/07/08 截图）。
- 验证：Windows 原生 RC3 `moon fmt --check`、`moon check --deny-warn`、`moon test cmd/web --target js --deny-warn` 49/49；WSL RC3 完整回归（单图 8 行、移图/拥挤/方向识别各 7 行且独立复算 12 类篡改拒绝、旧 0.1/0.2/0.3/0.4 升级与只读、三图、五模式组合、清晰图像及各复算）通过，证据清单登记单图 27、移图/拥挤/方向 18、组合 80、清晰 38、三图 29 张截图；CI [52466398444](https://github.com/pu-007/gaborsight-lab/actions/runs/52466398444) 成功。
- `moonx scripts/release.mbtx check` 通过（100 文件、589,275 字节）；`dry-run 0.5.0 6a0af3a…` 返回 HTTP 202；授权后 `publish 0.5.0 6a0af3a… --confirm-publish` 返回 HTTP 200，脚本回查摘要 `657243c7…` 并在临时消费者中安装、单独构建下载源码（`web.js` 2,077,385 字节）。
- 发布后 `moon view pu-007/gaborsight-lab@0.5.0 --json` 核对 checksum `657243c7…`、`license=MIT`、`yanked=false`、`created_at=2026-12-29T06:54:37.589483+00:00`、依赖 Science 0.5.0 与 Rabbita 0.18.0。未创建 Git 标签、GitHub Release 或部署站点；实机亮度/发光时序、读屏与跨标签并发仍未验证。

## Science 0.6.0 发布 · 2026-12-30

| 项 | 记录 |
| --- | --- |
| 模块与版本 | [`pu-007/gaborsight-science@0.6.0`](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) |
| 源提交与 CI | [9687f4c82bc9e3dfa822293c0aaa899fa19de201](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201) · [52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) |
| 发布时间 | 2026-12-30 11:27（北京时间；注册表 `created_at` 为 `2026-12-30T03:27:32.621741+00:00`） |
| 注册表摘要 | 362 个文件、961,355 字节，SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`，MIT，未弃用；`latest_version` 为 0.6.0；ZIP 与 P3 候选逐字节一致（列表与内容流均同） |
| 环境 | WSL Arch Linux，隔离 MoonBit RC3（`moon 0.1.20261218` / `moonc v1.0.0-rc3+59b6157b9`）；发布使用固定检出 `9687f4c` 的克隆与隔离 `science-home`（`MOON_WORK=off`，保留 `pu-007` 登录），发布后独立只读 verify 使用全新 Moon 主目录，未打印凭据 |

- 在隔离 `science-home` 中运行 `moonx scripts/release.mbtx check` 通过后，按授权执行 `dry-run 0.6.0 9687f4c…`：首次因 WSL 无 `gh` 在发布条件检查前失败（未上传）；补只调用已登录 Windows `gh` 的包装后输出 `Mooncakes preflight returned HTTP 202 Accepted.`。随后执行 `publish 0.6.0 9687f4c… --confirm-publish`：预检 202、正式响应 `Mooncakes publish returned HTTP 200 OK`、回查校验值与候选一致，并在临时消费者中安装、运行间距示例（4 行，最大绝对误差 7.4e-17 度）。
- 发布后独立只读 verify（全新 Moon home，`MOON_WORK=off`）运行 `moonx scripts/release.mbtx verify 0.6.0` 通过；`moon view pu-007/gaborsight-science@0.6.0 --json` 核对 checksum、`license=MIT`、`yanked=false`、`latest_version=0.6.0`；`moon tree` 解析为 registry 0.6.0；注册表缓存 ZIP 961,355 字节、`unzip -t` 362 文件完整，与候选 ZIP 列表/内容流一致。额外 API 冒烟消费者（`moon add pu-007/gaborsight-science@0.6.0`，registry 来源）实际运行并断言 `geometry`、根 spacing、`frame` 16×16 中心 218、`photometry.contrast_sensitivity(0.5)=2`（三个非法阈值被拒绝）、`staircase`、`observer`、`fit` 关键值。
- 两个项目自带消费者复制到隔离目录并把依赖切到注册表 `0.6.0` 后实跑：`gabor-stimulus-cli` 7/7 测试，single/batch/layout 的 PGM 与样例逐字节相同、manifest 仅版本字段与路径归一后相同；`psychophysics-sim` 6/6 测试，`summary.json` 除 `science_version_tested` 外与样例一致、`summary.csv` 逐字节相同。
- 发布后文档/消费者更新提交为 [14b5a68033bdd9eaa85b5d14ef9ef6cadb8faf5c](https://github.com/pu-007/gaborsight-science/tree/14b5a68033bdd9eaa85b5d14ef9ef6cadb8faf5c)（普通快进 `main`，同提交 CI [52672502642](https://github.com/pu-007/gaborsight-science/actions/runs/52672502642) 成功）；CHANGELOG、中英文 README/Quickstart/API/方法/维护记录与消费者依赖已同步为 0.6.0。该 Science 发布任务未创建 Git 标签或 GitHub Release，也未部署站点（Science 不部署站点；随后 P5-B 创建 annotated `v0.6.0` 标签与 GitHub Release，见下节）；Lab 正式依赖升级单独在 Lab `12fa035` 完成，Lab 0.6.0 随后由 P5 发布。P5 补充中英文 README 的 Lab 在线 Demo 入口，最终 Science `main` 为 [dc0dd313d01a21616919078bc8cda85b620ba326](https://github.com/pu-007/gaborsight-science/tree/dc0dd313d01a21616919078bc8cda85b620ba326)，同提交 CI [52688191281](https://github.com/pu-007/gaborsight-science/actions/runs/52688191281) 成功。

## Lab 0.6.0 发布 · 2026-12-30

| 项 | 记录 |
| --- | --- |
| 模块与版本 | [`pu-007/gaborsight-lab@0.6.0`](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0) |
| 源提交与 CI | [12fa03529962718606214f534bcd47a3a263fad4](https://github.com/pu-007/gaborsight-lab/tree/12fa03529962718606214f534bcd47a3a263fad4) · [52678934533](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934533) · quality [52678934499](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934499) |
| 发布时间 | 注册表 `created_at` 为 `2026-12-30T05:08:54.771532+00:00`（北京时间 13:08） |
| 注册表摘要 | 206 个文件、压缩 4,371,898 字节、解压 6,240,865 字节、SHA-256 `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5`，MIT，未弃用，`latest_version=0.6.0`；依赖 `pu-007/gaborsight-science@0.6.0` 与 Rabbita `0.18.0` |
| 环境 | WSL Arch Linux，隔离 MoonBit RC3（`moon 0.1.20261218` / `moonc v1.0.0-rc3+59b6157b9`），`MOON_WORK=off`，发布使用隔离 home 与调用 Windows `gh` 的包装；独立只读 verify 使用全新 Moon 主目录 |

- 发布前核对实时 `origin/main == 12fa035…`、同提交 Lab push CI 成功、Mooncakes
  版本列表无 0.6.0（最新 0.5.0）及来源戳为注册表 Science 0.6.0
  （`3d93a390…64ffc`）。`moonx scripts/release.mbtx check` 通过；`dry-run 0.6.0 12fa035…`
  返回 HTTP 202；`publish 0.6.0 12fa035… --confirm-publish` 预检 202、正式 HTTP 200，
  回查校验值与临时消费者构建（`web.js` 3,411,260 字节）一致。
- 候选差异：P4 在 Windows 工作树得到的本地候选 ZIP（206 文件、4,368,601 字节、
  SHA-256 `76d2a757…`）把符号链接 `AGENT.md` 打包为 9 字节占位文本；Linux 发布用
  `git archive` 取到其指向 `AGENTS.md` 的 5,692 字节内容，其余 205 个文件逐字节一致。
- 独立只读 verify（全新 Moon home、无登录、`MOON_WORK=off`）通过；`moon view` 核对
  checksum、MIT、未弃用、`latest_version=0.6.0`；文档页 HTTP 200。全新消费者固定安装
  注册表 0.6.0 后，从下载源码构建 3,411,260 字节 `web.js`，在下载源码中
  `science-stamp check-registry`、`preview.py`、两档 `single-demo` 与
  `recompute_single_session.py --mutations` 全部通过（单图 a 阈值 0.282843、对比敏感度
  3.535534；b 槽 `threshold_missing`；每档拒绝 39 session + 192 calibration 篡改）。
- 发布后 Lab main 追加 GitHub Pages 与文档提交（`ede27eb`、`61abee6`、`48de18a`），
  不属于 Mooncakes 0.6.0 源码包；最终 Lab main 为
  [48de18a3a90efa7e776783b99bcbd5843ff641f4](https://github.com/pu-007/gaborsight-lab/tree/48de18a3a90efa7e776783b99bcbd5843ff641f4)。
  该 Lab 发布任务本身未创建 Git 标签或 GitHub Release；随后 P5-B 创建 annotated `v0.6.0` 标签与 GitHub Release（见下节）。

## GitHub Pages 在线 Demo · 2026-12-30

- 仓库 `pu-007/gaborsight-lab` 通过 GitHub API 启用 Pages（`build_type=workflow`，
  HTTPS enforced），公开地址 <https://pu-007.github.io/gaborsight-lab/>。
- 工作流 `.github/workflows/pages.yml`：`build` job 仅 `contents: read`，确认 main SHA、
  核验 Science 来源戳、运行格式/检查/构建/98 项单测/预览/质量 quick、构建 `_site`（10 文件
  白名单）并在本地 `/gaborsight-lab/` 子路径运行完整 `tests/public_demo.py` 后上传
  Pages artifact；`deploy` job 仅 `pages: write` + `id-token: write`，部署前复查
  `refs/heads/main == github.sha`，使用 `actions/configure-pages@v6.0.0` 与
  `actions/deploy-pages@v5.0.1`；`verify-public` 对实际 HTTPS 地址运行 smoke。并发组
  `github-pages` 串行，PR 不部署；回滚用 main 上的 revert + 普通快进或 `workflow_dispatch`。
- 首次部署提交 `ede27ebe1f4402471bf6168a051d51da2b0534a9`
  （[Lab Pages 52686374327](https://github.com/pu-007/gaborsight-lab/actions/runs/52686374327)
  build/deploy/verify-public 均成功）；最终部署提交 `48de18a3a90efa7e776783b99bcbd5843ff641f4`
  （[Lab Pages 52689093155](https://github.com/pu-007/gaborsight-lab/actions/runs/52689093155)
  build/deploy/verify-public 均成功，`version.json` 与页脚为 `48de18a`；该部署上的
  公网完整 `tests/public_demo.py` 通过，205 请求均同源 GET）。
- 本地子路径完整回归及公网 HTTPS 完整浏览器验证通过：五模式/方向入口、单图快速体验、
  三图无侧翼完整实验、校准错误提示、键盘/鼠标、刷新恢复、历史、真实 JSON/CSV 下载与
  独立复算、备份导出/新上下文只读导入、配置预设/自定义/非法输入、深链接与前进后退、
  同源跨标签冲突与重新加载、独立上下文隔离、1920×1080 DPR2 / 390×844 / 200% 缩放；
  205 个请求均为同源 GET，无 POST/外部请求/控制台错误。详情见
  [Lab 在线 Demo 文档](https://github.com/pu-007/gaborsight-lab/blob/main/docs/pages.md)
  与 [GS-017](../../tasks/active/GS-017.md)。
## GitHub 正式标签与 Releases · 2026-12-30

两个软件仓库的 `v0.6.0` 标注标签与 GitHub Release 由 P5-B 发布管理任务于 2026-12-30 创建；P5 主任务（[GS-017](../../tasks/active/GS-017.md)）自身未执行标签或 Release 创建，这不表示项目尚无正式 Release。Workspace 不创建软件版本标签。完整说明见 [发布与版本](../releases/README.md) 与 [GitHub Release 溯源](../releases/github/release-manifest.md)。

| 仓库 | 标签（annotated） | 标签对象 | 指向的发布源提交 | Release ID | 发布时间（UTC） |
|---|---|---|---|---|---|
| `pu-007/gaborsight-science` | `v0.6.0` | `1c6c81ec27ccb558967b002352142e4a51ee6ea9` | `9687f4c82bc9e3dfa822293c0aaa899fa19de201` | `503476322` | `2026-12-30T05:36:07Z` |
| `pu-007/gaborsight-lab` | `v0.6.0` | `8cac9a605d60096620f883025a8248b8498953ae` | `12fa03529962718606214f534bcd47a3a263fad4` | `503477067` | `2026-12-30T05:37:03Z` |

- **Release 链接：** [Science v0.6.0](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0) · [Lab v0.6.0](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0)。两个 Release 均为正式版本（`draft=false`、`prerelease=false`），正文与 [docs/releases/github](https://github.com/pu-007/gaborsight-workspace/tree/main/docs/releases/github) 中的本地快照逐字一致；Release 正文快照不回写。
- **正式 Mooncakes 归档摘要：** Science 362 文件、961,355 字节，SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`；Lab 206 文件、压缩 4,371,898 字节、解压 6,240,865 字节，SHA-256 `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5`。Lab 本地 Windows 候选 ZIP（`76d2a757…`）不是正式发行摘要。
- **产物区分：** 正式发布源码固定在各仓 `v0.6.0` 标签与 Release 指向的发布源提交；GitHub 自动生成的 `Source code (zip/tar.gz)` 只是标签源码快照，不是 Mooncakes 发行包；两个 Release 均未上传任何自定义资产。P5 时 Lab 发布后 `main` 与 GitHub Pages 部署提交为 `48de18a`；P6 后更新为 `dc51642`（见下节；`5983b86`、`24409af` 为前两次 P6 部署）。在线站点由发布后 `main` 构建，不与 Mooncakes `0.6.0` 源码包逐字节相同；Science 发布后 `main` 为 `dc0dd31`。
- **未创建范围：** 未为 `0.1.0`–`0.5.0` 补建历史标签或 Release；未给 Workspace 创建软件版本标签；创建 Release 未触发发布或部署工作流（仅 tag 引用触发只读 CI）。

## P6 产品视觉升级与在线站点更新 · 2026-12-30

- **不发布新版本、不移动标签：** P6 只改产品视觉、导航、画廊、文档与测试；Science 未改动，Lab `0.6.0` 发布源 `12fa035`、annotated `v0.6.0`（对象 `8cac9a60…`）、GitHub Release 与 Mooncakes 注册表 ZIP SHA-256 `4dcd82a0…97ef5` 均保持不变。
- **Lab 主线与部署：** 合入 P6-B 设计系统（`3eb89ad`）、P6-A 首页（`9d21e6b`）、P6-C 视觉科学画廊（`a77b8dc`）、P6-D 独立视觉审计（`d777509`），主对话集成提交 `85dfdac`、single-demo 测试兼容提交 `24409af`、clear-demo 新首页导航适配 `5983b86` 与 clear-demo Tab 预算 `dc51642`；最终 Lab `main` = Pages 实际部署提交 = `dc51642a6f02f0f83c5c0793de14243a4c234667`。同提交检查见 [Lab CI](https://github.com/pu-007/gaborsight-lab/actions/runs/52714439406)、[Lab quality](https://github.com/pu-007/gaborsight-lab/actions/runs/52714439333)、[Lab Pages](https://github.com/pu-007/gaborsight-lab/actions/runs/52714439375)。
- **静态站点内容：** `scripts/build-site.mbtx` 白名单由 10 文件扩展为 33 文件（12 个基础文件 + `gallery/` 21 文件），新增 `ui-tokens.css`、`home.css` 与视觉科学画廊；`pages.yml` 在部署前运行 `gallery_site.py`，`home_browser.py` 与 `ui_controls.py` 由 CI 覆盖；`tests/public_demo.py` 仍验证 `/gaborsight-lab/` 子路径、版本/commit 与同源 GET 审计。
- **Workspace 交接：** 合并 P5 两分支与 P6-E 公开展示文档（`c2a32ba`、`cee3d93`、`26f8f47`），采纳 wt-17 未提交品牌返工到提交 `fe5ce38` 并重跑 `tools/branding/build.mbtx`；交接文档与完整证据索引见 `docs/agents/handoffs/P6-orca-review.md` 与私有目录 `.local/orca-handoff/P6/`。
