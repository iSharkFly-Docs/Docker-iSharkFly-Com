---
title: 探索 Docker Desktop 上的网络操作指南
description: 了解如何在 Docker Desktop 中将容器连接到主机、跨容器连接或通过代理和 VPN 连接。
---

# 探索 Docker Desktop 上的网络操作指南

本页面解释了如何配置和使用网络功能、将容器连接到主机服务、在代理或 VPN 后工作以及排除常见问题。

有关 Docker Desktop 如何在容器、VM 和主机之间路由网络流量和文件 I/O 的详细信息,请参阅[网络概述](/desktop/features/networking/#overview)。

## 核心网络操作指南

### 将容器连接到主机上的服务

主机有一个变化的 IP 地址,或者如果您没有网络访问权限则没有 IP 地址。要连接到在主机上运行的服务,请使用特殊的 DNS 名称:

| 名称                      | 描述                                      |
| ------------------------- | ------------------------------------------------ |
| `host.docker.internal`    | 解析为主机的内部 IP 地址 |
| `gateway.docker.internal` | 解析为 Docker VM 的网关 IP      |


#### 示例

在端口 `8000` 上运行一个简单的 HTTP 服务器:

```console
$ python -m http.server 8000
```

然后运行一个容器,安装 `curl`,并尝试使用以下命令连接到主机:

```console
$ docker run --rm -it alpine sh
# apk add curl
# curl http://host.docker.internal:8000
# exit
```

### 从主机连接到容器

要从主机或本地网络访问容器化服务,请使用 `-p` 或 `--publish` 标志发布端口。例如:

```console
$ docker run -d -p 80:80 --name webserver nginx
```

Docker Desktop 使容器中端口 `80` 上运行的任何内容(在本例中为 `nginx`)在 `localhost` 的端口 `80` 上可用。

> [!TIP]
>
> `-p` 的语法是 `HOST_PORT:CLIENT_PORT`。

要发布所有端口,请使用 `-P` 标志。例如,以下命令启动一个容器(在分离模式下),`-P` 标志将容器的所有暴露端口发布到主机上的随机端口。

```console
$ docker run -d -P --name webserver nginx
``` 

或者,您还可以使用[主机网络](/engine/network/drivers/host#docker-desktop)让容器直接访问主机的网络堆栈。

有关与 `docker run` 一起使用的发布选项的更多详细信息,请参阅 [run 命令](/reference/cli/docker/container/run)。

所有入站连接都通过 Docker Desktop 后端进程(`com.docker.backend`(Mac)、`com.docker.backend.exe`(Windows)或 `qemu`(Linux)),该进程处理到 VM 的端口转发。
有关更多详细信息,请参阅[暴露的端口如何工作](/desktop/features/networking/#how-exposed-ports-work)

### 使用 VPN

连接到 VPN 时,Docker Desktop 网络可以正常工作。

为此,Docker Desktop 拦截来自容器的流量并将其注入主机,就好像它源自 Docker 应用程序一样。

有关此流量如何对主机防火墙和端点检测系统显示的详细信息,请参阅[防火墙和端点可见性](/desktop/features/networking/#firewalls-and-endpoint-visibility)。

### 使用代理

Docker Desktop 可以使用系统代理或手动配置。
要配置代理:

1. 导航到 **Settings**(设置)中的 **Resources**(资源)选项卡。
2. 从下拉菜单中选择 **Proxies**(代理)。
3. 打开 **Manual proxy configuration**(手动代理配置)开关。
4. 输入您的 HTTP、HTTPS 或 SOCKS5 代理 URL。

有关代理和代理配置的更多详细信息,请参阅[代理设置文档](/desktop/settings-and-maintenance/settings#proxies)。

## Mac 和 Windows 的网络操作指南

您可以控制 Docker 如何处理容器网络和 DNS 解析,以更好地支持各种环境 - 从仅 IPv4 到双栈和仅 IPv6 系统。这些设置有助于防止由不兼容或配置错误的主机网络引起的超时和连接问题。

您可以在 Docker Desktop 仪表板设置的 **Network**(网络)选项卡上设置以下设置,或者如果您是管理员,可以通过 [`admin-settings.json` 文件](/desktop/enterprise/hardened-desktop/settings-management/configure-json-file#networking)或 [Docker Home](/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console) 使用设置管理。

> [!NOTE]
>
> 这些设置可以使用 CLI 标志或 Compose 文件选项在每个网络的基础上覆盖。

### 默认网络模式

选择 Docker 创建新网络时使用的默认 IP 协议。这使您可以将 Docker 与主机的网络功能或组织要求(例如强制执行仅 IPv6 访问)保持一致。

| 模式                         | 描述                                 |
| ---------------------------- | ------------------------------------------- |
| **Dual IPv4/IPv6 (default)**(双 IPv4/IPv6(默认)) | 同时支持 IPv4 和 IPv6。最灵活。 |
| **IPv4 only**(仅 IPv4)                | 仅使用 IPv4 寻址。                  |
| **IPv6 only**(仅 IPv6)                | 仅使用 IPv6 寻址。                  |

### DNS 解析行为

控制 Docker 如何过滤返回到容器的 DNS 记录,在仅支持 IPv4 或 IPv6 的环境中提高可靠性。此设置对于防止应用程序尝试使用实际上不可用的 IP 系列进行连接特别有用,这可能导致可避免的延迟或失败。

| 选项                         | 描述                                                                 |
| ------------------------------ | --------------------------------------------------------------------------- |
| **Auto (recommended)**(自动(推荐))         | 自动过滤不支持的记录类型。(IPv4 的 A 记录,IPv6 的 AAAA 记录) |
| **Filter IPv4 (A records)**(过滤 IPv4(A 记录))    | 阻止 IPv4 查找。仅在双栈模式下可用。                     |
| **Filter IPv6 (AAAA records)**(过滤 IPv6(AAAA 记录)) | 阻止 IPv6 查找。仅在双栈模式下可用。                     |
| **No filtering**(不过滤)               | 返回 A 和 AAAA 记录。                                            |

> [!IMPORTANT]
>
> 切换默认网络模式会将 DNS 过滤器重置为自动。

## Mac 和 Linux 的网络操作指南

### SSH 代理转发

Mac 和 Linux 版 Docker Desktop 允许您在容器内使用主机的 SSH 代理。为此:

1. 通过将以下参数添加到 `docker run` 命令来绑定挂载 SSH 代理套接字:

   ```console
   $--mount type=bind,src=/run/host-services/ssh-auth.sock,target=/run/host-services/ssh-auth.sock
   ```

2. 在容器中添加 `SSH_AUTH_SOCK` 环境变量:

    ```console
    $ -e SSH_AUTH_SOCK="/run/host-services/ssh-auth.sock"
    ```

要在 Docker Compose 中启用 SSH 代理,请将以下标志添加到您的服务:

 ```yaml
services:
  web:
    image: nginx:alpine
    volumes:
      - type: bind
        source: /run/host-services/ssh-auth.sock
        target: /run/host-services/ssh-auth.sock
    environment:
      - SSH_AUTH_SOCK=/run/host-services/ssh-auth.sock
 ```

## 已知限制

### 更改内部 IP 地址

Docker 使用的内部 IP 地址可以从 **Settings**(设置)更改。更改 IP 后,您需要重置 Kubernetes 集群并离开任何活动的 Swarm。

### 主机上没有 `docker0` 网桥

由于 Docker Desktop 中网络实现的方式,您无法在主机上看到 `docker0` 接口。此接口实际上在虚拟机内。

### 我无法 ping 我的容器

Docker Desktop 无法将流量路由到 Linux 容器。但是,如果您是 Windows 用户,您可以 ping Windows 容器。

### 无法进行每个容器的 IP 寻址

这是因为从主机无法访问 Docker `bridge` 网络。但是,如果您是 Windows 用户,则可以使用 Windows 容器进行每个容器的 IP 寻址。
