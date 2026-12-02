---
title: sbx schedule
description: 管理计划的云沙箱运行（仅限云）
---

# sbx schedule

**描述：** 管理计划的云沙箱运行（仅限云）

**用法：** `sbx schedule COMMAND`

## 描述

管理按 cron 周期启动云沙箱的计划。

计划是仅限云的功能；每个子命令都需要 --cloud。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx schedule create`](/reference/cli/sbx/schedule/create) | 创建按 cron 周期运行工具包的计划 |
| [`sbx schedule inspect`](/reference/cli/sbx/schedule/inspect) | 显示计划详情 |
| [`sbx schedule ls`](/reference/cli/sbx/schedule/ls) | 列出计划 |
| [`sbx schedule rm`](/reference/cli/sbx/schedule/rm) | 移除计划 |
| [`sbx schedule run`](/reference/cli/sbx/schedule/run) | 立即开始计划的一次运行 |
| [`sbx schedule runs`](/reference/cli/sbx/schedule/runs/) | 列出计划的运行记录 |
| [`sbx schedule update`](/reference/cli/sbx/schedule/update) | 更新计划的设置或运行内容 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
