---
title: Docker Offload 使用情况
description: 了解 Docker Offload 的计费方式以及如何监控使用情况。
---

# Docker Offload 使用情况

> **订阅：** Docker Agentic Platform  
> **要求：** Docker Desktop 4.97 或更高版本

Docker Offload 按云沙箱运行的时间计费，作为 Docker Agentic Platform 订阅的一部分。有关订阅和付款信息，请参阅[注册和计费](/agentic-platform/signup)。

## 计费内容

计费从沙箱创建完成时开始，到沙箱开始暂停时停止，无论您是运行 `docker offload stop` 还是沙箱在一段时间没有活动后自行暂停。

沙箱暂停时不计费。暂停的沙箱保留其容器、镜像和卷，因此您可以在会话之间保留工作负载，而无需为空闲时间付费。

默认情况下，沙箱在 5 分钟没有活动后暂停。您可以使用 `--idle-timeout` 更改该时间段。

> [!WARNING]
>
> `--keep-alive` 会关闭空闲检测，因此沙箱会继续运行，计费也会继续，直到您运行 `docker offload stop`。如果您的机器休眠超过沙箱的生存时间，它仍然会暂停，并在 24 小时后暂停。有关更多信息，请参阅[控制沙箱何时暂停](/offload/sandboxes#control-when-your-cloud-sandbox-pauses)。

某些工作负载即使在您停止使用后仍会保持沙箱处于唤醒状态，这意味着它会继续计费。在主机网络上运行的容器会这样做，大量正在运行的容器也会这样做。运行 `docker offload status` 以查看是什么使沙箱保持唤醒状态，并在完成后运行 `docker offload stop`。

## 监控使用情况

要查看正在运行的沙箱及其每小时价格，请打开 [Docker Agentic Platform 控制台](https://agentic-platform.docker.com/)。

### 在控制台中查找沙箱

Docker Offload 创建的沙箱在控制台中显示在您的账户下，名称以 `offload-` 开头。使用该前缀将其与您以其他方式启动的沙箱区分开。

您的使用情况显示沙箱的详细信息，例如其大小、vCPU 和内存。它不会报告 Docker Offload 创建了沙箱，因此名称前缀是识别它的方式。

## 减少使用量

由于您按沙箱运行的时间计费，减少支出的主要方法是在不使用时停止沙箱，并使构建速度更快。有关构建和传输优化，请参阅[优化 Docker Offload 使用](/offload/optimize)。
