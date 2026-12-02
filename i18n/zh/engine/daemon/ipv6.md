---
title: 使用 IPv6 网络
description: 如何在 Docker 守护进程中启用 IPv6 支持
---

# 使用 IPv6 网络

IPv6 仅在运行于 Linux 主机上的 Docker 守护进程上受支持。

## 创建 IPv6 网络

- 使用 `docker network create`：

  ```console
  $ docker network create --ipv6 ip6net
  ```

- 使用 `docker network create`，指定 IPv6 子网：

  ```console
  $ docker network create --ipv6 --subnet 2001:db8::/64 ip6net
  ```

- 使用 Docker Compose 文件：

  ```yaml
   networks:
     ip6net:
       enable_ipv6: true
       ipam:
         config:
           - subnet: 2001:db8::/64
  ```

> [!NOTE]
>
> 这些示例中的地址 `2001:db8::/64` 是[保留用于文档的][wikipedia-ipv6-reserved]。
> 请用有效的 IPv6 网络替换它，例如来自 `fd00::/8` 的[唯一本地地址 (ULA)][wikipedia-ipv6-ula] 子网。

现在你可以运行连接到 `ip6net` 网络的容器。

```console
$ docker run --rm --network ip6net -p 80:80 traefik/whoami
```

这会在 IPv6 和 IPv4 上发布端口 80。
你可以通过运行 curl 来验证 IPv6 连接，连接到 IPv6 环回地址的端口 80：

```console
$ curl http://[::1]:80
Hostname: ea1cfde18196
IP: 127.0.0.1
IP: ::1
IP: 172.17.0.2
IP: 2001:db8::2
IP: fe80::42:acff:fe11:2
RemoteAddr: [2001:db8::1]:37574
GET / HTTP/1.1
Host: [::1]
User-Agent: curl/8.1.2
Accept: */*
```

## 为默认桥接网络使用 IPv6

以下步骤向你展示如何在默认桥接网络上使用 IPv6。

1. 编辑位于 `/etc/docker/daemon.json` 的 Docker 守护进程配置文件。
   配置以下参数：

   ```json
   {
     "ipv6": true,
     "fixed-cidr-v6": "2001:db8:1::/64"
   }
   ```

   > [!NOTE]
   >
   > 此示例中的地址 `2001:db8:1::/64` 是[保留用于文档的][wikipedia-ipv6-reserved]。
   > 请用有效的 IPv6 网络替换它，例如来自 `fd00::/8` 的[唯一本地地址 (ULA)][wikipedia-ipv6-ula] 子网。

   - `ipv6` 在默认网络上启用 IPv6 网络。
   - `fixed-cidr-v6` 为默认桥接网络分配一个子网，启用动态 IPv6 地址分配。
   - `ip6tables` 启用额外的 IPv6 数据包过滤规则，提供网络隔离和端口映射。
     它默认启用，但可以禁用。

2. 保存配置文件。
3. 重启 Docker 守护进程以使更改生效。

   ```console
   $ sudo systemctl restart docker
   ```

现在你可以在默认桥接网络上运行容器。

```console
$ docker run --rm -p 80:80 traefik/whoami
```

这会在 IPv6 和 IPv4 上发布端口 80。
你可以通过向 IPv6 环回地址的端口 80 发出请求来验证 IPv6 连接：

```console
$ curl http://[::1]:80
Hostname: ea1cfde18196
IP: 127.0.0.1
IP: ::1
IP: 172.17.0.2
IP: 2001:db8:1::242:ac12:2
IP: fe80::42:acff:fe12:2
RemoteAddr: [2001:db8:1::1]:35558
GET / HTTP/1.1
Host: [::1]
User-Agent: curl/8.1.2
Accept: */*
```

## 动态 IPv6 子网分配

如果你没有使用 `docker network create --subnet=<your-subnet>` 为用户定义的网络显式配置子网，
这些网络将使用守护进程的默认地址池作为后备。
这也适用于从 Docker Compose 文件创建的网络，其中 `enable_ipv6` 设置为 `true`。

如果 Docker Engine 的 `default-address-pools` 中没有包含 IPv6 池，并且没有给出 `--subnet` 选项，
当启用 IPv6 时将使用[唯一本地地址 (ULA)][wikipedia-ipv6-ula]。这些 `/64` 子网包含一个基于
Docker Engine 随机生成的 ID 的 40 位全局 ID，以提供高概率的唯一性。

内置的默认地址池配置显示在[子网分配](/engine/network/#subnet-allocation)中。
它不包括任何 IPv6 池。

要为动态地址分配使用不同的 IPv6 子网池，你必须手动配置守护进程的地址池以包括：

- 默认的 IPv4 地址池
- 一个或多个你自己的 IPv6 池

以下示例显示了包含 IPv4 和 IPv6 池的有效配置，两个池都提供 256 个子网。
前缀长度为 `/24` 的 IPv4 子网将从 `/16` 池中分配。
前缀长度为 `/64` 的 IPv6 子网将从 `/56` 池中分配。

```json
{
  "default-address-pools": [
    { "base": "172.17.0.0/16", "size": 24 },
    { "base": "2001:db8::/56", "size": 64 }
  ]
}
```

> [!NOTE]
>
> 此示例中的地址 `2001:db8::` 是[保留用于文档的][wikipedia-ipv6-reserved]。
> 请用有效的 IPv6 网络替换它。
>
> 默认的 IPv4 池来自私有地址范围，类似于默认的 IPv6 [ULA][wikipedia-ipv6-ula] 网络。

有关 `default-address-pools` 的更多信息，请参见[子网分配](/engine/network/#subnet-allocation)。

[wikipedia-ipv6-reserved]: https://en.wikipedia.org/wiki/Reserved_IP_addresses#IPv6
[wikipedia-ipv6-ula]: https://en.wikipedia.org/wiki/Unique_local_address

## Docker in Docker

在使用 `xtables`（传统 `iptables`）而不是 `nftables` 的主机上，
在创建 IPv6 Docker 网络之前必须加载内核模块 `ip6_tables`，
它通常在 Docker 启动时自动加载。

但是，如果你运行的 Docker in Docker 不是基于最近版本的[官方 `docker` 镜像](https://hub.docker.com/_/docker)，
你可能需要在主机上运行 `modprobe ip6_tables`。或者，使用守护进程选项 `--ip6tables=false` 
为容器化的 Docker Engine 禁用 `ip6tables`。

## 后续步骤

- [网络概述](/engine/network/)
