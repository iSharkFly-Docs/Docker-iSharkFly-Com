---
title: Docker MCP 目录和工具包
description: 了解 Docker Hub 上的 Docker MCP 目录
---

# Docker MCP 目录和工具包

> **可用性：** Beta 版

[模型上下文协议](https://modelcontextprotocol.io/introduction)（MCP）是一个开放协议，标准化了 AI 应用程序访问外部工具和数据源的方式。通过将 LLM 连接到本地开发工具、数据库、API 和其他资源，MCP 扩展了它们超越基础训练的能力。

挑战在于，在本地运行 MCP 服务器会产生操作摩擦。每个服务器都需要为您使用的每个应用程序单独安装和配置。您直接在机器上运行不受信任的代码，手动管理更新，并自行解决依赖冲突。为 Claude 配置一个 GitHub 服务器，然后为 Cursor 再配置一次，依此类推。每次您都需要管理凭据、权限和环境设置。

## Docker MCP 功能

[MCP 工具包](/ai/mcp-catalog-and-toolkit/toolkit)和 [MCP 网关](/ai/mcp-catalog-and-toolkit/mcp-gateway)通过集中管理解决了这些挑战。您不必为每个 AI 应用程序单独配置每个服务器，只需设置一次并将所有客户端连接到它。工作流程围绕三个概念：目录、配置文件和客户端。

![MCP 概述](/assets/desktop/features/mcp-catalog-and-toolkit/images/mcp_toolkit.avif)

[目录](/ai/mcp-catalog-and-toolkit/catalog)是经过策划的 MCP 服务器集合。Docker MCP 目录提供 300 多个经过验证的服务器，打包为容器镜像，具有版本控制、来源追溯和安全更新。组织可以为其团队创建包含已批准服务器的[自定义目录](/ai/mcp-catalog-and-toolkit/catalog#custom-catalogs)。

[配置文件](/ai/mcp-catalog-and-toolkit/profiles)将服务器组织成不同项目的命名集合。您的"web-dev"配置文件可能使用 GitHub 和 Playwright；您的"backend"配置文件可能使用数据库工具。配置文件支持来自目录的容器化服务器和远程 MCP 服务器。配置一次配置文件，然后在客户端之间或与团队共享。

客户端是连接到您的配置文件的 AI 应用程序。Claude Code、Cursor、Zed 和其他应用程序通过 MCP 网关连接，网关将请求路由到正确的服务器并处理身份验证和生命周期管理。

> [!NOTE]
> 作为 Docker AI 治理一部分的 MCP 网关是仅限邀请的功能。[联系 Docker 销售](https://www.docker.com/pricing/contact-sales/)了解更多。

## 探索文档

- [MCP 工具包入门](/ai/mcp-catalog-and-toolkit/get-started)：了解如何快速安装和使用 MCP 工具包来设置服务器和客户端。
- [MCP 目录](/ai/mcp-catalog-and-toolkit/catalog)：浏览 Docker 策划的经过验证的 MCP 服务器集合
- [MCP 配置文件](/ai/mcp-catalog-and-toolkit/profiles)：将服务器组织到不同项目的配置文件中并共享配置
- [MCP 工具包](/ai/mcp-catalog-and-toolkit/toolkit)：使用 Docker Desktop 的 UI 来发现、配置和管理 MCP 服务器
- [MCP 网关](/ai/mcp-catalog-and-toolkit/mcp-gateway)：使用 CLI 和网关以自定义配置运行 MCP 服务器
- [动态 MCP](/ai/mcp-catalog-and-toolkit/dynamic-mcp)：使用自然语言按需发现和添加 MCP 服务器。此功能为实验性功能。
- [安全常见问题](/ai/mcp-catalog-and-toolkit/faqs)：关于 MCP 安全、凭据和服务器验证的常见问题
- [CLI 参考](/reference/cli/docker/mcp/)：查找用于管理服务器、客户端、配置文件和目录的 MCP 命令和选项。
