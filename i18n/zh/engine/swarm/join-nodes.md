---
title: 向 swarm 添加节点
description: 向 swarm 添加工作节点和管理节点
---

# 向 swarm 添加节点

当您首次创建 swarm 时，会将单个 Docker 引擎置于 Swarm 模式。要充分利用 Swarm 模式，您可以向 swarm 添加节点：

* 添加工作节点会增加容量。当您将服务部署到 swarm 时，引擎会在可用节点上调度任务，无论它们是工作节点还是管理节点。当您向 swarm 添加工作节点时，您可以扩展 swarm 的规模以处理任务，而不会影响管理节点的 raft 共识。
* 管理节点增加容错能力。管理节点为 swarm 执行编排和集群管理功能。在管理节点中，单个领导者节点执行编排任务。如果领导者节点出现故障，剩余的管理节点会选举新的领导者并恢复 swarm 状态的编排和维护。默认情况下，管理节点也运行任务。

Docker 引擎根据您提供给 `docker swarm join` 命令的 **join-token** 加入 swarm。节点仅在加入时使用令牌。如果您随后轮换令牌，它不会影响现有的 swarm 节点。请参阅[在 Swarm 模式下运行 Docker 引擎](/engine/swarm/swarm-mode#view-the-join-command-or-update-a-swarm-join-token)。

## 作为工作节点加入

要检索包含工作节点的加入令牌的加入命令，请在管理节点上运行以下命令：

```console
$ docker swarm join-token worker

To add a worker to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-49nj1cmql0jkz5s954yi3oex3nedyz0fb0xx14ie39trti4wxv-8vxv8rssmk743ojnwacrr2e7c \
    192.168.99.100:2377
```

在工作节点上运行输出中的命令以加入 swarm：

```console
$ docker swarm join \
  --token SWMTKN-1-49nj1cmql0jkz5s954yi3oex3nedyz0fb0xx14ie39trti4wxv-8vxv8rssmk743ojnwacrr2e7c \
  192.168.99.100:2377

This node joined a swarm as a worker.
```

`docker swarm join` 命令执行以下操作：

* 将当前节点上的 Docker 引擎切换到 Swarm 模式。
* 从管理节点请求 TLS 证书。
* 使用机器主机名命名节点。
* 根据 swarm 令牌，在管理节点侦听地址将当前节点加入 swarm。
* 将当前节点设置为 `Active` 可用性，这意味着它可以从调度器接收任务。
* 将 `ingress` 覆盖网络扩展到当前节点。

## 作为管理节点加入

当您运行 `docker swarm join` 并传递管理节点令牌时，Docker 引擎会像对工作节点一样切换到 Swarm 模式。管理节点也参与 raft 共识。新节点应该是 `Reachable`，但现有的管理节点仍然是 swarm `Leader`。

Docker 建议每个集群有三个或五个管理节点以实现高可用性。因为 Swarm 模式管理节点使用 Raft 共享数据，所以必须有奇数个管理节点。只要超过一半的管理节点的法定人数可用，swarm 就可以继续运行。

有关 swarm 管理节点和管理 swarm 的更多详细信息，请参阅[管理和维护 Docker 引擎集群](/engine/swarm/admin_guide)。

要检索包含管理节点的加入令牌的加入命令，请在管理节点上运行以下命令：

```console
$ docker swarm join-token manager

To add a manager to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-61ztec5kyafptydic6jfc1i33t37flcl4nuipzcusor96k7kby-5vy9t8u35tuqm7vh67lrz9xp6 \
    192.168.99.100:2377
```

在新的管理节点上运行输出中的命令以将其加入 swarm：

```console
$ docker swarm join \
  --token SWMTKN-1-61ztec5kyafptydic6jfc1i33t37flcl4nuipzcusor96k7kby-5vy9t8u35tuqm7vh67lrz9xp6 \
  192.168.99.100:2377

This node joined a swarm as a manager.
```

## 了解更多

* `swarm join` [命令行参考](/reference/cli/docker/swarm/join)
* [Swarm 模式教程](/engine/swarm/swarm-tutorial/)
