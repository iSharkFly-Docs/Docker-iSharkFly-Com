---
title: sbx policy approval inspect
description: 显示待批准请求
---

# sbx policy approval inspect

**描述：** 显示待批准请求

**用法：** `sbx policy approval inspect APPROVAL-ID [flags]`

## 描述

显示待批准请求的请求和可用选项 ID。

从 "sbx policy approval ls" 获取 APPROVAL-ID。只能检查待批准的请求。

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
sbx policy approval inspect APPROVAL-ID
```
