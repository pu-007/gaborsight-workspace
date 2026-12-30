# Branding build tools

这些脚本从提交的 SVG 源文件重建 GaborSight 的三张 GitHub Social Preview，并校验素材溯源、字体、尺寸与文本布局。设计说明见 [docs/branding/README.md](../../docs/branding/README.md) 与 [design-guide.md](../../docs/branding/design-guide.md)。

## 文件

| 文件 | 作用 |
| --- | --- |
| `build.mbtx` | 入口编排。用 `moonx` 在 WSL/Linux 中运行，显式检查子进程退出码；`--recompose` 先重建 SVG，其余参数转交 `render.py`。 |
| `compose_svgs.py` | 从真实素材与记录参数生成 `docs/branding/source/*.svg` 的可编辑源。`--direction split` 为当前采用方案，`--direction dark` 为已比较的探索方向。 |
| `render.py` | 校验 provenance 哈希与 Noto 字体，使用 WSL/Linux 无头 Chromium 渲染 1280×640 PNG，检查文字边界/重叠、图片存在性、尺寸与 900 KiB 预算，并写出 `previews/comparison.webp`。 |
| `regenerate_assets.py` | 从固定提交重建 `docs/branding/source/assets/`：导出 Science 提交，把采样器复制到临时副本运行；从 Lab 提交读取截图并裁剪。 |
| `science_sampler/` | 使用 Science 公开 `@stimulus.Gabor` API 输出 481×481 线性光采样的 MoonBit 包；只被 `regenerate_assets.py` 复制到临时 Science 树中构建，不属于 Science 子仓。 |

## 环境（WSL/Linux）

- Python 3，安装 Pillow、Playwright；Playwright Chromium 可执行。
- 开放字体：`Noto Sans`（400/600/700）、`Noto Serif`（700）、`Noto Sans Mono`（400）。Arch 包为 `noto-fonts` 与 `noto-fonts-extra`；许可为 SIL OFL 1.1。`render.py` 会用 `fc-match` 校验。
- `moonx`（仅运行 `build.mbtx` 时需要）；重新生成素材时还需要 `moon` 及 Science / Lab 的 git 检出。
- 渲染不使用 Windows 桌面、远端字体或网络资源。

## 常用命令

在 Workspace 根目录（WSL/Linux 路径）执行：

```sh
# 只重建最终 PNG + 组合预览 + report
moonx tools/branding/build.mbtx

# 同时写出 640×320 / 320×160 缩略检查图
moonx tools/branding/build.mbtx --checks-dir /tmp/gs-branding-checks

# 重建 SVG 后再渲染（会覆盖 source/*.svg）
moonx tools/branding/build.mbtx --recompose

# 直接渲染（等价的 Python 入口）
python3 -B tools/branding/render.py --strict \
  --report docs/branding/previews/render-report.json
```

渲染单张探索图：

```sh
python3 -B tools/branding/compose_svgs.py --direction dark --only science \
  --out-dir docs/branding/source/_explorations
python3 -B tools/branding/render.py \
  --source-dir docs/branding/source/_explorations \
  --out-dir /tmp/gs-exploration --only science --no-compare
```

重建素材（只读源仓，导出固定提交）：

```sh
python3 -B tools/branding/regenerate_assets.py
python3 -B tools/branding/regenerate_assets.py \
  --science-repo /path/to/gaborsight-science \
  --lab-repo /path/to/gaborsight-lab
```

固定源提交：

- Science `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（`0.6.0` 发布源）
- Lab `12fa03529962718606214f534bcd47a3a263fad4`（Lab `0.6.0` 候选）

`regenerate_assets.py` 只在临时目录写入，不修改子仓；缺少源仓时不会静默跳过，会以非零状态退出。默认从 `.worktrees/<name>` 向上寻找主工作区中的 `gaborsight-science` / `gaborsight-lab` 只读副本。

## 校验与失败语义

- `build.mbtx` 对 `compose_svgs.py`（如调用）与 `render.py` 的退出码逐项检查；任一非零即失败退出。
- `render.py --strict` 校验：provenance 中每个素材文件存在且 SHA-256 匹配；PNG 尺寸匹配；字体 `fc-match` 命中；字体与嵌入图片均可加载；文本不超出安全边、不互相碰撞；成品精确为 1280×640；PNG ≤ 900 KiB（GitHub 硬限制 1 MiB）。任一失败以非零状态退出。
- 输出报告写入 `docs/branding/previews/render-report.json`，记录 Chromium 版本、字节数、字体、嵌入图片与文本检查结果。
- 不执行 GitHub 上传、发布或部署；Social preview 目前只有网页设置页手动上传流程（见 [docs/branding/README.md](../../docs/branding/README.md#github-social-preview-上传说明)）。
