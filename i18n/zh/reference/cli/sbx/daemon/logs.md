---
title: sbx daemon logs
description: 显示 sandboxd 守护进程日志
---

# sbx daemon logs

**描述：** 显示 sandboxd 守护进程日志

**用法：** `sbx daemon logs [flags]`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--follow` |  | 持续打印新行直到中断 |
| `-n`, `--tail` | `100` | 要显示的最近行数 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx daemon logs

# 持续打印新行
sbx daemon logs --follow
```
