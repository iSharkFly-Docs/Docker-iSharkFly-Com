---
title: sbx kit builder
description: 管理工具包构建器沙箱
---

# sbx kit builder

**描述：** 管理工具包构建器沙箱

**用法：** `sbx kit builder COMMAND`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

管理工具包构建器沙箱。

源形式工具包构建（本地目录或 git 引用）在首次使用时创建的名为 sbx-kit-builder 的共享构建器沙箱内运行。其 Docker Engine 存储也用作工具包构建缓存，因此移除构建器是回收缓存的方式；下一次源形式构建会重新创建它。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx kit builder history`](/reference/cli/sbx/kit/builder/history/) | **实验性** 显示构建器沙箱中的工具包构建历史 |
| [`sbx kit builder rm`](/reference/cli/sbx/kit/builder/rm) | **实验性** 移除工具包构建器沙箱及其构建缓存 |
| [`sbx kit builder status`](/reference/cli/sbx/kit/builder/status) | **实验性** 显示工具包构建器沙箱和构建缓存状态 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
