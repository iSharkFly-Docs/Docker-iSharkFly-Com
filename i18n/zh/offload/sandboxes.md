---
title: 管理 Docker Offload 沙箱
description: 创建、列出、停止、恢复和删除 Docker Offload 用于运行容器的云沙箱。
---

# 管理 Docker Offload 沙箱

> **订阅：** Docker Agentic Platform  
> **要求：** Docker Desktop 4.97 或更高版本

云沙箱是 Docker 管理的硬件上的隔离环境，运行自己的 Docker 守护进程。Docker Offload 在那里运行您的构建和容器，而不是在您的机器上，使用您已经知道的 Docker 命令。有关为什么以这种方式运行工作负载，请参阅[核心概念](/offload/core-concepts)。

云沙箱在会话之间持久存在。停止它会暂停它而不是丢弃它，因此当您返回时，其容器、镜像和卷仍然存在。本页面涵盖了该生命周期，包括沙箱何时暂停、如何控制它以及在暂停时可用的内容。它还涵盖了同时使用本地和云容器。

您一次使用一个 Docker Offload 云沙箱。您可以从多台机器连接到它。

### 选择新云沙箱的大小

```console
$ docker offload create --cpus 8 --memory 16g --ttl 4h
```

| 标志 | 描述 |
| --- | --- |
| `--cpus <number>` | CPU 数量：1、2、4、8 或 16 |
| `--memory <size>` | 内存，作为大小如 `16g` |
| `--ttl <duration>` | 在您的机器停止续订后，云沙箱继续运行的时间，作为持续时间如 `4h` |

这些标志仅在 Docker Offload 创建沙箱时应用。如果云沙箱已经在运行，它们将被忽略，`docker offload create` 会告诉您。

要更改已有的云沙箱的大小，请使用 `--recreate` 重新创建它。

> [!WARNING]
>
> `--recreate` 会删除现有的云沙箱及其上的所有内容，包括容器、镜像和卷。

## 检查云沙箱的状态

```console
$ docker offload status

  Account: <your-account>

  Sandbox
    ID: sbx_001m49455jm42x4v6epbg8kd5fy
    State: Running
    Created: 6 days ago

  This machine
    State: Started (Active)
    Session started: 21 hours ago
    Idle detection: on (5m)
    Kept awake by: checking activity
```

`Account` 是沙箱所属的 Docker 账户。其余部分分组以将沙箱本身与您的连接分开。

Sandbox（沙箱）：

| 字段 | 描述 |
| --- | --- |
| ID | 沙箱 ID |
| State | 沙箱是运行还是暂停 |
| Created | 沙箱创建的时间 |

This machine（此机器）：

| 字段 | 描述 |
| --- | --- |
| State | 此机器是否连接到沙箱，以及它是否活动 |
| Session started | 此机器连接了多长时间 |
| Idle detection | 空闲检测是否开启，以及生效的空闲超时。默认值为 5m |
| Time until idle | 如果在此之前没有活动发生，此机器何时暂停沙箱 |
| Kept awake by | 什么使沙箱保持唤醒状态，例如正在运行的容器或来自此机器的 Docker 命令 |

`Time until idle` 和 `Kept awake by` 是替代项。倒计时在沙箱即将暂停时出现，当有东西使其保持打开状态时，`Kept awake by` 会出现在其位置。

您的沙箱还会出现在您账户下的 [Docker Agentic Platform 控制台](https://agentic-platform.docker.com/)中，名称以 `offload-` 开头。有关如何在那里报告，请参阅 [Docker Offload 使用情况](/offload/usage#find-your-sandbox-in-the-console)。

## 控制云沙箱何时暂停

Docker Offload 暂停空闲沙箱，以便您不会为未使用的时间付费。暂停的沙箱保留其容器、镜像和卷。

在创建或连接到沙箱时设置空闲超时：

```console
$ docker offload create --idle-timeout 30m
```

| 标志 | 行为 |
| --- | --- |
| `--idle-timeout <duration>` | 在沙箱安静了 `<duration>` 后暂停它。当您不传递标志时，默认值为 5m。最小值为 1m，没有最大值。值为 0 的行为类似于 `--keep-alive`。介于 0 和 1m 之间的值会被拒绝 |
| `--keep-alive` | 关闭空闲检测，因此沙箱会运行直到您停止它。不能与 `--idle-timeout` 结合使用 |

任一标志都会立即应用于正在运行的沙箱，而无需重新启动它。`docker offload create` 在新超时生效后返回。

每台机器都会记住您上次为沙箱使用的空闲超时。如果您不传递标志，Docker Offload 会重用该值，而不是重置为默认值。新沙箱从 5m 开始。

> [!WARNING]
>
> 使用 `--keep-alive`，沙箱会继续运行，计费也会继续，直到您运行 `docker offload stop`。如果您的机器休眠超过沙箱的生存时间，它仍然会暂停，并在 24 小时后暂停。有关更多信息，请参阅 [Docker Offload 使用情况](/offload/usage)。

空闲检测在连接到沙箱的机器上运行，因此仅在该机器处于唤醒和在线状态时才适用。如果您的机器休眠或离线，沙箱的生存时间会代替生效。

如果在配置覆盖文件中设置了 `idle_timeout`，它优先于两个标志，`docker offload create` 会在发生这种情况时告诉您。

### 什么算作活动

当以下两者都为真时，沙箱处于空闲状态：

- 沙箱内没有任何工作。Docker Offload 定期对沙箱进行采样，并将容器或 Docker 守护进程活动视为工作。
- 来自您机器的命令、构建或拉取没有进行中。附加的会话或转发的端口在没有数据通过它一分钟后停止计数。

某些工作负载即使您尚未完成它们也会被视为空闲。仅等待远程调用的作业是最常见的。为这些作业提高 `--idle-timeout` 或使用 `--keep-alive`。

反过来也会发生。在主机网络上运行的容器使沙箱保持唤醒状态，大量正在运行的容器也是如此，因为列出它们本身就是工作。处于该状态的沙箱不会自行暂停，因此在完成后停止它。

## 设置沙箱的生存时间

`--ttl` 标志设置沙箱的生存时间。最长时间为 24 小时。它独立于空闲检测：

```console
$ docker offload create --ttl 8h
```

当机器连接时，Docker Offload 会不断续订生存时间，因此它仅在没有机器连接后才开始倒计时。实际上，空闲超时处理您在机器前但未运行任何内容的情况，而生存时间处理您的机器已离开的情况。

## 停止沙箱

```console
$ docker offload stop
```

您的 Docker 上下文立即切换回 `desktop-linux`，沙箱在后台暂停。暂停可能需要几分钟才能完成。

暂停的沙箱保留其容器、镜像和卷。当沙箱开始暂停时，计费停止。有关更多信息，请参阅 [Docker Offload 使用情况](/offload/usage)。

停止会为账户上的每台机器暂停沙箱，而不仅仅是您运行命令的机器。

## 当沙箱暂停时

暂停的沙箱保留其容器、镜像和卷，但在恢复之前不提供任何服务。在暂停时：

- `docker ps` 和 `docker images` 不列出任何内容。您的容器和镜像仍然存在，并在沙箱恢复后再次出现。
- 转发的端口和文件同步不起作用。
- 附加的会话和 exec 会话已结束。在沙箱恢复后使用 `docker attach` 重新附加或启动新的 `docker exec`。

当您的机器唤醒、重新连接、登录或重新启动 Docker Desktop 时，沙箱保持暂停状态。当您运行需要它的命令时，它会恢复。

## 恢复沙箱

您不需要显式恢复沙箱。运行需要沙箱或其容器之一的命令会恢复它，包括 `docker run`、`docker start`、`docker exec`、`docker attach`、`docker logs` 和 `docker inspect`。`docker offload create` 也会恢复它。

不需要沙箱的命令会使其保持暂停状态，包括 `docker ps`、`docker images` 和 `docker offload status`。

恢复会还原沙箱的先前状态。正在运行的容器会恢复，写入卷和容器文件系统的数据得以保留。

如果您运行需要沙箱的命令时沙箱仍在暂停，Docker Offload 会等待暂停完成，然后恢复沙箱。如果暂停花费的时间超过等待时间，Docker Offload 会告诉您沙箱仍在暂停，并要求您稍后再试。

## 删除沙箱

```console
$ docker offload rm
```

Docker Offload 首先要求确认。传递 `--force` 以跳过提示。

删除沙箱会删除其上的所有内容，包括容器、镜像和卷，无论它是运行还是暂停。账户上的每台机器都使用相同的沙箱，因此 `docker offload rm` 会为所有机器删除它。

下一次 `docker offload create` 会创建一个新沙箱，该沙箱从默认空闲超时 5m 开始。

## 从多台机器连接

您可以从多台机器连接到同一个沙箱。在第二台机器上运行 `docker offload create` 会连接到您现有的沙箱，而不是创建另一个沙箱，因此两台机器报告相同的账户和相同的沙箱 ID。

每个连接单独跟踪，这意味着：

- `Session started` 从该机器连接时开始计数，因此在新连接的机器上重新启动，而较早的机器保持自己的计数。
- 空闲检测由每台机器独立管理，机器不共享该状态。`Time until idle` 可能在它们之间有所不同，每台机器可以使用不同的空闲超时。

因为每台机器应用自己的空闲超时，另一台机器可以在您仍在使用时在其超时时暂停沙箱。如果您从两台机器工作，请在两台机器上设置您想要的空闲超时。

> [!IMPORTANT]
>
> 停止和删除不是按机器的。账户上的每台机器都使用相同的沙箱，因此 `docker offload stop` 会为所有机器暂停它，`docker offload rm` 会为所有机器删除它。

## 使用本地和云容器

创建沙箱不会停止本地容器。它会更改您的命令访问哪个 Docker 守护进程。

当您的上下文为 `docker-cloud` 时：

- `docker ps -a` 列出沙箱中的容器。您的本地容器不会出现。
- 您在本地构建的镜像在沙箱中不存在，您在沙箱中构建的镜像在本地不存在。

要在不停止 Docker Offload 的情况下对本地守护进程运行命令，请显式传递上下文：

```console
$ docker --context desktop-linux ps -a
$ docker --context desktop-linux compose up
```

要在上下文保持本地的情况下向云发送单个命令，请使用 `--cloud` 标志：

```console
$ docker --cloud build .
```

`--cloud` 是 `docker` 命令上的全局标志，因此它位于子命令之前。在子命令之后传递它会失败：

```console
$ docker run --cloud --rm hello-world
unknown flag: --cloud
```

这适用于每个子命令，不仅仅是 `run`。

`--cloud` 适用于该命令。与 `docker offload create` 不同，它不会更改您的其他命令使用的上下文，因此您的终端的其余部分继续在本地工作。如果您还没有沙箱，`--cloud` 会创建一个并等待它准备就绪，与 `create` 的操作相同。

如果无法配置沙箱，该命令会失败。`--cloud` 永远不会回退到本地运行，因此您为云准备的构建或运行不会悄悄使用您自己的机器。

### 端口和文件

Docker Offload 将端口从沙箱中的容器转发到您的机器，并同步绑定挂载的文件，因此发布的端口的行为与在本地的行为相同。转发的端口和文件同步在沙箱暂停时停止工作，并在恢复时再次启动。

这与通过 `sbx` CLI 直接使用云沙箱不同，在那里没有回到您机器的路径。请参阅[比较本地和云沙箱](/ai/sandboxes/cloud/local-vs-cloud)。

<!-- TODO: Confirm how a port published in the sandbox is addressed from the
host: whether it's localhost:&lt;port> as with a local container, and whether
anything differs for ports already in use locally. -->

<!-- TODO: Confirm which bind mounts sync, and in which direction. -->

本地容器发布的端口无法通过 `docker-cloud` 上下文访问。切换上下文或使用 `--context desktop-linux` 访问它们。

## 在云沙箱中使用 Docker Compose

Compose 命令在沙箱中的行为与在本地的行为相同，Compose 状态在暂停后仍然存在：

- `docker compose stop` 保留容器及其数据。`docker compose up` 恢复它们。
- `docker compose down` 删除容器。`docker compose up` 然后创建没有先前数据的容器。

因为沙箱在暂停时持久存在，您在一个会话中启动的堆栈在恢复时仍然存在，包括写入其卷的数据。
