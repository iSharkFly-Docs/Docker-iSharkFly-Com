---
title: 网络驱动
description: 了解 Docker 网络驱动的基础知识
---

# 网络驱动

Docker 的网络子系统是可插拔的,使用驱动程序。默认情况下存在几个驱动程序,并提供核心网络功能:

- `bridge`:默认的网络驱动。如果您不指定驱动程序,则这是您正在创建的网络类型。桥接网络通常用于当您的应用程序在需要与同一主机上的其他容器通信的容器中运行时。
  参见 [桥接网络驱动](/engine/network/drivers/bridge)。

- `host`:移除容器与 Docker 主机之间的网络隔离,并直接使用主机的网络。
  参见 [主机网络驱动](/engine/network/drivers/host)。

- `overlay`:覆盖网络将多个 Docker 守护进程连接在一起,并使 Swarm 服务和容器能够跨节点通信。这种策略消除了进行操作系统级别路由的需要。
  参见 [覆盖网络驱动](/engine/network/drivers/overlay)。

- `ipvlan`:IPvlan 网络使用户完全控制 IPv4 和 IPv6 地址。VLAN 驱动建立在此基础之上,为操作员提供对第 2 层 VLAN 标记的完全控制,甚至为对底层网络集成感兴趣的用户提供 IPvlan L3 路由。
  参见 [IPvlan 网络驱动](/engine/network/drivers/ipvlan)。

- `macvlan`:Macvlan 网络允许您为容器分配 MAC 地址,使其在您的网络上显示为物理设备。Docker 守护进程通过容器的 MAC 地址将流量路由到容器。在处理期望直接连接到物理网络而不是通过 Docker 主机的网络堆栈路由的旧应用程序时,使用 `macvlan` 驱动有时是最佳选择。
  参见 [Macvlan 网络驱动](/engine/network/drivers/macvlan)。

- `none`:完全隔离容器与主机和其他容器。`none` 不适用于 Swarm 服务。
  参见 [None 网络驱动](/engine/network/drivers/none)。

- [网络插件](/engine/extend/plugins_network):您可以在 Docker 中安装和使用第三方网络插件。

### 网络驱动总结

- 默认桥接网络适合运行不需要特殊网络功能的容器。
- 用户定义的桥接网络使同一 Docker 主机上的容器能够相互通信。用户定义的网络通常为属于共同项目或组件的多个容器定义隔离的网络。
- 主机网络与容器共享主机的网络。当您使用此驱动程序时,容器的网络不与主机隔离。
- 当您需要在不同 Docker 主机上运行的容器进行通信时,或者当多个应用程序使用 Swarm 服务协同工作时,覆盖网络是最佳选择。
- 当您从虚拟机设置迁移或需要您的容器在网络上看起来像物理主机(每个都有唯一的 MAC 地址)时,Macvlan 网络是最佳选择。
- IPvlan 类似于 Macvlan,但不会为容器分配唯一的 MAC 地址。当可以分配给网络接口或端口的 MAC 地址数量受到限制时,请考虑使用 IPvlan。
- 第三方网络插件允许您将 Docker 与专门的网络堆栈集成。

## 下一步

每个驱动程序页面都包含详细的解释、配置选项和实际使用示例,帮助您有效地使用该驱动程序。
