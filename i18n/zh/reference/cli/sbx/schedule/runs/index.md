---
title: sbx schedule runs
description: 列出计划的运行记录
---

# sbx schedule runs

**描述：** 列出计划的运行记录

**用法：** `sbx schedule runs SCHEDULE_ID [flags]`

## 描述

列出计划的运行记录，最新的在前。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx schedule runs inspect`](/reference/cli/sbx/schedule/runs/inspect) | 显示计划运行的详情 |

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `--limit` | `20` | 显示的最大运行数量；0 显示全部 |
| `-q`, `--quiet` |  | 仅显示运行 ID |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx --cloud schedule runs SCHEDULE_ID
sbx --cloud schedule runs SCHEDULE_ID --limit 0 --json
```
