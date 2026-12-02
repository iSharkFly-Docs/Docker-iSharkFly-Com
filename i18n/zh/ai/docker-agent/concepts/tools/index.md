---
title: 工具
description: 工具赋予代理与世界交互的能力 — 读取文件、运行命令、搜索网络、查询数据库等等。
---

# 工具

_工具赋予代理与世界交互的能力 — 读取文件、运行命令、搜索网络、查询数据库等等。_

## 工具如何工作

当代理需要执行操作时，它会进行**工具调用**。Docker Agent 运行时执行该工具并将结果返回给代理，代理然后可以使用它来继续其工作。

1. 代理接收用户消息
2. 代理决定它需要使用工具（例如读取文件）
3. Docker Agent 执行工具并返回结果
4. 代理合并结果并响应

> [!NOTE]
> **工具确认**
>
> 默认情况下，Docker Agent 在执行具有副作用的工具（shell 命令、文件写入）之前会请求用户确认。使用 `--yolo` 自动批准所有工具调用。

## 内置工具

通过将内置工具集的 `type` 添加到代理的 `toolsets` 列表来启用它。例如：

```yaml
toolsets:
  - type: filesystem
  - type: shell
  - type: todo
```

根据代理需要的功能选择工具：

- **处理文件和进程：** [文件系统](/ai/docker-agent/tools/filesystem/)和 [Shell](/ai/docker-agent/tools/shell/)。
- **计划和记忆：** [待办事项](/ai/docker-agent/tools/todo/)、[记忆](/ai/docker-agent/tools/memory/)和 [RAG](/ai/docker-agent/tools/rag/)。
- **协调代理：** [转移任务](/ai/docker-agent/tools/transfer-task/)和[后台代理](/ai/docker-agent/tools/background-agents/)。

有关完整的目录，包括每个工具集的类型和配置参考，请参阅[内置工具](/ai/docker-agent/configuration/tools/#built-in-tools)。

## MCP 工具

Docker Agent 支持[模型上下文协议 (MCP)](https://modelcontextprotocol.io/) 以使用外部工具扩展代理。有三种方式连接 MCP 工具：

- **Docker MCP**（推荐）— 通过 [MCP Gateway](https://github.com/docker/mcp-gateway) 在 Docker 容器中运行 MCP 服务器。浏览 [Docker MCP 目录](https://hub.docker.com/search?q=&type=mcp)。
- **本地 MCP (stdio)** — 将 MCP 服务器作为通过 stdin/stdout 通信的本地进程运行。
- **远程 MCP (Streamable HTTP / SSE)** — 连接到在网络上运行的 MCP 服务器。请参阅[远程 MCP 服务器](/ai/docker-agent/features/remote-mcp/)。

```yaml
toolsets:
  - type: mcp
    ref: docker:duckduckgo
```

有关完整的 MCP 配置参考，请参阅[工具配置](/ai/docker-agent/configuration/tools/#mcp-tools)。

> [!TIP]
> **另请参阅**
>
> 有关完整的配置参考，请参阅[工具配置](/ai/docker-agent/configuration/tools/)。
