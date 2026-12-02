---
title: sbx env
description: 从 sbxenv.yaml 文件声明式管理沙箱
---

# sbx env

**描述：** 从 sbxenv.yaml 文件声明式管理沙箱

**用法：** `sbx env COMMAND`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

管理在 sbxenv.yaml 文件中声明的沙箱。该文件选择代理、工具包、工作区挂载、环境变量、密钥和凭据绑定。

使用 create 配置沙箱，使用 run 启动或加入其代理会话，使用 exec 运行命令，使用 rm 移除它及其配置的密钥。使用 plan 预览更改。更改需要批准；--force 跳过提示。

生命周期命令、基于命令的密钥和命令支持的 MCP 服务器使用您的权限在主机上执行。将密钥助手及其依赖项保持在可写沙箱挂载之外，并使用绝对助手路径。

MCP 命令批准在沙箱和守护进程重启后持续有效。使用 --skip-host-commands 跳过生命周期命令并禁用拥有的主机 MCP 命令，直到之后不带此标志的 "sbx env run"。如果 initialize 创建缺少的 MCP 可执行文件或更改其解析路径，则在注册或沙箱创建之前需要第二次批准。

默认情况下，与沙箱共享时环境文件以只读方式挂载。仅当您信任代理更改未来调用在主机上运行的内容时才设置 sandboxOptions.writableEnvFiles。

使用 --cloud 时，从同一文件管理云沙箱。不支持主机工作区挂载、主机端口绑定、MCP 定义、注册表凭据和未快照的动态密钥源。请改为在沙箱内克隆项目。

密钥和绑定在创建时配置；更改需要重新创建沙箱。移除会删除此环境配置的密钥；除非传递 --prune-bindings，否则绑定会保留。对后续命令使用相同的云目标、身份和有序文件。

有关文件语法和工作流程，请参阅：
https://docs.docker.com/ai/sandboxes/configuration/environment-files/

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx env create`](/reference/cli/sbx/env/create) | **实验性** 从 sbxenv.yaml 创建沙箱环境 |
| [`sbx env exec`](/reference/cli/sbx/env/exec) | **实验性** 在沙箱环境中执行命令 |
| [`sbx env plan`](/reference/cli/sbx/env/plan) | **实验性** 显示环境将在沙箱外更改的内容 |
| [`sbx env rm`](/reference/cli/sbx/env/rm) | **实验性** 移除沙箱环境及其范围资源 |
| [`sbx env run`](/reference/cli/sbx/env/run) | **实验性** 创建（如果需要）并连接到沙箱环境 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
