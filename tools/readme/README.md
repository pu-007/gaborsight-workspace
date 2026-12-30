# README 专用配图生成

[重建与验证](../../docs/verification/visual.md) · [品牌素材](../branding/README.md) · [文档地图](../../docs/README.md)

本目录保存两仓 README 专用配图的可复跑生成脚本与来源记录。公开配图本身在各自仓的 `docs/images/`；生成脚本留在 Workspace 工具层，避免为了 README 改图而增加 Science 发布库的 Python 文件或改动 Lab 测试计数。生成方法、视口、DPR、操作路径和来源提交写在图注与下表；文档提交与截图所用的候选代码提交分开记录，不循环引用最终 SHA。

| 配图 | 所属仓 | 输入 | 脚本 | 规格 |
| --- | --- | --- | --- | --- |
| `docs/images/readme-comparison.webp` | Science | `moon run examples/gabor --target native`（66,564 采样点） | `make-science-comparison.py` | 876×1200，无损 WebP，3× 最近邻；灰度 `round(255×L)` 供读图，不是 sRGB 帧输出 |
| `docs/images/readme-home-1440.webp` | Lab | 候选 Lab 构建的 `/` 首页 | `capture-lab.py` | 1440×900 DPR 1，浅色，视口截图；隔离无头 Chromium，合成数据 |
| `docs/images/readme-result-1440.webp` | Lab | 单图会话 a：校准 401 CSS px / 500 mm、练习、7 次有效作答（对、对、对、错、对、对、对）后停止并退出全屏 | `capture-lab.py` | 1440×900 DPR 1，浅色，结果区滚到顶；同一合成流程 |

## 复跑

在 WSL Linux 环境（Python 3.14、Pillow、matplotlib 字体、Playwright 1.66 与 Linux Chromium）：

```sh
# Science：从固定示例输出生成对比图
moon -C gaborsight-science run examples/gabor --target native > /tmp/gabor.txt
python3 tools/readme/make-science-comparison.py /tmp/gabor.txt gaborsight-science/docs/images/readme-comparison.webp

# Lab：先构建候选，再用隔离无头 Chromium 采集两张图
(cd gaborsight-lab && moon build)
CHROMIUM_PATH=/path/to/chrome-headless-shell python3 -B tools/readme/capture-lab.py \
  gaborsight-lab /tmp/gs-readme-shots <候选 UI 提交完整 SHA>
```

`capture-lab.py` 会在输出目录写入 PNG、WebP 与 `readme-capture-summary.json`（视口、DPR、主题、操作路径、结果文字摘要）；脚本复用 `gaborsight-lab/tests` 的隔离服务器与键盘驱动，不连接桌面浏览器。每次候选变化后重采截图并重新读图，旧证据保留不覆盖历史提交对应的图版。

## 证据边界

- 配图为合成数据与隔离无头 Chromium 的软件画面，不代表实体显示器亮度、发光时序、物理视距、真实读屏或临床效果。
- Science 图版比较的是方向、相位与对比度参数，不表示显示设备校准或实验数据；样本与预期值以 `examples/gabor` 和 `validation/gabor.py` 为准。
- 候选截图在未推送时只记录真实本地提交短 SHA 文字，不写成公开链接；在线站点以部署后的 `version.json` 为准。
