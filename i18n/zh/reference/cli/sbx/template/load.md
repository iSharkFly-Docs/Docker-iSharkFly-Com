---
title: sbx template load
description: 从 tar 文件加载镜像到沙箱运行时
---

# sbx template load

**描述：** 从 tar 文件加载镜像到沙箱运行时

**用法：** `sbx template load FILE [flags]`

## 描述

对于本地沙箱，将 FILE 加载到沙箱运行时的镜像存储中。

加载的镜像可以用作新沙箱的模板。Tar 文件通常使用以下命令创建：sbx template save SANDBOX TAG --output FILE

使用 --cloud：
将 tar 文件上传为云模板。需要 FILE 和 NAME；NAME 在每个账户中必须唯一。上传可能需要几分钟。

云上传需要 --cpus 和 --memory-mib 匹配可计费沙箱规格：

- micro（1 vCPU / 2048 MiB）
- small（2 vCPU / 4096 MiB）
- medium（4 vCPU / 8192 MiB）
- large（8 vCPU / 16384 MiB）
- xl（16 vCPU / 32768 MiB）

使用 --capture-mode disk 进行文件系统快照，或 all 捕获内存、磁盘和 microVM 检查点以更快恢复。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--capture-mode` | `disk` | 为此模板捕获的内容。"disk"（默认）仅捕获文件系统 — 从标准 OCI 镜像冷启动，加载更快。"all" 捕获内存 + 磁盘 + microVM 检查点 — 恢复时亚秒级 TTI，加载较慢。仅在 --cloud 时有效。 |
| `--cpus` | `0` | vCPU；与 --memory-mib 必须命名一个可计费规格（使用 --cloud 时必需） |
| `--description` |  | 可选的模板描述（仅限 --cloud） |
| `--memory-mib` | `0` | 内存（MiB）；--cpus/--memory-mib 必须命名一个可计费规格：micro（1 vCPU / 2048 MiB）、small（2 vCPU / 4096 MiB）、medium（4 vCPU / 8192 MiB）、large（8 vCPU / 16384 MiB）、xl（16 vCPU / 32768 MiB）（使用 --cloud 时必需） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 从 tar 文件加载镜像
sbx template load /tmp/myimage.tar              # Linux/macOS
sbx template load C:\Users\me\myimage.tar       # Windows

# 使用加载的镜像作为模板
sbx run --pull never -t myimage:v1.0 claude

# 云：上传 tar 作为云托管模板（磁盘捕获，加载更快）
sbx --cloud template load /tmp/myimage.tar my-template --cpus 2 --memory-mib 4096

# 云：捕获内存 + 磁盘 + microVM 检查点以亚秒级恢复
sbx --cloud template load /tmp/myimage.tar my-template --cpus 2 --memory-mib 4096 --capture-mode all

# 云：带描述
sbx --cloud template load /tmp/myimage.tar my-template --cpus 2 --memory-mib 4096 --description "Nightly baseline"
```
