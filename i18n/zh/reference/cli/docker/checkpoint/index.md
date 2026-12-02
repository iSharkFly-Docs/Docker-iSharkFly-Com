---
title: docker checkpoint
description: 管理检查点
---

# docker checkpoint

**描述：** 管理检查点

**用法：** `docker checkpoint`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈,因为它们的功能或设计可能在版本之间发生变化而不发出警告,或者可能在未来版本中完全删除。

## 描述

检查点和恢复是一个实验性功能,允许您通过指定检查点来冻结正在运行的容器,这会将容器状态转换为磁盘上的文件集合。稍后,容器可以从冻结的点恢复。

这是使用名为 [CRIU](https://criu.org) 的工具实现的,该工具是此功能的外部依赖项。有关 Docker 中检查点和恢复历史的良好概述,可以参阅这篇 [Kubernetes 博客文章](https://kubernetes.io/blog/2015/07/how-did-quake-demo-from-dockercon-work/)。

### 安装 CRIU

如果您使用 Debian 系统,可以添加 CRIU PPA 并使用 `apt-get` [从 CRIU launchpad](https://launchpad.net/~criu/+archive/ubuntu/ppa) 安装。

或者,您可以[从源代码构建 CRIU](https://criu.org/Installation)。

您需要至少 2.0 版本的 CRIU 才能在 Docker 中运行检查点和恢复。

### 检查点和恢复的用例

此功能目前专注于检查点和恢复的单主机用例。以下是几个示例:

- 重启主机而不停止/启动容器
- 加快启动缓慢的应用程序的启动时间
- 将进程"倒回"到较早的时间点
- 对运行中的进程进行"取证调试"

检查点和恢复在 Docker 之外的另一个主要用例是将服务器从一台机器实时迁移到另一台机器。这在当前实现中是可能的,但目前不是优先事项(因此工作流程没有为该任务进行优化)。

### 使用检查点和恢复

引入了一个新的顶级命令 `docker checkpoint`,包含三个子命令:

- `docker checkpoint create` (创建新检查点)
- `docker checkpoint ls` (列出现有检查点)
- `docker checkpoint rm` (删除现有检查点)

此外,向 `docker container start` 命令添加了 `--checkpoint` 标志。

`docker checkpoint create` 的选项:

```console
Usage:  docker checkpoint create [OPTIONS] CONTAINER CHECKPOINT

Create a checkpoint from a running container

  --leave-running=false    Leave the container running after checkpoint
  --checkpoint-dir         Use a custom checkpoint storage directory
```

恢复容器:

```console
Usage:  docker start --checkpoint CHECKPOINT_ID [OTHER OPTIONS] CONTAINER
```

使用检查点和恢复容器的示例:

```console
$ docker run --security-opt=seccomp:unconfined --name cr -d busybox /bin/sh -c 'i=0; while true; do echo $i; i=$(expr $i + 1); sleep 1; done'
abc0123

$ docker checkpoint create cr checkpoint1

# <稍后>
$ docker start --checkpoint checkpoint1 cr
abc0123
```

此进程只是将递增计数器记录到 stdout。如果您在运行/检查点/恢复之间运行 `docker logs`,您应该看到计数器在进程运行时增加,在冻结时停止,并在恢复后从中断的地方继续。

### 已知限制

`seccomp` 仅在非常新的内核中由 CRIU 支持。

不支持外部终端(即 `docker run -t ..`)。如果您尝试为具有外部终端的容器创建检查点,它将失败:

```console
$ docker checkpoint create cr checkpoint1
Error response from daemon: Cannot checkpoint container c1: rpc error: code = 2 desc = exit status 1: "criu failed: type NOTIFY errno 0\nlog file: /var/lib/docker/containers/eb62ebdbf237ce1a8736d2ae3c7d88601fc0a50235b0ba767b559a1f3c5a600b/checkpoints/checkpoint1/criu.work/dump.log\n"

$ cat /var/lib/docker/containers/eb62ebdbf237ce1a8736d2ae3c7d88601fc0a50235b0ba767b559a1f3c5a600b/checkpoints/checkpoint1/criu.work/dump.log
Error (mount.c:740): mnt: 126:./dev/console doesn't have a proper root mount
```

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker checkpoint create`](/reference/cli/docker/checkpoint/create) | 从正在运行的容器创建检查点 |
| [`docker checkpoint ls`](/reference/cli/docker/checkpoint/ls) | 列出容器的检查点 |
| [`docker checkpoint rm`](/reference/cli/docker/checkpoint/rm) | 删除检查点 |
