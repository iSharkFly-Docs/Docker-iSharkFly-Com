---
title: docker node demote
description: 将 Swarm 中的一个或多个节点从管理节点降级
---

# docker node demote

**描述：** 将 Swarm 中的一个或多个节点从管理节点降级

**用法：** `docker node demote NODE [NODE...]`

**编排器：** Swarm

## 描述

将现有管理节点降级，使其不再是管理节点。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的 [Swarm 模式章节](/engine/swarm/)。

## 示例

```console
$ docker node demote <node name>
```
