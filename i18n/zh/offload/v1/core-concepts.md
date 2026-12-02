---
title: 核心概念
description: 了解 Docker Offload v1 及其功能和工作原理。
---

# 核心概念

> **订阅：** Docker Offload 和 Docker Teams 或 Business 订阅  
> **要求：** Docker Desktop

Docker Offload v1 是一项完全托管的服务，用于使用您已经知道的 Docker 工具（包括 Docker Desktop、Docker CLI 和 Docker Compose）在云中构建和运行容器。它将您的本地开发工作流程扩展到可扩展的云驱动环境中，使开发者即使在虚拟桌面基础设施（VDI）环境或不支持嵌套虚拟化的系统中也能高效工作。

Docker Offload v1 通过将 Docker Desktop 连接到安全的专用云资源来取代在本地构建或运行容器的需求。

## 使用 Docker Offload v1 运行容器

当您使用 Docker Offload v1 构建或运行容器时，Docker Desktop 创建一个到云中运行的 Docker 守护进程的安全 SSH 隧道。您的容器完全在该远程环境中启动和管理。

以下是发生的情况：

1. Docker Desktop 连接到云并触发容器创建。
2. Docker Offload v1 在云中构建或拉取所需的镜像并启动容器。
3. 在容器运行且您保持活动状态时，连接保持打开状态。
4. 当容器停止运行时，环境会自动关闭和清理。

此设置避免了在本地运行容器的开销，并在低功耗机器上（包括不支持嵌套虚拟化的机器）实现了快速、可靠的容器。这使得 Docker Offload v1 非常适合使用虚拟桌面、云托管开发机器或旧硬件等环境的开发者。

尽管在远程运行，但绑定挂载和端口转发等功能继续工作，从 Docker Desktop 和 CLI 中提供类似本地的体验。

## 云资源

Docker Offload v1 使用具有 4 个 vCPU 和 8 GiB 内存的云主机。如果您有不同的要求，请<a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_offload_about" class="link" rel="noopener">联系 Docker</a> 探索选项。

## 会话管理和空闲状态

Docker Offload v1 使用会话管理和空闲状态策略来确保所有用户[公平使用](/offload/v1/#fair-use)云资源。

每个用户一次可以运行一个 Docker Offload v1 会话。当 Docker Desktop 处于 **Offload 空闲**状态时，它等待 Docker API 上的活动，并仅在需要时连接到云环境。连接后，会话移动到 **Offload 运行**状态，并在 Docker 检测到活动时保持连接。活动包括任何 Docker API 调用、正在运行的容器或活动的构建。

### 何时会看到提示

当 Docker Offload v1 运行时，Docker Desktop 在仪表板中显示提示以检查您是否仍然活动。提示在两种情况下出现：

1. 超过 3 分钟未检测到活动。
2. 会话已运行很长时间。

当提示出现时，您可以：
   - 选择**稍后再问我**以确认您仍然活动并继续会话。
   - 选择**立即空闲**以立即返回空闲状态。
   - 什么也不做，会话会自动返回空闲状态。

### 会话进入空闲状态时会发生什么

在会话返回空闲状态后，有 5 分钟的宽限期。您可以在此期间通过运行任何 Docker 命令来恢复会话。

> [!IMPORTANT]
> 如果空闲期超过 5 分钟而没有活动，会话将终止。Docker Offload v1 环境是临时的，因此远程环境及其中的任何容器、镜像或卷都会被删除。要在会话之间保留工作，请在会话结束前将镜像推送到注册表，例如 [Docker Hub](/docker-hub/)。

### 长会话提示

长会话提示在会话期间每 3 小时出现一次。在一天中累计使用 8 小时后，提示每小时出现一次。8 小时计数器在每天开始时重置。

## 下一步

通过遵循 [Docker Offload v1 快速入门](/offload/v1/quickstart)来实践使用 Docker Offload v1。
