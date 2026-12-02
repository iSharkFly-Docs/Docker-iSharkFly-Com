---
title: sbx env plan
description: 显示环境将在沙箱外更改的内容
---

# sbx env plan

**描述：** 显示环境将在沙箱外更改的内容

**用法：** `sbx env plan [PATH...] [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

从 PATH 读取环境文件（默认：当前目录）并打印应用它将设置的所有内容：它运行的主机命令、它配置的凭据和绑定、它注册的 MCP 服务器、它创建的目录、它发布的端口，以及沙箱本身及其运行的变量。

该计划与此环境上次在此机器上应用的内容进行比较，与没有应用它时批准的内容进行比较，以及与现在存在的内容进行比较，因此第二次运行仅显示移动的内容。不会应用、批准或记录任何内容：使用 "sbx env create" 或 "sbx env run" 进行操作。

每个 PATH 可以是目录（文件为 &lt;PATH>/sbxenv.yaml）或环境文件本身的路径。传递多个 PATH 会按顺序深度合并它们，与其他 "sbx env" 子命令匹配。

目录 PATH 选择 sbxenv.yaml；文件 PATH 选择该文件。没有 PATH 时，~/.sbxenv.yaml 在存在时提供共享默认值。显式 PATH 跳过这些默认值。后面的文件覆盖前面的值。具有相同沙箱端口和有效协议的端口、具有相同名称的 MCP 服务器以及具有相同容器目标的额外工作区使用后面的条目，包括一个文件中的重复条目。
工具包参数按源合并。entrypoint 和 cmd 数组替换前面的值；其他列表连接。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--clone` |  | 覆盖 sbxenv.yaml 中的 workspace.clone（--clone=true 仅限本地） |
| `--env-arg` |  | **实验性** 环境文件声明的参数值，格式为 name=value（可重复） |
| `--env-args-file` |  | **实验性** name=value 环境参数文件，每行一个（可重复）；--env-arg 覆盖 |
| `--kit-arg` |  | **实验性** 工具包声明的参数值，格式为 name=value（适用于所有工具包）或 kit.name=value（适用于一个）（可重复）；覆盖 sbxenv.yaml 中 kits: 条目固定的参数 |
| `--kit-args-file` |  | **实验性** name=value 工具包参数文件，每行一个（可重复）；--kit-arg 覆盖 |
| `--name` |  | 沙箱名称，覆盖 sbxenv.yaml 中的 'name:' 和派生的 &lt;agent>-&lt;directory>（寻址此环境的每个 'sbx env' 命令都需要相同的值） |
| `--skip-host-commands` |  | 在没有环境声明的主机生命周期命令和命令支持的 MCP 服务器的情况下进行计划 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx env plan
sbx env plan ./project
```
