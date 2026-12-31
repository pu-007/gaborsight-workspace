# GaborSight Lab · 赛事验收矩阵

[申报与验收清单](checklist.md) · [Science 验收矩阵](acceptance-matrix-science.md) · [项目进度](../../PROGRESS.md) · [Lab 仓库](https://github.com/pu-007/gaborsight-lab)

2026-12-31 独立复验的公开主线为 [`02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0`](https://github.com/pu-007/gaborsight-lab/tree/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0)。两档单图均能拒绝隐藏焦点轮廓的负例。第 8 项核对注册表 `0.6.0`。下表记录项目自查，赛事终验待确认。[三仓起点](../../tasks/history/GS-021.md) · [安装勘误](../releases/README.md#安装勘误)

## 公开提交的九项核查

| 项目 | 结果 | 复跑方法与证据 |
| --- | --- | --- |
| 1. MoonBit 主实现与编译器 | 通过 | MoonBit + Rabbita 驱动消息、校准、会话、存储与导出，通过 JS FFI 调用浏览器。`moon version --all` 在独立复验中报告 `moonc v1.0.0-rc3+59b6157b9`。[入口](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/cmd/web/main.mbt#L659) · [导入](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/cmd/web/moon.pkg) · [同提交工作流](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367051) |
| 2. 公开仓库和历史 | 通过 | 可公开克隆。检出上列 SHA 后 `git rev-list --count HEAD` 得 131。[提交历史](https://github.com/pu-007/gaborsight-lab/commits/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0) · [从发布源到复验提交](https://github.com/pu-007/gaborsight-lab/compare/12fa03529962718606214f534bcd47a3a263fad4...02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0) |
| 3. 结构和核心功能 | 两档通过 | 单图从校准、练习、失焦重试到恢复、导出、复算可跑。五模式的业务状态、历史、备份和浏览器适配可分别核查。[应用结构](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/docs/application.md) · [质量作业](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367006) |
| 4. README 的安装与示例 | 通过，归档有勘误 | GitHub 的构建、首次练习和下载示例可复现。两张图来自 [`0db2a58`](https://github.com/pu-007/gaborsight-lab/tree/0db2a58472328058abbb7af893ebf5375ab56050)。主线已标明截图来源和部署版本入口。包内第 64 行仍链接 `0.5.0`。[本地运行](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/README.md?plain=1#L44-L58) · [截图说明](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/README.md?plain=1#L11) · [版本说明](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/README.md?plain=1#L102) · [包内原文](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/README.md?plain=1#L64) |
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

[画廊测试](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests/gallery_site.py#L203-L217) 按文字核对三个链接。旧版指向 `docs/gallery.md` 时在「复现入口」失败。新站点通过 17 项素材、六档视口、三档灯箱、八条实验路径及历史与返回检查。实读桌面适宽图、手机原尺寸滚动与图注链接。[复跑命令](../../tasks/history/GS-021.md#lab-最终提交的最小复验)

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
- **固定提交**　`git ls-tree -rl HEAD` 共 339 个文件、15,845,003 字节。70 个 `.mbt` 共 926,030 字节，48 个生产文件含平台 FFI 共 709,424 字节，22 个白盒测试 216,606 字节。16 个 `.mbtx` 脚本 232,389 字节。37 个 Python 文件 1,142,780 字节，其中浏览器测试与独立下载复算等 `tests/` 文件 1,124,787 字节，画廊资产工具 17,993 字节。[实现分工](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/README.md?plain=1#L87) · [测试目录](https://github.com/pu-007/gaborsight-lab/tree/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/tests)
- **与实测对照**　16 个 `.mbtx` 命中属性。按 `.mbt`、清单和全部脚本相加，926,030 + 1,241 + 232,389 = 1,159,660 字节。扣除 `docs/preview.mbtx` 的 12,346 字节，得到 1,147,314，比平台多 876。与 `958fc06` 相比，单图脚本、画廊测试与页面分别增加 876、348、60 字节，恰与按上述口径及剔除 HTML 夹具后 MoonBit、Python、HTML 的差额相同。平台接口按仓库汇总，无法指定 SHA。[规则](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/.gitattributes) · [旧快照与分账决策](../decisions/0003-moonbit-first.md)

## 历史阶段

12 月 29 日建立的矩阵从 `0.5.0` 起对照 P2 集成、P3 独立验收与 12 月 30 日的发布。原表保留了每轮的命令、读数、候选缺口和当时的工作流。

- [12 月 29–30 日阶段记录与旧版九项逐条核对](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/docs/competition/acceptance-matrix-lab.md#历史阶段) · [季度四维证据](quarterly-evidence.md)
- [P3 并发归档反例](../../tasks/history/GS-015.md) · [Science 依赖升级](../../tasks/history/GS-016.md) · [0.6.0 发布与 Pages](../../tasks/history/GS-017.md) · [画廊与视觉审计](../../tasks/history/GS-018.md)
- [12 月 31 日独立复验](../../tasks/history/GS-021.md) · [当日联验清单](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/repositories.tsv)

## 仍待负责人确认

完整模式截图与用户手册扩展的优先级待定。真实读屏、实体多窗口焦点、长期用户研究和浏览器性能与内存基准尚缺。赛事终验、申报承诺与外部采用证据待负责人核对。[未决事项](../../GOALS.md#后续规划)
