---
title: sbx policy approval
description: 审查和响应待批准请求
---

# sbx policy approval

**描述：** 审查和响应待批准请求

**用法：** `sbx policy approval COMMAND`

## 描述

审查和响应来自本地守护进程的待批准请求。

使用 "sbx policy approval ls" 查找批准 ID，然后检查它以查看可用选项。使用该批准显示的选项 ID 进行响应。

持久授权适用于批准的沙箱中的匹配请求。授予访问权限后重试被阻止的操作。驳回批准不会授予访问权限；以后的请求可以再次提示。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx policy approval inspect`](/reference/cli/sbx/policy/approval/inspect) | 显示待批准请求 |
| [`sbx policy approval ls`](/reference/cli/sbx/policy/approval/ls) | 列出待批准请求 |
| [`sbx policy approval respond`](/reference/cli/sbx/policy/approval/respond) | 响应待批准请求 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
