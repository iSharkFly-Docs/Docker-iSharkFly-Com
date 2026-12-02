---
title: Docker 与 nftables
description: Docker 如何与 nftables 配合工作
---

# Docker 与 nftables

> [!WARNING]
>
> Docker 29.0.0 中引入的 nftables 支持是实验性的,配置选项、行为和实现都可能在未来版本中发生变化。覆盖网络的规则尚未从 iptables 迁移。因此,当 Docker 守护进程在 Swarm 模式下运行时,无法启用 nftables。

要使用 nftables 而不是 iptables,请在 Docker Engine 命令行中使用选项 `--firewall-backend=nftables`,或在其配置文件中使用 `"firewall-backend": "nftables"`。您可能还需要修改主机上的 IP 转发配置,并从 iptables `DOCKER-USER` 链迁移规则,请参阅[从 iptables 迁移到 nftables](#migrating-from-iptables-to-nftables)。

对于桥接网络,Docker 在主机的网络命名空间中创建 nftables 规则。对于桥接和其他网络类型,也会在容器的网络命名空间中创建用于 DNS 的 nftables 规则。

可以使用守护进程选项 `iptables` 和 `ip6tables` 禁用 nftables 规则的创建。_这些选项同时适用于 iptables 和 nftables。_ 请参阅[防止 Docker 操作防火墙规则](/engine/network/packet-filtering-firewalls#prevent-docker-from-manipulating-firewall-rules)。然而,对于大多数用户来说不建议这样做,因为这可能会破坏容器网络。

## Docker 的 nftables 表

对于桥接网络,Docker 创建两个表:`ip docker-bridges` 和 `ip6 docker-bridges`。

每个表包含多个[基础链](https://wiki.nftables.org/wiki-nftables/index.php/Configuring_chains#Adding_base_chains),并且为每个桥接网络添加更多链。moby 项目有一些[内部文档](https://github.com/moby/moby/blob/master/integration/network/bridge/nftablesdoc/index.md)描述了其 nftables,以及它们如何依赖于网络和容器配置。然而,这些表及其规则可能会在 Docker Engine 版本之间发生变化。

> [!NOTE]
>
> 不要直接修改 Docker 的表,因为修改可能会丢失,Docker 期望完全拥有其表的所有权。

> [!NOTE]
>
> 由于 iptables 具有一组固定的链,相当于 nftables 基础链,所有规则都包含在这些链中。`DOCKER-USER` 链作为一种方式提供,用于在 `filter` 表的 `FORWARD` 链中插入规则,以在 Docker 的规则之前运行。
> 在 Docker 的 nftables 实现中,没有 `DOCKER-USER` 链。相反,可以在单独的表中添加规则,这些表具有与 Docker 基础链相同类型和钩子点的基础链。如有必要,可以使用[基础链优先级](https://wiki.nftables.org/wiki-nftables/index.php/Configuring_chains#Base_chain_priority)来告诉 nftables 按什么顺序调用链。
> Docker 为其每个基础链使用众所周知的[优先级值](https://wiki.nftables.org/wiki-nftables/index.php/Netfilter_hooks#Priority_within_hook)。

## 从 iptables 迁移到 nftables

如果 Docker 守护进程一直使用 iptables 防火墙后端运行,使用 nftables 后端重新启动它将删除 Docker 的大多数 iptables 链和规则,并创建 nftables 规则。

如果未启用 IP 转发,Docker 在创建需要它的桥接网络时将报告错误。由于默认桥接的存在,如果禁用 IPv4 转发,将在守护进程启动期间报告错误。请参阅 [IP 转发](#ip-forwarding)。

如果您在 `DOCKER-USER` 链中有规则,请参阅[迁移 `DOCKER-USER`](#migrating-docker-user)。

如果 iptables `FORWARD` 策略已被 Docker 使用 iptables 设置为 `DROP`,或作为主机防火墙配置的一部分,您可能需要手动更新它。请参阅 [iptables 中的 FORWARD 策略](#forward-policy-in-iptables)。

### IP 转发

Docker 主机上的 IP 转发使 Docker 功能成为可能,包括端口发布、桥接网络之间的通信,以及从主机外部直接路由到桥接网络中的容器。

使用 iptables 运行时,根据网络和守护进程配置,Docker 可能会在主机上启用 IPv4 和 IPv6 转发。

启用 nftables 防火墙后端后,Docker 不会自己启用 IP 转发。如果需要转发但尚未启用,它将报告错误。要禁用 Docker 对 IP 转发的检查,让它在确定转发被禁用时启动并创建网络,请使用守护进程选项 `--ip-forward=false`,或在其配置文件中使用 `"ip-forward": false`。

> [!WARNING]
>
> 启用 IP 转发时,请确保您有防火墙规则来阻止非 Docker 接口之间的不需要的转发。

> [!NOTE]
>
> 如果您停止 Docker 以迁移到 nftables,Docker 可能已经在您的系统上启用了 IP 转发。重启后,如果没有其他服务重新启用转发,Docker 将无法启动。

如果 Docker 在只有单个网络接口且没有运行其他软件的虚拟机中,可能没有需要阻止的不需要的转发。但是,在具有多个网络接口的物理主机上,除非主机充当路由器,否则应该使用 nftables 规则阻止这些接口之间的转发。

要在主机上启用 IP 转发,请设置以下 sysctl:

- `net.ipv4.ip_forward=1`
- `net.ipv6.conf.all.forwarding=1`

如果您的主机使用 `systemd`,您可能能够使用 `systemd-sysctl`。例如,通过编辑 `/etc/sysctl.d/99-sysctl.conf`。

如果主机正在运行 `firewalld`,您可能能够使用它来阻止不需要的转发。Docker 的桥接位于名为 `docker` 的 firewalld 区域中,它创建了一个名为 `docker-forwarding` 的转发策略,该策略接受从 `ANY` 区域到 `docker` 区域的转发。

例如,要使用 nftables 阻止接口 `eth0` 和 `eth1` 之间的转发,您可以使用:

```console
table inet no-ext-forwarding {
	chain no-ext-forwarding {
		type filter hook forward priority filter; policy accept;
		iifname "eth0" oifname "eth1" drop
		iifname "eth1" oifname "eth0" drop
	}
}
```

### iptables 中的 FORWARD 策略

具有 `FORWARD` 策略 `DROP` 的 iptables 链将丢弃已被 Docker 的 nftables 规则接受的数据包,因为数据包将由 iptables 链以及 Docker 的 nftables 链处理。

包括端口发布在内的一些功能将无法工作,除非删除 `DROP` 策略,或向 iptables `FORWARD` 链添加额外的 iptables 规则以接受与 Docker 相关的流量。

当 Docker 使用 iptables 并在主机上启用 IP 转发时,它会将 iptables `FORWARD` 链的默认策略设置为 `DROP`。因此,如果您停止 Docker 以迁移到 nftables,它可能已经设置了需要删除的 `DROP`。无论如何,它会在重启时被删除。

要继续使用 `DOCKER-USER` 中依赖于链具有策略 `DROP` 的规则,您必须为与 Docker 相关的流量添加明确的 `ACCEPT` 规则。

要检查当前的 iptables `FORWARD` 策略,请使用:

```console
$ iptables -L FORWARD
Chain FORWARD (policy DROP)
target     prot opt source               destination
$ ip6tables -L FORWARD
Chain FORWARD (policy ACCEPT)
target     prot opt source               destination
```

要为 IPv4 和 IPv6 将 iptables 策略设置为 `ACCEPT`:

```console
$ iptables -P FORWARD ACCEPT
$ ip6tables -P FORWARD ACCEPT
```

### 迁移 `DOCKER-USER`

使用防火墙后端"iptables"时,添加到 iptables `DOCKER-USER` 的规则在 filter 表的 `FORWARD` 链中 Docker 的规则之前被处理。

在使用 iptables 运行后使用 nftables 启动守护进程时,Docker 不会删除从 `FORWARD` 链到 `DOCKER-USER` 的跳转。因此,在 `DOCKER-USER` 中创建的规则将继续运行,直到删除跳转或主机重启。

使用 nftables 启动时,守护进程不会添加跳转。因此,除非存在现有的跳转,否则 `DOCKER-USER` 中的规则将被忽略。

#### 迁移 ACCEPT 规则

`DOCKER-USER` 链中的某些规则将继续工作。例如,如果数据包被丢弃,它将在 Docker 的 `filter-FORWARD` 链中的 nftables 规则之前或之后被丢弃。但其他规则,特别是用于覆盖 Docker 的 `DROP` 规则的 `ACCEPT` 规则,将无法工作。

在 nftables 中,"accept"规则不是最终的。它终止其基础链的处理,但被接受的数据包仍将由其他基础链处理,这些链可能会丢弃它。

要覆盖 Docker 的 `drop` 规则,您必须使用防火墙标记。选择一个在您的主机上尚未使用的标记,并使用 Docker Engine 选项 `--bridge-accept-fwmark`。

例如,`--bridge-accept-fwmark=1` 告诉守护进程接受任何 `fwmark` 值为 `1` 的数据包。可选地,您可以提供一个掩码来匹配标记中的特定位,`--bridge-accept-fwmark=0x1/0x3`。

然后,不是在 `DOCKER-USER` 中接受数据包,而是添加您选择的防火墙标记,Docker 就不会丢弃它。

防火墙标记必须在 Docker 的规则运行之前添加。因此,如果在具有类型 `filter` 和钩子 `forward` 的链中添加标记,它必须具有优先级 `filter - 1` 或更低。

> [!NOTE]
>
> 默认情况下,远程主机只能通过发布到 Docker 主机地址之一的端口访问容器。不允许直接向容器自己的 IP 地址发送数据包(即"直接路由"访问)。
>
> 这些数据包被 `docker-bridges` 表的 `raw-PREROUTING` 链中的规则丢弃。因为丢弃是最终的,所以您自己表中的规则无法允许它们。而且,因为该链在 `prerouting` 钩子处运行,在 Docker 的 `filter-FORWARD` 规则之前,使用 `--bridge-accept-fwmark` 添加的防火墙标记对它没有影响。
>
> 任何到达主机防火墙规则时已经寻址到容器的数据包都会以这种方式处理。例如,Kubernetes CNI 插件可能会在数据包到达主机的预路由规则之前将 Service 地址转换为容器地址。Docker 无法区分这种结果和远程主机路由到容器的数据包。这些数据包到达哪个主机接口取决于插件的数据路径——对于覆盖网络,通常是隧道设备。
>
> 要允许直接路由访问容器的*已发布*端口,请使用网络选项 `com.docker.network.bridge.trusted_host_interfaces` 或守护进程选项 `allow-direct-routing`。未发布的端口仍然受到保护。请参阅[桥接网络中容器的直接路由](/engine/network/port-publishing#direct-routing-to-containers-in-bridge-networks)。
> 要允许直接路由访问所有容器端口(无论是否发布),请参阅[网关模式](/engine/network/port-publishing#gateway-modes)。

#### 用 nftables 表替换 `DOCKER-USER`

由于 nftables 没有预定义的链,要替换 `DOCKER-USER` 链,您可以创建自己的表并向其添加链和规则。

`DOCKER-USER` 链具有类型 `filter` 和钩子 `forward`,因此它只能在 filter forward 链中有规则。您的表中的基础链可以具有任何 `type` 或 `hook`。如果您的规则需要在 Docker 的规则之前运行,请为基础链提供一个比 Docker 链更低的 `priority` 编号。或者,更高的优先级以确保它们在 Docker 的规则之后运行。

Docker 的基础链使用在[优先级值](https://wiki.nftables.org/wiki-nftables/index.php/Netfilter_hooks#Priority_within_hook)中定义的优先级值。

#### 示例:限制外部连接到容器

默认情况下,任何远程主机都可以连接到发布到 Docker 主机外部地址的端口。

要仅允许特定的 IP 或网络访问容器,请创建一个具有基础链和丢弃规则的表。例如,以下表会丢弃除 `192.0.2.2` 之外的所有 IP 地址的数据包:

```console
table ip my-table {
	chain my-filter-forward {
		type filter hook forward priority filter; policy accept;
		iifname "ext_if" ip saddr != 192.0.2.2 counter drop
	}
}
```

您需要将 `ext_if` 更改为主机的外部接口名称。

您也可以接受来自源子网的连接。以下表仅接受来自子网 `192.0.2.0/24` 的访问:

```console
table ip my-table {
	chain my-filter-forward {
		type filter hook forward priority filter; policy accept;
		iifname "ext_if" ip saddr != 192.0.2.0/24 counter drop
	}
}
```

如果您在主机上运行其他使用 IP 转发且需要由不同外部主机访问的服务,您将需要更具体的过滤器。例如,要匹配属于 Docker 用户定义桥接网络的桥接设备的默认前缀 `br-`:

```console
table ip my-table {
	chain my-filter-forward {
		type filter hook forward priority filter; policy accept;
		iifname "ext_if" oifname "br-*" ip saddr != 192.0.2.0/24 counter drop
	}
}
```

有关 nftables 配置和高级用法的更多信息,请参阅 [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page)。
