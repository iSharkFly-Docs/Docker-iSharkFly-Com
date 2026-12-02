---
title: Docker 与 iptables
description: Docker 如何与 iptables 配合工作
---

# Docker 与 iptables

Docker 在主机的网络命名空间中为桥接网络创建 iptables 规则。对于桥接和其他网络类型,也会在容器的网络命名空间中创建用于 DNS 的 iptables 规则。

可以使用守护进程选项 `iptables` 和 `ip6tables` 禁用 iptables 规则的创建,请参阅[防止 Docker 操作防火墙规则](/engine/network/packet-filtering-firewalls#prevent-docker-from-manipulating-firewall-rules)。然而,对于大多数用户来说不建议这样做,因为这可能会破坏容器网络。

### Docker 和 iptables 链

为了支持桥接和覆盖网络,Docker 在 `filter` 表中创建以下自定义 `iptables` 链:

* `DOCKER-USER`
    * 一个占位符,用于存放用户定义的规则,这些规则将在 `DOCKER-FORWARD` 和 `DOCKER` 链中的规则之前被处理。
* `DOCKER-FORWARD`
    * Docker 网络处理的第一阶段。将与已建立连接无关的数据包传递到其他 Docker 链的规则,以及接受作为已建立连接一部分的数据包的规则。
* `DOCKER`、`DOCKER-BRIDGE`、`DOCKER-INTERNAL`
    * 根据运行中容器的端口转发配置,决定不属于已建立连接的数据包是否应该被接受的规则。
* `DOCKER-CT`
    * 每个桥接的连接跟踪规则。
* `DOCKER-INGRESS`
    * 与 Swarm 网络相关的规则。

在 `FORWARD` 链中,Docker 添加无条件跳转到 `DOCKER-USER`、`DOCKER-FORWARD` 和 `DOCKER-INGRESS` 链的规则。

在 `nat` 表中,Docker 创建 `DOCKER` 链并添加规则来实现伪装和端口映射。

Docker 要求在主机上启用 IP 转发才能使用其默认的桥接网络配置。如果它启用了 IP 转发,它还会将 `filter` 表中 iptables `FORWARD` 链的默认策略设置为 `DROP`。

### 在 Docker 规则之前添加 iptables 策略

在这些自定义链中被接受或拒绝的数据包不会被追加到 `FORWARD` 链的用户定义规则看到。因此,要添加额外的规则来过滤这些数据包,请使用 `DOCKER-USER` 链。

追加到 `FORWARD` 链的规则将在 Docker 的规则之后被处理。

> [!NOTE]
>
> 默认情况下,远程主机只能通过发布到 Docker 主机地址之一的端口访问容器。不允许直接向容器自己的 IP 地址发送数据包(即"直接路由"访问)。
>
> 这些数据包被 `raw` 表的 `PREROUTING` 链中的规则丢弃,该链在 `filter` 表之前处理。因此,它们永远不会到达 `DOCKER-USER` 链,`DOCKER-USER` 中的规则也无法允许它们。
>
> 任何到达主机防火墙规则时已经寻址到容器的数据包都会以这种方式处理。例如,Kubernetes CNI 插件可能会在数据包到达主机的 `PREROUTING` 规则之前将 Service 地址转换为容器地址。Docker 无法区分这种结果和远程主机路由到容器的数据包。这些数据包到达哪个主机接口取决于插件的数据路径——对于覆盖网络,通常是隧道设备。
>
> 要允许直接路由访问容器的*已发布*端口,请使用网络选项 `com.docker.network.bridge.trusted_host_interfaces` 或守护进程选项 `allow-direct-routing`。未发布的端口仍然受到保护。请参阅[桥接网络中容器的直接路由](/engine/network/port-publishing#direct-routing-to-containers-in-bridge-networks)。
> 要允许直接路由访问所有容器端口(无论是否发布),请参阅[网关模式](/engine/network/port-publishing#gateway-modes)。

### 匹配请求的原始 IP 和端口

当数据包到达 `DOCKER-USER` 链时,它们已经通过了目标网络地址转换(DNAT)过滤器。这意味着您使用的 `iptables` 标志只能匹配容器的内部 IP 地址和端口。

如果您想根据网络请求中的原始 IP 和端口来匹配流量,您必须使用 [`conntrack` iptables 扩展](https://ipset.netfilter.org/iptables-extensions.man.html#lbAO)。例如:

```console
$ sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
$ sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctorigdst 198.51.100.2 --ctorigdstport 80 -j ACCEPT
```

> [!IMPORTANT]
>
> 使用 `conntrack` 扩展可能会导致性能下降。

### 允许主机接口之间的转发

如果 Docker 已将 `filter` 表中 `FORWARD` 链的默认策略设置为 `DROP`,可以使用 `DOCKER-USER` 中的规则来允许主机接口之间的转发。例如:

```console
$ iptables -I DOCKER-USER -i src_if -o dst_if -j ACCEPT
```

### 限制外部连接到容器

默认情况下,允许所有外部源 IP 连接到已发布到 Docker 主机地址的端口。

要仅允许特定的 IP 或网络访问容器,请在 `DOCKER-USER` 过滤链的顶部插入一条否定规则。例如,以下规则会丢弃除 `192.0.2.2` 之外的所有 IP 地址的数据包:

```console
$ iptables -I DOCKER-USER -i ext_if ! -s 192.0.2.2 -j DROP
```

您需要将 `ext_if` 更改为与主机实际的外部接口相对应。您也可以允许来自源子网的连接。以下规则仅允许来自子网 `192.0.2.0/24` 的访问:

```console
$ iptables -I DOCKER-USER -i ext_if ! -s 192.0.2.0/24 -j DROP
```

最后,您可以使用 `--src-range` 指定要接受的 IP 地址范围(记住在使用 `--src-range` 或 `--dst-range` 时也要添加 `-m iprange`):

```console
$ iptables -I DOCKER-USER -m iprange -i ext_if ! --src-range 192.0.2.1-192.0.2.3 -j DROP
```

您可以将 `-s` 或 `--src-range` 与 `-d` 或 `--dst-range` 结合使用来控制源和目标。例如,如果 Docker 主机具有地址 `2001:db8:1111::2` 和 `2001:db8:2222::2`,您可以制定特定于 `2001:db8:1111::2` 的规则,并保持 `2001:db8:2222::2` 开放。

您可能需要允许来自允许的外部地址范围之外的服务器的响应。例如,容器可能会向不允许访问容器服务的主机发送 DNS 或 HTTP 请求。以下规则接受属于已被其他规则接受的流的任何传入或传出数据包。它必须放在限制外部地址范围访问的 `DROP` 规则之前。

```console
$ iptables -I DOCKER-USER -m state --state RELATED,ESTABLISHED -j ACCEPT
```

有关 iptables 配置和高级用法的更多信息,请参阅 [Netfilter.org HOWTO](https://www.netfilter.org/documentation/HOWTO/NAT-HOWTO.html)。
