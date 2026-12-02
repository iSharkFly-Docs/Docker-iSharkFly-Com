---
title: sbx completion powershell
description: 为 powershell 生成自动补全脚本
---

# sbx completion powershell

**描述：** 为 powershell 生成自动补全脚本

**用法：** `sbx completion powershell [flags]`

## 描述

为 powershell 生成自动补全脚本。

要在当前 shell 会话中加载补全：

	sbx completion powershell | Out-String | Invoke-Expression

要为每个新会话加载补全，请将上述命令的输出添加到您的 powershell 配置文件中。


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
# 在当前会话中加载补全
sbx completion powershell | Out-String | Invoke-Expression

# 为每个新会话安装
sbx completion powershell >> $PROFILE
```
