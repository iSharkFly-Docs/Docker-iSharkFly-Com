---
title: 环境工具
description: 报告操作系统和解析的 shell，以便模型选择正确的语法。
---

# 环境工具

_报告操作系统和解析的 shell，以便模型选择正确的语法。_

## 概述

环境工具暴露一个只读调用——`get_environment_info`——它返回操作系统和将运行 shell 工具命令的解析 shell，例如 `{"os":"Windows","shell":"powershell"}`。

它不接受参数，没有副作用，只读取 `runtime.GOOS` 和 shell 工具已经解析的 shell 二进制文件。它的 `ReadOnlyHint` 注解将其分类为安全的。平衡、受限和自主模式会自动批准它，除非权限规则或抢占钩子介入。旧版默认仅在普通的预工具钩子运行后才自动批准。严格模式不会仅仅因为它是只读的就自动批准；请参阅[权限](/ai/docker-agent/configuration/permissions/)。

## 何时使用

当模型可能在具有不熟悉 shell（Windows PowerShell、cmd.exe、fish、nushell）的主机上运行时，与 shell 工具集配对使用。shell 工具描述已经命名了解析的解释器，但该提示位于工具模式中；给模型一个可调用的工具为边缘情况提供了一流的后备，例如多智能体移交或模式提示已滑出注意力的长会话。

## 配置

```yaml
toolsets:
  - type: environment
  - type: shell
```

无配置选项。

## 输出格式

```json
{
  "os": "Windows",
  "shell": "powershell"
}
```

- `os`——`runtime.GOOS` 的友好标签（`Windows`、`macOS`、`Linux`，或任何特殊的原始 `GOOS`）。
- `shell`——解析的 shell 的小写基本名称（`powershell`、`pwsh`、`cmd`、`bash`、`zsh`、`fish`……）。

输出格式是固定的。没有工作目录、完整路径或用户名——任何用户控制的内容都会出现在对话记录中。
