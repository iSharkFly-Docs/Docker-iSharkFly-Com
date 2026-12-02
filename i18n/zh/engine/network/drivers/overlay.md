---
title: Overlay 网络驱动
description: 关于使用 overlay 网络的所有内容
---

# Overlay 网络驱动

`overlay` 网络驱动在多个 Docker 守护进程主机之间创建分布式网络。该网络位于特定主机网络之上（覆盖），允许连接到它的容器在启用加密时安全通信。Docker 透明地处理每个数据包到正确的 Docker 守护进程主机和正确的目标容器的路由。

您可以使用 `docker network create` 创建用户定义的 `overlay` 网络，就像创建用户定义的 `bridge` 网络一样。服务或容器可以同时连接到多个网络。服务或容器只能跨它们各自连接的网络进行通信。

Overlay 网络通常用于在 Swarm 服务之间创建连接，但您也可以使用它来连接在不同主机上运行的独立容器。在使用独立容器时，仍然需要使用 Swarm 模式在主机之间建立连接。

本页描述了一般的 overlay 网络，以及与独立容器一起使用时的情况。有关 Swarm 服务的 overlay 网络信息，请参阅[管理 Swarm 服务网络](/engine/swarm/networking)。

## 要求

Docker 主机必须是 swarm 的一部分才能使用 overlay 网络，即使连接独立容器也是如此。参与的主机之间必须打开以下端口：

| 端口                   | 描述                                                                                                                                             |
| :--------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------- |
| `2377/tcp`             | 默认的 Swarm 控制平面端口，可通过 [`docker swarm join --listen-addr`](/reference/cli/docker/swarm/join#listen-addr) 配置                       |
| `4789/udp`             | 默认的 overlay 流量端口，可通过 [`docker swarm init --data-path-port`](/reference/cli/docker/swarm/init#data-path-port) 配置                   |
| `7946/tcp`, `7946/udp` | 用于节点之间的通信，不可配置                                                                                                                     |

## 创建 overlay 网络

要创建其他 Docker 主机上的容器可以连接的 overlay 网络，请运行以下命令：

```console
$ docker network create -d overlay --attachable my-attachable-overlay
```

`--attachable` 选项使独立容器和 Swarm 服务都能连接到 overlay 网络。如果没有 `--attachable`，只有 Swarm 服务可以连接到网络。

您可以指定 IP 地址范围、子网、网关和其他选项。详细信息请参阅 `docker network create --help`。

## 加密 overlay 网络上的流量

使用 `--opt encrypted` 标志加密通过 overlay 网络传输的应用程序数据：

```console
$ docker network create \
  --opt encrypted \
  --driver overlay \
  --attachable \
  my-attachable-multi-host-network
```

这会在虚拟可扩展局域网 (VXLAN) 级别启用 IPsec 加密。这种加密会带来不可忽视的性能损失，因此您应该在生产环境中使用之前测试此选项。

> [!WARNING]
>
> 不要将 Windows 容器连接到加密的 overlay 网络。
>
> Windows 不支持 overlay 网络加密。
> 当 Windows 主机尝试连接到加密的 overlay 网络时，Swarm 不会报告错误，
> 但 Windows 容器的网络会受到以下影响：
>
> - Windows 容器无法与网络上的 Linux 容器通信
> - Windows 容器之间的数据流量不会被加密

## 将容器连接到 overlay 网络

将容器添加到 overlay 网络使它们能够与其他容器通信，而无需在各个 Docker 守护进程主机上设置路由。这样做的前提是主机已加入同一个 Swarm。

要使用 `busybox` 容器加入名为 `multi-host-network` 的 overlay 网络：

```console
$ docker run --network multi-host-network busybox sh
```

> [!NOTE]
>
> 这仅在 overlay 网络可连接时有效（使用 `--attachable` 标志创建）。

## 容器发现

在 overlay 网络上发布容器的端口会向同一网络上的其他容器开放端口。容器可以通过使用容器名称进行 DNS 查找来发现。

| 标志值                          | 描述                                                                                                                                      |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `-p 8080:80`                    | 将容器中的 TCP 端口 80 映射到 overlay 网络上的端口 `8080`。                                                                              |
| `-p 8080:80/udp`                | 将容器中的 UDP 端口 80 映射到 overlay 网络上的端口 `8080`。                                                                              |
| `-p 8080:80/sctp`               | 将容器中的 SCTP 端口 80 映射到 overlay 网络上的端口 `8080`。                                                                             |
| `-p 8080:80/tcp -p 8080:80/udp` | 将容器中的 TCP 端口 80 映射到 overlay 网络上的 TCP 端口 `8080`，并将容器中的 UDP 端口 80 映射到 overlay 网络上的 UDP 端口 `8080`。 |

## Overlay 网络的连接限制

由于 Linux 内核的限制，当 1000 个容器位于同一主机上时，overlay 网络会变得不稳定，容器之间的通信可能会中断。

有关此限制的更多信息，请参阅 [moby/moby#44973](https://github.com/moby/moby/issues/44973#issuecomment-1543747718)。

## 使用示例

本节提供了使用 overlay 网络的实际示例。这些示例涵盖了多个 Docker 主机上的 swarm 服务和独立容器。

### 前提条件

所有示例都需要至少一个单节点 swarm。通过在主机上运行 `docker swarm init` 来初始化一个。您也可以在多节点 swarm 上运行这些示例。

### 使用默认的 overlay 网络

此示例展示了默认 overlay 网络如何与 swarm 服务配合使用。您将创建一个 `nginx` 服务并从服务容器的角度检查网络。

#### 多节点设置的前提条件

此演练需要三个可以在同一网络上相互通信的 Docker 主机，它们之间没有防火墙阻止流量：

- `manager`：既作为管理器又作为工作节点
- `worker-1`：仅作为工作节点
- `worker-2`：仅作为工作节点

如果您没有三个可用的主机，可以在安装了 Docker 的云提供商上设置三个虚拟机。

#### 创建 swarm

1. 在 `manager` 上，初始化 swarm。如果主机只有一个网络接口，`--advertise-addr` 标志是可选的：

   ```console
   $ docker swarm init --advertise-addr=<IP-ADDRESS-OF-MANAGER>
   ```

   保存显示的加入令牌以供工作节点使用。

2. 在 `worker-1` 上，加入 swarm：

   ```console
   $ docker swarm join --token <TOKEN> \
     --advertise-addr <IP-ADDRESS-OF-WORKER-1> \
     <IP-ADDRESS-OF-MANAGER>:2377
   ```

3. 在 `worker-2` 上，加入 swarm：

   ```console
   $ docker swarm join --token <TOKEN> \
     --advertise-addr <IP-ADDRESS-OF-WORKER-2> \
     <IP-ADDRESS-OF-MANAGER>:2377
   ```

4. 在 `manager` 上，列出所有节点：

   ```console
   $ docker node ls

   ID                            HOSTNAME            STATUS              AVAILABILITY        MANAGER STATUS
   d68ace5iraw6whp7llvgjpu48 *   ip-172-31-34-146    Ready               Active              Leader
   nvp5rwavvb8lhdggo8fcf7plg     ip-172-31-35-151    Ready               Active
   ouvx2l7qfcxisoyms8mtkgahw     ip-172-31-36-89     Ready               Active
   ```

   如果需要，可按角色筛选：

   ```console
   $ docker node ls --filter role=manager
   $ docker node ls --filter role=worker
   ```

5. 在所有主机上列出 Docker 网络。现在每个主机都有一个名为 `ingress` 的 overlay 网络和一个名为 `docker_gwbridge` 的桥接网络：

   ```console
   $ docker network ls

   NETWORK ID          NAME                DRIVER              SCOPE
   495c570066be        bridge              bridge              local
   961c6cae9945        docker_gwbridge     bridge              local
   ff35ceda3643        host                host                local
   trtnl4tqnc3n        ingress             overlay             swarm
   c8357deec9cb        none                null                local
   ```

`docker_gwbridge` 将 `ingress` 网络连接到 Docker 主机的网络接口。如果您在创建服务时未指定网络，它们将连接到 `ingress`。建议为每个应用程序或一组相关应用程序使用单独的 overlay 网络。

#### 创建服务

1. 在 `manager` 上，创建一个新的 overlay 网络：

   ```console
   $ docker network create -d overlay nginx-net
   ```

   当工作节点运行需要它的服务任务时，会自动在工作节点上创建 overlay 网络。

2. 在 `manager` 上，创建一个连接到 `nginx-net` 的 5 副本 Nginx 服务：

   > [!NOTE]
   > 服务只能在管理器上创建。

   ```console
   $ docker service create \
     --name my-nginx \
     --publish target=80,published=80 \
     --replicas=5 \
     --network nginx-net \
     nginx
   ```

   默认的 `ingress` 发布模式意味着您可以浏览到任何节点的端口 80 并连接到 5 个服务任务之一，即使该节点上没有运行任务。

3. 监控服务创建进度：

   ```console
   $ docker service ls
   ```

4. 在所有主机上检查 `nginx-net` 网络。`Containers` 部分列出了从该主机连接到 overlay 网络的所有服务任务。

5. 从 `manager` 检查服务：

   ```console
   $ docker service inspect my-nginx
   ```

   注意有关端口和端点的信息。

6. 创建第二个网络并更新服务以使用它：

   ```console
   $ docker network create -d overlay nginx-net-2
   $ docker service update \
     --network-add nginx-net-2 \
     --network-rm nginx-net \
     my-nginx
   ```

7. 验证更新已完成：

   ```console
   $ docker service ls
   ```

   检查两个网络以验证容器已从 `nginx-net` 移动到 `nginx-net-2`。

   > [!NOTE]
   > Overlay 网络会根据需要在 swarm 工作节点上自动创建，
   > 但不会自动删除。

8. 清理：

   ```console
   $ docker service rm my-nginx
   $ docker network rm nginx-net nginx-net-2
   ```

### 使用用户定义的 overlay 网络

此示例展示了使用自定义 overlay 网络的生产服务的推荐方法。

#### 前提条件

假设 swarm 已经设置好，并且您在管理器节点上。

#### 步骤

1. 创建用户定义的 overlay 网络：

   ```console
   $ docker network create -d overlay my-overlay
   ```

2. 启动使用 overlay 网络的服务，将端口 80 发布到端口 8080：

   ```console
   $ docker service create \
     --name my-nginx \
     --network my-overlay \
     --replicas 1 \
     --publish published=8080,target=80 \
     nginx:latest
   ```

3. 验证服务任务已连接到网络：

   ```console
   $ docker network inspect my-overlay
   ```

   检查 `Containers` 部分以查找 `my-nginx` 服务任务。

4. 清理：

   ```console
   $ docker service rm my-nginx
   $ docker network rm my-overlay
   ```

### 为独立容器使用 overlay 网络

此示例演示了使用 overlay 网络在不同 Docker 主机上的独立容器之间进行 DNS 容器发现。

#### 前提条件

您需要两个可以相互通信的 Docker 主机，它们之间打开了以下端口：

- TCP 端口 2377
- TCP 和 UDP 端口 7946
- UDP 端口 4789

此示例将主机称为 `host1` 和 `host2`。

#### 步骤

1. 设置 swarm：

   在 `host1` 上，初始化一个 swarm：

   ```console
   $ docker swarm init
   Swarm initialized: current node (vz1mm9am11qcmo979tlrlox42) is now a manager.

   To add a worker to this swarm, run the following command:

       docker swarm join --token SWMTKN-1-5g90q48weqrtqryq4kj6ow0e8xm9wmv9o6vgqc5j320ymybd5c-8ex8j0bc40s6hgvy5ui5gl4gy 172.31.47.252:2377
   ```

   在 `host2` 上，使用前面输出中的令牌加入 swarm：

   ```console
   $ docker swarm join --token <your_token> <your_ip_address>:2377
   This node joined a swarm as a worker.
   ```

   如果加入失败，在 `host2` 上运行 `docker swarm leave --force`，验证网络和防火墙设置，然后重试。

2. 在 `host1` 上，创建一个可连接的 overlay 网络：

   ```console
   $ docker network create --driver=overlay --attachable test-net
   uqsof8phj3ak0rq9k86zta6ht
   ```

   注意返回的网络 ID。

3. 在 `host1` 上，启动一个连接到 `test-net` 的交互式容器：

   ```console
   $ docker run -it --name alpine1 --network test-net alpine
   / #
   ```

4. 在 `host2` 上，列出可用的网络。请注意，`test-net` 尚不存在：

   ```console
   $ docker network ls
   NETWORK ID          NAME                DRIVER              SCOPE
   ec299350b504        bridge              bridge              local
   66e77d0d0e9a        docker_gwbridge     bridge              local
   9f6ae26ccb82        host                host                local
   omvdxqrda80z        ingress             overlay             swarm
   b65c952a4b2b        none                null                local
   ```

5. 在 `host2` 上，启动一个连接到 `test-net` 的分离式交互式容器：

   ```console
   $ docker run -dit --name alpine2 --network test-net alpine
   fb635f5ece59563e7b8b99556f816d24e6949a5f6a5b1fbd92ca244db17a4342
   ```

   > [!NOTE]
   > 自动 DNS 容器发现仅适用于唯一的容器名称。

6. 在 `host2` 上，验证 `test-net` 是用与 `host1` 上相同的网络 ID 创建的：

   ```console
   $ docker network ls
   NETWORK ID          NAME                DRIVER              SCOPE
   ...
   uqsof8phj3ak        test-net            overlay             swarm
   ```

7. 在 `host1` 上，从 `alpine1` 内部 ping `alpine2`：

   ```console
   / # ping -c 2 alpine2
   PING alpine2 (10.0.0.5): 56 data bytes
   64 bytes from 10.0.0.5: seq=0 ttl=64 time=0.600 ms
   64 bytes from 10.0.0.5: seq=1 ttl=64 time=0.555 ms

   --- alpine2 ping statistics ---
   2 packets transmitted, 2 packets received, 0% packet loss
   round-trip min/avg/max = 0.555/0.577/0.600 ms
   ```

   两个容器通过连接两个主机的 overlay 网络进行通信。您还可以在 `host2` 上运行另一个容器并 ping `alpine1`：

   ```console
   $ docker run -it --rm --name alpine3 --network test-net alpine
   / # ping -c 2 alpine1
   / # exit
   ```

8. 在 `host1` 上，关闭 `alpine1` 会话（这会停止容器）：

   ```console
   / # exit
   ```

9. 清理。您必须在每个主机上独立停止和删除容器：

   在 `host2` 上：

   ```console
   $ docker container stop alpine2
   $ docker network ls
   $ docker container rm alpine2
   ```

   当您停止 `alpine2` 时，`test-net` 会从 `host2` 消失。

   在 `host1` 上：

   ```console
   $ docker container rm alpine1
   $ docker network rm test-net
   ```

## 下一步

- 了解[从容器角度看网络](/engine/network/)
- 了解[独立桥接网络](/engine/network/drivers/bridge)
- 了解 [Macvlan 网络](/engine/network/drivers/macvlan)
