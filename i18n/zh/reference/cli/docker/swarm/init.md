---
title: docker swarm init
description: 初始化 swarm
---

# docker swarm init

**描述：** 初始化 swarm

**用法：** `docker swarm init [OPTIONS]`

**编排器：** Swarm

## 描述

初始化一个 swarm。此命令针对的 Docker 引擎将成为新创建的单节点 swarm 中的管理节点。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--advertise-addr` |  | 广播地址（格式：`<ip\|interface>[:port]`） |
| `--autolock` |  | 启用管理节点自动锁定（需要解锁密钥来启动已停止的管理节点） |
| `--availability` | `active` | 节点的可用性（`active`、`pause`、`drain`） |
| `--cert-expiry` | `2160h0m0s` | 节点证书的有效期（ns\|us\|ms\|s\|m\|h） |
| `--data-path-addr` |  | API 1.31+ 用于数据路径流量的地址或接口（格式：`<ip\|interface>`） |
| `--data-path-port` |  | API 1.40+ 用于数据路径流量的端口号（1024 - 49151）。如果未设置值或设置为 0，则使用默认端口（4789）。 |
| `--default-addr-pool` |  | API 1.39+ CIDR 格式的默认地址池 |
| `--default-addr-pool-mask-length` | `24` | API 1.39+ 默认地址池子网掩码长度 |
| `--dispatcher-heartbeat` | `5s` | 调度器心跳周期（ns\|us\|ms\|s\|m\|h） |
| `--external-ca` |  | 一个或多个证书签名端点的规范 |
| `--force-new-cluster` |  | 从当前状态强制创建新集群 |
| `--listen-addr` | `0.0.0.0:2377` | 监听地址（格式：`<ip\|interface>[:port]`） |
| `--max-snapshots` |  | API 1.25+ 要保留的额外 Raft 快照数量 |
| `--snapshot-interval` | `10000` | API 1.25+ Raft 快照之间的日志条目数 |
| `--task-history-limit` | `5` | 任务历史记录保留限制 |

## 示例

```console
$ docker swarm init --advertise-addr 192.168.99.121

Swarm initialized: current node (bvz81updecsj6wjz393c09vti) is now a manager.

To add a worker to this swarm, run the following command:

    docker swarm join --token SWMTKN-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233... 172.17.0.2:2377

To add a manager to this swarm, run 'docker swarm join-token manager' and follow the instructions.
```

`docker swarm init` 命令生成两个随机令牌：一个工作节点令牌和一个管理节点令牌。当您将新节点加入 Swarm 时，该节点会根据您传递给 [swarm join](/reference/cli/docker/swarm/join) 的令牌成为工作节点或管理节点。

创建 Swarm 后，您可以使用 [swarm join-token](/reference/cli/docker/swarm/join-token) 显示或轮换令牌。

### 保护管理节点密钥和数据 (--autolock) {#autolock}

`--autolock` 标志启用使用加密密钥自动锁定管理节点。所有管理节点存储的私钥和数据都受到输出中打印的加密密钥保护，没有该密钥将无法访问。请务必安全地存储此密钥，以便在管理节点重启后重新激活它。将密钥传递给 `docker swarm unlock` 命令以重新激活管理节点。您可以通过运行 `docker swarm update --autolock=false` 来禁用自动锁定。禁用后，启动管理节点不再需要加密密钥，它将在没有用户干预的情况下自行启动。

### 配置节点健康检查频率 (--dispatcher-heartbeat) {#dispatcher-heartbeat}

`--dispatcher-heartbeat` 标志设置节点报告其健康状态的频率。

### 使用外部证书颁发机构 (--external-ca) {#external-ca}

此标志设置 Swarm 使用外部 CA 来颁发节点证书。该值的格式为 `protocol=X,url=Y`。`protocol` 的值指定应使用哪种协议将签名请求发送到外部 CA。目前，唯一支持的值是 `cfssl`。URL 指定应提交签名请求的端点。

### 强制重启节点为单节点模式管理节点 (--force-new-cluster) {#force-new-cluster}

此标志强制一个曾是已丢失仲裁一部分的现有节点重启为单节点管理节点，而不会丢失其数据。

### 指定入站控制平面流量的接口 (--listen-addr) {#listen-addr}

节点在此地址上侦听入站 Swarm 管理节点流量。默认情况下侦听 `0.0.0.0:2377`。也可以指定网络接口以侦听该接口的地址；例如 `--listen-addr eth0:2377`。

指定端口是可选的。如果值是裸 IP 地址或接口名称，则使用默认端口 2377。

### 指定出站控制平面流量的接口 (--advertise-addr) {#advertise-addr}

`--advertise-addr` 标志指定将向 Swarm 其他成员广播的用于 API 访问和覆盖网络的地址。如果未指定，Docker 将检查系统是否有单个 IP 地址，并将该 IP 地址与监听端口一起使用（参见 `--listen-addr`）。如果系统有多个 IP 地址，则必须指定 `--advertise-addr`，以便为管理节点间通信和覆盖网络选择正确的地址。

也可以指定网络接口以广播该接口的地址；例如 `--advertise-addr eth0:2377`。

指定端口是可选的。如果值是裸 IP 地址或接口名称，则使用默认端口 2377。

### 指定数据流量的接口 (--data-path-addr) {#data-path-addr}

`--data-path-addr` 标志指定全局范围网络驱动程序将向其他节点发布的地址，以便访问在此节点上运行的容器。使用此参数可以将容器的数据流量与集群的管理流量分开。

如果未指定，则使用广播地址的 IP 地址或接口。

设置 `--data-path-addr` 不会限制 VXLAN 套接字绑定的接口或源 IP 地址。与 `--advertise-addr` 类似，此标志的目的是通知 Swarm 的其他成员用于控制平面流量的地址。要限制对节点 VXLAN 端口的访问，请使用防火墙规则。

### 配置数据流量的端口号 (--data-path-port) {#data-path-port}

`--data-path-port` 标志允许您配置用于数据路径流量的 UDP 端口号。提供的端口号必须在 1024 - 49151 范围内。如果未设置此标志，或者将其设置为 0，则使用默认端口号 4789。数据路径端口只能在初始化 Swarm 时配置，并适用于加入 Swarm 的所有节点。以下示例初始化一个新的 Swarm，并将数据路径端口配置为 UDP 端口 7777：

```console
$ docker swarm init --data-path-port=7777
```

Swarm 初始化后，使用 `docker info` 命令验证端口是否已配置：

```console
$ docker info
<...>
ClusterID: 9vs5ygs0gguyyec4iqf2314c0
Managers: 1
Nodes: 1
Data Path Port: 7777
<...>
```

### 指定默认子网池 (--default-addr-pool) {#default-addr-pool}

`--default-addr-pool` 标志指定全局范围网络的默认子网池。例如，要指定两个地址池：

```console
$ docker swarm init \
  --default-addr-pool 30.30.0.0/16 \
  --default-addr-pool 40.40.0.0/16
```

使用 `--default-addr-pool-mask-length` 标志指定子网池的默认子网池掩码长度。

### 设置要保留的快照数量限制 (--max-snapshots) {#max-snapshots}

此标志设置除当前 Raft 快照之外要保留的旧 Raft 快照数量。默认情况下，不保留旧快照。此选项可用于调试，或用于存储 Swarm 状态的旧快照以进行灾难恢复。

### 配置 Raft 快照日志间隔 (--snapshot-interval) {#snapshot-interval}

`--snapshot-interval` 标志指定 Raft 快照之间允许多少日志条目。将此设置为较高的数字将减少快照触发的频率。快照压缩 Raft 日志，并允许更有效地将状态传输到新的管理节点。但是，频繁拍摄快照会产生性能成本。

### 配置管理节点的可用性 (--availability) {#availability}

`--availability` 标志指定节点在加入主节点时的可用性。可能的可用性值为 `active`、`pause` 或 `drain`。

此标志在某些情况下很有用。例如，集群可能希望拥有不作为工作节点的专用管理节点。您可以通过将 `--availability=drain` 传递给 `docker swarm init` 来实现这一点。
