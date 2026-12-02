---
title: sbx completion
description: 为指定的 shell 生成自动补全脚本
---

# sbx completion

**描述：** 为指定的 shell 生成自动补全脚本

**用法：** `sbx completion COMMAND`

## 描述

为指定的 shell 生成 sbx 的自动补全脚本。
请参阅每个子命令的帮助以了解如何使用生成的脚本。


## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx completion bash`](/reference/cli/sbx/completion/bash) | 为 bash 生成自动补全脚本 |
| [`sbx completion fish`](/reference/cli/sbx/completion/fish) | 为 fish 生成自动补全脚本 |
| [`sbx completion powershell`](/reference/cli/sbx/completion/powershell) | 为 powershell 生成自动补全脚本 |
| [`sbx completion zsh`](/reference/cli/sbx/completion/zsh) | 为 zsh 生成自动补全脚本 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
