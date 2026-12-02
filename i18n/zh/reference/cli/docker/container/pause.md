---
title: docker container pause
description: "暂停一个或多个容器内的所有进程"
---

# docker container pause

**描述：** 暂停一个或多个容器内的所有进程

**用法：** `docker container pause CONTAINER [CONTAINER...]`

**别名：** `docker pause`

## 描述

`docker pause` 命令暂停指定容器中的所有进程。在 Linux 上，这使用 freezer cgroup 来实现。传统上，暂停进程时使用 `SIGSTOP` 信号，这对被暂停的进程是可见的。使用 freezer cgroup，进程不会意识到也无法捕获到它正在被暂停，随后也无法感知到恢复。在 Windows 上，只有 Hyper-V 容器可以被暂停。

有关更多详细信息，请参阅 [freezer cgroup 文档](https://www.kernel.org/doc/Documentation/cgroup-v1/freezer-subsystem.txt)。

## 示例

```console
$ docker pause my_container
```
