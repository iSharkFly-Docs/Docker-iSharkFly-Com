---
title: 核心概念
description: 了解 Docker Offload 及其功能和工作原理。
---

# 核心概念

> **订阅：** Docker Agentic Platform  
> **要求：** Docker Desktop 4.97 或更高版本

Docker Offload 通过将 Docker Desktop 连接到运行自己的 Docker 守护进程的云沙箱，取代了在本地构建或运行容器的需求。

当您运行 `docker offload create` 或 `docker --cloud <command>` 时：

1. Docker Offload 为您的账户配置一个云沙箱。
2. Docker Desktop 打开一个到该沙箱中 Docker 守护进程的安全隧道。
3. 您的 Docker 上下文切换到 `docker-cloud`，因此 Docker 命令在沙箱中运行。
4. 构建和容器在云硬件上运行，它们的输出流式传输到您的终端。

当您的上下文为 `docker-cloud` 时，Docker 命令不再访问本地守护进程。要对本地守护进程运行命令，请使用 `--context` 传递本地上下文。有关更多信息，请参阅[管理沙箱](/offload/sandboxes#work-with-local-and-cloud-containers)。

## 与 Docker Sandboxes 的关系

Docker Offload 运行在与 Docker Agentic Platform 中[云沙箱](/ai/sandboxes/cloud/)相同的云基础设施上。

Docker Offload 创建的沙箱属于您的账户，并在 Docker Agentic Platform 控制台中显示，名称以 `offload-` 开头。

## 云资源

您可以在 Docker Offload 创建沙箱时使用 `--cpus` 和 `--memory` 选择沙箱的大小。有关可用大小，请参阅[选择新云沙箱的大小](/offload/sandboxes#choose-the-size-of-a-new-cloud-sandbox)。

默认值为 4 个 vCPU 和 8 GiB 内存。

## 会话生命周期

Docker Offload 沙箱在运行状态和暂停状态之间转换。

- 运行中：沙箱已连接且计费。构建和容器在云硬件上执行。
- 已暂停：沙箱已挂起且不计费。其容器、镜像和卷得以保留。

当您运行 `docker offload stop` 时，沙箱会暂停，或者在一段时间没有活动后自动暂停。默认情况下，该时间段为 5 分钟。Docker Offload 需要一点时间来检测沙箱已经安静，因此自动暂停会在超时后不久开始，而不是恰好在超时时开始。暂停本身需要几分钟才能完成。

您不需要显式恢复沙箱。运行需要沙箱或其容器之一的命令会恢复它。恢复会还原沙箱之前的确切状态：正在运行的容器会恢复，写入卷和容器文件系统的数据仍然存在，早期会话的构建日志仍然可用。有关哪些命令恢复沙箱以及在暂停时不可用的内容，请参阅[恢复沙箱](/offload/sandboxes#resume-a-sandbox)。

两个独立的计时器控制沙箱，因为空闲检测在连接到它的机器上运行：

- 当您的机器处于唤醒状态但您没有运行任何内容时，空闲超时会暂停沙箱。您可以使用 `--idle-timeout` 更改它，或使用 `--keep-alive` 将其关闭。
- 生存时间（TTL）适用于没有机器连接的情况，例如当您的机器休眠或离线时。Docker Offload 在机器连接时不断续订它。

有关如何设置两者，请参阅[控制沙箱何时暂停](/offload/sandboxes#control-when-your-cloud-sandbox-pauses)。

## 从多台机器工作

您可以从多台机器连接到同一个沙箱。第二次运行 `docker offload create` 会连接到您现有的沙箱，而不是创建另一个沙箱，因此两台机器报告相同的沙箱 ID。

每个连接单独跟踪，这意味着：

- `Session started` 从该机器连接时开始计数，因此在新连接的机器上重新启动，而较早的机器保持自己的计数。
- 空闲检测由每台机器独立管理，机器不共享该状态。`Time until idle` 可能在它们之间有所不同，每台机器可以使用不同的空闲超时。

有关更多信息，请参阅[从多台机器连接](/offload/sandboxes#connect-from-more-than-one-machine)。

## 与 Docker Offload v1 的比较

| | Docker Offload | [Docker Offload v1](/offload/v1/) |
| --- | --- | --- |
| 订阅 | Docker Agentic Platform，由个人开发者购买 | Docker Offload v1，由具有 Teams 或 Business 订阅的组织购买。 |
| 启动方式 | `docker --cloud <command>` 或 `docker offload create` | `docker offload start`，或仪表板切换开关 |
| 停止时 | 沙箱暂停并保持其状态 | 环境被终止且其内容被删除 |
| 多台机器 | 从多台机器连接到同一个沙箱 | 每个用户一次一个会话 |
| 计费 | 按沙箱运行时间计费 | 由组织的订阅覆盖，受公平使用政策约束 |

两个版本都使用 `docker-cloud` Docker 上下文，因此按名称引用它的脚本和工具可以继续工作。

## 下一步

通过遵循 [Docker Offload 快速入门](/offload/quickstart)来实践使用 Docker Offload。

有关日常使用的命令，请参阅[管理沙箱](/offload/sandboxes)。
