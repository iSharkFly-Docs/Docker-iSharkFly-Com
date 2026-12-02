---
title: sbx completion bash
description: 为 bash 生成自动补全脚本
---

# sbx completion bash

**描述：** 为 bash 生成自动补全脚本

**用法：** `sbx completion bash`

## 描述

为 bash shell 生成自动补全脚本。

此脚本依赖于 'bash-completion' 包。
如果尚未安装，您可以通过操作系统的包管理器安装它。

要在当前 shell 会话中加载补全：

	source <(sbx completion bash)

要为每个新会话加载补全，执行一次：

#### Linux：

	sbx completion bash > /etc/bash_completion.d/sbx

#### macOS：

	sbx completion bash > $(brew --prefix)/etc/bash_completion.d/sbx

您需要启动新的 shell 才能使此设置生效。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--no-descriptions` |  | 禁用补全描述 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 在当前 shell 中加载补全
source <(sbx completion bash)

# 为每个新 shell 安装
sbx completion bash > /etc/bash_completion.d/sbx
```
