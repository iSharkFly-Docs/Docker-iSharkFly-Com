---
title: docker service rollback
description: 回滚服务配置的更改
---

# docker service rollback

**描述：** 回滚服务配置的更改

**用法:** `docker service rollback [OPTIONS] SERVICE`

**编排器:** Swarm

## 描述

将指定的服务回滚到 swarm 中的先前版本。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm 管理节点上执行。要了解管理节点和工作节点的相关信息，请参阅文档中的
> [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--detach` |  | API 1.29+ 立即退出而不是等待服务收敛 |
| `-q`, `--quiet` |  | 禁止进度输出 |

## 示例

### 回滚到服务的先前版本

使用 `docker service rollback` 命令回滚到服务的先前版本。执行此命令后，服务将恢复到最近一次 `docker service update` 命令之前的配置。

以下示例创建了一个具有单个副本的服务，将服务更新为使用三个副本，然后将服务回滚到先前版本，恢复为一个副本。

创建具有单个副本的服务：

```console
$ docker service create --name my-service -p 8080:80 nginx:alpine
```

确认服务正在以单个副本运行：

```console
$ docker service ls

ID                  NAME                MODE                REPLICAS            IMAGE               PORTS
xbw728mf6q0d        my-service          replicated          1/1                 nginx:alpine        *:8080->80/tcp
```

更新服务以使用三个副本：

```console
$ docker service update --replicas=3 my-service

$ docker service ls

ID                  NAME                MODE                REPLICAS            IMAGE               PORTS
xbw728mf6q0d        my-service          replicated          3/3                 nginx:alpine        *:8080->80/tcp
```

现在将服务回滚到其先前版本，并确认它再次运行单个副本：

```console
$ docker service rollback my-service

$ docker service ls

ID                  NAME                MODE                REPLICAS            IMAGE               PORTS
xbw728mf6q0d        my-service          replicated          1/1                 nginx:alpine        *:8080->80/tcp
```
