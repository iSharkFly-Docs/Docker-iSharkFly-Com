---
title: sbx settings ls
description: 列出设置
---

# sbx settings ls

**描述：** 列出设置

**用法：** `sbx settings ls [flags]`

## 描述

列出已知设置及其评估值、类型、来源和描述。

SOURCE 列显示值的来源。RESTART 标识需要 'sbx daemon restart' 才能使现有守护进程端使用者生效的设置。长值和描述会被截断以保持表格可读；使用 --no-trunc 或 --format json 获取完整输出。使用 'sbx settings get KEY' 完整打印一个值。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `--no-trunc` |  | 显示完整的值和描述，每个设置一个块 |
| `-q`, `--quiet` |  | 仅显示设置键 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 以表格形式列出设置
sbx settings ls

# 以 JSON 格式列出设置
sbx settings ls --format json

# 仅列出设置键
sbx settings ls -q
```
