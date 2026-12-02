---
title: docker node promote
description: 将 Swarm 中的一个或多个节点提升为管理节点
---

# docker node promote

**描述：** 将 Swarm 中的一个或多个节点提升为管理节点

**用法：** `docker node promote NODE [NODE...]`

**编排器：** Swarm

## 描述

将节点提升为管理节点。此命令只能在管理节点上执行。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的 [Swarm 模式章节](/engine/swarm/)。

## 示例

```console
$ docker node promote <node name>
```
