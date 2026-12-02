---
title: sbx rm
description: 移除一个或多个沙箱
---

# sbx rm

**描述：** 移除一个或多个沙箱

**用法：** `sbx rm [SANDBOX...] [flags]`

## 描述

移除一个或多个沙箱。使用 --cloud 时，传入来自 "sbx --cloud ls" 的沙箱 ID（sbx_*）或名称。

对于本地沙箱，停止它们，移除其容器，移除为它们添加到主机仓库的任何 Git 远程，删除沙箱状态，并删除每个移除的沙箱范围内的密钥。主机挂载目录和使用保留支持创建的持久 volume@1 存储会保留；使用相同工具包创建相同沙箱名称会重新附加其持久卷。此操作无法撤销。使用 --cloud 时，在 Docker Sandboxes Cloud 中删除沙箱。此操作无法撤销。一旦服务器接受请求，rm 会为每个沙箱等待最多 60 秒以完成删除。在此之后仍在完成的移除会退出 0。稍后使用 "sbx --cloud ls" 验证它。

移除需要确认；使用 --force 跳过确认提示（用于非交互式脚本）并删除正在使用中的沙箱（例如打开的 SSH 连接）。使用 --all 移除所有沙箱。使用 --cloud 时，--all 被有意禁用作为安全门 - 爆炸半径覆盖凭据能看到的每个沙箱，这可能包括共享或生产工作负载。在 --cloud 模式下显式传递 ID。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 移除所有沙箱 |
| `-f`, `--force` |  | 跳过确认提示并删除运行中的沙箱或正在使用中的沙箱（例如打开的 SSH 连接） |
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx rm my-sandbox

# 一次移除多个
sbx rm one two

# 不询问直接移除所有沙箱
sbx rm --all --force

# 通过名称或 ID 移除云沙箱
sbx --cloud rm my-sandbox
sbx --cloud rm sbx_abc123

# 不确认直接移除特定云沙箱
sbx --cloud rm sbx_abc123 sbx_def456 --force
```
