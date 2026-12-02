---
title: docker service scale
description: 缩放一个或多个副本服务
---

# docker service scale

**描述：** 缩放一个或多个副本服务

**用法:** `docker service scale SERVICE=REPLICAS [SERVICE=REPLICAS...]`

**编排器:** Swarm

## 描述

scale 命令使您能够将一个或多个副本服务向上或向下缩放到所需的副本数量。此命令不能应用于全局模式的服务。该命令将立即返回，但服务的实际缩放可能需要一些时间。要在保持服务在 swarm 中活动的同时停止服务的所有副本，可以将规模设置为 0。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm 管理节点上执行。要了解管理节点和工作节点的相关信息，请参阅文档中的
> [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--detach` |  | API 1.29+ 立即退出而不是等待服务收敛 |

## 示例

### 缩放单个服务

以下命令将 "frontend" 服务缩放到 50 个任务。

```console
$ docker service scale frontend=50

frontend scaled to 50
```

以下命令尝试将全局服务缩放到 10 个任务并返回错误。

```console
$ docker service create --mode global --name backend backend:latest

b4g08uwuairexjub6ome6usqh

$ docker service scale backend=10

backend: scale can only be used with replicated or replicated-job mode
```

随后立即运行 `docker service ls`，查看实际的副本数量。

```console
$ docker service ls --filter name=frontend

ID            NAME      MODE        REPLICAS  IMAGE
3pr5mlvu3fh9  frontend  replicated  15/50     nginx:alpine
```

您还可以使用 [`docker service update`](/reference/cli/docker/service/update) 命令缩放服务。以下命令等效：

```console
$ docker service scale frontend=50
$ docker service update --replicas=50 frontend
```

### 缩放多个服务

`docker service scale` 命令允许您一次为多个服务设置所需的任务数量。以下示例同时缩放 backend 和 frontend 服务：

```console
$ docker service scale backend=3 frontend=5

backend scaled to 3
frontend scaled to 5

$ docker service ls

ID            NAME      MODE        REPLICAS  IMAGE
3pr5mlvu3fh9  frontend  replicated  5/5       nginx:alpine
74nzcxxjv6fq  backend   replicated  3/3       redis:7.4.1
```
