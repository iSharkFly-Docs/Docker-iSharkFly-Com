---
title: Docker Offload
description: 查找有关 Docker Offload 的文档，帮助您将容器卸载到云端。
---

# Docker Offload

> **订阅：** Docker Agentic Platform  
> **要求：** Docker Desktop 4.97 或更高版本

Docker Offload 是一项完全托管的服务，让您可以使用已经熟悉的 Docker 工具将容器的构建和运行卸载到云端。它在云沙箱中运行您的容器，而不是在本地机器上，因此您可以在无法运行工作负载的硬件、虚拟桌面基础设施（VDI）环境或不支持嵌套虚拟化的系统上工作。

## 主要功能

- 持久化的云沙箱：您的容器、镜像和卷在暂停和恢复后仍然保留，因此您可以在离开的地方继续长期运行的工作负载。
- 熟悉的命令：运行您已经使用的 Docker CLI 和 Docker Compose 命令。您的上下文决定了它们在哪里运行。
- 端口转发和文件同步：从您的机器访问沙箱中发布的端口，并使用绑定挂载的文件，就像使用本地容器一样。
- 安全通信：在 Docker Desktop 和云沙箱之间使用加密隧道，支持安全的密钥和镜像拉取。
- 按使用量计费：为沙箱运行的时间付费，而不是为其暂停的时间付费。
- VDI 友好：在虚拟桌面环境或不支持嵌套虚拟化的系统中[使用 Docker Desktop](/desktop/setup/vm-vdi)。

Docker Offload 面向个人开发者，包含在 [Docker Agentic Platform](/subscription-billing/plans/docker-agentic-platform) 订阅中。您需要为云沙箱运行的时间付费。

> [!NOTE]
>
> 如果您使用 `docker offload start` 或 Docker Desktop 仪表板标题中的云切换开关启动 Docker Offload，则您的组织订阅的是 [Docker Offload v1](/offload/v1/)。要使用最新版本的 Docker Offload，请参阅[迁移到当前版本的 Docker Offload](/offload/v1/configuration#move-to-the-current-version-of-docker-offload)。

## 浏览文档

在以下主题中，了解 Docker Offload、如何设置它、如何在工作流程中使用它，以及如何解决常见问题。

- [快速入门](/offload/quickstart)：只需几个步骤即可开始使用 Docker Offload。
- [Offload 的工作原理](https://docs.docker.com/offload/about/)：了解 Docker Offload 及其工作原理。
- [管理云沙箱](/offload/sandboxes)：启动、停止、检查和恢复运行容器的云沙箱。
- [使用情况](/offload/usage)：了解 Docker Offload 的计费方式以及如何监控支出。
- [优化](/offload/optimize)：提高 Docker Offload 的性能和成本效率。
- [故障排除](/offload/troubleshoot)：了解如何解决 Docker Offload 的问题。
- [反馈](/offload/feedback)：提供有关 Docker Offload 的反馈。
- [CLI 参考](/reference/cli/docker/offload/)：查找用于管理云沙箱的 Offload 命令和选项。
