---
title: sbx policy approval respond
description: 响应待批准请求
---

# sbx policy approval respond

**描述：** 响应待批准请求

**用法：** `sbx policy approval respond APPROVAL-ID --option OPTION-ID [flags]`

## 描述

使用提供的选项之一响应待批准请求。

在响应之前使用 "sbx policy approval inspect APPROVAL-ID" 审查请求和选项 ID。已回答或不再待批准的请求无法再次回答。

授予访问权限后，重试被阻止的操作。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--option` |  | 批准提供的选项 ID |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx policy approval inspect APPROVAL-ID
sbx policy approval respond APPROVAL-ID --option OPTION-ID
```
