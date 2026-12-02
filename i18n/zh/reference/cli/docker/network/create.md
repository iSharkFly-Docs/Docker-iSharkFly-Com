---
title: docker network create
description: 创建网络
---

# docker network create

**描述：** 创建网络

**用法：** `docker network create [OPTIONS] NETWORK`

## 描述

创建新网络。`DRIVER` 接受 `bridge` 或 `overlay`，这些是内置的网络驱动程序。如果您安装了第三方或自定义网络驱动程序，也可以在这里指定该 `DRIVER`。如果不指定 `--driver` 选项，该命令会自动为您创建一个 `bridge` 网络。当您安装 Docker Engine 时，它会自动创建一个 `bridge` 网络。此网络对应于 Docker Engine 传统上依赖的 `docker0` 网桥。当您使用 `docker run` 启动新容器时，它会自动连接到此桥接网络。您不能移除此默认桥接网络，但可以使用 `network create` 命令创建新的网络。

```console
$ docker network create -d bridge my-bridge-network
```

桥接网络是单个 Docker Engine 安装上的隔离网络。如果您想创建跨越多个运行 Docker Engine 的 Docker 主机的网络，您必须启用 Swarm 模式，并创建 `overlay` 网络。要了解有关 Swarm 模式下覆盖网络的更多信息，请参阅["*使用覆盖网络*"](https://docs.docker.com/network/overlay/)。

启用 Swarm 模式后，您可以创建 Swarm 范围的覆盖网络：

```console
$ docker network create --scope=swarm --attachable -d overlay my-multihost-network
```

默认情况下，Swarm 范围的网络不允许手动启动的容器连接。添加此限制是为了防止有权访问 Swarm 集群中非管理节点的人运行能够访问 Swarm 服务网络堆栈的容器。

上面示例中使用的 `--attachable` 选项禁用了此限制，允许 Swarm 服务和手动启动的容器都连接到覆盖网络。

网络名称必须是唯一的。Docker 守护进程会尝试识别命名冲突，但这不能保证。避免命名冲突是用户的责任。

### 覆盖网络限制

使用默认的基于 VIP 的端点模式创建网络时，您应该使用 `/24` 块（默认值）创建覆盖网络，这将您限制在 256 个 IP 地址。此建议解决了 [Swarm 模式的限制](https://github.com/moby/moby/issues/30820)。如果您需要超过 256 个 IP 地址，请不要增加 IP 块大小。您可以使用带有外部负载均衡器的 `dnsrr` 端点模式，或使用多个较小的覆盖网络。有关不同端点模式的更多信息，请参阅[配置服务发现](/engine/swarm/networking#configure-service-discovery)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--attachable` |  | API 1.25+ 启用手动容器连接 |
| `--aux-address` |  | 网络驱动程序使用的辅助 IPv4 或 IPv6 地址 |
| `--config-from` |  | API 1.30+ 要从中复制配置的网络 |
| `--config-only` |  | API 1.30+ 创建仅配置网络 |
| `-d`, `--driver` | `bridge` | 管理网络的驱动程序 |
| `--gateway` |  | 主子网的 IPv4 或 IPv6 网关 |
| `--ingress` |  | API 1.29+ 创建 Swarm 路由网格网络 |
| `--internal` |  | 限制对网络的外部访问 |
| `--ip-range` |  | 从子范围分配容器 IP |
| `--ipam-driver` |  | IP 地址管理驱动程序 |
| `--ipam-opt` |  | 设置 IPAM 驱动程序特定选项 |
| `--ipv4` | `true` | 启用或禁用 IPv4 地址分配 |
| `--ipv6` |  | 启用或禁用 IPv6 地址分配 |
| `--label` |  | 在网络上设置元数据 |
| `-o`, `--opt` |  | 设置驱动程序特定选项 |
| `--scope` |  | API 1.30+ 控制网络的范围 |
| `--subnet` |  | 表示网络段的 CIDR 格式子网 |

## 示例

### 连接容器

启动容器时，使用 `--network` 标志将其连接到网络。此示例将 `busybox` 容器添加到 `mynet` 网络：

```console
$ docker run -itd --network=mynet busybox
```

如果您想在容器已经运行后将其添加到网络，请使用 `docker network connect` 子命令。

您可以将多个容器连接到同一网络。连接后，容器只能使用另一个容器的 IP 地址或名称进行通信。对于支持多主机连接的 `overlay` 网络或自定义插件，从不同守护进程启动但连接到同一多主机网络的容器也可以通过这种方式进行通信。

您可以使用 `docker network disconnect` 命令将容器从网络断开。

### 指定高级选项

创建网络时，Docker Engine 默认为网络创建一个非重叠的子网。此子网不是现有网络的细分。它纯粹用于 IP 寻址目的。您可以使用 `--subnet` 选项直接覆盖此默认值并指定子网值。在 `bridge` 网络上，您只能创建单个子网：

```console
$ docker network create --driver=bridge --subnet=192.168.0.0/16 br0
```

此外，您还可以指定 `--gateway`、`--ip-range` 和 `--aux-address` 选项。

```console
$ docker network create \
  --driver=bridge \
  --subnet=172.28.0.0/16 \
  --ip-range=172.28.5.0/24 \
  --gateway=172.28.5.254 \
  br0
```

如果省略 `--gateway` 标志，Docker Engine 会从首选池中为您选择一个。对于支持它的 `overlay` 网络和网络驱动程序插件，您可以创建多个子网。此示例使用两个 `/25` 子网掩码来遵循当前不要在单个覆盖网络中拥有超过 256 个 IP 的指导。每个子网有 126 个可用地址。

```console
$ docker network create -d overlay \
  --subnet=192.168.10.0/25 \
  --subnet=192.168.20.0/25 \
  --gateway=192.168.10.100 \
  --gateway=192.168.20.100 \
  --aux-address="my-router=192.168.10.5" --aux-address="my-switch=192.168.10.6" \
  --aux-address="my-printer=192.168.20.5" --aux-address="my-nas=192.168.20.6" \
  my-multihost-network
```

确保您的子网不重叠。如果重叠，网络创建将失败，Docker Engine 将返回错误。

### 桥接驱动程序选项

创建自定义 `bridge` 网络时，可以传递以下附加选项。其中一些选项具有等效的标志，可用于 dockerd 命令行或 `daemon.json` 中配置默认桥接 `docker0`：

| 网络创建选项 | `docker0` 的守护进程选项 | 描述 |
|--------------------------------------------------|-----------------------------|-------------------------------------------------------|
| `com.docker.network.bridge.name` | - | 创建 Linux 桥接时使用的桥接名称 |
| `com.docker.network.bridge.enable_ip_masquerade` | `--ip-masq` | 启用 IP 伪装 |
| `com.docker.network.bridge.enable_icc` | `--icc` | 启用或禁用容器间连接 |
| `com.docker.network.bridge.host_binding_ipv4` | `--ip` | 绑定容器端口时的默认 IP |
| `com.docker.network.driver.mtu` | `--mtu` | 设置容器网络 MTU |
| `com.docker.network.container_iface_prefix` | - | 为容器接口设置自定义前缀 |

以下参数可以传递给任何网络驱动程序的 `docker network create`，同样与用于 `docker0` 桥接的 Docker 守护进程标志近似等效：

| 网络创建选项 | `docker0` 的守护进程选项 | 描述 |
|-----------------------|-----------------------------------|--------------------------------------------|
| `--gateway` | - | 主子网的 IPv4 或 IPv6 网关 |
| `--ip-range` | `--fixed-cidr`, `--fixed-cidr-v6` | 从范围分配 IP 地址 |
| `--internal` | - | 限制对网络的外部访问 |
| `--ipv4` | - | 启用或禁用 IPv4 地址分配 |
| `--ipv6` | `--ipv6` | 启用或禁用 IPv6 地址分配 |
| `--subnet` | `--bip`, `--bip6` | 网络的子网 |

例如，让我们使用 `-o` 或 `--opt` 选项在发布端口时指定 IP 地址绑定：

```console
$ docker network create \
    -o "com.docker.network.bridge.host_binding_ipv4"="172.19.0.1" \
    simple-network
```

### 网络内部模式 (--internal) {#internal}

内部网络上的容器可以相互通信，但不能与任何其他网络通信，因为没有配置默认路由，并且设置了防火墙规则来丢弃所有进出其他网络的流量。可以与网关 IP 地址（以及适当配置的主机服务）通信，主机也可以直接与任何容器 IP 通信。

默认情况下，当您将容器连接到 `overlay` 网络时，Docker 还会将桥接网络连接到它以提供外部连接。如果您想创建外部隔离的 `overlay` 网络，可以指定 `--internal` 选项。

### 网络入口模式 (--ingress) {#ingress}

您可以创建将用于在 Swarm 集群中提供路由网格的网络。通过在创建网络时指定 `--ingress` 来实现。一次只能创建一个入口网络。只有在没有服务依赖该网络时才能移除该网络。创建覆盖网络时可用的任何选项在创建入口网络时也可用，除了 `--attachable` 选项。

```console
$ docker network create -d overlay \
  --subnet=10.11.0.0/16 \
  --ingress \
  --opt com.docker.network.driver.mtu=9216 \
  --opt encrypted=true \
  my-ingress-network
```

### 在预定义网络上运行服务

您可以在预定义的 Docker 网络 `bridge` 和 `host` 上创建服务。

```console
$ docker service create --name my-service \
  --network host \
  --replicas 2 \
  busybox top
```

### 使用本地范围驱动程序的 Swarm 网络

您可以使用本地范围网络驱动程序创建 Swarm 网络。通过在创建网络时将网络范围提升为 `swarm` 来实现。然后，您可以在创建服务时使用此网络。

```console
$ docker network create -d bridge \
  --scope swarm \
  --attachable \
  swarm-network
```

对于提供跨主机连接的网络驱动程序（例如 macvlan），如果需要节点特定的配置才能在每个主机上建立网络，您将通过仅配置网络提供该配置。当您创建 Swarm 范围的网络时，您将指定包含配置的网络名称。

```console
node1$ docker network create --config-only --subnet 192.168.100.0/24 --gateway 192.168.100.115 mv-config
node2$ docker network create --config-only --subnet 192.168.200.0/24 --gateway 192.168.200.202 mv-config
node1$ docker network create -d macvlan --scope swarm --config-from mv-config --attachable swarm-network
```
