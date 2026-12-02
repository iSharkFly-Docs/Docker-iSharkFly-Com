---
title: sbx completion zsh
description: 为 zsh 生成自动补全脚本
---

# sbx completion zsh

**描述：** 为 zsh 生成自动补全脚本

**用法：** `sbx completion zsh [flags]`

## 描述

为 zsh shell 生成自动补全脚本。

如果您的环境中尚未启用 shell 补全，您需要启用它。您可以执行一次以下命令：

	echo "autoload -U compinit; compinit" >> ~/.zshrc

要在当前 shell 会话中加载补全：

	source <(sbx completion zsh)

要为每个新会话加载补全，执行一次：

#### Linux：

	sbx completion zsh > "${fpath[1]}/_sbx"

#### macOS：

	sbx completion zsh > $(brew --prefix)/share/zsh/site-functions/_sbx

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
source <(sbx completion zsh)

# 为每个新 shell 安装
sbx completion zsh > "${fpath[1]}/_sbx"
```
