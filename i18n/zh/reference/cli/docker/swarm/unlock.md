---
title: docker swarm unlock
description: 解锁 Swarm
---

# docker swarm unlock

**描述：** 解锁 Swarm

**用法：** `docker swarm unlock`

**编排器：** Swarm

## 描述

使用用户提供的解锁密钥解锁已锁定的管理节点。如果启用了自动锁定设置，则必须使用此命令在管理节点的 Docker 守护进程重启后重新激活管理节点。解锁密钥在启用自动锁定时打印，也可以从 `docker swarm unlock-key` 命令获取。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点的相关信息，请参阅文档中的
> [Swarm 模式部分](/engine/swarm/)。

## 示例

```console
$ docker swarm unlock
Enter unlock key:
```
