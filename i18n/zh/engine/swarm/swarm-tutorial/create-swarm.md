---
title: 创建 Swarm 集群
description: 初始化 Swarm 集群
---

# 创建 Swarm 集群

在完成[教程设置](/engine/swarm/swarm-tutorial/)步骤后，你就可以创建一个 Swarm 集群了。确保 Docker Engine 守护进程已在主机上启动。

1.  打开终端并通过 SSH 连接到你想要运行管理节点的机器。本教程使用名为 `manager1` 的机器。

2.  运行以下命令创建一个新的 Swarm 集群：

    ```console
    $ docker swarm init --advertise-addr <MANAGER-IP>
    ```

    在教程中，以下命令在 `manager1` 机器上创建 Swarm 集群：

    ```console
    $ docker swarm init --advertise-addr 192.168.99.100
    Swarm initialized: current node (dxn1zf6l61qsb1josjja83ngz) is now a manager.

    To add a worker to this swarm, run the following command:

        docker swarm join \
        --token SWMTKN-1-49nj1cmql0jkz5s954yi3oex3nedyz0fb0xx14ie39trti4wxv-8vxv8rssmk743ojnwacrr2e7c \
        192.168.99.100:2377

    To add a manager to this swarm, run 'docker swarm join-token manager' and follow the instructions.
    ```

    `--advertise-addr` 标志配置管理节点将其地址发布为 `192.168.99.100`。Swarm 集群中的其他节点必须能够通过该 IP 地址访问管理节点。

    输出包括将新节点加入 Swarm 集群的命令。节点将根据 `--token` 标志的值加入为管理节点或工作节点。

3.  运行 `docker info` 查看 Swarm 集群的当前状态：

    ```console
    $ docker info

    Containers: 2
    Running: 0
    Paused: 0
    Stopped: 2
      ...snip...
    Swarm: active
      NodeID: dxn1zf6l61qsb1josjja83ngz
      Is Manager: true
      Managers: 1
      Nodes: 1
      ...snip...
    ```

4.  运行 `docker node ls` 命令查看节点信息：

    ```console
    $ docker node ls

    ID                           HOSTNAME  STATUS  AVAILABILITY  MANAGER STATUS
    dxn1zf6l61qsb1josjja83ngz *  manager1  Ready   Active        Leader

    ```

    节点 ID 旁边的 `*` 表示你当前连接到该节点。

    Docker Engine Swarm 模式会自动使用机器主机名作为节点名称。本教程将在后续步骤中介绍其他列。

## 下一步

接下来，你将向集群添加另外两个节点。

[添加两个节点](/engine/swarm/swarm-tutorial/add-nodes)
