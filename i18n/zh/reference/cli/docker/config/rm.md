---
title: docker config rm
description: 删除一个或多个配置
---

# docker config rm

**描述：** 删除一个或多个配置

**用法：** `docker config rm CONFIG [CONFIG...]`

**别名：** `docker config remove`

**编排器：** Swarm

## 描述

从 Swarm 中删除指定的配置。

有关使用配置的详细信息，请参阅[使用 Docker 配置存储配置数据](/engine/swarm/configs)。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的
> [Swarm 模式章节](/engine/swarm/)。

## 示例

此示例删除一个配置：

```console
$ docker config rm my_config
sapth4csdo5b6wz2p5uimh5xg
```

> [!WARNING]
> 此命令在删除配置之前不会要求确认。
{ .warning }
