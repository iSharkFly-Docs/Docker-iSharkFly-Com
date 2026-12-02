---
title: docker container unpause
description: "恢复一个或多个容器内的所有进程"
---

# docker container unpause

**描述：** 恢复一个或多个容器内的所有进程

**用法：** `docker container unpause CONTAINER [CONTAINER...]`

**别名：** `docker unpause`

## 描述

`docker unpause` 命令恢复指定容器中所有被暂停的进程。在 Linux 上，这通过使用 freezer cgroup 来实现。

有关更多详细信息，请参阅 [freezer cgroup 文档](https://www.kernel.org/doc/Documentation/cgroup-v1/freezer-subsystem.txt)。

## 示例

```console
$ docker unpause my_container
my_container
```
