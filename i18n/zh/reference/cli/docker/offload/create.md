---
title: docker offload create
description: 创建 Docker Offload 云沙盒
---

# docker offload create

**描述：** 创建 Docker Offload 云沙盒

**用法：** `docker offload create [OPTIONS]`

## 描述

创建 Docker Offload 云沙盒。

当 Docker Desktop 设置中的 **Enable Docker Offload** 关闭或未显示时，此命令可用。如果该设置已开启，系统会要求您在继续之前将其关闭。

如果您的账户已存在沙盒，`create` 会连接到它而不是创建第二个，如果沙盒已暂停则会恢复它。

沙盒在空闲超时后会暂停，默认为 5 分钟（除非您设置了其他值）：没有任何工作在其中运行，也没有命令、构建或拉取正在进行。暂停会保留其容器，需要沙盒的 docker 命令（如 `run`、`start` 或 `attach`）会恢复它。暂停会切断附加的会话；使用 `docker attach` 重新附加。Exec 会话需要重新启动。

使用 `--idle-timeout` 设置空闲超时，至少 1 分钟，或使用 `--keep-alive` 关闭暂停。任一设置都会立即应用于已运行的沙盒，并为该机器上的沙盒保留；新沙盒从 5 分钟开始。保持活动的沙盒会一直运行直到您停止它，但如果此机器休眠超过其 `--ttl`，或 24 小时后仍会暂停。

`--cpus`、`--memory` 和 `--ttl` 仅在创建沙盒时应用。如果沙盒已在运行，它们不会被应用，`create` 会告诉您。要调整大小，请使用 `--recreate` 重新创建，这会删除沙盒及其上的所有内容。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cpus` |  | 新沙盒的 CPU 数量：1、2、4、8 或 16 |
| `--idle-timeout` |  | 沙盒暂停前的空闲时间，格式如 30m（默认 5m，最小 1m，0 表示 --keep-alive） |
| `--keep-alive` |  | 永不因空闲而暂停沙盒 |
| `--memory` |  | 新沙盒的内存，格式如 16g |
| `--recreate` |  | 如果沙盒大小与请求的不同，则重新创建沙盒。删除旧沙盒及其上的所有内容。 |
| `--timeout` | `15m0s` | 等待沙盒准备就绪的时间 |
| `--ttl` |  | 在守护进程停止续订后（例如此机器休眠或离线）沙盒继续运行的时间，格式如 4h |

## 示例

### 创建沙盒并连接到它

```console
$ docker offload create
```

### 创建具有选定大小和生命周期的沙盒

```console
$ docker offload create --cpus 8 --memory 16g --ttl 4h
```

### 更改空闲超时

立即应用于已运行的沙盒：

```console
$ docker offload create --idle-timeout 30m
```

### 保持沙盒唤醒

沙盒会运行并计费，直到您停止它：

```console
$ docker offload create --keep-alive
```
