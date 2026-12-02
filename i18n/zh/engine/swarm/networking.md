---
title: 管理 swarm 服务网络
description: 使用 swarm 模式覆盖网络功能
outline:
  - 2
  - 3
---

# 管理 swarm 服务网络

本页面描述了 swarm 服务的网络。

## Swarm 和流量类型

Docker swarm 生成两种不同类型的流量：

- 控制和管理平面流量：这包括 swarm 管理消息，例如加入或离开 swarm 的请求。此流量始终是加密的。

- 应用数据平面流量：这包括容器流量以及来自外部客户端的流量。

## 核心网络概念

以下三个网络概念对 swarm 服务很重要：

- 覆盖网络管理参与 swarm 的 Docker 守护进程之间的通信。你可以创建覆盖网络，方式与为独立容器创建用户定义网络相同。你也可以将服务附加到一个或多个现有的覆盖网络，以启用服务间通信。覆盖网络是使用 `overlay` 网络驱动程序的 Docker 网络。

- ingress 网络是一个特殊的覆盖网络，用于促进服务节点之间的负载均衡。当任何 swarm 节点在已发布端口上接收到请求时，它将该请求交给一个名为 `IPVS` 的模块。`IPVS` 跟踪参与该服务的所有 IP 地址，选择其中一个，并通过 `ingress` 网络将请求路由到它。

  `ingress` 网络在你初始化或加入 swarm 时自动创建。大多数用户不需要自定义其配置，但 Docker 允许你这样做。

- docker_gwbridge 是一个桥接网络，它将覆盖网络（包括 `ingress` 网络）连接到各个 Docker 守护进程的物理网络。默认情况下，服务运行的每个容器都连接到其本地 Docker 守护进程主机的 `docker_gwbridge` 网络。

  `docker_gwbridge` 网络在你初始化或加入 swarm 时自动创建。大多数用户不需要自定义其配置，但 Docker 允许你这样做。

> [!TIP]
>
> 另请参阅[网络概述](/engine/network/)以了解有关 Swarm 网络的更多详细信息。

## 防火墙注意事项

参与 swarm 的 Docker 守护进程需要能够通过以下端口相互通信：

* 端口 `7946` TCP/UDP 用于容器网络发现。
* 端口 `4789` UDP（可配置）用于覆盖网络（包括 ingress）数据路径。

在 Swarm 中设置网络时，应特别小心。请参阅[教程](/engine/swarm/swarm-tutorial/#open-protocols-and-ports-between-the-hosts)以获取概述。

## 覆盖网络

当你初始化 swarm 或将 Docker 主机加入现有 swarm 时，该 Docker 主机上会创建两个新网络：

- 名为 `ingress` 的覆盖网络，处理与 swarm 服务相关的控制和数据流量。当你创建一个 swarm 服务并且不将其连接到用户定义的覆盖网络时，它默认连接到 `ingress` 网络。
- 名为 `docker_gwbridge` 的桥接网络，将各个 Docker 守护进程连接到参与 swarm 的其他守护进程。

### 创建覆盖网络

要创建覆盖网络，在使用 `docker network create` 命令时指定 `overlay` 驱动程序：

```console
$ docker network create \
  --driver overlay \
  my-network
```

上述命令没有指定任何自定义选项，因此 Docker 分配子网并使用默认选项。你可以使用 `docker network inspect` 查看有关网络的信息。

当没有容器连接到覆盖网络时，其配置并不是很令人兴奋：

```console
$ docker network inspect my-network
[
    {
        "Name": "my-network",
        "Id": "fsf1dmx3i9q75an49z36jycxd",
        "Created": "0001-01-01T00:00:00Z",
        "Scope": "swarm",
        "Driver": "overlay",
        "EnableIPv6": false,
        "IPAM": {
            "Driver": "default",
            "Options": null,
            "Config": []
        },
        "Internal": false,
        "Attachable": false,
        "Ingress": false,
        "Containers": null,
        "Options": {
            "com.docker.network.driver.overlay.vxlanid_list": "4097"
        },
        "Labels": null
    }
]
```

在上述输出中，请注意驱动程序是 `overlay`，作用域是 `swarm`，而不是你在其他类型的 Docker 网络中可能看到的 `local`、`host` 或 `global` 作用域。此作用域表示只有参与 swarm 的主机才能访问此网络。

网络的子网和网关在服务第一次连接到网络时动态配置。以下示例显示了上面相同的网络，但有三个 `redis` 服务的容器连接到它。

```console
$ docker network inspect my-network
[
    {
        "Name": "my-network",
        "Id": "fsf1dmx3i9q75an49z36jycxd",
        "Created": "2017-05-31T18:35:58.877628262Z",
        "Scope": "swarm",
        "Driver": "overlay",
        "EnableIPv6": false,
        "IPAM": {
            "Driver": "default",
            "Options": null,
            "Config": [
                {
                    "Subnet": "10.0.0.0/24",
                    "Gateway": "10.0.0.1"
                }
            ]
        },
        "Internal": false,
        "Attachable": false,
        "Ingress": false,
        "Containers": {
            "0e08442918814c2275c31321f877a47569ba3447498db10e25d234e47773756d": {
                "Name": "my-redis.1.ka6oo5cfmxbe6mq8qat2djgyj",
                "EndpointID": "950ce63a3ace13fe7ef40724afbdb297a50642b6d47f83a5ca8636d44039e1dd",
                "MacAddress": "02:42:0a:00:00:03",
                "IPv4Address": "10.0.0.3/24",
                "IPv6Address": ""
            },
            "88d55505c2a02632c1e0e42930bcde7e2fa6e3cce074507908dc4b827016b833": {
                "Name": "my-redis.2.s7vlybipal9xlmjfqnt6qwz5e",
                "EndpointID": "dd822cb68bcd4ae172e29c321ced70b731b9994eee5a4ad1d807d9ae80ecc365",
                "MacAddress": "02:42:0a:00:00:05",
                "IPv4Address": "10.0.0.5/24",
                "IPv6Address": ""
            },
            "9ed165407384f1276e5cfb0e065e7914adbf2658794fd861cfb9b991eddca754": {
                "Name": "my-redis.3.hbz3uk3hi5gb61xhxol27hl7d",
                "EndpointID": "f62c686a34c9f4d70a47b869576c37dffe5200732e1dd6609b488581634cf5d2",
                "MacAddress": "02:42:0a:00:00:04",
                "IPv4Address": "10.0.0.4/24",
                "IPv6Address": ""
            }
        },
        "Options": {
            "com.docker.network.driver.overlay.vxlanid_list": "4097"
        },
        "Labels": {},
        "Peers": [
            {
                "Name": "moby-e57c567e25e2",
                "IP": "192.168.65.2"
            }
        ]
    }
]
```

### 自定义覆盖网络

在某些情况下，你可能不想使用覆盖网络的默认配置。有关可配置选项的完整列表，请运行命令 `docker network create --help`。以下是一些最常更改的选项。

#### 配置子网和网关

默认情况下，网络的子网和网关在第一个服务连接到网络时自动配置。你可以在创建网络时使用 `--subnet` 和 `--gateway` 标志配置这些。以下示例通过配置子网和网关来扩展前一个示例。

```console
$ docker network create \
  --driver overlay \
  --subnet 10.0.9.0/24 \
  --gateway 10.0.9.99 \
  my-network
```

##### 使用自定义默认地址池

要为你的 Swarm 网络自定义子网分配，你可以在 `swarm init` 期间[选择性地配置它们](/engine/swarm/swarm-mode)。

例如，在初始化 Swarm 时使用以下命令：

```console
$ docker swarm init --default-addr-pool 10.20.0.0/16 --default-addr-pool-mask-length 26
```

每当用户创建网络但不使用 `--subnet` 命令行选项时，该网络的子网将从池中的下一个可用子网顺序分配。如果指定的网络已被分配，该网络将不会用于 Swarm。

如果需要不连续的地址空间，可以配置多个池。但是，不支持从特定池分配。网络子网将从 IP 池空间顺序分配，并且当从已删除的网络中释放时，子网将被重用。

默认掩码长度可以配置，并且对所有网络都相同。默认设置为 `/24`。要更改默认子网掩码长度，请使用 `--default-addr-pool-mask-length` 命令行选项。

> [!NOTE]
>
> 默认地址池只能在 `swarm init` 时配置，并且在集群创建后无法更改。

##### 覆盖网络大小限制

Docker 建议使用 `/24` 块创建覆盖网络。`/24` 覆盖网络块将网络限制为 256 个 IP 地址。

此建议解决了 [swarm 模式的限制](https://github.com/moby/moby/issues/30820)。如果你需要超过 256 个 IP 地址，不要增加 IP 块大小。你可以使用带有外部负载均衡器的 `dnsrr` 端点模式，或使用多个较小的覆盖网络。有关不同端点模式的更多信息，请参阅[配置服务发现](#configure-service-discovery)。

#### 使用直接服务器返回

直接服务器返回（DSR）改变东西向覆盖负载均衡，使 IPVS 通过更改目标 MAC 地址来路由数据包。源 IP 和目标虚拟 IP（VIP）保持不变。

创建使用 DSR 的覆盖网络：

```console
$ docker network create \
  --driver overlay \
  --opt dsr \
  dsr-net
```

> [!NOTE]
>
> DSR 仅支持 Linux 节点上服务之间的流量。入口路由网格不使用 DSR。

#### 配置应用数据加密 {#encryption}

与 swarm 相关的管理和控制平面数据始终是加密的。有关加密机制的更多详细信息，请参阅 [Docker swarm 模式覆盖网络安全模型](/engine/network/drivers/overlay)。

swarm 节点之间的应用数据默认不加密。要在给定的覆盖网络上加密此流量，请在 `docker network create` 上使用 `--opt encrypted` 标志。这会在 vxlan 级别启用 IPSEC 加密。此加密会带来不可忽略的性能损失，因此在生产环境中使用之前应测试此选项。

> [!NOTE]
>
> 你必须[自定义自动创建的 ingress](#customize-ingress) 以启用加密。默认情况下，所有 ingress 流量都是未加密的，因为加密是网络级选项。

## 将服务附加到覆盖网络

要将服务附加到现有的覆盖网络，请将 `--network` 标志传递给 `docker service create`，或将 `--network-add` 标志传递给 `docker service update`。

```console
$ docker service create \
  --replicas 3 \
  --name my-web \
  --network my-network \
  nginx
```

连接到覆盖网络的服务容器可以通过它相互通信。

要查看服务连接到哪些网络，使用 `docker service ls` 查找服务的名称，然后使用 `docker service ps <service-name>` 列出网络。或者，要查看哪些服务的容器连接到网络，使用 `docker network inspect <network-name>`。你可以从加入 swarm 并处于 `running` 状态的任何 swarm 节点运行这些命令。

### 配置服务发现

服务发现是 Docker 用来将来自服务外部客户端的请求路由到单个 swarm 节点的机制，而无需客户端知道有多少节点参与服务或它们的 IP 地址或端口。你不需要发布在同一网络上的服务之间使用的端口。例如，如果你有一个 WordPress 服务将其数据存储在 MySQL 服务中，并且它们连接到同一个覆盖网络，则不需要向客户端发布 MySQL 端口，只需要发布 WordPress HTTP 端口。

服务发现可以以两种不同的方式工作：使用嵌入式 DNS 和虚拟 IP（VIP）在第 3 层和第 4 层进行内部基于连接的负载均衡，或使用 DNS 轮询（DNSRR）在第 7 层进行外部和自定义的基于请求的负载均衡。你可以为每个服务配置此选项。

- 默认情况下，当你将服务附加到网络并且该服务发布一个或多个端口时，Docker 为服务分配一个虚拟 IP（VIP），这是客户端访问服务的"前端"。Docker 保留服务中所有工作节点的列表，并在客户端和其中一个节点之间路由请求。来自客户端的每个请求可能会被路由到不同的节点。

- 如果你配置服务使用 DNS 轮询（DNSRR）服务发现，则没有单个虚拟 IP。相反，Docker 为服务设置 DNS 条目，以便对服务名称的 DNS 查询返回 IP 地址列表，客户端直接连接到其中一个。

  当你想要使用自己的负载均衡器（例如 HAProxy）时，DNS 轮询非常有用。要配置服务使用 DNSRR，在创建新服务或更新现有服务时使用标志 `--endpoint-mode dnsrr`。

### 容器发现

对于大多数情况，连接到服务名称。Docker 在支持服务的所有运行任务（"容器"）之间负载均衡请求。要直接解析支持服务的所有单个任务的 IP 地址，请对 `tasks.<service-name>` 执行 DNS 查找。Docker 返回该服务的所有任务 IP 地址列表，每个运行的副本一个。

## 自定义 ingress 网络 {#customize-ingress}

大多数用户不需要配置 `ingress` 网络，但 Docker 允许你这样做。如果自动选择的子网与网络上已存在的子网冲突，或者你需要自定义其他低级网络设置（例如 MTU），或者如果你想要[启用加密](#encryption)，这可能很有用。

自定义 `ingress` 网络涉及删除和重新创建它。这通常在你在 swarm 中创建任何服务之前完成。如果你有现有的发布端口的服务，则需要在删除 `ingress` 网络之前删除这些服务。

在没有 `ingress` 网络的期间，不发布端口的现有服务继续运行但不进行负载均衡。这会影响发布端口的服务，例如发布端口 80 的 WordPress 服务。

1.  使用 `docker network inspect ingress` 检查 `ingress` 网络，并删除其容器连接到它的任何服务。这些是发布端口的服务，例如发布端口 80 的 WordPress 服务。如果所有此类服务都没有停止，则下一步将失败。

2.  删除现有的 `ingress` 网络：

    ```console
    $ docker network rm ingress

    WARNING! Before removing the routing-mesh network, make sure all the nodes
    in your swarm run the same docker engine version. Otherwise, removal may not
    be effective and functionality of newly created ingress networks will be
    impaired.
    Are you sure you want to continue? [y/N]
    ```

3.  使用 `--ingress` 标志创建一个新的覆盖网络，以及你想要设置的自定义选项。此示例将 MTU 设置为 1200，将子网设置为 `10.11.0.0/16`，并将网关设置为 `10.11.0.2`。

    ```console
    $ docker network create \
      --driver overlay \
      --ingress \
      --subnet=10.11.0.0/16 \
      --gateway=10.11.0.2 \
      --opt com.docker.network.driver.mtu=1200 \
      my-ingress
    ```

    > [!NOTE]
    >
    > 你可以将 `ingress` 网络命名为其他名称而不是 `ingress`，但你只能有一个。尝试创建第二个会失败。

4.  重新启动你在第一步中停止的服务。

## 自定义 docker_gwbridge

`docker_gwbridge` 是一个虚拟桥接器，它将覆盖网络（包括 `ingress` 网络）连接到各个 Docker 守护进程的物理网络。Docker 在你初始化 swarm 或将 Docker 主机加入 swarm 时自动创建它，但它不是 Docker 设备。它存在于 Docker 主机的内核中。如果你需要自定义其设置，则必须在将 Docker 主机加入 swarm 之前或在临时从 swarm 中删除主机之后这样做。

你需要在操作系统上安装 `brctl` 应用程序才能删除现有的桥接器。包名称是 `bridge-utils`。

1.  停止 Docker。

2.  使用 `brctl show docker_gwbridge` 命令检查是否存在名为 `docker_gwbridge` 的桥接设备。如果存在，请使用 `brctl delbr docker_gwbridge` 删除它。

3.  启动 Docker。不要加入或初始化 swarm。

4.  使用你的自定义设置创建或重新创建 `docker_gwbridge` 桥接器。此示例使用子网 `10.11.0.0/16`。有关可自定义选项的完整列表，请参阅[桥接驱动程序选项](/reference/cli/docker/network/create#bridge-driver-options)。

    ```console
    $ docker network create \
    --subnet 10.11.0.0/16 \
    --opt com.docker.network.bridge.name=docker_gwbridge \
    --opt com.docker.network.bridge.enable_icc=false \
    --opt com.docker.network.bridge.enable_ip_masquerade=true \
    docker_gwbridge
    ```

5.  初始化或加入 swarm。

## 为控制和数据流量使用单独的接口

默认情况下，所有 swarm 流量都通过同一接口发送，包括用于维护 swarm 本身的控制和管理流量以及与服务容器之间的数据流量。

你可以通过在初始化或加入 swarm 时传递 `--data-path-addr` 标志来分离此流量。如果有多个接口，必须明确指定 `--advertise-addr`，如果未指定 `--data-path-addr`，则它默认为 `--advertise-addr`。有关加入、离开和管理 swarm 的流量通过 `--advertise-addr` 接口发送，服务容器之间的流量通过 `--data-path-addr` 接口发送。这些标志可以采用 IP 地址或网络设备名称，例如 `eth0`。

此示例使用单独的 `--data-path-addr` 初始化 swarm。它假设你的 Docker 主机有两个不同的网络接口：10.0.0.1 应该用于控制和管理流量，192.168.0.1 应该用于与服务相关的流量。

```console
$ docker swarm init --advertise-addr 10.0.0.1 --data-path-addr 192.168.0.1
```

此示例加入由主机 `192.168.99.100:2377` 管理的 swarm，并将 `--advertise-addr` 标志设置为 `eth0`，将 `--data-path-addr` 标志设置为 `eth1`。

```console
$ docker swarm join \
  --token SWMTKN-1-49nj1cmql0jkz5s954yi3oex3nedyz0fb0xx14ie39trti4wxv-8vxv8rssmk743ojnwacrr2d7c \
  --advertise-addr eth0 \
  --data-path-addr eth1 \
  192.168.99.100:2377
```

## 在覆盖网络上发布端口

连接到同一覆盖网络的 Swarm 服务有效地向彼此暴露所有端口。要使端口在服务外部可访问，必须使用 `docker service create` 或 `docker service update` 上的 `-p` 或 `--publish` 标志_发布_该端口。支持旧的冒号分隔语法和较新的逗号分隔值语法。较长的语法是首选的，因为它在某种程度上是自文档化的。

<table>
<thead>
<tr>
<th>标志值</th>
<th>描述</th>
</tr>
</thead>
<tr>
<td>&lt;tt>-p 8080:80&lt;/tt> 或<br />&lt;tt>-p published=8080,target=80&lt;/tt></td>
<td>将服务上的 TCP 端口 80 映射到路由网格上的端口 8080。</td>
</tr>
<tr>
<td>&lt;tt>-p 8080:80/udp&lt;/tt> 或<br />&lt;tt>-p published=8080,target=80,protocol=udp&lt;/tt></td>
<td>将服务上的 UDP 端口 80 映射到路由网格上的端口 8080。</td>
</tr>
<tr>
<td>&lt;tt>-p 8080:80/tcp -p 8080:80/udp&lt;/tt> 或 <br />&lt;tt>-p published=8080,target=80,protocol=tcp -p published=8080,target=80,protocol=udp&lt;/tt></td>
<td>将服务上的 TCP 端口 80 映射到路由网格上的 TCP 端口 8080，并将服务上的 UDP 端口 80 映射到路由网格上的 UDP 端口 8080。</td>
</tr>
</table>

## 了解更多

* [将服务部署到 swarm](/engine/swarm/services)
* [Swarm 管理指南](/engine/swarm/admin_guide)
* [Swarm 模式教程](/engine/swarm/swarm-tutorial/)
* [网络概述](/engine/network/)
* [Docker CLI 参考](/reference/cli/docker/)
