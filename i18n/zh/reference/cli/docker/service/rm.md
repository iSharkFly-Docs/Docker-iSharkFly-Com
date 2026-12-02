---
title: docker service rm
description: 删除一个或多个服务
---

# docker service rm

**描述:** 删除一个或多个服务

**用法:** `docker service rm SERVICE [SERVICE...]`

**别名:** `docker service remove`

**编排器:** Swarm

## 描述

从 swarm 中删除指定的服务。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm 管理节点上执行。要了解管理节点和工作节点的相关信息，请参阅文档中的
> [Swarm 模式部分](/engine/swarm/)。

## 示例

删除 `redis` 服务：

```console
$ docker service rm redis

redis

$ docker service ls

ID  NAME  MODE  REPLICAS  IMAGE
```

> [!WARNING]
> 与 `docker rm` 不同，此命令在删除正在运行的服务之前不会要求确认。
