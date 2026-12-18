# 从源代码到 Mooncakes 和 Lab

[工程目录](README.md) · [GitHub 操作](github-cli.md) · [反馈记录](../feedback/README.md) · [阶段目标](../../GOALS.md)

## 版本计划

| 候选版本 | 独立价值 | 下游验收 |
|---|---|---|
| 0.1.0 | 显示几何、对比度、基础刺激生成 | 校准和真实帧 |
| 0.2.0 | 阶梯、随机化、观察者、单目标实验 | 呈现、输入、失焦 |
| 0.3.0 | 条件控制、侧翼、恢复和导出 | 断点前后一致、数据复算 |
| 0.4.0 或后续 | 汇总验证与接口整理 | 用新环境从发布包复现 |

`moon.mod` 中的版本是开发目标。每次升级独立决定是否需要更高版本。补丁用于兼容修复，0.x 的不兼容修改至少提高次版本并附迁移步骤。参数物理含义改变也算行为变化。数据格式和协议单独带版本。

## 预检

1. 在 Science 记录 `git status --short`、`git rev-parse HEAD`、`moon version --all`、`moon tree`。核对默认分支 CI、接口、文档与本次发布范围。新增或未跟踪文件同样检查。
2. 执行[完整验证](build.md)，用 `moon package --list` 核对包名、MIT、README、例子、证明模型、验证资料和排除项。禁止引入旧媒体、缓存和私人样本。
3. `moon whoami` 核对 `pu-007`。缺登录由本人交互执行 `moon login`。`moon publish --dry-run` 会将候选包提交服务端验证，检查本地解包及服务端结果。202 Accepted 只表明预检受理。

## 正式发布和回退

获得维护者对版本与提交的明确确认后，在同一干净提交运行 `moon publish`。记录结果，查询 `moon view pu-007/gaborsight-science --versions`，确认可见后再打匹配的 Git 标签和建立 Release。`gh release create 标签 --target 完整SHA --notes-file 变更说明文件` 也会公开发布，需核对目标。中途断网先查询服务端，不能盲重发。

在独立空模块运行 `moon add pu-007/gaborsight-science@实际版本`，参照示例导入公开包，执行 `moon tree`、`moon check` 和 `moon run`，记录实际输出。Lab 在单独 PR 固定该版本，检查脚本、截图和记录迁移。确认后更新父仓清单与反馈。失败时保留旧版 Lab 依赖，停止推广，记录受影响版本并准备新修复版本。不要复用已发布版本或默认删除历史。
