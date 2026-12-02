---
title: 节点的工作原理
description: Swarm 节点的工作原理
---

# 节点的工作原理

Swarm 模式允许您创建一个由一个或多个 Docker Engine 组成的集群，称为 swarm。一个 swarm 由一个或多个节点组成：运行 Docker Engine 的物理或虚拟机。

有两种类型的节点：[管理节点](#manager-nodes)和[工作节点](#worker-nodes)。

![Swarm 模式集群](/assets/engine/swarm/images/swarm-diagram.webp)

如果您还没有阅读，请先通读 [Swarm 模式概述](/engine/swarm/)和[关键概念](/engine/swarm/key-concepts)。

## 管理节点

管理节点处理集群管理任务：

* 维护集群状态
* 调度服务
* 提供 Swarm 模式 [HTTP API 端点](/reference/api/engine/)

通过使用 [Raft](https://raft.github.io/raft.pdf) 实现，管理节点维护整个 swarm 及其上运行的所有服务的一致内部状态。对于测试目的，可以使用单个管理节点运行 swarm。如果单管理节点 swarm 中的管理节点发生故障，您的服务将继续运行，但您需要创建一个新集群来恢复。

为了利用 Swarm 模式的容错功能，我们建议您根据组织的高可用性要求实施奇数个节点。当您有多个管理节点时，可以在无停机时间的情况下从管理节点故障中恢复。

* 一个三管理节点的 swarm 最多可容忍一个管理节点的损失。
* 一个五管理节点的 swarm 最多可同时容忍两个管理节点的损失。
* 集群中有奇数 `N` 个管理节点，最多可容忍 `(N-1)/2` 个管理节点的损失。
Docker 建议 swarm 最多使用七个管理节点。

    > [!IMPORTANT]
    >
    > 添加更多管理节点并不意味着增加可扩展性或提高性能。通常情况下，恰恰相反。

## 工作节点

工作节点也是 Docker Engine 的实例，其唯一目的是执行容器。工作节点不参与 Raft 分布式状态，不做调度决策，也不提供 swarm 模式 HTTP API。

您可以创建一个只有一个管理节点的 swarm，但是不能在没有至少一个管理节点的情况下拥有工作节点。默认情况下，所有管理节点也是工作节点。在单管理节点集群中，您可以运行类似 `docker service create` 的命令，调度器会将所有任务放置在本地引擎上。

为了防止调度器在多节点 swarm 中的管理节点上放置任务，请将管理节点的可用性设置为 `Drain`。调度器会优雅地停止处于 `Drain` 模式的节点上的任务，并将任务调度到 `Active` 节点上。调度器不会将新任务分配给具有 `Drain` 可用性的节点。

请参阅 [`docker node update`](/reference/cli/docker/node/update) 命令行参考以了解如何更改节点可用性。

## 更改角色

您可以通过运行 `docker node promote` 将工作节点提升为管理节点。例如，当您使管理节点离线进行维护时，您可能希望提升工作节点。请参阅 [node promote](/reference/cli/docker/node/promote)。

您还可以将管理节点降级为工作节点。请参阅 [node demote](/reference/cli/docker/node/demote)。


## 了解更多

* 阅读 Swarm 模式[服务](/engine/swarm/how-swarm-mode-works/services)的工作原理。
* 了解 [PKI](/engine/swarm/how-swarm-mode-works/pki) 在 Swarm 模式中的工作原理。
