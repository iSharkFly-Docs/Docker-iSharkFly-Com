---
title: 在 Swarm 模式下运行 Docker Engine
description: 在 Swarm 模式下运行 Docker Engine
---

# 在 Swarm 模式下运行 Docker Engine

当您首次安装并开始使用 Docker Engine 时，默认情况下禁用 Swarm 模式。当您启用 Swarm 模式时，您将使用通过 `docker service` 命令管理的服务概念。

有两种方式可以在 Swarm 模式下运行引擎：

* 创建一个新的 swarm，本文涵盖此内容。
* [加入现有的 swarm](/engine/swarm/join-nodes)。

当您在本地机器上以 Swarm 模式运行引擎时，您可以根据您创建的镜像或其他可用镜像创建和测试服务。在您的生产环境中，Swarm 模式提供了一个具有集群管理功能的容错平台，以保持您的服务运行和可用。

这些说明假设您已在一台机器上安装了 Docker Engine，以充当 swarm 中的管理器节点。

如果您还没有，请阅读 [Swarm 模式关键概念](/engine/swarm/key-concepts)并尝试 [Swarm 模式教程](/engine/swarm/swarm-tutorial/)。

## 创建 Swarm

当您运行命令创建 swarm 时，Docker Engine 开始在 Swarm 模式下运行。

运行 [`docker swarm init`](/reference/cli/docker/swarm/init) 在当前节点上创建单节点 swarm。引擎按如下方式设置 swarm：

* 将当前节点切换到 Swarm 模式。
* 创建一个名为 `default` 的 swarm。
* 将当前节点指定为 swarm 的领导管理器节点。
* 使用机器主机名命名节点。
* 将管理器配置为在端口 `2377` 上的活动网络接口上侦听。
* 将当前节点设置为 `Active` 可用性，这意味着它可以从调度器接收任务。
* 为参与 swarm 的引擎启动一个内部分布式数据存储，以维护 swarm 和在其上运行的所有服务的一致视图。
* 默认情况下，为 swarm 生成一个自签名根 CA。
* 默认情况下，为工作节点和管理器节点生成令牌以加入 swarm。
* 创建一个名为 `ingress` 的覆盖网络，用于在 swarm 外部发布服务端口。
* 为您的网络创建一个覆盖默认 IP 地址和子网掩码

`docker swarm init` 的输出提供了在新工作节点加入 swarm 时使用的连接命令：

```console
$ docker swarm init
Swarm initialized: current node (dxn1zf6l61qsb1josjja83ngz) is now a manager.

To add a worker to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-49nj1cmql0jkz5s954yi3oex3nedyz0fb0xx14ie39trti4wxv-8vxv8rssmk743ojnwacrr2e7c \
    192.168.99.100:2377

To add a manager to this swarm, run 'docker swarm join-token manager' and follow the instructions.
```

### 配置默认地址池

默认情况下，Swarm 模式为全局范围（覆盖）网络使用默认地址池 `10.0.0.0/8`。每个没有指定子网的网络都将从此池中按顺序分配一个子网。在某些情况下，可能希望为网络使用不同的默认 IP 地址池。

例如，如果默认的 `10.0.0.0/8` 范围与您网络中已分配的地址空间冲突，那么希望确保网络使用不同的范围，而不需要 swarm 用户使用 `--subnet` 命令指定每个子网。

要配置自定义默认地址池，您必须在 swarm 初始化时使用 `--default-addr-pool` 命令行选项定义池。此命令行选项使用 CIDR 表示法来定义子网掩码。要为 Swarm 创建自定义地址池，您必须至少定义一个默认地址池，以及一个可选的默认地址池子网掩码。例如，对于 `10.0.0.0/27`，使用值 `27`。

Docker 从 `--default-addr-pool` 选项指定的地址范围分配子网地址。例如，命令行选项 `--default-addr-pool 10.10.0.0/16` 表示 Docker 将从该 `/16` 地址范围分配子网。如果未指定 `--default-addr-pool-mask-len` 或明确设置为 24，这将导致 256 个形式为 `10.10.X.0/24` 的 `/24` 网络。

子网范围来自 `--default-addr-pool`（例如 `10.10.0.0/16`）。这里的大小 16 表示可以在该 `default-addr-pool` 范围内创建的网络数量。`--default-addr-pool` 选项可以多次出现，每个选项为 docker 提供额外的地址以用于覆盖子网。

命令的格式为：

```console
$ docker swarm init --default-addr-pool <IP range in CIDR> [--default-addr-pool <IP range in CIDR> --default-addr-pool-mask-length <CIDR value>]
```

用于为 `10.20.0.0` 网络创建具有 /16（B 类）的默认 IP 地址池的命令如下所示：

```console
$ docker swarm init --default-addr-pool 10.20.0.0/16
```

用于为 `10.20.0.0` 和 `10.30.0.0` 网络创建具有 `/16`（B 类）的默认 IP 地址池，并为每个网络创建 `/26` 的子网掩码的命令如下所示：

```console
$ docker swarm init --default-addr-pool 10.20.0.0/16 --default-addr-pool 10.30.0.0/16 --default-addr-pool-mask-length 26
```

在此示例中，`docker network create -d overlay net1` 将导致 `10.20.0.0/26` 作为 `net1` 的分配子网，而 `docker network create -d overlay net2` 将导致 `10.20.0.64/26` 作为 `net2` 的分配子网。这将一直持续到所有子网耗尽。

有关更多信息，请参阅以下页面：
- [Swarm 网络](/engine/swarm/networking)以获取有关默认地址池使用的更多信息
- `docker swarm init` [CLI 参考](/reference/cli/docker/swarm/init)以获取有关 `--default-addr-pool` 标志的更多详细信息。

### 配置广播地址

管理器节点使用广播地址来允许 swarm 中的其他节点访问 Swarmkit API 和覆盖网络。swarm 上的其他节点必须能够访问管理器节点的广播地址。

如果您不指定广播地址，Docker 会检查系统是否有单个 IP 地址。如果是这样，Docker 默认使用 IP 地址和侦听端口 `2377`。如果系统有多个 IP 地址，您必须指定正确的 `--advertise-addr` 以启用管理器间通信和覆盖网络：

```console
$ docker swarm init --advertise-addr <MANAGER-IP>
```

如果其他节点到达第一个管理器节点的地址与管理器看到自己的地址不同，您还必须指定 `--advertise-addr`。例如，在跨越不同区域的云设置中，主机既有用于区域内访问的内部地址，也有用于从该区域外部访问的外部地址。在这种情况下，使用 `--advertise-addr` 指定外部地址，以便节点可以将该信息传播到随后连接到它的其他节点。

有关广播地址的更多详细信息，请参阅 `docker swarm init` [CLI 参考](/reference/cli/docker/swarm/init)。

### 查看加入命令或更新 swarm 加入令牌

节点需要一个秘密令牌才能加入 swarm。工作节点的令牌与管理器节点的令牌不同。节点仅在加入 swarm 的那一刻使用加入令牌。在节点已经加入 swarm 后轮换加入令牌不会影响节点的 swarm 成员资格。令牌轮换确保旧令牌不能被任何尝试加入 swarm 的新节点使用。

要检索包括工作节点加入令牌的加入命令，请运行：

```console
$ docker swarm join-token worker

To add a worker to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-49nj1cmql0jkz5s954yi3oex3nedyz0fb0xx14ie39trti4wxv-8vxv8rssmk743ojnwacrr2e7c \
    192.168.99.100:2377

This node joined a swarm as a worker.
```

要查看管理器节点的加入命令和令牌，请运行：

```console
$ docker swarm join-token manager

To add a manager to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-59egwe8qangbzbqb3ryawxzk3jn97ifahlsrw01yar60pmkr90-bdjfnkcflhooyafetgjod97sz \
    192.168.99.100:2377
```

传递 `--quiet` 标志仅打印令牌：

```console
$ docker swarm join-token --quiet worker

SWMTKN-1-49nj1cmql0jkz5s954yi3oex3nedyz0fb0xx14ie39trti4wxv-8vxv8rssmk743ojnwacrr2e7c
```

小心使用加入令牌，因为它们是加入 swarm 所需的秘密。特别是，将秘密检入版本控制是一种不好的做法，因为它允许任何有权访问应用程序源代码的人向 swarm 添加新节点。管理器令牌尤其敏感，因为它们允许新管理器节点加入并获得对整个 swarm 的控制。

我们建议您在以下情况下轮换加入令牌：

* 如果令牌意外检入到版本控制系统、群组聊天或意外打印到您的日志中。
* 如果您怀疑节点已被泄露。
* 如果您希望保证没有新节点可以加入 swarm。

此外，实施任何秘密的定期轮换计划都是最佳实践，包括 swarm 加入令牌。我们建议您至少每 6 个月轮换一次令牌。

运行 `swarm join-token --rotate` 以使旧令牌失效并生成新令牌。指定您是否要轮换 `worker` 或 `manager` 节点的令牌：

```console
$ docker swarm join-token  --rotate worker

To add a worker to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-2kscvs0zuymrsc9t0ocyy1rdns9dhaodvpl639j2bqx55uptag-ebmn5u927reawo27s3azntd44 \
    192.168.99.100:2377
```

## 了解更多

* [将节点加入 swarm](/engine/swarm/join-nodes)
* `swarm init` [命令行参考](/reference/cli/docker/swarm/init)
* [Swarm 模式教程](/engine/swarm/swarm-tutorial/)
