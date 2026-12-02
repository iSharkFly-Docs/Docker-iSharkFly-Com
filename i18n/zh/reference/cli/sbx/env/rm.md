---
title: sbx env rm
description: 移除沙箱环境及其范围资源
---

# sbx env rm

**描述：** 移除沙箱环境及其范围资源

**用法：** `sbx env rm [PATH...] [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

移除 sbxenv.yaml 中声明的沙箱以及在其沙箱范围配置的密钥值（服务、自定义和注册表凭据）。默认情况下保留全局凭据绑定，因为它们是用户范围的，可能与其他沙箱共享；传递 --prune-bindings 也移除此环境声明的绑定。

每个 PATH 可以是目录（文件为 &lt;PATH>/sbxenv.yaml）或环境文件本身的路径。传递多个 PATH 会按顺序深度合并它们（docker-compose `-f` 语义），因此用于创建环境的相同集合在移除时解析为相同的沙箱。

目录 PATH 选择 sbxenv.yaml；文件 PATH 选择该文件。没有 PATH 时，~/.sbxenv.yaml 在存在时提供共享默认值。显式 PATH 跳过这些默认值。后面的文件覆盖前面的值。具有相同沙箱端口和有效协议的端口、具有相同名称的 MCP 服务器以及具有相同容器目标的额外工作区使用后面的条目，包括一个文件中的重复条目。
工具包参数按源合并。entrypoint 和 cmd 数组替换前面的值；其他列表连接。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--env-arg` |  | **实验性** 环境文件声明的参数值，格式为 name=value（可重复） |
| `--env-args-file` |  | **实验性** name=value 环境参数文件，每行一个（可重复）；--env-arg 覆盖 |
| `-f`, `--force` |  | 跳过确认提示并删除运行中的沙箱或正在使用中的沙箱（例如打开的 SSH 连接） |
| `--name` |  | 沙箱名称，覆盖 sbxenv.yaml 中的 'name:' 和派生的 &lt;agent>-&lt;directory>（寻址此环境的每个 'sbx env' 命令都需要相同的值） |
| `--prune-bindings` |  | 也从全局 credentials.yaml 中移除此环境的绑定 |
| `--skip-host-commands` |  | 跳过主机 preRemove 命令并禁用拥有的主机 MCP 命令；成功的环境移除会删除它们的注册 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx env rm

# 也移除环境创建的凭据绑定
sbx env rm --force --prune-bindings ./project
```
