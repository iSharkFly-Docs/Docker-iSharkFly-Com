---
title: Docker Offload v1
description: 查找 Docker Offload v1 的文档，这是使用 docker offload start 启动的基于订阅的版本。
---

# Docker Offload v1

> **订阅：** Docker Offload 和 Docker Teams 或 Business 订阅  
> **要求：** Docker Desktop

Docker Offload v1 是组织订阅的 Docker Offload 版本，您使用 `docker offload start` 或 Docker Desktop 仪表板标题中的切换开关启动它。它在临时云环境中运行构建和容器，当会话结束时该环境会被删除。

如果以下任何一项适用于您，这些页面适合您：

- 您的组织拥有 Docker Offload v1 订阅。
- 您在 Docker Desktop 仪表板标题中看到 **Docker Offload** 切换开关。
- **启用 Docker Offload** 在 Docker Desktop 设置中可见且已打开。

对于个人开发者订阅并使用 `docker offload create` 启动的版本，请参阅 [Docker Offload](/offload/)。

## 主要功能

Docker Offload v1 包括以下功能以支持现代容器工作流程：

- 临时云运行器：自动为每个容器会话配置和拆除云环境。
- 安全通信：在 Docker Desktop 和云环境之间使用加密隧道，支持安全的密钥和镜像拉取。
- 端口转发和绑定挂载：即使在云中运行容器，也能保留本地开发体验。
- VDI 友好：在虚拟桌面环境或不支持嵌套虚拟化的系统中[使用 Docker Desktop](/desktop/setup/vm-vdi)。

## 公平使用

Docker Offload v1 执行公平使用政策以防止资源滥用。公平使用定义为每个命名用户每天最多 8 个计算小时，在所有用户会话中累计。超过此阈值的使用可能会受到 Docker 酌情决定的会话管理。

- [快速入门](/offload/v1/quickstart)：开始使用 Docker Offload v1。
- [关于](https://docs.docker.com/offload/v1/about/)：了解 Docker Offload v1 及其工作原理。
- [配置](/offload/v1/configuration)：为您的组织和 Docker Desktop 管理 Docker Offload v1。
- [使用情况](/offload/v1/usage)：监控您组织的 Docker Offload v1 会话。
- [故障排除](/offload/v1/troubleshoot)：排除 Docker Offload v1 的问题。
