# 从源代码到 Mooncakes 和 Lab

[工程目录](README.md) · [GitHub 操作](github-cli.md) · [反馈记录](../feedback/README.md) · [阶段目标](../../GOALS.md)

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

## 版本计划

| 候选版本 | 独立价值 | 下游验收 |
|---|---|---|
| 0.1.0（已发布） | 显示几何、对比度、基础刺激生成、阶梯单步与两时段计划 | Lab 另发预览应用；正式依赖接入仍待验证 |
| 0.2.0 | 阶梯、随机化、观察者、单目标实验 | 呈现、输入、失焦 |
| 0.3.0 | 条件控制、侧翼、对比度与偏移、视标阵列、恢复和导出 | 五种模式逐一验证，断点前后一致、数据复算 |
| 0.4.0 或后续 | 汇总验证与接口整理 | 用新环境从发布包复现 |

`moon.mod` 中的版本是开发目标。每次升级独立决定是否需要更高版本。补丁用于兼容修复，0.x 的不兼容修改至少提高次版本并附迁移步骤。参数物理含义改变也算行为变化。数据格式和协议单独带版本。

## 预检

1. 在 Science 记录 `git status --short`、`git rev-parse HEAD`、`moon version --all`、`moon tree`。核对默认分支 CI、接口、文档与本次发布范围。新增或未跟踪文件同样检查。
2. 执行[完整验证](build.md)，用 `moon package --list` 核对包名、MIT、README、例子、证明模型、验证资料和排除项。禁止引入旧媒体、缓存和私人样本。
3. `moon whoami` 核对 `pu-007`。缺登录由本人交互执行 `moon login`。`moon publish --dry-run` 会将候选包提交服务端验证，检查本地解包及服务端结果。202 Accepted 只表明预检受理。

**0.1.0 候选包检查**　[旧版 18a0dcb](https://github.com/pu-007/gaborsight-science/commit/18a0dcb2117a2343ad4c6a2985e7f4513236ffa6) 仓内相对链接 167/167 可达，解包后仅 165/167，因为实包不含工作流文件。到 `d3eff90`，`docs/README.md` 和 `docs/maintenance.md` 已改用指向 `blob/main` 的公开链接，内容会随主线变化。首发包中仍有指向主线的 CI 链接，核对历史证据请用本页首发表中的固定配置。后续发版应固定引用并在空目录检查实包。`6ba6cb7` 的本地相对链接检查结果为源码 225/225、实包 224/224，不包括外部网址。

## 正式发布和回退

获得维护者对版本与提交的明确确认后，在同一干净提交运行 `moon publish`。记录结果，查询 `moon view pu-007/gaborsight-science --versions`，确认可见后再打匹配的 Git 标签和建立 Release。`gh release create 标签 --target 完整SHA --notes-file 变更说明文件` 也会公开发布，需核对目标。中途断网先查询服务端，不能盲重发。

在独立空模块运行 `moon add pu-007/gaborsight-science@实际版本`，参照示例导入公开包，执行 `moon tree`、`moon check` 和 `moon run`，记录实际输出。Lab 用独立提交固定该版本，检查脚本、截图和记录迁移。确认后更新父仓清单与反馈。失败时保留旧版 Lab 依赖，停止推广，记录受影响版本并准备新修复版本。不要复用已发布版本或默认删除历史。
