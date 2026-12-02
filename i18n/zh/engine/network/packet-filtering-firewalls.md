---
title: 数据包过滤和防火墙
description: Docker 如何与数据包过滤、iptables 和防火墙配合工作
---

# 数据包过滤和防火墙

在 Linux 上，Docker 创建防火墙规则来实现网络隔离、[端口发布](/engine/network/port-publishing)和过滤。

由于这些规则是 Docker 桥接网络正常运行所必需的，因此您不应修改 Docker 创建的规则。

本页描述了控制 Docker 防火墙规则以实现包括端口发布和 NAT/伪装在内的功能的选项。

> [!NOTE]
> 
> Docker 为桥接网络创建防火墙规则。
> 
> 不会为 `ipvlan`、`macvlan` 或 `host` 网络创建规则。

## 防火墙后端

默认情况下，Docker Engine 使用 iptables 创建其防火墙规则，请参阅 [Docker 与 iptables](/engine/network/firewall-iptables)。它还支持 nftables，请参阅 [Docker 与 nftables](/engine/network/firewall-nftables)。

对于桥接网络，iptables 和 nftables 具有相同的功能。

Docker Engine 选项 `firewall-backend` 可用于选择使用 iptables 还是 nftables。请参阅[守护进程配置](/reference/cli/dockerd)。

## 路由器上的 Docker

在 Linux 上，Docker 需要在主机上启用"IP 转发"。因此，如果在启动时 `sysctl` 设置 `net.ipv4.ip_forward` 和 `net.ipv6.conf.all.forwarding` 尚未启用，它会启用它们。当它这样做时，它还会配置防火墙以丢弃转发的数据包，除非它们被明确接受。

当 Docker 将默认转发策略设置为"丢弃"时，它将阻止您的 Docker 主机充当路由器。这是启用 IP 转发时的推荐设置，除非需要路由器功能。

要阻止 Docker 将转发策略设置为"丢弃"，请在 `/etc/docker/daemon.json` 中包含 `"ip-forward-no-drop": true`，或将选项 `--ip-forward-no-drop` 添加到 `dockerd` 命令行。

> [!NOTE]
>
> 使用实验性的 nftables 后端，Docker 本身不会启用 IP 转发，也不会创建默认的"丢弃"nftables 策略。请参阅[从 iptables 迁移到 nftables](/engine/network/firewall-nftables#migrating-from-iptables-to-nftables)。

## 防止 Docker 操作防火墙规则

在[守护进程配置](/reference/cli/dockerd)中将 `iptables` 或 `ip6tables` 键设置为 `false`，将阻止 Docker 创建其大部分 `iptables` 或 `nftables` 规则。但是，此选项不适合大多数用户，它可能会破坏 Docker Engine 的容器网络。

例如，在 Docker 的防火墙被禁用且没有替换规则的情况下，桥接网络中的容器将无法通过伪装访问互联网主机，但本地网络上的主机可以访问它们的所有端口。

无法完全阻止 Docker 创建防火墙规则，事后创建规则极其复杂，超出了这些说明的范围。

## 与 firewalld 集成

如果您在将 `iptables` 或 `ip6tables` 选项设置为 `true` 的情况下运行 Docker，并且在您的系统上启用了 [firewalld](https://firewalld.org)，除了其通常的 iptables 或 nftables 规则之外，Docker 还会创建一个名为 `docker` 的 `firewalld` 区域，目标为 `ACCEPT`。

Docker 创建的所有桥接网络接口（例如，`docker0`）都被插入到 `docker` 区域中。

Docker 还创建一个名为 `docker-forwarding` 的转发策略，允许从 `ANY` 区域转发到 `docker` 区域。

## Docker 和 ufw

[Uncomplicated Firewall](https://launchpad.net/ufw) (ufw) 是 Ubuntu 附带的前端，它允许您管理防火墙规则。Docker 和 ufw 以使它们彼此不兼容的方式使用防火墙规则。

当您使用 Docker 发布容器的端口时，进出该容器的流量会在通过 ufw 防火墙设置之前被转移。Docker 在 `nat` 表中路由容器流量，这意味着数据包在到达 ufw 使用的 `INPUT` 和 `OUTPUT` 链之前被转移。在应用防火墙规则之前路由数据包，从而有效地忽略您的防火墙配置。
