---
title: Swarm 模式
description: Docker Engine Swarm 模式概述
---

# Swarm 模式

> [!NOTE]
>
> Swarm 模式是用于管理 Docker 守护进程集群的高级功能。
>
> 如果您打算将 Swarm 用作生产运行时环境，请使用 Swarm 模式。
> 
> 如果您不打算使用 Swarm 进行部署，请改用 [Docker Compose](/compose/)。
> 如果您正在为 Kubernetes 部署进行开发，请考虑在 Docker Desktop 中使用[集成的 Kubernetes 功能](/desktop/use-desktop/kubernetes)。

当前版本的 Docker 包括用于原生管理 Docker 引擎集群（称为 swarm）的 Swarm 模式。使用 Docker CLI 创建 swarm、将应用程序服务部署到 swarm 并管理 swarm 行为。

Docker Swarm 模式内置在 Docker 引擎中。不要将 Docker Swarm 模式与 [Docker Classic Swarm](https://github.com/docker/classicswarm)（已不再积极开发）混淆。

## 功能亮点

### 与 Docker 引擎集成的集群管理

使用 Docker 引擎 CLI 创建 Docker 引擎的 swarm，您可以在其中部署应用程序服务。您不需要额外的编排软件来创建或管理 swarm。

### 去中心化设计

Docker 引擎不是在部署时处理节点角色之间的差异，而是在运行时处理任何专业化。您可以使用 Docker 引擎部署两种类型的节点：管理节点和工作节点。这意味着您可以从单个磁盘镜像构建整个 swarm。

### 声明式服务模型

Docker 引擎使用声明式方法让您定义应用程序堆栈中各种服务的所需状态。例如，您可以描述由具有消息队列服务和数据库后端的 Web 前端服务组成的应用程序。

### 扩展

对于每个服务，您可以声明要运行的任务数。当您向上或向下扩展时，swarm 管理器通过添加或删除任务来自动适应以维持所需状态。

### 所需状态协调

Swarm 管理器节点持续监控集群状态并协调实际状态和您表达的所需状态之间的任何差异。例如，如果您设置一个服务来运行容器的 10 个副本，并且托管其中两个副本的工作机器崩溃，管理器会创建两个新副本来替换崩溃的副本。Swarm 管理器将新副本分配给正在运行且可用的工作节点。

### 多主机网络

您可以为服务指定覆盖网络。当 swarm 管理器初始化或更新应用程序时，它会自动为覆盖网络上的容器分配地址。

### 服务发现

Swarm 管理器节点为 swarm 中的每个服务分配一个唯一的 DNS 名称并对运行的容器进行负载均衡。您可以通过嵌入在 swarm 中的 DNS 服务器查询在 swarm 中运行的每个容器。

### 负载均衡

您可以将服务的端口公开给外部负载均衡器。在内部，swarm 允许您指定如何在节点之间分配服务容器。

### 默认安全

Swarm 中的每个节点都强制执行 TLS 相互身份验证和加密，以保护其自身与所有其他节点之间的通信。您可以选择使用自签名根证书或来自自定义根 CA 的证书。

### 滚动更新

在推出时，您可以逐步将服务更新应用于节点。Swarm 管理器允许您控制服务部署到不同节点集之间的延迟。如果出现任何问题，您可以回滚到服务的先前版本。

## 下一步？

* 学习 Swarm 模式[关键概念](/engine/swarm/key-concepts)。
* 开始使用 [Swarm 模式教程](/engine/swarm/swarm-tutorial/)。
* 探索 Swarm 模式 CLI 命令
  * [swarm init](/reference/cli/docker/swarm/init)
  * [swarm join](/reference/cli/docker/swarm/join)
  * [service create](/reference/cli/docker/service/create)
  * [service inspect](/reference/cli/docker/service/inspect)
  * [service ls](/reference/cli/docker/service/ls)
  * [service rm](/reference/cli/docker/service/rm)
  * [service scale](/reference/cli/docker/service/scale)
  * [service ps](/reference/cli/docker/service/ps)
  * [service update](/reference/cli/docker/service/update)
