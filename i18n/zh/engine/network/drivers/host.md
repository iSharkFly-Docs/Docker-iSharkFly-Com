---
title: 主机网络驱动
description: 关于在 Docker 主机的网络上暴露容器的所有信息
---

# 主机网络驱动

如果您对容器使用 `host` 网络模式,该容器的网络堆栈不会与 Docker 主机隔离(容器共享主机的网络命名空间),并且容器不会被分配自己的 IP 地址。例如,如果您运行一个绑定到端口 80 的容器并使用 `host` 网络,容器的应用程序将在主机的 IP 地址的端口 80 上可用。

> [!NOTE]
>
> 由于使用 `host` 模式网络时容器没有自己的 IP 地址,[端口映射](/engine/network/port-publishing)不会生效,并且 `-p`、`--publish`、`-P` 和 `--publish-all` 选项会被忽略,并产生警告:
>
> ```console
> WARNING: Published ports are discarded when using host network mode
> ```

主机模式网络对以下用例很有用:

- 优化性能
- 在容器需要处理大量端口范围的情况下

这是因为它不需要网络地址转换(NAT),并且不会为每个端口创建"用户态代理"。

## 平台支持

主机网络驱动在以下平台上受支持:

- Linux 上的 Docker Engine
- Docker Desktop 版本 4.34 及更高版本(需要在设置中启用该功能)

> [!NOTE]
> 对于 Docker Desktop 用户,请参阅下面的 [Docker Desktop 部分](#docker-desktop)以获取设置说明。

您还可以通过将 `--network host` 传递给 `docker service create` 命令,对 swarm 服务使用 `host` 网络。在这种情况下,控制流量(与管理 swarm 和服务相关的流量)仍然通过覆盖网络发送,但各个 swarm 服务容器使用 Docker 守护进程的主机网络和端口发送数据。这会产生一些额外的限制。例如,如果服务容器绑定到端口 80,则在给定的 swarm 节点上只能运行一个服务容器。

## Docker Desktop

Docker Desktop 版本 4.34 及更高版本支持主机网络。要启用此功能:

1. 在 Docker Desktop 中登录您的 Docker 账户。
2. 导航到 **Settings(设置)**。
3. 在 **Resources(资源)** 选项卡下,选择 **Network(网络)**。
4. 勾选 **Enable host networking(启用主机网络)** 选项。
5. 选择 **Apply and restart(应用并重启)**。

此功能可以双向工作。这意味着您可以从主机访问容器中运行的服务器,也可以从启用了主机网络的任何容器访问主机上运行的服务器。TCP 和 UDP 都被支持作为通信协议。

### 示例

以下命令在容器中启动 netcat,监听端口 `8000`:

```console
$ docker run --rm -it --net=host nicolaka/netshoot nc -lkv 0.0.0.0 8000
```

端口 `8000` 将在主机上可用,您可以从另一个终端使用以下命令连接到它:

```console
$ nc localhost 8000
```

您在此处键入的内容将出现在容器运行的终端上。

要从容器访问主机上运行的服务,可以使用以下命令启动启用了主机网络的容器:

```console
$ docker run --rm -it --net=host nicolaka/netshoot
```

如果您想从容器访问主机上的服务(在本例中是在端口 `80` 上运行的 Web 服务器),可以这样做:

```console
$ nc localhost 80
```

### 限制

- 容器内的进程无法绑定到主机的 IP 地址,因为容器无法直接访问主机的接口。
- Docker Desktop 的主机网络功能在第 4 层工作。这意味着与 Linux 上的 Docker 不同,不支持在 TCP 或 UDP 下运行的网络协议。
- 此功能不适用于启用了增强容器隔离的情况,因为将容器与主机隔离并允许它们访问主机网络是相互矛盾的。
- 仅支持 Linux 容器。主机网络不适用于 Windows 容器。

## 使用示例

此示例显示如何启动直接绑定到 Docker 主机端口 80 的 Nginx 容器。从网络角度来看,这提供了与 Nginx 直接在主机上运行相同的隔离级别,但容器在所有其他方面(存储、进程命名空间、用户命名空间)仍然是隔离的。

### 前提条件

- Docker 主机上的端口 80 必须可用。要使 Nginx 监听不同的端口,请参阅 [Nginx 镜像文档](https://hub.docker.com/_/nginx/)。
- 主机网络驱动仅适用于 Linux 主机,并且作为 Docker Desktop 版本 4.34 及更高版本的选择性功能。

### 步骤

1. 将容器创建并启动为分离进程。`--rm` 选项在容器退出时删除容器。`-d` 标志在后台启动它:

   ```console
   $ docker run --rm -d --network host --name my_nginx nginx
   ```

2. 通过浏览 [http://localhost:80/](http://localhost:80/) 访问 Nginx。

3. 检查您的网络堆栈:

   检查所有网络接口并验证没有创建新接口:

   ```console
   $ ip addr show
   ```

   使用 `netstat` 验证哪个进程绑定到端口 80。您需要 `sudo`,因为该进程由 Docker 守护进程用户拥有:

   ```console
   $ sudo netstat -tulpn | grep :80
   ```

4. 停止容器。由于 `--rm` 选项,它会自动删除:

   ```console
   $ docker container stop my_nginx
   ```

## 下一步

- 了解[从容器角度看网络](/engine/network/)
- 了解[桥接网络](/engine/network/drivers/bridge)
- 了解[覆盖网络](/engine/network/drivers/overlay)
- 了解[Macvlan 网络](/engine/network/drivers/macvlan)
