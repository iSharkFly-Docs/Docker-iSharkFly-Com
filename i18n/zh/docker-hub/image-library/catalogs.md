---
title: 生成式 AI 内容
description: 探索 Docker Hub 的生成式 AI 目录和沙箱工具包。
---

# 生成式 AI 内容

Docker Hub 将其生成式 AI 内容（包括精选目录和沙箱工具包）归类到生成式 AI 类别下。目录是您获取可信、即用型容器镜像和资源的首选集合，专为满足特定的开发需求而定制。它们使您更容易找到高质量、经过预验证的内容，让您可以快速自信地构建、部署和管理您的应用程序。Docker Hub 中的目录：

- 简化内容发现：经过组织和精选的内容使您能够轻松发现针对您特定领域或技术量身定制的工具和资源。
- 降低复杂性：由 Docker 及其合作伙伴审核的可信资源确保了安全性、可靠性和对最佳实践的遵循。
- 加速开发：快速将高级功能集成到您的应用程序中，而无需进行大量研究或设置。

以下部分概述了 Docker Hub 中可用的生成式 AI 内容。

## MCP 目录

[MCP 目录](https://hub.docker.com/mcp/) 是一个集中式、可信的注册中心，用于发现、共享和运行与模型上下文协议 (MCP) 兼容的工具。该目录无缝集成到 Docker Hub 中，包括：

- 超过 100 个经过验证的 MCP 服务器，打包为 Docker 镜像
- 来自 New Relic、Stripe 和 Grafana 等合作伙伴的工具
- 带有发布者验证的版本化发布
- 通过 Docker Desktop 和 Docker CLI 简化拉取和运行支持

每个服务器都在隔离的容器中运行，以确保行为一致并最大限度地减少配置问题。对于使用 Claude Desktop 或其他 MCP 客户端的开发人员，该目录提供了一种通过即插即用工具扩展功能的简便方法。

要了解有关 MCP 服务器的更多信息，请参阅 [MCP 目录和工具包](/ai/mcp-catalog-and-toolkit/)。

## AI 模型目录

[AI 模型目录](https://hub.docker.com/catalogs/models/) 提供了与 [Docker 模型运行器](/ai/model-runner/) 兼容的精选可信模型。该目录旨在通过提供预打包、即用型模型使 AI 开发更加便捷，您可以使用熟悉的 Docker 工具来拉取、运行和交互。

通过 AI 模型目录和 Docker 模型运行器，您可以：

- 从 Docker Hub 或任何符合 OCI 标准的注册中心拉取和提供模型服务
- 通过与 OpenAI 兼容的 API 与模型交互
- 使用 Docker Desktop 或 CLI 在本地运行和测试模型
- 使用 `docker model` CLI 打包和发布模型

无论您是构建生成式 AI 应用程序、将 LLM 集成到您的工作流程中，还是尝试机器学习工具，AI 模型目录都能简化模型管理体验。

## 沙箱工具包

[沙箱工具包](https://hub.docker.com/search?type=sbx_kit) 打包了 AI 编码代理在 [Docker 沙箱](/ai/sandboxes/) 中运行所需的内容：其镜像、工具、凭据、网络规则和启动命令。

请遵循发布者关于该工具包的架构版本和角色的说明。定义完整环境的工具包是传递给 `sbx run` 的主要参考。使用 `--kit` 添加混入。一个沙箱中的组件必须使用兼容的工具包格式。有关 v3 模型，请参阅 [工具包](/ai/sandboxes/customize/)；有关与内置代理一起使用的工具包，请参阅 [工具包 v2](/ai/sandboxes/customize/kits-v2)。
