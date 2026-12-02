---
title: sbx policy rm
description: 移除策略规则
---

# sbx policy rm

**描述：** 移除策略规则

**用法：** `sbx policy rm COMMAND`

## 描述

移除先前添加的允许或拒绝规则。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx policy rm network`](/reference/cli/sbx/policy/rm/network) | 移除网络规则 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
