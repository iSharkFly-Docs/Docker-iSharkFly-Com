---
title: sbx template save
description: 保存沙箱快照为模板
---

# sbx template save

**描述：** 保存沙箱快照为模板

**用法：** `sbx template save SANDBOX TAG [flags]`

## 描述

在本地镜像存储中保存沙箱快照为模板。从保存的模板创建沙箱时使用 --pull never。

创建沙箱的镜像必须仍在本地镜像存储中。如果已移除，请先恢复它，例如使用 sbx template load。

使用 --output 导出 tar 文件以在另一台主机上使用 sbx template load 加载。

使用 --cloud：
将正在运行的云沙箱快照到云托管模板。对于工具包大小的镜像，快照可能需要几分钟；命令轮询完成。使用 --description 为保存的模板附加自由格式描述。

--capture-mode 控制捕获的内容："disk"（默认）从文件系统冷启动；"all" 捕获内存 + 磁盘 + microVM 检查点，以便后续运行以亚秒级时间恢复，代价是加载较慢。

云快照通常产生多 GB 模板，需要几分钟完成。详见 https://docs.docker.com/ai/sandboxes/ 了解快照/加载模型。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--capture-mode` | `disk` | 为此模板捕获的内容。"disk"（默认）仅捕获文件系统 — 从标准 OCI 镜像冷启动，加载更快。"all" 捕获内存 + 磁盘 + microVM 检查点 — 恢复时亚秒级 TTI，加载较慢。仅在 --cloud 时有效。 |
| `--description` |  | 模板描述（仅限云） |
| `-o`, `--output` |  | 同时导出镜像到 tar 文件 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 保存为此主机上新沙箱的模板
sbx template save my-sandbox myimage:v1.0

# 从保存的模板创建沙箱
sbx run --pull never -t myimage:v1.0 claude ./project

# 同时导出为可共享的 tar 文件
sbx template save my-sandbox myimage:v1.0 --output /tmp/myimage.tar

# 云：将正在运行的云沙箱快照到云托管模板
sbx --cloud template save sbx_abc123 my-snap

# 云：为保存的模板附加描述
sbx --cloud template save sbx_abc123 my-snap --description "nightly build"

# 云：捕获内存 + 磁盘 + microVM 检查点以亚秒级恢复
sbx --cloud template save sbx_abc123 my-snap --capture-mode all
```
