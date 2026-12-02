---
title: docker secret rm
description: 删除一个或多个密钥
---

# docker secret rm

**描述：** 删除一个或多个密钥

**用法：** `docker secret rm SECRET [SECRET...]`

**别名：** `docker secret remove`

**编排器：** Swarm

## 描述

从 Swarm 中删除指定的密钥。

有关使用密钥的详细信息，请参阅[使用 Docker 密钥管理敏感数据](/engine/swarm/secrets)。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的
> [Swarm 模式部分](/engine/swarm/)。

## 示例

此示例删除一个密钥：

```console
$ docker secret rm secret.json
sapth4csdo5b6wz2p5uimh5xg
```

> [!WARNING]
> 与 `docker rm` 不同，此命令在删除密钥之前不会要求确认。
{ .warning }
