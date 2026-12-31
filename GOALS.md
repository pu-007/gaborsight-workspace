# 阶段目标

[长期路线图](ROADMAP.md) · [复验记录](PROGRESS.md) · [任务索引](tasks/README.md)

## 当前阶段验收

**已发布的基线为 Science 与 Lab 0.6.1。** Lab 解析注册表 Science 0.6.1。独立安装、源码联验、旧记录兼容与站点复验的范围见 [GS-022](tasks/history/GS-022.md#lab-061-与三仓联验)。十二月月赛采用当天较早的 [0.6.0 快照](docs/competition/evidence-navigation.md)。

**当前目标是让读者能独立复算一次单图实验。** 从[首页](README.md#在线体验)可找到合成样例，按[复跑步骤](docs/engineering/build.md#单图下载复算)核对下载记录。验收时核对 7 次有效作答、1 次中断、2 次反转和约 0.282843 的阈值。无有效作答的会话应保留空阈值与原因。

**跨后端复现页已上线。** [本次复验](PROGRESS.md#跨后端复现页上线--12-月-31-日)核对了同一浏览器中的各后端输出。后续计划用相同预设在不同设备和浏览器上复跑。[验收条件](docs/engineering/implementation-plan.md#第三步-跨平台展示与可追溯报告)

## 后续规划

[项目路线图](ROADMAP.md)说明下一步要回答的问题。[实施计划](docs/engineering/implementation-plan.md)列出对照条件和交付判据。发布脚本对错误提交、账号、版本、CI 失败和超时的离线替身覆盖仍待补齐。[首轮检查范围](docs/engineering/release.md#固定脚本)

### 单图复验待核项

- 首发 Lab 下载副本在系统 Chromium 159 的 `interrupted-retry` 曾读到监听数 `[1,0]`，原因未定位。保留[首发复验](docs/engineering/release.md#首次发布)与[后续接包复验](tasks/history/GS-014.md#lab-接包与单图复验)。
- 保留[快速调宽后立即确认](https://github.com/pu-007/gaborsight-lab/blob/1a09fcaf66540d7d7bb4d7c23921eb2a83b00aa8/docs/testing.md#快速调宽后立即确认)的历史首败。修订版已通过默认预览中的快速确认回归，仍可按旧版输入顺序核查首次确认时轮廓读值滞后的原因。默认预览用 428 CSS px，训练初次用 401 CSS px。

### 三图待核项

12 月 28 日在 1440×900 和 1920×1080 核对中心与侧翼，采样窗边缘少量像素与背景相差约 1 码值，放大差值后可见矩形边界。此观感限制已记录。Science `d5bc4df` 补齐 0° 载波方向和相位图注，随 `0.2.0` 发布。[独立读图](tasks/history/GS-014.md#science-三图源码与读图)

## 另行安排

十二月赛事的通知、终验和奖励状态以[交付核查](docs/competition/checklist.md#交付核查)为准。此前的阶段决策可按日期追溯。

[12 月 23 日原排期](https://github.com/pu-007/gaborsight-workspace/blob/b24bb88eeff9a2957300604ec50e99264b031fab/GOALS.md) · [12 月 28–30 日分支、版本与验收原记录](https://github.com/pu-007/gaborsight-workspace/blob/2bf2265e87c639a6103f844c95ea317f0194f437/GOALS.md)
