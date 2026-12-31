# GaborSight Lab · 赛事验收矩阵

[申报与验收清单](checklist.md) · [Science 验收矩阵](acceptance-matrix-science.md) · [项目进度](../../PROGRESS.md) · [Lab 仓库](https://github.com/pu-007/gaborsight-lab)

2026-12-31 独立复验的公开主线为 [`02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0`](https://github.com/pu-007/gaborsight-lab/tree/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0)。两档单图均能拒绝隐藏焦点轮廓的负例。第 8 项核对注册表 `0.6.0`。下表记录项目自查，赛事终验待确认。[三仓起点](../../tasks/active/GS-021.md) · [安装勘误](../releases/README.md#安装勘误)

## 公开提交的九项核查

| 项目 | 结果 | 复跑方法与证据 |
| --- | --- | --- |
| 1. MoonBit 主实现与编译器 | 通过 | MoonBit + Rabbita 驱动消息、校准、会话、存储与导出，通过 JS FFI 调用浏览器。`moon version --all` 在独立复验中报告 `moonc v1.0.0-rc3+59b6157b9`。[入口](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/cmd/web/main.mbt#L659) · [导入](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/cmd/web/moon.pkg) · [同提交工作流](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367051) |
| 2. 公开仓库和历史 | 通过 | 可公开克隆。检出上列 SHA 后 `git rev-list --count HEAD` 得 131。[提交历史](https://github.com/pu-007/gaborsight-lab/commits/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0) · [从发布源到复验提交](https://github.com/pu-007/gaborsight-lab/compare/12fa03529962718606214f534bcd47a3a263fad4...02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0) |
| 3. 结构和核心功能 | 两档通过 | 单图从校准、练习、失焦重试到恢复、导出、复算可跑。五模式的业务状态、历史、备份和浏览器适配可分别核查。[应用结构](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/docs/application.md) · [质量作业](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367006) |
| 4. README 的安装与示例 | 通过，归档有勘误 | GitHub 的构建、首次练习和下载示例可复现。两张图来自 [`0db2a58`](https://github.com/pu-007/gaborsight-lab/tree/0db2a58472328058abbb7af893ebf5375ab56050)。主线已标明截图来源和部署版本入口。包内第 64 行仍链接 `0.5.0`。[本地运行](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/README.md#L44-L58) · [截图说明](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/README.md#L11) · [版本说明](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/README.md#L102) · [包内原文](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/README.md#L64) |
| 5. 同提交 CI | 通过 | 第 24 步单图下载复算及后续七步均通过，verify 作业成功。[工作流](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/.github/workflows/ci.yml#L46-L113) · [作业](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367051/job/163737343376) |
| 6. 可运行示例 | 通过 | `moon build` 后 `python -B tests/preview.py`，360 与 1200 宽度的预览、校准通过。公网版见下方 Pages 记录。[预览脚本](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests/preview.py) · [在线体验](https://pu-007.github.io/gaborsight-lab/) |
| 7. 核心测试与反例 | 通过 | `moon test --target js --deny-warn` 为 110/110。两档单图复算、焦点切换、旧版兼容通过。两档均拒绝阻断聚焦、隐藏轮廓、零宽、透明和隐藏结果区。[白盒测试](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/cmd/web/backup_wbtest.mbt) · [焦点断言](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests/single-demo.mbtx#L219-L252) · [复算](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests/recompute_single_session.py) |
| 8. Mooncakes | 通过 | `moon add pu-007/gaborsight-lab@0.6.0` 下载源码。`moonx scripts/release.mbtx verify 0.6.0` 在仓库根核对并独立构建。ZIP 206 文件、4,371,898 字节，SHA-256 `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5`。发布包 JS 98/98，两档单图与复算通过。[包](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0) · [发布源 `12fa035`](https://github.com/pu-007/gaborsight-lab/tree/12fa03529962718606214f534bcd47a3a263fad4) · [发布 CI](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934533) · [quality](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934499) |
| 9. 许可和来源 | 仓库范围通过 | Lab、Science 为 MIT，Rabbita 0.18.0 为 Apache-2.0。线上依赖许可与原文一致。`moon tree` 另列传递依赖 async 0.22.10、moonback 0.8.11、x 0.5.9，模块均声明 Apache-2.0。未逐符号审计编译产物。截图和夹具来自合成数据。[许可](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/LICENSE) · [第三方](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/docs/third-party.md) · [站点装配](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/scripts/build-site.mbtx#L665) |

### 单图失败与工作流范围

[旧版 `1ad8a5e` 主 CI](https://github.com/pu-007/gaborsight-lab/actions/runs/52807759704/job/163461386740) 在退出全屏后等待 `#enter` 获焦，5 秒内失败，后续七步跳过。02:11（北京时间）独立复验的 1440 档通过，1920 档按 Enter 后轮廓上沿为 −416.6875 CSS px，未生成 `a.json`。旧脚本按瞬时焦点选断言目标，没有记录失败节点 ID。[旧断言](https://github.com/pu-007/gaborsight-lab/blob/1ad8a5e1b2f41801da48cb389101339a5d883318/tests/single-demo.mbtx#L212-L223) · [退出回调](https://github.com/pu-007/gaborsight-lab/blob/958fc060f502d4197a9ab2d8fa047508c850eb0f/cmd/web/calibration_view.mbt#L107)

在 `02cbff0` 上，[单图脚本](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests/single-demo.mbtx#L147) 在进入全屏前识别配置区。新旧构建均用合成会话在独立 Chromium 上下文完成 1440×900 DPR1、1920×1080 DPR2 两档。另在退出时记录连续 12 帧和下一次 Tab，检查截图、活动元素、轮廓样式及边界。

| 检查 | 结果 |
| --- | --- |
| 新版自然完成 | `#enter` 短暂停留后转到 `#session-result`，两档均连续 12 帧稳定。橙色实线 3 px，含偏移的上下沿为 25.89 和 383.58 CSS px。Tab 到 `#export-json`。 |
| 下载与独立复算 | 每档 a 槽 7 次有效、1 次无效，分别为失焦、页面重启。阈值 0.282843，对比敏感度 3.535534。b 槽手动停止，0 次有效，无阈值。JSON 与 CSV 均已下载。每档 a、b 分别拒绝 39、4 个会话变异及 192、24 个校准变异。 |
| [旧构建 `f43a27c`](https://github.com/pu-007/gaborsight-lab/tree/f43a27ca06af3fc129d0ceaa25ba3f06b16b0e3f) | 两档均稳定在 `#enter`，Tab 到「返回协议预览」。旧 Science 0.1.0 检查点升级、只读导出及复算通过，0.2.0 五个协议入口只读验证通过。[复跑命令](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/.github/workflows/ci.yml#L65-L78) |
| 阻止结果区聚焦 | 两档都在等待 `#session-result` 时失败，退出码 1。 |
| 隐藏轮廓 | 两档都在按 Enter 前注入 `#session-result:focus { outline: none !important; outline-offset: 0 !important }`。两个脚本在同档的截图逐字节相同，橙框消失。[旧断言](https://github.com/pu-007/gaborsight-lab/blob/958fc060f502d4197a9ab2d8fa047508c850eb0f/tests/single-demo.mbtx#L227-L237) 放行。[新断言](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests/single-demo.mbtx#L227-L252) 在 `focusVisible=true`、`outlineStyle=none` 时退出 1。 |
| 其他负例 | 两档分别注入 `outline-width: 0`、`outline-color: transparent`、`opacity: 0`，宽度 0、alpha 0、`visible=false` 分别触发失败。 |
| 通过的对照 | 延迟聚焦 350 ms 后两档均通过，实测 350.5、350.6 ms。换成 Display P3 异色虚线 2 px、alpha 204 也通过。正常、延迟、异色三组场景的下一次 Tab 均到「导出 JSON」。 |

旧版拥挤模式偶发找不到 `#trial-session`、三图 4K 截图后读取 `singleFrame` 失败，在本次独立专项复验中均未复现，根因待查。[模式导航](https://github.com/pu-007/gaborsight-lab/blob/958fc060f502d4197a9ab2d8fa047508c850eb0f/tests/modes-browser.mbtx#L29-L44) · [三图取帧](https://github.com/pu-007/gaborsight-lab/blob/958fc060f502d4197a9ab2d8fa047508c850eb0f/tests/triplet-browser.mbtx#L108)

### 画廊 FIG.04

[复现入口](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/gallery/index.html#L593) 指向 [Science `17e22c5` 的命令块](https://github.com/pu-007/gaborsight-science/blob/17e22c55bc4c6c2b14a7e6e4c665f49654579ce3/docs/tutorials/staircase-reliability.md#limits-version-notes-and-references)。前两条命令生成阶梯稳健性图，第三条另生成配置矩阵。独立 Python 复算通过 32 组各 200 个种子、114 行轨迹。图中末柱 100% 来自 199/200 取整。重建 SVG、图源和 Lab 素材均为 7,665 字节，SHA-256 `cee32f5931781e4c5874bd4ccfd6f236ad3c9a0a997f5c14af4306b5356404aa`。

[画廊测试](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests/gallery_site.py#L203-L217) 按文字核对三个链接。旧版指向 `docs/gallery.md` 时在「复现入口」失败。新站点通过 17 项素材、六档视口、三档灯箱、八条实验路径及历史与返回检查。实读桌面适宽图、手机原尺寸滚动与图注链接。[复跑命令](../../tasks/active/GS-021.md#lab-最终提交的最小复验)

### 同提交工作流

旧版 `958fc06` 的 [verify 作业](https://github.com/pu-007/gaborsight-lab/actions/runs/52812660592/job/163478116691) 在 02:29:33 通过第 24 步，02:37:55 完成第 30、31 步。原跳过的七步最终全部通过。[quality](https://github.com/pu-007/gaborsight-lab/actions/runs/52812660453) 与 [Pages](https://github.com/pu-007/gaborsight-lab/actions/runs/52812660461) 成功。公网于 02:09 返回 `1ad8a5e`，02:37 返回 `958fc06`。

| 步骤 | 检查 | `02cbff0` 状态 |
| --- | --- | --- |
| 24 | 单图与下载复算 | 10:54:55 通过 |
| 25 | 移图与拥挤 | 通过 |
| 26 | 旧版 0.1.0 检查点与升级 | 通过 |
| 27 | 三图、4K 与下载回放 | 通过 |
| 28 | 清晰图像与五模式恢复 | 通过 |
| 29 | 完整自适应三图与清晰图像 | 通过 |
| 30 | 完整模式失败、恢复与有效次数边界 | 11:02:44 通过 |
| 31 | 备份独立复算 | 11:02:44 通过 |

12 月 31 日（北京时间），[主 CI](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367051/job/163737343376) 成功。[quality](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367006) 的 quick、concurrency、integration、history、config、backup 成功，手动 full 跳过。[Pages](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367117) 的 build、deploy、verify-public 均成功。[公网版本](https://pu-007.github.io/gaborsight-lab/version.json) 与本地构建逐字节相同，返回页首完整提交、Lab 和 Science 版本 `0.6.0`、来源 `registry` 和 Science 摘要 `3d93a390…64ffc`。

### 单图复跑

复跑单图时在 Lab 根使用 RC3、Python 虚拟环境、Playwright 1.66.0 和 Linux Chromium Headless Shell，设置 `CHROMIUM_PATH` 指向可执行文件。分别核对两档下载和篡改拒绝结果。

```sh
export MOON_WORK=off
moon update
moon check --deny-warn
moon build
out=$(mktemp -d)
moonx scripts/science-stamp.mbtx check-registry "$PWD" "$out/stamp.json"
moonx tests/single-demo.mbtx "$PWD" "$out/single" "$(command -v python)" "$CHROMIUM_PATH" "$out/stamp.json"
python -B tests/recompute_single_session.py "$out/single/1440x900-dpr1" "$out/single/1920x1080-dpr2" --stamp "$out/stamp.json" --mutations
```

### 语言统计

- **GitHub 实测**　12 月 31 日 10:54（北京时间），同一 GraphQL 查询返回 `main` 的 `02cbff0` 与仓库语言字节数，MoonBit 1,146,438、Python 1,142,432、CSS 142,389、HTML 66,914、JavaScript 10,476。10:57 和 11:06 [Languages](https://api.github.com/repos/pu-007/gaborsight-lab/languages) 读数一致。02:33 的历史读数依次为 859,495、863,882、123,454、62,213、6,664。
- **固定提交**　`git ls-tree -rl HEAD` 共 339 个文件、15,845,003 字节。70 个 `.mbt` 共 926,030 字节，48 个生产文件含平台 FFI 共 709,424 字节，22 个白盒测试 216,606 字节。16 个 `.mbtx` 脚本 232,389 字节。37 个 Python 文件 1,142,780 字节，其中浏览器测试与独立下载复算等 `tests/` 文件 1,124,787 字节，画廊资产工具 17,993 字节。[实现分工](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/README.md#L87) · [测试目录](https://github.com/pu-007/gaborsight-lab/tree/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests)
- **与实测对照**　16 个 `.mbtx` 命中属性。按 `.mbt`、清单和全部脚本相加，926,030 + 1,241 + 232,389 = 1,159,660 字节。扣除 `docs/preview.mbtx` 的 12,346 字节，得到 1,147,314，比平台多 876。与 `958fc06` 相比，单图脚本、画廊测试与页面分别增加 876、348、60 字节，恰与按上述口径及剔除 HTML 夹具后 MoonBit、Python、HTML 的差额相同。平台接口按仓库汇总，无法指定 SHA。[规则](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/.gitattributes) · [旧快照与分账决策](../decisions/0003-moonbit-first.md)

## 历史阶段

以下条目按当时的版本和验收范围保留。12 月 30 日 P6.2 本地集成见 [GS-020](../../tasks/active/GS-020.md)，公开复验见页首。

核对日期：2026-12-29。上一轮独立验收基线为 `6a0af3a53544777565f03f71097143f8ec5e6a0e`（0.5.0 已发布）；本轮主线提交 `7f79b5ec87d79484625a5f257cc7ad316442d492` 修复单图/移图题量说明并由协议配置统一生成说明，新增三图与清晰图像完整自适应实验模式（与四题演示隔离）；后续 `c31eab0` / `d6de0f9f3047cf93292082915211d1dbbbfbb128` 把完整模式两档视口无头流程、实际下载、独立复算、篡改拒绝与截图纳入仓库脚本和 CI。此后 P0 修复提交 `3d923a58f32c97084dcc6354e58cfda80b2c5ad0`（同提交 CI [52532320831](https://github.com/pu-007/gaborsight-lab/actions/runs/52532320831) 成功）补齐完整导出字段、单字段负例、未校准阶段与校准批次语义；P1 提交 `55641036995fc7511dfeb637483b71d7754e5d2c` 与 `17271d44d1eca7e8c30133022195ef3247182ad2`（当前 HEAD，同提交 CI [52538611280](https://github.com/pu-007/gaborsight-lab/actions/runs/52538611280) 成功）扩展到四完整模式两档视口、中断/零有效/最大有效/重复按键边界和禁用控件视觉区分。`moon.mod` 版本为未发布的 `0.6.0` 候选。已发布最新版本仍为 Mooncakes `0.5.0`。以上为 2026-12-29 核对基线；当前 0.6.0 已发布、GitHub `v0.6.0` Release 与 GitHub Pages 在线 Demo 已创建，见下方 P5 更新。以下每条区分「当前状态 / 证据 / 提交 / 复现命令 / 公开链接 / 仍存问题 / 解决办法 / 验收条件」。

**P3 发布前最终验收更新（2026-12-30，历史记录）。** Lab `main` 最终提交为 `0286a4fb205899e3f7ac29ca84b99a75e7d03b9a`（[Lab CI 52653819403](https://github.com/pu-007/gaborsight-lab/actions/runs/52653819403) 与 [Lab quality 52653819276](https://github.com/pu-007/gaborsight-lab/actions/runs/52653819276) 均成功）。从 GitHub 固定提交、不配置源码 workspace、全新 Moon 主目录解析注册表 Science `0.5.0`（ZIP SHA-256 `44739b47…fa869`）：JS 93/93、预览、来源戳与完整十组无头质量矩阵全部通过（259.45s，parallel 2）。P3 新增强制并发归档、`pagehide` 对延迟异步保存、禁用 Web Locks、丢失 `storage` 事件四个跨标签反例与备份同 ID 冲突/隔离回滚两个反例；实际发现并修复不同槽位并发归档丢失历史索引条目的缺陷（归档回调在全局独占保存锁内执行），并修复发布脚本允许清单漏掉 `history.css`；本地 `release.mbtx check`（不上传）重新通过，候选 ZIP 203 文件、4,361,237 字节、解压 6,200,633 字节、SHA-256 `33a8ff06…9ae4`，无缓存/临时日志/个人路径。仍未发布 `0.6.0`，Lab 仍依赖 Science `0.5.0`；`quality.yml` 的 `full` 仅覆盖 cross-mode/resilience/visual，本地 P3 已跑完整十组。详见 [GS-015](../../tasks/active/GS-015.md)。以下 P2 及更早条目保留历史记录。

**P6 产品视觉升级、视觉科学画廊与独立审计更新（2026-12-30，历史记录）。** Lab `main` 与 GitHub Pages 部署提交为 `dc51642a6f02f0f83c5c0793de14243a4c234667`（`85dfdac` 为 P6 集成提交，`24409af` 补 single-demo 对隐藏导航 `<summary>` 的跳过，`5983b86` 补 `clear_demo` 对新首页与折叠协议入口的导航，`dc51642` 将 `tab_to` 键盘预算提高到 120）。P6 合入首页重构（“探索视觉感知”首屏、三步指南、五模式实验大厅、统一品牌导航）、全局设计系统（`ui-tokens.css`、按钮/表单/焦点/深浅色、测量区域隔离）、视觉科学画廊（`/gaborsight-lab/gallery/`，17 个固定提交资产与灯箱）、独立视觉审计与门禁（`tests/visual_audit_gate.py` 最终 0 硬失败，基线 `48de18a` 报告保留）；静态站点白名单 33 文件，新增 `tests/home_browser.py`、`tests/ui_controls.py`、`tests/gallery_site.py`。Windows RC3 单测 99/99、`moon fmt/check/build/info`、发布脚本 7/7 与 build-site 2/2 通过；WSL 隔离 Chromium 下 `preview.py`、`public_demo.py`（本地 `/gaborsight-lab/` 子路径完整）、`home_browser.py`、`ui_controls.py`、`gallery_site.py`、十组质量矩阵（`all --parallel 2`，263.4s，全部 ok）、`single-demo` 两档与下载复算通过；`visual_audit_gate.py` 0 硬失败/399 advisory。未发布新版本、未移动标签，Lab `0.6.0` 发布源 `12fa035` 与注册表归档不变。P6 交接见 [GS-018](../../tasks/active/GS-018.md) 与 [Orca 交接](../agents/handoffs/P6-orca-review.md)。

**P5 正式发布、GitHub Pages 在线体验与清理更新（2026-12-30，历史记录，已被 P6 视觉升级更新取代）。** Lab `0.6.0` 已从授权固定源提交 `12fa03529962718606214f534bcd47a3a263fad4` 正式发布到 [Mooncakes](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0)：注册表 206 个文件、压缩 4,371,898 字节、解压 6,240,865 字节、SHA-256 `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5`、`created_at` `2026-12-30T05:08:54.771532+00:00`、MIT、未弃用、`latest_version=0.6.0`，依赖注册表 Science `0.6.0` 与 Rabbita `0.18.0`；固定脚本 check → dry-run 202 → publish 200 → 独立只读 verify（全新 Moon home/无登录/`MOON_WORK=off`）与下载源码构建 `web.js` 3,411,260 字节、`science-stamp check-registry`、`preview.py`、两档 `single-demo` 和独立复算/篡改拒绝通过。公开在线 Demo 已启用并部署 GitHub Pages：<https://pu-007.github.io/gaborsight-lab/>（`build_type=workflow`，`.github/workflows/pages.yml` 的 build/deploy 权限分离、main SHA 门禁、10 文件静态 allowlist、本地 `/gaborsight-lab/` 子路径与公网 HTTPS 完整 `tests/public_demo.py`、部署后 smoke；最终 Lab main `48de18a3a90efa7e776783b99bcbd5843ff641f4`，Pages 运行 [52689093155](https://github.com/pu-007/gaborsight-lab/actions/runs/52689093155)）。Lab JS 98/98、`preview.py`、质量 quick（smoke+a11y）与 visual、本地子路径完整回归与公网 HTTPS 验证（205 请求同源 GET、无上传、五模式/方向、单图与完整实验、下载/备份/配置/深链接/跨标签/多视口）通过；清理 30 个旧工作树、18 个已合并临时分支并释放约 2.3 GB。Lab 发布后 main 含 Pages/文档提交，不与 Mooncakes 0.6.0 源码包逐字节相同；证据边界不变。详见 [GS-017](../../tasks/active/GS-017.md)；P5-B 已将 Lab 0.6.0 发布源 `12fa035` 固定为 annotated `v0.6.0` 标签与 [GitHub Release](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0)（P5 主任务自身未执行 Release 创建），见[发布与版本](../releases/README.md)；P4 及更早条目保留历史记录，与本节不一致处以本节为准。

**P4 Science 0.6.0 依赖升级与对比敏感度更新（2026-12-30，历史记录，已被 P5 发布更新取代）。** Lab `main` 最终提交 `12fa03529962718606214f534bcd47a3a263fad4`（依赖升级与对比敏感度提交 `0b6db75`；首次推送因旧只读导出精确相等测试未兼容新增派生字段失败，`12fa035` 修复后同提交 CI [Lab 52678934533](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934533) 与 [Lab quality 52678934499](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934499) 成功）。Lab 已升级到注册表 Science `0.6.0`（ZIP SHA-256 `3d93a390…64ffc`，362 文件）并通过 `@photometry.contrast_sensitivity` 仅为单图检测与三图无侧翼对照（演示/完整）的有效 Michelson 阈值展示/导出对比敏感度（1/C），保留原 `threshold`/单位，不重写公式，不表示视力或临床结果；非适用协议与缺失/非法/溢出/换算失败给出明确原因。结果页 `#contrast-sensitivity`、JSON/CSV 末尾四字段、历史详情派生显示、新增「查看 0.5.0 旧会话」只读入口；备份导入允许旧 0.3.0–0.5.0 导出缺省四字段，当前 0.6.0 导出强制校验。JS 98/98，`.mbti` 无差异；WSL 十组质量矩阵、`preview.py`、单图/三图/移图/清晰图像/完整模式浏览器回归与独立 Python 复算、旧 0.1.0 升级与 0.2.0 只读、`release.mbtx check`（候选 ZIP 206 文件、4,368,601 字节、解压 6,235,182 字节、SHA-256 `76d2a757…`）全部通过。Lab `0.6.0` 尚未发布，Lab dry-run/publish 未执行并等待负责人单独授权。详见 [GS-016](../../tasks/active/GS-016.md)；P3 及更早条目保留历史记录，与本节不一致处以本节为准。

**P2 集成更新（2026-12-29，历史记录）。** Lab `main` 由 4 个 P2 分支（实验配置、长期历史中心、本地备份恢复、P2 质量矩阵）加集成修复更新到 `a7c861e5abd56699b3a636c6a0e132dc7e7817a9`。当前 0.6.0 候选：JS 测试 93/93，WSL 无头 Chromium 质量组 a11y/smoke/config/backup/tabs（`--expect-fixed`）/integration(A–E)/history/visual/resilience/cross-mode 全部通过，`clear_demo.py --combined` 三视口通过（旧单图夹具块由 CI 执行），文档本地链接 12 文件/157 条缺失 0。本轮修复跨标签覆盖/回滚/复活、自定义配置历史/备份身份、390×844 缓冲不足提示、焦点/禁用控件对比度等，并加入质量 CI（`quality.yml`：快速门禁、跨标签、集成、config/history/backup 模块与手动 full）。首次推送后修复 `tests/single-demo.mbtx` 对新增配置摘要 details/窄屏 512 提示的兼容（`de82929`）、`tests/triplet-browser.mbtx` 对异步停止保存和 360 窄屏 512 提示的兼容（`f31dece`），以及 `adopt_saved_trial` 在异步保存成功后再起算首帧请求时间、避免锁等待挤占帧延迟上限（`a7c861e`），均保持旧构建兼容；最终同提交 CI：[Lab 52584560658](https://github.com/pu-007/gaborsight-lab/actions/runs/52584560658) 与 [Lab quality 52584560305](https://github.com/pu-007/gaborsight-lab/actions/runs/52584560305) 均成功。仍未发布 0.6.0，未运行 release check/dry-run/publish；Lab 主线仍依赖注册表 Science 0.5.0。以下较早条目保留历史记录，与本节不一致处以本节为准。

## 阶段三九项标准

下列分项保留 12 月 29 日至 30 日的测试条件、问题与补充记录。[12 月 31 日九项核查](#公开提交的九项核查)

### 1. 以 MoonBit 为主要实现语言

- **状态**：满足。
- **证据**：应用代码在 `cmd/web/*.mbt` 以 MoonBit + Rabbita 0.18.0 编写；JS FFI 仅限 Canvas、全屏、帧调度、本地存储等平台能力，边界写入 `docs/application.md`；科学计算全部经 Mooncakes Science 0.6.0 公共 API 调用（含 `photometry.contrast_sensitivity`），不在前端复制算法。
- **提交**：`17271d44d1eca7e8c30133022195ef3247182ad2`。
- **复现命令**：`moon check --deny-warn --target js`、`moon build --target js`。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab>。
- **仍存问题**：无。
- **验收条件**：CI 与发布构建均由 MoonBit 源码生成 `web.js`。

### 2. GitHub 仓库公开可访问，提交记录清晰

- **状态**：满足。
- **证据**：公开 main 可克隆；本轮提交将协议文案配置、完整模式、测试和文档集中记录，历史中保留失败样本与修正提交。
- **提交**：`17271d44d1eca7e8c30133022195ef3247182ad2`（含前序 `3d923a5`、`5564103`）。
- **复现命令**：`git clone https://github.com/pu-007/gaborsight-lab.git`、`git log --oneline -10`。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/commits/main>。
- **仍存问题**：无。
- **验收条件**：提交历史可对应到源码、测试与文档。

### 3. 源代码结构清晰，能够完成声明的核心功能

- **状态**：基本满足，长期功能仍有缺口。
- **证据**：单图、三图（两协议与无侧翼对照）、清晰图像、移图、拥挤、拥挤方向识别均有校准→练习→正式→反馈→中断/恢复→历史→JSON/CSV 导出路径；三图/清晰图像的演示与完整实验使用独立协议 ID、存储键、会话配置和导出字段；协议文案与停止条件从同一 `SessionConfigRecord` 生成，避免再次出现「四题」文案漂移。
- **提交**：`17271d44d1eca7e8c30133022195ef3247182ad2`。
- **复现命令**：`moon test --target js --deny-warn`（62 项）、`moon build --target js`。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/blob/main/docs/training.md>。
- **仍存问题**：本轮完善了完整模式导出校验、未校准阶段、重复按键与四条完整协议边界；多会话筛选/日期筛选/趋势图/阶梯轨迹/JSON 导入/备份恢复已在 0.6.0 集成并发布（历史中心 + 备份 v1）；长期报告仍需区分不可比协议；P4 已通过 Science 0.6.0 公开 API 接入单图与无侧翼对照的对比敏感度展示/导出，其余协议明确标为不适用。
- **解决办法**：在下一阶段扩展本地历史模型与导出复算，并为每种模式补真实截图、图注与重建步骤。
- **验收条件**：声明的模式、状态和导出均可复现；未实现能力明确标为规划。

### 4. README 包含目标、安装、使用和可复现示例

- **状态**：基本满足，配图仍有缺口。
- **证据**：README 说明项目范围、预览与校准、五模式与方向协议、演示/完整模式区别、键盘路径、恢复、历史、阈值与缺失原因、本地运行、MoonBit/Rabbita 分工、许可与非医疗器械声明；本轮更新模式表、完整实验章节和发布包说明。
- **提交**：`17271d44d1eca7e8c30133022195ef3247182ad2`。
- **复现命令**：按 README 运行 `moon update && moon check --deny-warn && moon test --deny-warn && moon build`，再用 `python3 -m http.server 4178 --bind 127.0.0.1` 打开页面。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab#readme>。
- **仍存问题**：首页及完整实验模式尚缺新截图；用户手册可继续补充 FAQ 与各模式真实流程图片。
- **解决办法**：用合成数据与隔离无头 Chromium 采集截图，保留脚本、参数与图注后入库。
- **验收条件**：首次用户按 README 与用户手册可完成一次训练并理解结果与限制。

### 5. 持续集成覆盖检查、构建和测试

- **状态**：满足，质量矩阵门禁已入 CI。
- **证据**：`.github/workflows/ci.yml` 包含 `moon fmt --check`、脚本格式检查、`moon check --deny-warn`、`moon build`、`moon test --deny-warn`、released Science 归档来源核验、`tests/preview.py`、单图/移图/拥挤/旧版本/三图/清晰图像浏览器回归与复算、证据清单与发布脚本测试。本轮两提交 push CI 均成功：[7f79b5e](https://github.com/pu-007/gaborsight-lab/actions/runs/52484692079) 与 [c31eab0](https://github.com/pu-007/gaborsight-lab/actions/runs/52488113517)（含新的完整模式浏览器、下载复算与篡改拒绝步骤）。
- **提交**：`17271d44d1eca7e8c30133022195ef3247182ad2`。
- **复现命令**：见 workflow；本地对应 `moon fmt --check && moon check --deny-warn && moon build && moon test --deny-warn` 与 WSL `python3 tests/preview.py`。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/blob/main/.github/workflows/ci.yml>。
- **仍存问题**：CI 已包含四模式两档视口、边界、旧记录兼容、独立复算和备份参考检查；新增 `quality.yml` 覆盖快速门禁、跨标签（`--expect-fixed`）、A–E 集成、config/history/backup 模块浏览器回归；Lab 文档本地链接 12 文件/157 条缺失 0。
- **解决办法**：在 Lab CI 增加文档链接检查；跨标签并发需要 storage 锁/冲突策略后再补双页测试。
- **验收条件**：CI 覆盖格式、检查、构建、测试、浏览器回归、复算和文档检查，且无跳过步骤被当成通过。

### 6. 至少一个可运行示例或最小使用样例

- **状态**：满足。
- **证据**：`index.html` + `lab.css` + MoonBit 前端可从源码本地运行；`tests/preview.py` 与 `tests/clear_demo.py` 提供可复跑的合成流程；本轮依赖校验后的完整模式可从 `?mode=triplet&protocol=spacing-full&session=a` 与 `?mode=clear-full&session=a` 进入并完成练习与正式作答。
- **提交**：`17271d44d1eca7e8c30133022195ef3247182ad2`。
- **复现命令**：`moon build && python3 -m http.server 4178 --bind 127.0.0.1`；或 `python3 tests/preview.py`（Linux/WSL 无头 Chromium）。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab>。
- **仍存问题**：尚无已部署公开演示站点（本会话不部署公开服务）。
- **解决办法**：由负责人决定是否部署；当前以源码运行与合成回归为可复现样例。
- **验收条件**：干净检出按文档可构建并完成至少一个完整模式流程。

### 7. 完整测试覆盖核心功能路径

- **状态**：基本满足，仍有未覆盖矩阵。
- **证据**：Windows 原生 JS `moon test --deny-warn` 62/62 通过（原 49 + 协议文案 3 + 完整模式 5 + P0/P1 新增 5）；WSL 隔离无头 Chromium 通过 `tests/preview.py`（预览与校准）和本轮完整模式 smoke（同源入口文本、校准、练习不落盘、首次正式作答写入 `gabor-sight:clear:full:v1:a:registry:<SHA>` 与 `gabor-sight:triplet_flanker_spacing_2ifc_full_v1:v1:a:registry:<SHA>`、阶梯配置与刺激条件字段）。此前版本新增 `tests/full_modes.py` 在两模式、两档视口（1440×900 DPR 1 与 1920×1080 DPR 2）中完成 7 次合成作答至 2 次反转停止、退出全屏、实际下载 JSON/CSV、独立 Python 重算阶梯/阈值/\(log10_sd\)/单位/校准与 CSV 行，并拒绝阈值与估计原因篡改；截图（1440×900 DPR 1，`docs/images/full-*.webp`）已由本地实际查看。既有单图/移图/拥挤/三图/清晰图像演示浏览器与复算基线保留在 CI；Lab CI [52488113517](https://github.com/pu-007/gaborsight-lab/actions/runs/52488113517)（c31eab0）与 [52492592752](https://github.com/pu-007/gaborsight-lab/actions/runs/52492592752)（d6de0f9，完整模式两档视口）均成功。
- **P0/P1 增补证据（2026-12-29）**：JS 62/62；WSL 无头 Chromium 通过 `tests/full_modes.py`（四完整模式 × 1440×900 DPR 1 / 1920×1080 DPR 2，含未校准阶段、导出禁用与提示、独立字段/CSV 复算、JSON 与 CSV 单字段负例）和 `tests/full_mode_edges.py`（四模式 1440×900：退出全屏中断→重试同计划→再次中断→停止零有效导出；连续 12 次正确→`ValidTrialLimit`/`insufficient_reversals`/空阈值；同一应答连按两次只提交一次）。实际查看未校准入口与反转不足结果截图，确认阶段标签、探索性说明、禁用导出控件与历史列表可见；P0 提交 CI [52532320831](https://github.com/pu-007/gaborsight-lab/actions/runs/52532320831) 成功，P1/CSS 提交 CI [52538611280](https://github.com/pu-007/gaborsight-lab/actions/runs/52538611280) 成功。
- **P2 集成后（2026-12-29）**：`moon test --target js --deny-warn` 93/93（含配置/历史/备份契约与跨标签协调新增测试）；WSL 质量组全部通过（a11y、smoke、config、backup、tabs、integration A–E、history、visual、resilience、cross-mode），`clear_demo.py --combined` 三视口通过；`full_modes.py`、`full_mode_edges.py`、`preview.py` 复跑通过。实体设备、真实读屏与实体显示器多窗口焦点仍未验证；无头截图为合成数据。
- **提交**：`a7c861e5abd56699b3a636c6a0e132dc7e7817a9`。
- **复现命令**：`moon test --target js --deny-warn`；WSL `tests/quality_all.py <root> <dest> --stamp <stamp> --groups all`、`tests/clear_demo.py <root> <dest> --combined --stamp <stamp>`、`tests/preview.py`、`tests/full_modes.py <root> <dest> [--stamp ...]`、`tests/full_mode_edges.py <root> <dest> [--stamp ...]`；CI 中的 `tests/single-demo.mbtx`、`tests/modes-browser.mbtx`、`tests/triplet-browser.mbtx` 等。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/blob/main/docs/testing.md>。
- **仍存问题**：演示五模式的同源切换/槽隔离/失焦/超时/存储失败/旧版迁移/键盘焦点已有组合脚本；四个完整模式的正常反转（两档视口）与零有效/中断恢复/最大有效/重复按键（1440×900）已自动化，跨标签并发已在 Linux 无头 Chromium 回归（含 `--expect-fixed` 与 A–E 集成）；真实屏幕阅读器、实体设备亮度/视距/发光时间和实体显示器多窗口焦点仍未验证。
- **解决办法**：扩展组合脚本覆盖两档视口与其余故障场景并保存证据清单；未覆盖条件继续标为未验证。
- **验收条件**：核心故障矩阵都有可复跑测试与最小失败样本记录，不把未验证写成通过。

### 8. 发布到 Mooncakes

- **状态**：Lab 0.6.0 已发布（2026-12-30，并已创建 annotated `v0.6.0` 标签与 GitHub Release）；此前 0.5.0 仍可安装；GitHub Pages 在线 Demo 已部署（P5 当时部署提交 `48de18a`；P6 后当前 main 与 Pages 部署为 `dc51642`，现网以 `version.json` 为准）。
- **证据**：`pu-007/gaborsight-lab@0.6.0` 已正式发布（206 文件、压缩 4,371,898 字节、SHA-256 `4dcd82a0…97ef5`，依赖 Science 0.6.0 与 Rabbita 0.18.0；发布源 `12fa035`）；P5 部署了 GitHub Pages 在线 Demo，不创建独立演示仓库。GitHub [Release v0.6.0](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0) 指向同一发布源；0.5.0（100 文件，SHA-256 `657243c7…`）保留为历史版本。
- **提交**：0.6.0 发布源 `12fa03529962718606214f534bcd47a3a263fad4`（tag `v0.6.0` 目标）；P5 发布后 main 与部署 `48de18a3a90efa7e776783b99bcbd5843ff641f4`；P6 后当前 main 与 GitHub Pages 部署 `dc51642a6f02f0f83c5c0793de14243a4c234667`（历史部署链 `24409af`、`5983b86`）；0.5.0 源 `6a0af3a`。
- **复现命令**：`moonx scripts/release.mbtx verify 0.6.0`；`moonx scripts/release.mbtx verify 0.5.0`；发布前 `moonx scripts/release.mbtx check`（后续版本仍需授权）。
- **公开链接**：<https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0> · <https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0> · <https://pu-007.github.io/gaborsight-lab/>。
- **仍存问题**：无发布阻塞；Mooncakes 正式归档摘要已核对为 `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5`（206 文件、4,371,898 字节）；Windows 本地候选 ZIP `76d2a757…` 不是正式发行摘要。发布后 `main` 的站点/文档提交不属于 0.6.0 包。
- **解决办法**：后续版本与展示更新按授权流程单独提交；GitHub 正式标签与 Release 已由 P5-B 完成。
- **验收条件**：授权后 publish 成功、新消费者独立构建并核对版本。

### 9. 使用 OSI 认可的许可证，符合参考项目与依赖许可要求

- **状态**：满足。
- **证据**：仓库 `LICENSE` 为 MIT；旧 Vue 原作原创代码采用 MIT，未复用第三方素材；Rabbita 为 Apache-2.0，README 说明分发构建包时应附许可与版权声明。
- **提交**：`17271d44d1eca7e8c30133022195ef3247182ad2`。
- **复现命令**：查看 `LICENSE`、`moon.mod`、README 许可段。
- **公开链接**：<https://github.com/pu-007/gaborsight-lab/blob/main/LICENSE>。
- **仍存问题**：发布 ZIP 的分发许可声明核对需在下次发布时复核。
- **验收条件**：源码包与任何静态构建产物均附正确许可与第三方声明。

## 季度社区项目四项维度

沿用早期季度材料的维度和权重。各项分值表示当时的权重，十二月官方评分待确认。[口径说明](checklist.md#交付核查)

### 工程深度与实现强度（25 分）

- **已有证据**：五模式和独立方向协议均有完整会话状态机、校准、练习隔离、失败恢复、重放校验、本地历史和 JSON/CSV 导出；三图和清晰图像完整自适应测量与演示协议分离；P0/P1 补齐四模式导出字段独立复算与单字段负例、未校准/中断恢复/零有效/最大有效/重复按键边界，且实际读图确认阶段标签与禁用控件。
- **缺口与计划**：配置预设/快照、历史筛选/详情/阶梯轨迹/趋势、导入只读、备份 v1 与跨标签协调已在 0.6.0 集成并发布；真实纵向训练数据、外部导入格式扩展、无障碍人工复核与 UI 精修仍在后续。

### 技术贡献与攻关（25 分）

- **已有证据**：MoonBit 枚举表达阶段与中断原因、纯函数更新与命令/订阅边界、校准批次与来源戳校验、保存前写盘、暂停/失焦/超时失败样本、历史焦点裁切修复与自动断言；协议文案/范围由配置同源生成并区分演示与完整；`required_calibration_epoch` 运行门槛与历史 `calibration_epoch` 语义已写入文档与测试；侧翼间距估计明确标为探索性。
- **缺口与计划**：未做浏览器性能或内存基准；未与成熟 Web 实验框架对比；下一步建立可重复测量并如实报告环境与结果。

### 生态增量（25 分）

- **下游使用关系**：Lab 是 Science 的真实下游应用：已发布 Lab 0.6.0 依赖注册表 Science `0.6.0` 并调用 `staircase.Session`、`ContrastPair`、`frame.generate_local_layout`、`crowding`、`moving_gabor` 与 `photometry.contrast_sensitivity`；在线 Demo 同样解析注册表 Science 0.6.0 并显示于页脚/`version.json`。这是本项目内部采用，不当作外部第三方采用。
- **2026-12-29 Mooncakes 搜索**：`vision training` 等关键词见游戏/神经网络项目，未见同一定位（弱视训练实验流程 + 可复算导出）的成熟 MoonBit 应用；不能据此宣称唯一。
- **缺口与计划**：尚无外部第三方采用记录；下一步提供独立使用案例与可复现文档，区分内部与外部。

### 开发与验证能力（25 分）

- **已有证据**：由独立复核发现的题量文案、未校准「会话进行中」、完整导出字段校验不足与校准批次语义出发，逐项复现并建立可复跑正例/单字段负例（`tests/full_mode_reference.py`）、状态机用例和浏览器边界脚本；CI 覆盖格式、严格检查、构建、62 项测试、浏览器回归与复算，保留旧演示兼容。
- **缺口与计划**：完整模式无头流程、下载复算、边界、配置/历史/备份、跨标签与 A–E 集成回归已入 CI；文档本地链接检查已建立；真实读屏与实机环境仍缺；Windows native 不适用（Lab 只支持 JS）。

## 仍待负责人确认

- 0.6.0 已发布并部署在线 Demo；后续版本范围与发布说明待确认。
- 公开演示站点与视觉科学画廊已部署（<https://pu-007.github.io/gaborsight-lab/>、<https://pu-007.github.io/gaborsight-lab/gallery/>）；P6 视觉升级已交付，后续版本范围与发布说明待确认。
- 完整模式截图采集与用户手册扩展的优先级。
- 赛事终验材料、外部采用证据与任何申报承诺需本人核对。
