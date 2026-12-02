---
title: docker swarm join
description: 以节点和/或管理节点身份加入 swarm
---

# docker swarm join

**描述：** 以节点和/或管理节点身份加入 swarm

**用法：** `docker swarm join [OPTIONS] HOST:PORT`

**编排器：** Swarm

## 描述

将节点加入 swarm。节点根据您使用 `--token` 标志传递的令牌成为管理节点或工作节点。如果您传递管理节点令牌，节点将以管理节点身份加入。如果您传递工作节点令牌，节点将以工作节点身份加入。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--advertise-addr` |  | 广播地址（格式：`<ip\|interface>[:port]`） |
| `--availability` | `active` | 节点的可用性（`active`、`pause`、`drain`） |
| `--data-path-addr` |  | API 1.31+ 用于数据路径流量的地址或接口（格式：`<ip\|interface>`） |
| `--listen-addr` | `0.0.0.0:2377` | 监听地址（格式：`<ip\|interface>[:port]`） |
| `--token` |  | 进入 swarm 的令牌 |

## 示例

### 以管理节点身份将节点加入 swarm

以下示例演示了使用管理节点令牌加入管理节点。

```console
$ docker swarm join --token SWMTKN-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233... 192.168.99.121:2377
This node joined a swarm as a manager.

$ docker node ls
ID                           HOSTNAME  STATUS  AVAILABILITY  MANAGER STATUS
dkp8vy1dq1kxleu9g4u78tlag *  manager2  Ready   Active        Reachable
dvfxp4zseq4s0rih1selh0d20    manager1  Ready   Active        Leader
```

集群应该最多只有 3-7 个管理节点，因为大多数管理节点必须可用才能使集群正常运行。不打算参与此管理仲裁的节点应该以工作节点身份加入。管理节点应该是具有静态 IP 地址的稳定主机。

### 以工作节点身份将节点加入 swarm

以下示例演示了使用工作节点令牌加入工作节点。

```console
$ docker swarm join --token SWMTKN-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233... 192.168.99.121:2377
This node joined a swarm as a worker.

$ docker node ls
ID                           HOSTNAME  STATUS  AVAILABILITY  MANAGER STATUS
7ln70fl22uw2dvjn2ft53m3q5    worker2   Ready   Active
dkp8vy1dq1kxleu9g4u78tlag    worker1   Ready   Active        Reachable
dvfxp4zseq4s0rih1selh0d20 *  manager1  Ready   Active        Leader
```

### `--listen-addr value` {#listen-addr}

如果节点是管理节点，它将在此地址上侦听入站 Swarm 管理节点流量。默认情况下侦听 0.0.0.0:2377。也可以指定网络接口以侦听该接口的地址；例如 `--listen-addr eth0:2377`。

指定端口是可选的。如果值是裸 IP 地址或接口名称，则将使用默认端口 2377。

加入现有 Swarm 时，通常不需要此标志。

### `--advertise-addr value` {#advertise-addr}

此标志指定将向 Swarm 其他成员广播的用于 API 访问的地址。如果未指定，Docker 将检查系统是否有单个 IP 地址，并将该 IP 地址与监听端口一起使用（参见 `--listen-addr`）。如果系统有多个 IP 地址，则必须指定 `--advertise-addr`，以便为管理节点间通信和覆盖网络选择正确的地址。

也可以指定网络接口以广播该接口的地址；例如 `--advertise-addr eth0:2377`。

指定端口是可选的。如果值是裸 IP 地址或接口名称，则将使用默认端口 2377。

加入现有 Swarm 时，通常不需要此标志。如果您通过负载均衡器加入新节点，则应使用此标志确保节点广播其 IP 地址而不是负载均衡器的 IP 地址。

### `--data-path-addr` {#data-path-addr}

此标志指定全局范围网络驱动程序将向其他节点发布的地址，以便访问在此节点上运行的容器。使用此参数可以将容器的数据流量与集群的管理流量分开。如果未指定，Docker 将使用与广播地址相同的 IP 地址或接口。

### `--token string` {#token}

节点加入 Swarm 所需的密钥值

### `--availability` {#availability}

此标志指定节点在加入主节点时的可用性。可能的可用性值为 `active`、`pause` 或 `drain`。

此标志在某些情况下很有用。例如，集群可能希望拥有不作为工作节点的专用管理节点。这可以通过将 `--availability=drain` 传递给 `docker swarm join` 来实现。
