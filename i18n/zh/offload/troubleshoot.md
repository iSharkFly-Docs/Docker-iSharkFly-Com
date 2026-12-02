---
title: Docker Offload 故障排除
description: 了解如何排除 Docker Offload 的问题。
---

# Docker Offload 故障排除

> **订阅：** Docker Agentic Platform  
> **要求：** Docker Desktop 4.97 或更高版本

Docker Offload 需要：

- Docker Desktop 4.97 或更高版本
- 身份验证
- 活动的互联网连接
- 没有限制性代理或防火墙阻止到 Docker Cloud 的流量
- Docker Agentic Platform 订阅
- **启用 Docker Offload** 关闭（如果该设置出现在 Docker Desktop 设置中）

## Docker Offload 命令报告错误

由于有两个版本的 Docker Offload，并且一次只能激活一个，因此大多数访问错误来自**启用 Docker Offload** 设置与您的订阅之间的不匹配。使用下表将错误映射到修复。

| 您看到 | 原因 | 修复 |
| --- | --- | --- |
| 当您运行 `docker offload create` 或 `docker --cloud` 时，提示您关闭**启用 Docker Offload** 的消息 | 该设置已打开，因此您的命令使用 Docker Offload v1 | 在**设置** > **Docker Offload** 中关闭**启用 Docker Offload**，然后确认您的账户具有 Docker Agentic Platform 订阅 |
| 没有 Docker Agentic Platform 订阅，带有购买链接 | 您的账户没有涵盖 Docker Offload 的订阅 | [激活订阅](/agentic-platform/signup#activate-cloud-access) |

## 构建或容器未在云中运行

1. 检查是否连接了沙箱：

   ```console
   $ docker offload status
   ```

1. 检查选择了哪个 Docker 上下文。Docker Offload 使用 `docker-cloud` 上下文：

   ```console
   $ docker context ls
   ```

   如果选择的上下文是 `desktop-linux`，您的命令在本地运行。运行 `docker offload create` 进行连接，或在各个命令上传递 `--cloud`。

1. 使用 `docker login` 验证身份验证。如果需要，注销并重新登录：

   ```console
   $ docker logout
   $ docker login
   ```

## Docker 命令报告未知的 --cloud 标志

```console
$ docker run --cloud --rm hello-world
unknown flag: --cloud
```

`--cloud` 是 `docker` 命令上的全局标志，因此它必须位于子命令之前：

```console
$ docker --cloud run --rm hello-world
```

子命令本身不定义 `--cloud`，因此它会拒绝该标志出现在子命令名称之后的任何位置，包括在其他选项之间。这适用于每个子命令。

## 您的容器丢失了

如果 `docker ps -a` 没有显示您期望的容器，请检查选择了哪个上下文。云沙箱中的容器和本地机器上的容器是分开的，每个上下文只显示自己的容器。

要在连接 Docker Offload 时列出本地容器：

```console
$ docker --context desktop-linux ps -a
```

有关更多信息，请参阅[使用本地和云容器](/offload/sandboxes#work-with-local-and-cloud-containers)。

## 您的容器消失了

如果 `docker ps` 和 `docker images` 不列出任何内容，请检查沙箱是否暂停：

```console
$ docker offload status
```

暂停的沙箱保留其容器、镜像和卷，但不列出它们。`docker ps` 和 `docker images` 都不会恢复沙箱。运行需要沙箱的命令，例如 `docker start` 或 `docker logs`，您的容器会再次出现。有关更多信息，请参阅[当沙箱暂停时](/offload/sandboxes#while-your-sandbox-is-paused)。

如果沙箱没有暂停，请检查选择了哪个上下文。请参阅[您的容器丢失了](#your-containers-are-missing)。

## 您的沙箱在您仍在工作时暂停了

默认情况下，沙箱在 5 分钟没有活动后暂停。仅等待远程调用的作业被视为空闲，命令之间的长时间间隔也是如此。

附加的会话或转发的端口仅在数据通过它时才算作活动，因此附加到容器的空闲终端不会使沙箱保持唤醒状态。

提高空闲超时，或为您不想中断的会话关闭空闲检测：

```console
$ docker offload create --idle-timeout 30m
$ docker offload create --keep-alive
```

每台机器都会记住您上次使用的空闲超时，因此您不需要每次都传递标志。使用 `--keep-alive`，沙箱会运行并计费，直到您停止它。有关更多信息，请参阅[控制沙箱何时暂停](/offload/sandboxes#control-when-your-cloud-sandbox-pauses)。

如果 `docker offload create` 报告您的设置未应用，则配置覆盖文件中的 `idle_timeout` 优先于两个标志。

## 您的附加或 exec 会话结束了

暂停会结束附加会话和 exec 会话。沙箱恢复后，使用 `docker attach` 重新附加，或启动新的 `docker exec`。

## 您的沙箱在机器休眠时停止了

空闲检测在连接到沙箱的机器上运行，因此当该机器休眠或离线时不适用。沙箱的生存时间代替适用。Docker Offload 在机器连接时续订生存时间，因此它仅在没有机器连接后才开始倒计时。

要让沙箱在断开连接时存活更长时间，请在创建时设置更长的生存时间：

```console
$ docker offload create --ttl 8h
```

## 两台机器报告不同的空闲时间

这是预期的。连接到沙箱的每台机器都跟踪自己的会话和自己的空闲检测，它们不共享该状态。两台机器报告相同的账户和沙箱 ID。有关更多信息，请参阅[从多台机器连接](/offload/sandboxes#connect-from-more-than-one-machine)。

## 恢复沙箱很慢

暂停需要几分钟才能完成。如果您在沙箱仍在暂停时运行需要沙箱的命令，Docker Offload 会等待暂停完成，然后恢复沙箱。如果暂停花费的时间超过该等待时间，Docker Offload 会告诉您沙箱仍在暂停。稍后再次尝试该命令。

恢复已完成暂停的沙箱不到一分钟。
