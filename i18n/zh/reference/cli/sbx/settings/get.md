---
title: sbx settings get
description: 获取设置的值
---

# sbx settings get

**描述：** 获取设置的值

**用法：** `sbx settings get KEY [flags]`

## 描述

打印设置的评估值。

使用 --json 打印完整的设置记录，包括其来源、类型、默认值和描述。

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
# 获取设置值
sbx settings get proxy.daemon

# 以 JSON 格式获取并带来源信息
sbx settings get --json proxy.daemon
```
