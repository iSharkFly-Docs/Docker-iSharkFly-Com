---
title: sbx kit builder history
description: 显示构建器沙箱中的工具包构建历史
---

# sbx kit builder history

**描述：** 显示构建器沙箱中的工具包构建历史

**用法：** `sbx kit builder history COMMAND`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

检查构建器沙箱中的工具包构建历史。

每个子命令在构建器沙箱内运行匹配的 docker buildx history 命令，针对工具包构建使用的 Buildx 实例。标志和参数原样传递。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx kit builder history export`](/reference/cli/sbx/kit/builder/history/export) | **实验性** 将工具包构建记录导出到包中 |
| [`sbx kit builder history inspect`](/reference/cli/sbx/kit/builder/history/inspect) | **实验性** 显示工具包构建记录 |
| [`sbx kit builder history logs`](/reference/cli/sbx/kit/builder/history/logs) | **实验性** 显示工具包构建的日志 |
| [`sbx kit builder history ls`](/reference/cli/sbx/kit/builder/history/ls) | **实验性** 列出工具包构建记录 |
| [`sbx kit builder history rm`](/reference/cli/sbx/kit/builder/history/rm) | **实验性** 移除工具包构建记录 |
| [`sbx kit builder history trace`](/reference/cli/sbx/kit/builder/history/trace) | **实验性** 显示工具包构建的执行跟踪 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
