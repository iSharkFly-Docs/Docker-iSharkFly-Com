---
title: docker stack rm
description: 移除一个或多个堆栈
---

# docker stack rm

**描述：** 移除一个或多个堆栈

**用法：** `docker stack rm [OPTIONS] STACK [STACK...]`

**别名：** `docker stack remove`、`docker stack down`

**编排器：** Swarm

## 描述

从 swarm 中移除堆栈。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的 [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--detach` | `true` | 不等待堆栈移除 |

## 示例

### 移除堆栈

这将移除名为 `myapp` 的堆栈。与堆栈关联的服务、网络和密钥将被移除。

```console
$ docker stack rm myapp

Removing service myapp_redis
Removing service myapp_web
Removing service myapp_lb
Removing network myapp_default
Removing network myapp_frontend
```

### 移除多个堆栈

这将移除所有指定的堆栈，`myapp` 和 `vossibility`。与所有指定堆栈关联的服务、网络和密钥将被移除。

```console
$ docker stack rm myapp vossibility

Removing service myapp_redis
Removing service myapp_web
Removing service myapp_lb
Removing network myapp_default
Removing network myapp_frontend
Removing service vossibility_nsqd
Removing service vossibility_logstash
Removing service vossibility_elasticsearch
Removing service vossibility_kibana
Removing service vossibility_ghollector
Removing service vossibility_lookupd
Removing network vossibility_default
Removing network vossibility_vossibility
```
