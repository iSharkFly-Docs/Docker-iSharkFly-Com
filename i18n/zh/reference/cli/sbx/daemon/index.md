---
title: sbx daemon
description: 管理 sandboxd 守护进程
---

# sbx daemon

**描述：** 管理 sandboxd 守护进程

**用法：** `sbx daemon COMMAND`

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx daemon log-level`](/reference/cli/sbx/daemon/log-level/) | 显示或更改 sandboxd 的每类别日志级别 |
| [`sbx daemon logs`](/reference/cli/sbx/daemon/logs) | 显示 sandboxd 守护进程日志 |
| [`sbx daemon restart`](/reference/cli/sbx/daemon/restart) | 重启 sandboxd 守护进程 |
| [`sbx daemon start`](/reference/cli/sbx/daemon/start) | 启动 sandboxd 守护进程 |
| [`sbx daemon status`](/reference/cli/sbx/daemon/status) | 显示 sandboxd 守护进程状态 |
| [`sbx daemon stop`](/reference/cli/sbx/daemon/stop) | 停止 sandboxd 守护进程 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
