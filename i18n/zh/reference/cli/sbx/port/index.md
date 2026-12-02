---
title: sbx port
description: 管理沙箱端口发布
---

# sbx port

**描述：** 管理沙箱端口发布

**用法：** `sbx port COMMAND`

## 描述

管理沙箱端口发布。

列出、发布或取消发布沙箱的端口。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx port ls`](/reference/cli/sbx/port/ls) | 列出已发布端口 |
| [`sbx port publish`](/reference/cli/sbx/port/publish) | 发布端口 |
| [`sbx port unpublish`](/reference/cli/sbx/port/unpublish) | 取消发布端口 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
