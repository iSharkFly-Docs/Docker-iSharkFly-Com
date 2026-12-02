---
title: Docker Offload 快速入门
description: 了解如何使用 Docker Offload 在云端构建和运行容器镜像。
---

# Docker Offload 快速入门

> **订阅：** Docker Agentic Platform  
> **要求：** Docker Desktop 4.97 或更高版本

本快速入门涵盖了开发者开始使用 Docker Offload 所需的步骤。

它描述了使用 `docker offload create` 和 `docker --cloud` 的 Docker Offload 使用方式，这需要 Docker Agentic Platform 订阅。如果您使用 `docker offload start` 或 Docker Desktop 仪表板标题中的切换开关启动 Offload，请参阅 [Docker Offload v1](/offload/v1/)。

## 先决条件

- [Docker Desktop](/desktop/) 4.97 或更高版本。Docker 建议使用最新版本以访问 Docker Offload 中的最新功能和改进。
- Docker Agentic Platform 订阅。要订阅，请参阅[注册和计费](/agentic-platform/signup)。

## 步骤 1：创建云沙箱

运行以下命令创建沙箱并将 Docker 连接到它：

```console
$ docker offload create
```

Docker Offload 创建一个云沙箱并将您的 Docker 上下文切换到 `docker-cloud`。从此刻起，`docker` 命令在云沙箱中运行，而不是在本地机器上运行。

要确认选择了哪个上下文：

```console
$ docker context ls
```

## 步骤 2：运行容器

运行一个容器以验证 Docker Offload 是否正常工作：

```console
$ docker run --rm hello-world
```

容器在云沙箱中运行，其输出流式传输到您的终端。如果 Docker Offload 正常工作，您会在输出中看到 `Hello from Docker!`。

您也可以在不首先运行 `docker offload create` 的情况下向沙箱发送单个命令。`--cloud` 标志在云端运行该命令，并保持您的上下文不变：

```console
$ docker --cloud build .
$ docker --cloud run --rm hello-world
```

如果您还没有沙箱，`docker --cloud` 会创建一个。

> [!IMPORTANT]
>
> `--cloud` 是一个全局标志，因此它位于子命令之前。在之后传递它，如 `docker run --cloud hello-world`，会失败并显示 `unknown flag: --cloud`。

## 步骤 3：检查您的沙箱

您可以在 [Docker Agentic Platform 控制台](https://agentic-platform.docker.com/)中查看您的沙箱，包括其每小时价格，其名称以 `offload-` 开头。

您一次使用一个 Docker Offload 沙箱。如果您在沙箱存在时运行 `docker offload create`，Docker Offload 会将您连接到该沙箱，而不是创建第二个沙箱。这就是您如何从多台机器工作的方式。

要检查沙箱的状态以及您与它的连接：

```console
$ docker offload status

  Account: <your-account>

  Sandbox
    ID: sbx_001m49455jm42x4v6epbg8kd5fy
    State: Running
    Created: 4 minutes ago

  This machine
    State: Started (Active)
    Session started: 4 minutes ago
    Idle detection: on (5m)
    Kept awake by: checking activity
```

输出将沙箱（您账户上的每台机器都共享）与此机器与它的连接分开。有关每个字段的含义，请参阅[检查云沙箱的状态](/offload/sandboxes#check-the-status-of-your-cloud-sandbox)。

## 步骤 4：访问本地容器

创建沙箱不会停止本地容器，但会更改 Docker 命令应用于哪些容器。当您的上下文为 `docker-cloud` 时：

- `docker ps -a` 列出沙箱中的容器，而不是本地容器。
- 本地容器发布的端口无法通过 `docker-cloud` 上下文访问。

要在不离开 Docker Offload 的情况下使用本地容器，请显式传递本地上下文：

```console
$ docker --context desktop-linux ps -a
```

沙箱中容器发布的端口会转发到您的机器，因此您访问它们的方式与访问本地容器端口的方式相同。有关更多信息，请参阅[端口和文件](/offload/sandboxes#ports-and-files)。


## 步骤 5：停止 Docker Offload

完成后，停止 Docker Offload：

```console
$ docker offload stop
```

您的 Docker 上下文立即切换回先前的上下文，沙箱在后台暂停。您的本地容器及其发布的端口再次可用。

停止不会丢弃您的工作。沙箱保留其容器、镜像和卷，因此您可以从离开的地方恢复。有关保留的内容以及计费如何停止，请参阅[管理沙箱](/offload/sandboxes)。

如果您忘记停止它，沙箱会在 5 分钟没有活动后自行暂停。要更改该时间段或将其关闭，请参阅[控制沙箱何时暂停](/offload/sandboxes#control-when-your-cloud-sandbox-pauses)。

要从离开的地方继续，运行需要沙箱的命令，例如 `docker start` 或 `docker run`。这会恢复它。

## 步骤 6：删除云沙箱

要删除沙箱及其上的所有内容，请运行：

```console
$ docker offload rm
```

沙箱也会从 Docker Agentic Platform 控制台中删除。

## 下一步

- [浏览 Docker Offload CLI 参考](/reference/cli/docker/offload/)。
- [了解 Docker Offload 的工作原理](/offload/core-concepts)
- [管理您的沙箱](/offload/sandboxes)，包括恢复和删除它
- [优化您的 Docker Offload 使用](/offload/optimize)
