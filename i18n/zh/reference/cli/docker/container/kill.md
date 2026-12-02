---
title: docker container kill
description: "终止一个或多个运行中的容器"
---

# docker container kill

**描述：** 终止一个或多个运行中的容器

**用法：** `docker container kill [OPTIONS] CONTAINER [CONTAINER...]`

**别名：** `docker kill`

## 描述

`docker kill` 子命令用于终止一个或多个容器。默认情况下，会向容器内的主进程发送 `SIGKILL` 信号，或者发送通过 `--signal` 选项指定的信号。您可以通过容器的 ID、ID 前缀或名称来引用容器。

`--signal` 标志设置要发送到容器的系统调用信号。此信号可以是格式为 `SIG<NAME>` 的信号名称，例如 `SIGINT`，也可以是与内核系统调用表中位置对应的无符号数字，例如 `2`。

虽然默认信号（`SIGKILL`）会终止容器，但通过 `--signal` 设置的信号可能是非终止信号，这取决于容器的主进程。例如，在大多数情况下，`SIGHUP` 信号是非终止信号，容器在接收到该信号后会继续运行。

> [!NOTE]
> 以 *shell* 形式运行的 `ENTRYPOINT` 和 `CMD` 会作为 `/bin/sh -c` 的子进程运行，该进程不会传递信号。这意味着可执行文件不是容器的 PID 1，不会接收 Unix 信号。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-s`, `--signal` |  | 要发送到容器的信号 |

## 示例

### 向容器发送 KILL 信号

以下示例向名为 `my_container` 的容器发送默认的 `SIGKILL` 信号：

```console
$ docker kill my_container
```

### 向容器发送自定义信号 (--signal) {#signal}

以下示例向名为 `my_container` 的容器发送 `SIGHUP` 信号：

```console
$ docker kill --signal=SIGHUP  my_container
```

您可以通过 _名称_ 或 _数字_ 来指定自定义信号。`SIG` 前缀是可选的，因此以下示例是等效的：

```console
$ docker kill --signal=SIGHUP my_container
$ docker kill --signal=HUP my_container
$ docker kill --signal=1 my_container
```

有关标准 Linux 信号的列表，请参阅 [`signal(7)`](https://man7.org/linux/man-pages/man7/signal.7.html) 手册页。
