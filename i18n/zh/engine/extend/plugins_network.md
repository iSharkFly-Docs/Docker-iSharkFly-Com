---
title: Docker 网络驱动插件
description: 网络驱动插件。
---

# Docker 网络驱动插件

本文档描述了 Docker Engine 中通常可用的 Docker Engine 网络驱动插件。
要查看由 Docker Engine 管理的插件信息，请参阅 [Docker Engine 插件系统](/engine/extend/)。

Docker Engine 网络插件使 Engine 部署能够扩展以支持广泛的网络技术，
例如 VXLAN、IPVLAN、MACVLAN 或完全不同的技术。网络驱动插件通过 LibNetwork 项目支持。
每个插件都实现为 LibNetwork 的"远程驱动程序"，它与 Engine 共享插件基础设施。
实际上，网络驱动插件的激活方式与其他插件相同，并使用相同类型的协议。

## 网络插件和 Swarm 模式

[旧版插件](/engine/extend/legacy_plugins)在 Swarm 模式下不起作用。
但是，使用 [v2 插件系统](/engine/extend/)编写的插件在 Swarm 模式下可以工作，
只要它们安装在每个 Swarm 工作节点上。

## 使用网络驱动插件

安装和运行网络驱动插件的方式取决于特定的插件。
因此，请务必根据从插件开发人员处获得的说明安装插件。

然而，一旦运行，网络驱动插件的使用方式就像内置网络驱动一样:
在面向网络的 Docker 命令中作为驱动程序提及。例如，

```console
$ docker network create --driver weave mynet
```

一些网络驱动插件列在[插件](/engine/extend/legacy_plugins)中

`mynet` 网络现在由 `weave` 拥有，因此引用该网络的后续命令将发送到插件，

```console
$ docker run --network=mynet busybox top
```

## 查找网络插件

网络插件由第三方编写，并由这些第三方发布，
在 [Docker Hub](https://hub.docker.com/search?q=&type=plugin) 或第三方的网站上。

## 编写网络插件

网络插件实现 [Docker 插件 API](/engine/extend/plugin_api) 和网络插件协议

## 网络插件协议

除了插件激活调用外，网络驱动协议作为 libnetwork 的一部分进行了记录:
[https://github.com/moby/moby/blob/master/daemon/libnetwork/docs/remote.md](https://github.com/moby/moby/blob/master/daemon/libnetwork/docs/remote.md)。
