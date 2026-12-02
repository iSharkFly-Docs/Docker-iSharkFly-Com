---
title: docker container stop
description: "停止一个或多个运行中的容器"
---

# docker container stop

**描述：** 停止一个或多个运行中的容器

**用法：** `docker container stop [OPTIONS] CONTAINER [CONTAINER...]`

**别名：** `docker stop`

## 描述

容器内的主进程将收到 `SIGTERM` 信号，在宽限期后会收到 `SIGKILL` 信号。可以通过容器 Dockerfile 中的 `STOPSIGNAL` 指令或 `docker run` 和 `docker create` 的 `--stop-signal` 选项来更改第一个信号。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-s`, `--signal` |  | 要发送到容器的信号 |
| `-t`, `--timeout` |  | 终止容器前等待的秒数 |

## 示例

```console
$ docker stop my_container
```

### 使用信号停止容器 (-s, --signal) {#signal}

`--signal` 标志向容器发送系统调用信号以退出。此信号可以是格式为 `SIG<NAME>` 的信号名称，例如 `SIGKILL`，也可以是与内核系统调用表中位置对应的无符号数字，例如 `9`。请参阅 [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html) 获取可用信号。

默认使用的信号由镜像的 [`StopSignal`](https://github.com/opencontainers/image-spec/blob/v1.1.0/config.md) 定义，可以在构建镜像时通过 [`STOPSIGNAL`](/reference/dockerfile#stopsignal) Dockerfile 指令设置，或在创建容器时使用 [`--stop-signal`](/reference/cli/docker/container/run#stop-signal) 选项配置。如果容器没有配置信号，则使用 `SIGTERM` 作为默认值。

### 使用超时停止容器 (-t, --timeout) {#timeout}

`--timeout` 标志设置发送预定义信号（参见 [`--signal`](#signal)）后等待容器停止的秒数。如果容器在超时后仍未退出，它将被 `SIGKILL` 信号强制终止。

如果将 `--timeout` 设置为 `-1`，则不应用超时，守护进程将无限期等待容器退出。

默认超时可以在创建容器时使用 [`--stop-timeout`](/reference/cli/docker/container/run#stop-timeout) 选项指定。如果容器没有配置默认值，则由守护进程确定默认值，Linux 容器为 10 秒，Windows 容器为 30 秒。
