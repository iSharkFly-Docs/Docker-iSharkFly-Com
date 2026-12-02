---
title: sbx env run
description: 创建（如果需要）并连接到沙箱环境
---

# sbx env run

**描述：** 创建（如果需要）并连接到沙箱环境

**用法：** `sbx env run [PATH...] [-- ARG...] [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

从 PATH 读取环境文件（默认：当前目录）并启动其代理。如果沙箱已存在，它会启动并重新连接而不会重新配置；否则先创建它（配置密钥和绑定）然后连接。

每个 PATH 可以是目录（文件为 &lt;PATH>/sbxenv.yaml）或环境文件本身的路径。传递多个 PATH 会按顺序深度合并它们（docker-compose `-f` 语义）：后面的文件覆盖前面的。值可以使用 ${{ env.args.NAME }} 引用文件声明的参数，由 --env-arg 提供，加上 ${{ env.projectDir }} 和 ${{ env.fileDir }}。不会扩展其他任何内容，因此 "$" 是字面文本。

可选的 entrypoint 和 cmd 数组仅为此环境覆盖代理启动。省略或 null 字段继承默认值；空数组清除它们。后面的文件替换这些数组而不是连接它们。-- 后的参数在配置了覆盖时替换 cmd；否则它们被转发到代理保存的启动器。不对数组元素执行 shell 扩展。覆盖绕过保存的启动器，在每次 env run 时应用，并保持 env exec、普通 sbx run、发布的工具包和沙箱的 PID 1 不变。分离运行仅启动沙箱，而不是配置的命令。继承启动默认值可能需要再次解析环境的工作负载工具包。

目录 PATH 选择 sbxenv.yaml；文件 PATH 选择该文件。没有 PATH 时，~/.sbxenv.yaml 在存在时提供共享默认值。显式 PATH 跳过这些默认值。后面的文件覆盖前面的值。具有相同沙箱端口和有效协议的端口、具有相同名称的 MCP 服务器以及具有相同容器目标的额外工作区使用后面的条目，包括一个文件中的重复条目。
工具包参数按源合并。entrypoint 和 cmd 数组替换前面的值；其他列表连接。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--clone` |  | 覆盖 sbxenv.yaml 中的 workspace.clone（--clone=true 仅限本地） |
| `-d`, `--detach` |  | 创建/启动沙箱而不连接 |
| `--env-arg` |  | **实验性** 环境文件声明的参数值，格式为 name=value（可重复） |
| `--env-args-file` |  | **实验性** name=value 环境参数文件，每行一个（可重复）；--env-arg 覆盖 |
| `-f`, `--force` |  | 无需询问即应用环境计划 |
| `--kit-arg` |  | **实验性** 工具包声明的参数值，格式为 name=value（适用于所有工具包）或 kit.name=value（适用于一个）（可重复）；覆盖 sbxenv.yaml 中 kits: 条目固定的参数 |
| `--kit-args-file` |  | **实验性** name=value 工具包参数文件，每行一个（可重复）；--kit-arg 覆盖 |
| `--name` |  | 沙箱名称，覆盖 sbxenv.yaml 中的 'name:' 和派生的 &lt;agent>-&lt;directory>（寻址此环境的每个 'sbx env' 命令都需要相同的值） |
| `--on-timeout` |  | --ttl 过期时发生的情况：'stop' 就地停止沙箱以便稍后重新启动，'restart' 通过停止并立即启动保持运行，或 'delete' 移除它。省略此标志时，服务器在可以稍后重新启动时停止沙箱，否则删除它。使用 'restart' 时，提供的 --ttl 必须至少为 1h（仅限云）。仅在创建沙箱时应用；'sbx --cloud env run' 在连接到现有沙箱时拒绝它。 |
| `--skip-host-commands` |  | 跳过主机生命周期命令并禁用环境 MCP 命令，直到之后不带此标志的 env run |
| `--ttl` |  | 云沙箱超时前的生存时间（例如 30m、2h、1h30m；单位不区分大小写），最多为您账户的最大值，或 'none' 表示没有截止时间的沙箱。'none' 需要允许它的账户和 --on-timeout stop，当省略标志时会选择它（仅限云；默认：服务器端）。仅在创建沙箱时应用；'sbx --cloud env run' 在连接到现有沙箱时拒绝它 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx env run

# 启动而不连接
sbx env run --detach ./project

# 在保持配置的 entrypoint 的同时替换 cmd
sbx env run . -- --base HEAD

sbx --cloud env run
sbx --cloud env run --detach ./project
```
