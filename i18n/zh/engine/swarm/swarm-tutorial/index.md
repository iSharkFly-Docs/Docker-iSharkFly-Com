---
title: Swarm 模式入门
description: Docker Engine Swarm 模式入门教程
outline:
  - 2
  - 4
---

# Swarm 模式入门

本教程向您介绍 Docker Engine Swarm 模式的功能。在开始之前，您可能需要先熟悉[关键概念](/engine/swarm/key-concepts)。

本教程将引导您完成以下内容：

* 在 Swarm 模式下初始化 Docker Engine 集群
* 向 Swarm 添加节点
* 将应用程序服务部署到 Swarm
* 在一切运行后管理 Swarm

本教程使用在终端窗口命令行中输入的 Docker Engine CLI 命令。

如果您是 Docker 的新手，请参阅[关于 Docker Engine](/engine/)。

## 设置

运行本教程需要：

- [设置](#set-up)
  - [三台联网的主机](#three-networked-host-machines)
    - [在 Linux 机器上安装 Docker Engine](#install-docker-engine-on-linux-machines)
  - [管理节点的 IP 地址](#the-ip-address-of-the-manager-machine)
  - [在主机之间开放协议和端口](#open-protocols-and-ports-between-the-hosts)
- [下一步](#next-steps)

### 三台联网的主机

本教程需要三台安装了 Docker 并可以通过网络相互通信的 Linux 主机。这些主机可以是物理机、虚拟机、Amazon EC2 实例，或以其他方式托管。

其中一台机器是管理节点（称为 `manager1`），另外两台是工作节点（`worker1` 和 `worker2`）。

> [!NOTE]
>
> 您也可以按照教程的许多步骤来测试单节点 Swarm，在这种情况下，您只需要一台主机。多节点命令将无法工作，但您可以初始化 Swarm、创建服务并对其进行扩展。

#### 在 Linux 机器上安装 Docker Engine

如果您使用基于 Linux 的物理计算机或云提供的计算机作为主机，只需按照您平台的 [Linux 安装说明](/engine/install/)进行操作。启动三台机器，然后您就准备好了。您可以在 Linux 机器上测试单节点和多节点 Swarm 场景。

### 管理节点的 IP 地址

IP 地址必须分配给主机操作系统可用的网络接口。Swarm 中的所有节点都需要通过 IP 地址连接到管理节点。

因为其他节点通过 IP 地址与管理节点联系，所以您应该使用固定的 IP 地址。

您可以在 Linux 上运行 `ip addr`，或在 macOS 上运行 `ifconfig`，以查看可用网络接口的列表。

本教程使用 `manager1`: `192.168.99.100`。

### 在主机之间开放协议和端口

以下端口必须可用。在某些系统上，这些端口默认是开放的。

* 端口 `2377` TCP 用于管理节点之间的通信
* 端口 `7946` TCP/UDP 用于覆盖网络节点发现
* 端口 `4789` UDP（可配置）用于覆盖网络流量

如果您计划创建加密的覆盖网络（`--opt encrypted`），您还需要确保允许 IP 协议 50（IPSec ESP）流量。

端口 `4789` 是 Swarm 数据路径端口的默认值，也称为 VXLAN 端口。重要的是要防止任何不受信任的流量到达此端口，因为 VXLAN 不提供身份验证。此端口应该仅对受信任的网络开放，永远不要在周边防火墙上开放。

如果 Swarm 流量通过的网络不完全受信任，强烈建议使用加密的覆盖网络。如果仅使用加密的覆盖网络，建议进行一些额外的加固措施：

* [自定义默认入口网络](/engine/swarm/networking)以使用加密
* 仅在数据路径端口上接受加密的数据包：

```bash
# 示例 iptables 规则（顺序和其他工具可能需要自定义）
iptables -I INPUT -m udp --dport 4789 -m policy --dir in --pol none -j DROP
```

## 下一步

接下来，您将创建一个 Swarm。

[创建 Swarm](/engine/swarm/swarm-tutorial/create-swarm)
