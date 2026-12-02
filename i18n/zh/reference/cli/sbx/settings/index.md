---
title: sbx settings
description: 管理 Docker Sandboxes 设置
---

# sbx settings

**描述：** 管理 Docker Sandboxes 设置

**用法：** `sbx settings COMMAND`

## 描述

查看和管理 Docker Sandboxes 的设置。

设置可以来自默认值、环境变量或用户覆盖。这些命令使用本地守护进程读取评估的值并管理覆盖，必要时会启动它。

大多数更改在约五秒内生效。某些更改需要重启守护进程。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx settings get`](/reference/cli/sbx/settings/get) | 获取设置的值 |
| [`sbx settings ls`](/reference/cli/sbx/settings/ls) | 列出设置 |
| [`sbx settings set`](/reference/cli/sbx/settings/set) | 设置设置覆盖 |
| [`sbx settings unset`](/reference/cli/sbx/settings/unset) | 移除设置覆盖 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
