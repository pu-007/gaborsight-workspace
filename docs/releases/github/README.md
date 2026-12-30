# GitHub Release Notes 与版本溯源

本目录保存 GaborSight Science 与 GaborSight Lab 的 GitHub 正式版本标签、Release Notes 来源和发布溯源对应表。每个软件仓库独立使用 `v0.6.0` 标签；Workspace 不创建软件版本标签。

[Science Release Notes](science-v0.6.0.md) · [Lab Release Notes](lab-v0.6.0.md) · [发布溯源表](release-manifest.md) · [Workspace 发布与版本](../README.md) · [发布记录](../../engineering/release.md) · [GS-016 发布与升级记录](../../../tasks/active/GS-016.md)

两个 Release 由 P5-B 发布管理任务于 2026-12-30 创建；P5 主任务（[GS-017](../../../tasks/active/GS-017.md)）自身未执行标签或 Release 操作，这不表示项目尚无正式 Release。正式 Mooncakes 归档摘要、发布源与发布后 `main` / Pages 部署提交的统一对照见[发布与版本](../README.md)与[发布溯源表](release-manifest.md)。

## 对应关系

| 仓库 | 标签 | 指向的发布源提交 | GitHub Release | 发布说明来源 |
|---|---|---|---|---|
| `pu-007/gaborsight-science` | `v0.6.0` | `9687f4c82bc9e3dfa822293c0aaa899fa19de201` | [releases/tag/v0.6.0](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0) | [science-v0.6.0.md](science-v0.6.0.md) |
| `pu-007/gaborsight-lab` | `v0.6.0` | `12fa03529962718606214f534bcd47a3a263fad4` | [releases/tag/v0.6.0](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0) | [lab-v0.6.0.md](lab-v0.6.0.md) |

两个标签都是 annotated tag，分别解析到各自仓库的正式发布源提交，而不是各自当前 `main` 的后续提交。完整标签对象、Release ID、Mooncakes 注册表摘要、CI 与验证记录见 [release-manifest.md](release-manifest.md)。

- **正式发布源码：** Science `9687f4c82bc9e3dfa822293c0aaa899fa19de201`（`v0.6.0` 标签目标）；Lab `12fa03529962718606214f534bcd47a3a263fad4`（`v0.6.0` 标签目标）。
- **正式 Mooncakes 归档：** [Science 0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) 362 个文件、961,355 字节，SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`；[Lab 0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0) 206 个文件、压缩 4,371,898 字节，SHA-256 `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5`。
- **GitHub 自动源码压缩包：** Release 页面自动提供的 `Source code (zip)` / `Source code (tar.gz)` 只是标签源码快照，不是 Mooncakes 发行归档；两个 Release 均未上传自定义资产。

## 文件说明

- [`science-v0.6.0.md`](science-v0.6.0.md)：Science `v0.6.0` GitHub Release 正文的本地来源；正文已原样发布到 [Science Release](https://github.com/pu-007/gaborsight-science/releases/tag/v0.6.0)。
- [`lab-v0.6.0.md`](lab-v0.6.0.md)：Lab `v0.6.0` GitHub Release 正文的本地来源；正文已原样发布到 [Lab Release](https://github.com/pu-007/gaborsight-lab/releases/tag/v0.6.0)。
- [`release-manifest.md`](release-manifest.md)：标签对象与目标提交、Release 元数据、Mooncakes 注册表版本/摘要、发布源 CI、当前 `main` 与发布源差异、工作流副作用审查、资产策略与候选包核对记录。

## 使用约定

1. **正文快照。** 两个 Release 的正文是创建时本目录 Markdown 的快照；已发布正文不回写。需要修正说明时，通过新的版本发布处理。
2. **定义精确。** 标签固定在正式发布源提交；`v0.6.0` 对应的 Mooncakes 包是正式发布产物，不能把 GitHub 自动生成的 `Source code (zip)` / `Source code (tar.gz)` 压缩包摘要写成 Mooncakes 发行包摘要。
3. **无自定义资产。** 两个 Release 仅使用 GitHub 自动提供的源码附件，未上传本机候选 ZIP、原始验证日志、浏览器截图包、含私有路径的构建产物或未验证二进制文件。
4. **历史版本标签。** 本次只创建两个仓库各自的 `v0.6.0`；`0.1.0`–`0.5.0` 的历史版本标签与 Release 暂不补建。Release Notes 中对 0.5.0 的比较使用已验证的发布源提交 SHA，不虚构历史标签。
5. **当前主线。** 标签与 Release 创建后，两个仓库的 `main` 可能继续推进（文档、消费者示例或站点工具提交）；这些后续提交不属于 `v0.6.0` 发布包内容，差异记录在 [release-manifest.md](release-manifest.md)。
