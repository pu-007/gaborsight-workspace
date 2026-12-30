# GaborSight Lab 0.6.0 发布说明（候选草稿）

> **状态：候选草稿，尚未发布。** Lab Mooncakes 最新版本仍为 `0.5.0`；本文件不是
> 已发布公告，不代表已执行 dry-run、publish、创建 GitHub Release 或部署站点。
> Science `0.6.0` 已于 2026-12-30 正式发布，Lab `0.6.0` 候选已升级到注册表 Science `0.6.0`
> 并接入对比敏感度；Lab 正式发布必须获得维护者对版本和完整提交 SHA 的明确授权，并按
> [Lab 发布手册](https://github.com/pu-007/gaborsight-lab/blob/main/docs/release.md)
> 与 Workspace 发布记录执行。

## 版本定位

Lab `0.6.0` 把 Lab 从单图/多模式演示推进为可完整走通“配置 → 校准 → 练习 →
正式作答 → 恢复 → 结果 → 历史/趋势 → 备份恢复/导出”的本地实验性应用，同时保留
已发布 `0.5.0` 的旧记录和只读入口。它是研究、教学与训练辅助工具，不是医疗
器械，不提供诊断或疗效保证。

## 新增内容

- **完整实验模式与演示分离**：三图三个完整协议（固定间距测中心对比度、固定
  对比度调间距、无侧翼对照）与清晰图像完整实验，使用独立协议 ID、存储键、线性/
  几何 `staircase.Session`、有效上限/反转停止及阈值缺失原因；四题演示保留原协议
  与无阈值语义。
- **实验配置**：快速演示、标准练习、完整流程、自定义预设；表单校验不静默裁剪；
  非默认配置保存不可变 `config_snapshot`，使用 `:cfg:<fingerprint>` 独立存储键，
  已有会话锁定快照并支持显式“新建配置（保留旧历史）”。
- **历史中心**（`?view=history`）：汇总当前检查点、长期归档与经校验的导入只读
  记录；筛选、单次详情、逐题阶梯曲线、多次趋势、条件对照、归档与导入提示；
  不同协议/配置/单位/校准/类型不混入同一趋势，缺失阈值不补零。
- **本地备份 v1**（`?mode=backup`）：导出当前槽位、归档和导入记录；预览/取消、
  只读导入命名空间、内容标识幂等、同标识不同内容冲突不覆盖、未验证原件隔离且
  不进入历史/趋势、写失败逆序回滚。
- **跨标签保存协调**：全局独占 Web Locks 内比较写入/幂等/冲突并在同一锁内归档
  历史索引；`storage` 事件冻结旧页并提供重新加载；无 Web Locks 时安全退化为同步
  比较/回读与冲突提示；`pagehide` 同步比较写入保留 `FocusLost`。
- **可访问性与窄屏**：390×844 等窄屏在缓冲不足时给出 ≥512 像素的可操作提示；
  统一焦点/禁用控件与历史导入 badge 样式；完整模式异步保存完成后再起算首帧
  请求时间，避免锁等待影响帧延迟上限。
- **Science 0.6.0 与对比敏感度**：依赖升级到已发布 `pu-007/gaborsight-science@0.6.0`
  （ZIP SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`，362 文件），
  通过 `@photometry.contrast_sensitivity` 仅为单图检测与三图无侧翼对照的适用 Michelson 阈值
  展示并导出对比敏感度（1/C）；保留原 `threshold` 与单位，不重写公式，不表示视力或临床结果，
  非适用协议与缺失/非法阈值给出明确原因。结果页 `#contrast-sensitivity`、JSON 四字段与
  CSV 末尾四列；新增「查看 0.5.0 旧会话」只读入口，旧 0.5.0 导出缺少对比敏感度字段可导入，
  0.6.0 导出强制校验。
- **测试与证据**：JS 单元测试 98 项（含对比敏感度换算/适用范围/导出/备份兼容）；新增跨模式 13 路由、故障恢复、跨标签 11
  场景、配置/历史/备份、可访问性、视觉、集成 A–E、完整模式两档视口与边界回归；
  P3 补并发归档、页面卸载竞争、无 Web Locks、丢失存储事件、备份同 ID 冲突与
  隔离原件配额回滚反例；P4 将浏览器与独立 Python 参考升级到 Science 0.6.0 并校验新导出字段。

## 兼容性与数据迁移

- `0.1.0`–`0.5.0` 旧会话键保留并继续以只读入口展示/导出原始记录（0.5.0 由「查看 0.5.0 旧会话」打开）；历史中心扫描
  旧键并提示只读，不修改原值。旧备份夹具按只读导入验证；旧 0.3.0–0.5.0 导出缺少
  四个 `contrast_sensitivity*` 字段允许缺省，当前 0.6.0 导出强制校验。
- 默认标准配置保持原存储键和导出字段；自定义/非默认配置追加 `config_snapshot`
  与 `:cfg:` 键。导入只读记录不写入实时训练槽位。
- 当前候选已依赖已发布的 Science `0.6.0`，来源戳与 JS/浏览器/质量矩阵复验已完成；
  Lab `0.6.0` 尚未发布到 Mooncakes，需维护者另行授权 dry-run/publish。

## 性能、验证与检查依据

- `0.6.0` 候选的 P4 源提交为
  `12fa03529962718606214f534bcd47a3a263fad4`（依赖升级与对比敏感度提交 `0b6db75`；修复旧只读导出测试后重新通过 CI；前序基线 `0286a4fb205899e3f7ac29ca84b99a75e7d03b9a`）。
  在 WSL 隔离环境解析注册表 Science `0.6.0`（ZIP SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`）：
  `moon fmt --check`、`moon check --deny-warn`、`moon build`、JS 98/98 测试、
  `science-stamp check-registry`、`tests/preview.py` 与十组无头质量矩阵（smoke/backup/integration/config 77.9s；cross-mode/resilience/tabs/history/a11y/visual 200.3s）
  以及 `single-demo`、`modes-browser`、`triplet-browser`、`clear_demo --combined`、`full_modes`、`full_mode_edges` 全部通过。首次推送的
  `0b6db75` 在 Lab CI 的旧 0.1.0 升级/只读导出步骤失败：新增对比敏感度派生字段使旧测试的
  `result` 精确相等断言不再成立；`12fa035` 将 `science-upgrade`、`legacy_registry`、
  `recompute-single-demo` 改为保留原结果字段并显式核对新增四字段（`clear_demo` 历史三图路径同步），
  重新通过同一提交 CI。
- 本地发布检查 `moonx scripts/release.mbtx check`（不上传、不发布）通过，实际
  候选 ZIP 为 206 个文件、4,368,601 字节、解压 6,235,182 字节、SHA-256
  `76d2a757aaa212b9f6fa27041e82f04d7cceea405a7ff2a898ce6a9031cfc053`；内容为
  `cmd/web/`、`docs/`、`scripts/`、`tests/` 与根入口/样式/许可文件，不含
  `_build/`、缓存、临时日志或个人路径；包含新增的 `cmd/web/contrast_sensitivity.mbt`、
  `cmd/web/contrast_sensitivity_wbtest.mbt` 与 `tests/contrast_reference.py`。
- 浏览器证据全部来自 Linux/WSL 无头 Chromium 隔离临时上下文和合成数据；跨标签、
  故障恢复、配置/历史/备份、可访问性、多视口/4K/缩放截图和下载字段独立复算由
  `tests/quality_all.py` 分组复跑。AX 自动检查不是真实屏幕阅读器实测；无头浏览器
  不是实体显示器测量；接口测试不等于长期训练效果。

## 安装与运行

正式发布后的源码包安装与本地构建：

```sh
moon add pu-007/gaborsight-lab@0.6.0
moon update
moon build
python3 -m http.server 4178 --bind 127.0.0.1
```

当前未发布时请按[仓库 README](https://github.com/pu-007/gaborsight-lab#本地运行)
克隆源码运行。Mooncakes 分发源码、文档与回归脚本；部署 Web 站点需要另行组装
静态入口、样式、构建产物和第三方许可，当前没有部署站点。

## 已知限制

- 短阶梯（标准练习）是流程与教学配置；完整流程采用更长反转/有效上限，但模拟
  结果不自动等同于其他协议或临床精度；三图侧翼间距完整实验是探索性估计，
  不能解释为标准心理物理阈值或感受野大小。
- 跨标签并发、无头焦点和缩放在 Linux 无头 Chromium 验证；实体显示器上的物理
  多窗口焦点、实际亮度/发光时序、真实读屏、真实用户长期训练数据和外部第三方
  采用未验证。
- 仅 localStorage 单浏览器配置，无加密/云同步；导入是整文件校验与逆序回滚，
  不是大规模数据库事务；候选尚未发布，也未部署。
