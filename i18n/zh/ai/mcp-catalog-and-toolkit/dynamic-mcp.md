---
title: 动态 MCP
description: 使用动态 MCP 服务器通过自然语言按需发现和添加 MCP 服务器
---

# 动态 MCP

动态 MCP 使 AI 代理能够在对话期间按需发现和添加 MCP 服务器，无需手动配置。您不必在启动代理会话之前预先配置每个 MCP 服务器，客户端可以搜索 [MCP 目录](/ai/mcp-catalog-and-toolkit/catalog)并根据需要添加服务器。

当您将 MCP 客户端连接到 [MCP 工具包](/ai/mcp-catalog-and-toolkit/toolkit)时，此功能会自动启用。网关提供一组原始工具，代理使用这些工具在运行时发现和管理服务器。

> [!WARNING]
> **实验性功能**
>
> 动态 MCP 是处于早期开发阶段的实验性功能。虽然欢迎您尝试并探索其功能，但您可能会遇到意外行为或限制。欢迎通过 [GitHub issues](https://github.com/docker/mcp-gateway/issues) 提交错误报告，通过 [GitHub discussions](https://github.com/docker/mcp-gateway/discussions) 提出一般问题和功能请求来提供反馈。

## 工作原理

当您将客户端连接到 MCP 网关时，网关会在您活动配置文件中的任何 MCP 服务器旁边公开一小组管理工具。这些管理工具让代理可以与网关的配置交互：

| 工具             | 描述                                                                 |
| ---------------- | -------------------------------------------------------------------- |
| `mcp-find`       | 按名称或描述在目录中搜索 MCP 服务器                                  |
| `mcp-add`        | 将新的 MCP 服务器添加到当前会话                                      |
| `mcp-config-set` | 配置 MCP 服务器的设置                                                |
| `mcp-remove`     | 从会话中删除 MCP 服务器                                              |
| `mcp-exec`       | 执行当前会话中存在的按名称指定的工具                                 |
| `code-mode`      | 创建一个支持 JavaScript 的工具，可组合多个 MCP 服务器工具            |

有了这些工具，代理可以搜索目录、添加服务器、处理身份验证，并直接使用新添加的工具，无需重新启动或手动配置。

动态添加的服务器和工具仅与您的_当前会话_关联。它们不会持久化到您的配置文件。当您启动新会话时，只有您通过 [MCP 工具包](/ai/mcp-catalog-and-toolkit/toolkit)或[配置文件](/ai/mcp-catalog-and-toolkit/profiles)添加到配置文件的服务器才可用。

## 先决条件

要使用动态 MCP，您需要：

- Docker Desktop 4.50 或更高版本，启用了 [MCP 工具包](/ai/mcp-catalog-and-toolkit/toolkit)
- 支持 MCP 的 LLM 应用程序（如 Claude Desktop、Visual Studio Code 或 Claude Code）
- 您的客户端配置为连接到 MCP 网关

有关设置说明，请参阅 [Docker MCP 工具包入门](/ai/mcp-catalog-and-toolkit/get-started)。

## 使用方法

当您使用 MCP 工具包时，动态 MCP 会自动启用。您连接的客户端现在可以在对话期间使用 `mcp-find`、`mcp-add` 和其他管理工具。

要查看动态 MCP 的实际效果，请将您的 AI 客户端连接到 Docker MCP 工具包并尝试此提示：

```plaintext
What MCP servers can I use for working with SQL databases?
```

给定此提示，您的代理将使用 MCP 工具包提供的 `mcp-find` 工具在 [MCP 目录](/ai/mcp-catalog-and-toolkit/catalog)中搜索与 SQL 相关的服务器。

要将服务器添加到会话，只需编写提示，MCP 工具包会负责安装和运行服务器：

```plaintext
Add the postgres mcp server
```

## 使用代码模式进行工具组合

`code-mode` 工具作为实验性功能可用，用于创建组合多个 MCP 服务器工具的自定义 JavaScript 函数。预期用例是启用在单个操作中协调多个服务的工作流程。

> **注意**
>
> 代码模式处于早期开发阶段，尚未可靠地用于一般用途。本文档目前故意省略了使用示例。
>
> 核心动态 MCP 功能（`mcp-find`、`mcp-add`、`mcp-config-set`、`mcp-remove`）按文档所述工作，是当前使用的推荐重点。

架构工作原理如下：

1. 代理使用服务器名称列表和工具名称调用 `code-mode`
2. 网关创建一个可访问这些服务器工具的沙箱
3. 在当前会话中使用指定的名称注册一个新工具
4. 代理调用新创建的工具
5. 代码在沙箱中执行，可访问指定的工具
6. 结果返回给代理

沙箱只能通过 MCP 工具与外部世界交互，这些工具已经在具有受限权限的隔离容器中运行。

## 安全考虑

动态 MCP 维护与 MCP 工具包中静态 MCP 服务器配置相同的安全模型：

- MCP 目录中的所有服务器都由 Docker 构建、签名和维护
- 服务器在具有受限资源的隔离容器中运行
- 代码模式在隔离的沙箱中运行代理编写的 JavaScript，该沙箱只能通过 MCP 工具进行交互
- 凭据由网关管理并安全注入到容器中

动态功能的主要区别在于代理可以在运行时添加新工具。

## 禁用动态 MCP

默认情况下，MCP 工具包中启用了动态 MCP。如果您更喜欢只使用静态配置的 MCP 服务器，可以禁用动态工具功能：

```console
$ docker mcp feature disable dynamic-tools
```

要稍后重新启用该功能：

```console
$ docker mcp feature enable dynamic-tools
```

更改此设置后，您可能需要重新启动任何已连接的 MCP 客户端。

## 延伸阅读

查看 [Dynamic MCP servers with Docker](https://docker.com/blog) 博客文章，了解更多关于如何使用动态工具的示例和灵感。
