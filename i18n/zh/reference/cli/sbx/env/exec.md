---
title: sbx env exec
description: 在沙箱环境中执行命令
---

# sbx env exec

**描述：** 在沙箱环境中执行命令

**用法：** `sbx env exec [flags] [PATH... --] COMMAND [ARG...]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

在 sbxenv.yaml 中声明的沙箱中运行 COMMAND。如果沙箱已停止，会先启动它。如果不存在，交互式终端会在运行 COMMAND 之前提示创建它并批准环境计划。没有交互式终端，或使用 --no-input 时，请先使用 "sbx env create" 创建它。

`--` 之前的参数是环境文件路径，遵循与其他 "sbx env" 子命令相同的规则：每个 PATH 可以是目录（文件为 &lt;PATH>/sbxenv.yaml）或环境文件本身的路径，传递多个会按顺序深度合并它们。没有 `--` 时，每个位置参数构成命令，环境文件从当前目录读取。

目录 PATH 选择 sbxenv.yaml；文件 PATH 选择该文件。没有 PATH 时，~/.sbxenv.yaml 在存在时提供共享默认值。显式 PATH 跳过这些默认值。后面的文件覆盖前面的值。具有相同沙箱端口和有效协议的端口、具有相同名称的 MCP 服务器以及具有相同容器目标的额外工作区使用后面的条目，包括一个文件中的重复条目。
工具包参数按源合并。entrypoint 和 cmd 数组替换前面的值；其他列表连接。

标志与 "sbx exec" 的行为匹配。

退出状态是命令的退出状态。如果 sbx 无法运行命令（例如沙箱不存在），则退出 125。缺少的命令退出 127，除非云后端将其报告为错误而非状态，这将退出 125。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-e`, `--env` |  | 设置环境变量 |
| `--env-arg` |  | **实验性** 环境文件声明的参数值，格式为 name=value（可重复） |
| `--env-args-file` |  | **实验性** name=value 环境参数文件，每行一个（可重复）；--env-arg 覆盖 |
| `--env-file` |  | 读取环境变量文件 |
| `-i`, `--interactive` |  | 即使未连接也保持 STDIN 打开 |
| `--name` |  | 沙箱名称，覆盖 sbxenv.yaml 中的 'name:' 和派生的 &lt;agent>-&lt;directory>（寻址此环境的每个 'sbx env' 命令都需要相同的值） |
| `--no-progress` |  | 抑制进度输出 |
| `-t`, `--tty` |  | 分配伪 TTY |
| `-u`, `--user` |  | 用户名或 UID（格式：<name\|uid>[:<group\|gid>]） |
| `-w`, `--workdir` |  | 容器内的工作目录 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 在当前目录声明的环境中运行命令
sbx env exec go test ./...

# 打开 shell
sbx env exec -it -- bash

# 针对显式合并的环境文件运行
sbx env exec sbxenv.yaml override.yaml -- npm test
```
