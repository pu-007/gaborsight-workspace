# GaborSight 发布与版本记录

[项目首页](../../README.md) · [文档地图](../README.md) · [品牌与封面](../branding/README.md) · [工程发布记录](../engineering/release.md) · [GitHub Release 溯源](github/release-manifest.md)

## 0.6.1 清洁修复

2026-12-31，Science 和 Lab 均已发布 `0.6.1`。按用途选择[运行科学计算示例](#science-061)或[下载并构建浏览器应用](#lab-061)。[GS-022 联验](../../tasks/history/GS-022.md#lab-061-与三仓联验) · [0.6.0 安装勘误](#安装勘误)

### Science 0.6.1

在新的 MoonBit 模块根目录执行以下命令。按包内 [中文示例](https://github.com/pu-007/gaborsight-science/blob/248ecf95255b91c4d6a0b6ed0cbfb8f075c48acf/README.zh-CN.md#安装与第一个结果)或 [English](https://github.com/pu-007/gaborsight-science/blob/248ecf95255b91c4d6a0b6ed0cbfb8f075c48acf/README.md#install-and-first-result) 写入 `moon.pkg` 和 `main.mbt`，再执行 `moon run . --target native`。Michelson 对比度阈值为 0.5 时，实测对比敏感度为 `2`。

```sh
export MOON_WORK=off
moon update
moon view pu-007/gaborsight-science@0.6.1
moon add pu-007/gaborsight-science@0.6.1
```

- **Mooncakes**　[pu-007/gaborsight-science@0.6.1](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.1) 于 `2026-12-31T03:53:55.634741Z` 发布。MIT，未弃用。ZIP 共 364 个文件、1,012,115 字节，SHA-256 `d6a63f908ab72ed85bbd9bf7fa32321c81e66c66c8a26d11174b011db6d270ed`。
- **发布源**　[248ecf95255b91c4d6a0b6ed0cbfb8f075c48acf](https://github.com/pu-007/gaborsight-science/tree/248ecf95255b91c4d6a0b6ed0cbfb8f075c48acf)。[主线 CI 52894801362](https://github.com/pu-007/gaborsight-science/actions/runs/52894801362) 与 [标签 CI 52897806433](https://github.com/pu-007/gaborsight-science/actions/runs/52897806433) 均在此提交成功。
- **GitHub**　标注标签 `v0.6.1` 的对象 `722dde7f77fd6eda283b61e991471536dc623278` 指向上述发布源。[Release 504886100](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.1) 于 `2026-12-31T04:02:12Z` 发布。
- **发布后主线**　[f28e559aacc72cfc012bd106563d82be8cbfacdb](https://github.com/pu-007/gaborsight-science/blob/f28e559aacc72cfc012bd106563d82be8cbfacdb/docs/zh-CN/maintenance.md#061-发布证据) 补入发布证据，更新两个独立消费者的依赖。[CI 52898760846](https://github.com/pu-007/gaborsight-science/actions/runs/52898760846) 通过。此提交的改动在发行包之外。

### Lab 0.6.1

在新的 MoonBit 模块根目录下载 Lab 源码，复制到临时目录，按[包内 README](https://github.com/pu-007/gaborsight-lab/blob/6ef8536578fad01eb49dfc6f2eae13748e142f9d/README.md#本地运行)独立构建。打开 <http://127.0.0.1:4178/>，页脚应显示 Lab 与 Science 均为 `0.6.1`。

```sh
export MOON_WORK=off
moon update
moon add pu-007/gaborsight-lab@0.6.1
lab_source=$(mktemp -d)
cp -aL -- .mooncakes/pu-007/gaborsight-lab "$lab_source/lab-0.6.1"
cd "$lab_source/lab-0.6.1"
moon update
moon tree
moon check --deny-warn
moon test --deny-warn
moon build
python3 -m http.server 4178 --bind 127.0.0.1
```

- **Mooncakes**　[pu-007/gaborsight-lab@0.6.1](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.1) 于 `2026-12-31T05:07:17.715945Z` 发布。MIT，未弃用，依赖 Science `0.6.1` 和 Rabbita `0.18.0`。ZIP 共 227 项，压缩 3,553,541 字节，解压 6,125,685 字节，SHA-256 `ebb88e290025883b003b5d3395806906d6863760ea257a2aa79080e91f88a2f6`。
- **发布源**　[6ef8536578fad01eb49dfc6f2eae13748e142f9d](https://github.com/pu-007/gaborsight-lab/tree/6ef8536578fad01eb49dfc6f2eae13748e142f9d)。同提交 [主 CI 52903148699](https://github.com/pu-007/gaborsight-lab/actions/runs/52903148699)、[quality 52903148737](https://github.com/pu-007/gaborsight-lab/actions/runs/52903148737) 和 [Pages 52903148702](https://github.com/pu-007/gaborsight-lab/actions/runs/52903148702) 成功。公网 [version.json](https://pu-007.github.io/gaborsight-lab/version.json) 与本次构建逐字节一致。
- **GitHub**　标注标签 `v0.6.1` 的对象 `89df4981500b6917b6671841487ea9f316b950b8` 指向上述发布源。[Release 504941451](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.1) 于 `2026-12-31T05:15:34Z` 正式发布。[包内变更记录](https://github.com/pu-007/gaborsight-lab/blob/6ef8536578fad01eb49dfc6f2eae13748e142f9d/docs/changelog.md#061-候选)保留发布前的「候选」标题。[标签 CI 52907154898](https://github.com/pu-007/gaborsight-lab/actions/runs/52907154898) 在 12 月 31 日回查时仍在运行。

## 0.6.0 发布记录

2026-12-30，Science `0.6.0` 与 Lab `0.6.0` 均已正式发布到 Mooncakes，并分别创建 annotated `v0.6.0` 标签与 GitHub Release。

### 安装勘误

以下命令适用于 **0.6.0**。Mooncakes 展示的是打包时的 README。[Science 第 11 行](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/README.md?plain=1#L11) 仍推荐 `0.5.0` 并称 `0.6.0` 未发布。[Lab 第 64 行](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/README.md?plain=1#L64) 仍链接 `0.5.0`，将 Science 依赖升级列为待发布。请在独立消费者模块根运行对应命令，先执行 `export MOON_WORK=off` 和 `moon update`。

- **Science**　`moon add pu-007/gaborsight-science@0.6.0`。按[首次运行示例](https://github.com/pu-007/gaborsight-science/blob/28e1445ff5a4e4ab8091cda8f16daba34616f307/README.md?plain=1#L17-L42) 写好 `moon.pkg` 与 `main.mbt`，执行 `moon run . --target native`。阈值 0.5 应输出 `2`。同一示例在 `0.5.0` 上运行 `moon check --explain` 报 E4021。
- **Lab**　`moon add pu-007/gaborsight-lab@0.6.0` 下载应用源码。在该消费者根目录执行下列命令，复制到新的临时目录单独构建，再访问 <http://127.0.0.1:4178/>。[下载与构建脚本](https://github.com/pu-007/gaborsight-lab/blob/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0/scripts/release.mbtx#L324-L378)

```sh
lab_source=$(mktemp -d)
cp -aL .mooncakes/pu-007/gaborsight-lab "$lab_source/lab-0.6.0"
cd "$lab_source/lab-0.6.0"
moon tree
moon build --target js
python3 -m http.server 4178 --bind 127.0.0.1
```

在各自的 Git 克隆根执行 `moonx scripts/release.mbtx verify 0.6.0` 可独立核对注册表下载。两个 ZIP 的摘要和对应发布源如下。

### Science 0.6.0

- **GitHub 正式标签与 Release：** [`v0.6.0`](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0)（annotated tag 对象 `1c6c81ec27ccb558967b002352142e4a51ee6ea9`，Release ID `503476322`，发布时间 `2026-12-30T05:36:07Z`）。
- **正式发布源提交：** [`9687f4c82bc9e3dfa822293c0aaa899fa19de201`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201)，标签指向该提交；同提交 CI [52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) 成功。
- **Mooncakes 正式归档：** [pu-007/gaborsight-science@0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0)，362 个文件、961,355 字节，SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`（MIT，未弃用）。
- 12 月 31 日核对的发布后主线为 [`28e1445ff5a4e4ab8091cda8f16daba34616f307`](https://github.com/pu-007/gaborsight-science/tree/28e1445ff5a4e4ab8091cda8f16daba34616f307)。[同提交 CI 与额外证明结果](../competition/acceptance-matrix-science.md)
- **发布说明：** [GitHub Release 正文来源](github/science-v0.6.0.md)。

### Lab 0.6.0

- **GitHub 正式标签与 Release：** [`v0.6.0`](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0)（annotated tag 对象 `8cac9a605d60096620f883025a8248b8498953ae`，Release ID `503477067`，发布时间 `2026-12-30T05:37:03Z`）。
- **正式发布源提交：** [`12fa03529962718606214f534bcd47a3a263fad4`](https://github.com/pu-007/gaborsight-lab/tree/12fa03529962718606214f534bcd47a3a263fad4)，标签指向该提交；同提交 CI [52678934533](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934533) 与 quality [52678934499](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934499) 成功。
- **Mooncakes 正式归档：** [pu-007/gaborsight-lab@0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0)，206 个文件、压缩 4,371,898 字节、解压 6,240,865 字节，SHA-256 `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5`（MIT，未弃用，依赖注册表 Science `0.6.0` 与 Rabbita `0.18.0`）。
- 12 月 31 日核对的发布后主线为 [`02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0`](https://github.com/pu-007/gaborsight-lab/tree/02cbff04b7c4024aec1ef24fbbc688f70ac1f7a0)。[主 CI、quality 与单图负例](../competition/acceptance-matrix-lab.md)
- 12 月 31 日 11:01:32（北京时间）公网 [version.json](https://pu-007.github.io/gaborsight-lab/version.json) 返回同一 Lab 提交和上列注册表 Science `0.6.0` 摘要。[Pages 构建、部署与公网检查](https://github.com/pu-007/gaborsight-lab/actions/runs/52889367117)
- **发布说明：** [GitHub Release 正文来源](github/lab-v0.6.0.md)。

### 五类产物不要混用

1. **正式发布源码：** 各仓 annotated `v0.6.0` 标签指向的提交，即上表的 Science `9687f4c` 与 Lab `12fa035`。标签与 Release 不改写这些提交的内容。
2. **正式 Mooncakes ZIP：** 注册表接收并发布的正式归档，只有上表列出的文件数、字节数与 SHA-256 是发行摘要。Lab 的 Windows 本地候选 ZIP（`76d2a757…`）与注册表正式归档不同，不得用候选摘要代表正式发行包。
3. **GitHub 自动生成的源码压缩包：** Release 页面自动提供的 `Source code (zip)` / `Source code (tar.gz)` 是标签源码的自动打包；两个 Release 均未上传自定义资产（未上传本机候选 ZIP、验证日志或构建产物），自动压缩包也不是 Mooncakes 发行包。
4. **发布后主线**　文档、消费者示例、站点工具与界面继续演进。核对代码时以提交 SHA 为准，`moon.mod` 里的版本号可能仍是 `0.6.0`。
5. **GitHub Pages**　[在线 Demo](https://pu-007.github.io/gaborsight-lab/) 与画廊来自部署工作流。对照页脚、`version.json` 与对应运行的提交。[P5 部署记录](../engineering/release.md#github-pages-在线-demo--2026-12-30) · [P6 记录](../../tasks/history/GS-018.md)

## 记录入口

- [GitHub Release 说明目录](github/README.md)：两个 0.6.0 Release 正文的本地来源、标签对象与文件说明。
- [0.6.0 发布溯源表](github/release-manifest.md)：标签对象、Release ID、Mooncakes 摘要、发布源核对、工作流副作用与资产策略。
- [工程发布记录](../engineering/release.md)：首发以来各版本的发布命令、响应、独立 `verify` 与验证边界。
- [GS-017](../../tasks/history/GS-017.md) 记录 Lab 发布和首次部署。同日 P5-B 创建两仓正式标签与 Release。`0.1.0`–`0.5.0` 历史版本未补建标签或 Release；Workspace 不创建软件版本标签。

## 视觉画廊

Lab 视觉科学画廊已随 P6 合入 Lab `main` 并部署到 <https://pu-007.github.io/gaborsight-lab/gallery/>：静态页面包括三仓统一品牌封面、Gabor 刺激解剖、五模式实验形态与科学图版，17 个固定提交资产由 `gallery/assets/manifest.json` 记录 SHA-256 与来源。演示页与在线 Lab 共用 `/gaborsight-lab/` 子路径，`tests/gallery_site.py` 验证六种视口、懒加载图片、灯箱焦点与返回 Lab。Workspace 的[品牌与封面](../branding/README.md)保留三张最终封面、组合预览与重建脚本。
