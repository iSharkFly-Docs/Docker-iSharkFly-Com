---
title: docker service
description: 管理 Swarm 服务
---

# docker service

**描述:** 管理 Swarm 服务

**用法:** `docker service`

**编排器:** Swarm

## 描述

管理 Swarm 服务。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm 管理节点上执行。要了解管理节点和工作节点的相关信息，请参阅文档中的
> [Swarm 模式部分](/engine/swarm/)。

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker service create`](/reference/cli/docker/service/create) | 创建新服务 |
| [`docker service inspect`](/reference/cli/docker/service/inspect) | 显示一个或多个服务的详细信息 |
| [`docker service logs`](/reference/cli/docker/service/logs) | 获取服务或任务的日志 |
| [`docker service ls`](/reference/cli/docker/service/ls) | 列出服务 |
| [`docker service ps`](/reference/cli/docker/service/ps) | 列出一个或多个服务的任务 |
| [`docker service rm`](/reference/cli/docker/service/rm) | 删除一个或多个服务 |
| [`docker service rollback`](/reference/cli/docker/service/rollback) | 回滚服务配置的更改 |
| [`docker service scale`](/reference/cli/docker/service/scale) | 缩放一个或多个副本服务 |
| [`docker service update`](/reference/cli/docker/service/update) | 更新服务 |
