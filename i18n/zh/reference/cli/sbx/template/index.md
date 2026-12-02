---
title: sbx template
description: 管理沙箱模板
---

# sbx template

**描述：** 管理沙箱模板

**用法：** `sbx template COMMAND`

## 描述

管理沙箱模板。

模板是沙箱的保存快照，可以重用来创建新沙箱：sbx run --pull never -t TAG AGENT [WORKSPACE]

使用 --cloud：
管理云沙箱模板。

使用保存的模板重用：sbx --cloud run --template TEMPLATE

云快照和加载通常产生多 GB 的构件，需要几分钟。详见 https://docs.docker.com/ai/sandboxes/。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx template inspect`](/reference/cli/sbx/template/inspect) | 显示模板详情 |
| [`sbx template load`](/reference/cli/sbx/template/load) | 从 tar 文件加载镜像到沙箱运行时 |
| [`sbx template ls`](/reference/cli/sbx/template/ls) | 列出模板镜像 |
| [`sbx template prune`](/reference/cli/sbx/template/prune) | 移除未使用的模板镜像 |
| [`sbx template rm`](/reference/cli/sbx/template/rm) | 移除模板镜像 |
| [`sbx template save`](/reference/cli/sbx/template/save) | 保存沙箱快照为模板 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
