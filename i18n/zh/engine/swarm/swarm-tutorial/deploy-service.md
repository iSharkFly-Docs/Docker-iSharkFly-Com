---
title: 向 Swarm 集群部署服务
description: 向 Swarm 集群部署服务
---

# 向 Swarm 集群部署服务

在你[创建 Swarm 集群](/engine/swarm/swarm-tutorial/create-swarm)之后，你可以向 Swarm 集群部署服务。对于本教程，你还[添加了工作节点](/engine/swarm/swarm-tutorial/add-nodes)，但这并不是部署服务的必要条件。

1.  打开终端并通过 SSH 连接到运行管理节点的机器。例如，本教程使用名为 `manager1` 的机器。

2.  运行以下命令：

    ```console
    $ docker service create --replicas 1 --name helloworld alpine ping docker.com

    9uk4639qpg7npwf3fn2aasksr
    ```

    * `docker service create` 命令创建服务。
    * `--name` 标志将服务命名为 `helloworld`。
    * `--replicas` 标志指定期望状态为 1 个运行实例。
    * 参数 `alpine ping docker.com` 定义该服务为一个执行 `ping docker.com` 命令的 Alpine Linux 容器。

3.  运行 `docker service ls` 查看正在运行的服务列表：

    ```console
    $ docker service ls

    ID            NAME        SCALE  IMAGE   COMMAND
    9uk4639qpg7n  helloworld  1/1    alpine  ping docker.com
    ```

## 下一步

现在你已准备好检查服务了。

[检查服务](/engine/swarm/swarm-tutorial/inspect-service)
