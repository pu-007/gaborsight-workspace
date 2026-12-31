# 阶段目标

[进度](PROGRESS.md) · [任务索引](tasks/README.md) · [版本与发布](docs/engineering/release.md) · [五模式训练](docs/project/training.md)

## 当前阶段验收

[GS-022](tasks/active/GS-022.md) 准备 Science 和 Lab 的 `0.6.1` 清洁修复。先核对 Science 正式包在独立消费者中的安装和示例，再核对 Lab 解析的依赖、下载源码构建、旧记录兼容与浏览器回归。每仓的发布源、工作流和正式归档见[版本索引](docs/releases/README.md#061-清洁修复)。

12 月 31 日两仓九项自查已完成。[月赛快照](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/docs/competition/evidence-navigation.md) 固定当时的源码、注册表 `0.6.0` 和 Pages 结果。[三轮应用反馈](docs/feedback/README.md)已有复测记录。

## 后续规划

- **发布脚本**　用离线命令替身逐项核对脏树、错误提交或账号、主线 CI 失败、版本不符的停止路径。复查 Science 注册表地址与正式请求前的版本检查、Lab 超时处理。[首轮覆盖范围](docs/engineering/release.md#固定脚本)
- **Science**　专题和外部参考仍有缺口。多阶段步长、恒定刺激、拟合不确定度与拟合质量指标待定。贝叶斯方法与双眼实验另行研究。[科学验证](docs/competition/acceptance-matrix-science.md#历史阶段)
- **Lab**　长期训练编排、外部纵向数据、浏览器性能与内存基准待验证。完整模式的边界回归以 1440×900 为主。截图与用户手册扩展的优先级待确认。[应用验证](docs/competition/acceptance-matrix-lab.md#历史阶段)

### 单图复验待核项

- 首发 Lab 下载副本在系统 Chromium 159 的 `interrupted-retry` 曾读到监听数 `[1,0]`，原因未定位。保留[首发复验](docs/engineering/release.md#首次发布)与[后续接包复验](tasks/history/GS-014.md#lab-接包与单图复验)。
- 保留[快速调宽后立即确认](https://github.com/pu-007/gaborsight-lab/blob/1a09fcaf66540d7d7bb4d7c23921eb2a83b00aa8/docs/testing.md#快速调宽后立即确认)的历史首败。修订版已通过默认预览中的快速确认回归，仍可按旧版输入顺序核查首次确认时轮廓读值滞后的原因。默认预览用 428 CSS px，训练初次用 401 CSS px。

### 三图待核项

12 月 28 日在 1440×900 和 1920×1080 核对中心与侧翼，采样窗边缘少量像素与背景相差约 1 码值，放大差值后可见矩形边界。此观感限制已记录。Science `d5bc4df` 补齐 0° 载波方向和相位图注，随 `0.2.0` 发布。[独立读图](tasks/history/GS-014.md#science-三图源码与读图)

## 另行安排

- **赛事**　按正式承诺核对交付、许可与展示授权。两项通知细节、终验、奖励及第三方采用待确认。[交付核查](docs/competition/checklist.md#交付核查)
- **实机**　真实读屏、实体多窗口键盘焦点、亮度、视距和发光时序待测。短协议和模拟观察者仅有软件与合成数据证据，临床效果未验证。[证据边界](docs/verification/README.md)

[12 月 23 日原排期](https://github.com/pu-007/gaborsight-workspace/blob/b24bb88eeff9a2957300604ec50e99264b031fab/GOALS.md) · [12 月 28–30 日分支、版本与验收原记录](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/GOALS.md)
