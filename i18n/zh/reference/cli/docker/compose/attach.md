---
title: docker compose attach
description: 将本地标准输入、输出和错误流附加到服务的运行容器
---

# docker compose attach

**描述：** 将本地标准输入、输出和错误流附加到服务的运行容器


**用法：** `docker compose attach [OPTIONS] SERVICE`

## 描述

将本地标准输入、输出和错误流附加到服务的运行容器


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--detach-keys` |  | 覆盖从容器分离的键序列。 |
| `--index` |  | 如果服务有多个副本，则指定容器的索引。 |
| `--no-stdin` |  | 不附加 STDIN |
| `--sig-proxy` | `true` | 将所有接收到的信号代理到进程 |
