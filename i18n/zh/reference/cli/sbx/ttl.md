---
title: sbx ttl
description: 显示或延长云沙箱的 TTL
---

# sbx ttl

**描述：** 显示或延长云沙箱的 TTL

**用法：** `sbx ttl [+DURATION] SANDBOX [flags]`

## 描述

检查或延长云沙箱的 TTL。

使用一个参数时，打印当前到期时间和沙箱从创建开始的 24 小时硬上限之前的最大剩余时间。

使用两个参数时 - 以 '+' 为前缀的持续时间后跟沙箱 ID 或名称 - 将 TTL 延长该数量，受服务器强制的上限限制。服务器无法缩短到期时间，因此 DURATION 必须为正数。单位是 Go 的持续时间单位（h、m、s、ms、us、ns），大小写不限（+2h、+2H、+1h30m）。

SANDBOX 可以通过 ID（sbx_*）或名称给出，如 "sbx --cloud ls" 所示。

仅限云：本地沙箱不受 TTL 管理。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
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
# 显示剩余 TTL
sbx --cloud ttl my-sandbox

# 延长两小时
sbx --cloud ttl +2h my-sandbox
```
