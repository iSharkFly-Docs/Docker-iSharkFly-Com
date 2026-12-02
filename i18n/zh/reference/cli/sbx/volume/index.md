---
title: sbx volume
description: 管理持久卷（仅限云）
---

# sbx volume

**描述：** 管理持久卷（仅限云）

**用法：** `sbx volume COMMAND`

## 描述

管理云沙箱的持久卷。

卷提供跨沙箱运行持久存在的持久存储。数据在沙箱退出时保存为快照，而非持续同步。如果多个沙箱同时挂载同一卷，最后退出的沙箱获胜 — 其快照覆盖其他的。

卷是仅限云的功能；每个子命令都需要 --cloud。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx volume create`](/reference/cli/sbx/volume/create) | 创建新的持久卷 |
| [`sbx volume inspect`](/reference/cli/sbx/volume/inspect) | 显示卷详情 |
| [`sbx volume ls`](/reference/cli/sbx/volume/ls) | 列出持久卷 |
| [`sbx volume rm`](/reference/cli/sbx/volume/rm) | 移除持久卷 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
