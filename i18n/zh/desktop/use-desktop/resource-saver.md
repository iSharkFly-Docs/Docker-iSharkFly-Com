---
title: Docker Desktop 的资源节省模式
description: 了解什么是 Docker Desktop 资源节省模式以及如何配置它
---

# Docker Desktop 的资源节省模式

资源节省模式通过在一段时间内没有容器运行时自动停止 Docker Desktop Linux VM，显著减少 Docker Desktop 在主机上的 CPU 和内存利用率，可节省 2 GB 或更多。默认时间设置为 5 分钟，但可以根据您的需要进行调整。

使用资源节省模式，Docker Desktop 在空闲时使用最少的系统资源，从而帮助您节省笔记本电脑的电池寿命并改善您的多任务处理体验。

> [!NOTE]
>
> 如果您启用了任何 WSL 集成，Docker Desktop 会将其视为持续活动，即使在空闲计时器原本已过期后也不会进入资源节省模式。

## 配置资源节省

资源节省默认启用，但可以通过导航到**设置**中的**资源**选项卡来禁用。您还可以配置空闲计时器，如下所示。

如果可用的值不能满足您的需求，只要值大于 30 秒，您就可以通过更改 Docker Desktop `settings-store.json` 文件中的 `autoPauseTimeoutSeconds` 将其重新配置为任何值：

  - Mac：`~/Library/Group Containers/group.com.docker/settings-store.json`
  - Windows：`C:\Users\[USERNAME]\AppData\Roaming\Docker\settings-store.json`
  - Linux：`~/.docker/desktop/settings-store.json`

重新配置后无需重启 Docker Desktop。

当 Docker Desktop 进入资源节省模式时：
- Docker Desktop 状态栏以及系统托盘中的 Docker 图标上会显示月亮图标。
- 不运行容器的 Docker 命令，例如列出容器镜像或卷，不一定会触发退出资源节省模式，因为 Docker Desktop 可以在不必要地唤醒 Linux VM 的情况下处理此类命令。

> [!NOTE]
>
> Docker Desktop 会在需要时自动退出资源节省模式。
> 导致退出资源节省的命令执行时间会稍长一些（大约 3 到 10 秒），因为 Docker Desktop 会重启 Linux VM。
> 在 Mac 和 Linux 上通常更快，在使用 Hyper-V 的 Windows 上较慢。
> 一旦 Linux VM 重启，后续容器运行将像往常一样立即执行。

## 资源节省模式与暂停

资源节省的优先级高于较旧的暂停功能，这意味着当 Docker Desktop 处于资源节省模式时，不可能手动暂停 Docker Desktop（这也没有意义，因为资源节省实际上会停止 Docker Desktop Linux VM）。一般来说，我们建议保持资源节省启用，而不是禁用它并使用手动暂停功能，因为这会带来更好的 CPU 和内存节省效果。

## Windows 上的资源节省模式

资源节省在带有 WSL 的 Windows 上的工作方式略有不同。它不是停止 WSL VM，而是仅暂停 `docker-desktop` WSL 发行版内的 Docker Engine。这是因为在 WSL 中，所有 WSL 发行版共享一个 Linux VM，因此 Docker Desktop 无法停止 Linux VM（即 WSL Linux VM 不归 Docker Desktop 所有）。因此，资源节省会减少 WSL 上的 CPU 利用率，但不会减少 Docker 的内存利用率。

要减少 WSL 上的内存利用率，请启用 WSL 的 `autoMemoryReclaim` 功能，如 [Docker Desktop WSL 文档](/desktop/features/wsl/)中所述。最后，由于 Docker Desktop 不会在 WSL 上停止 Linux VM，因此退出资源节省模式是立即的（没有退出延迟）。
