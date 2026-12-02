---
title: docker network disconnect
description: 将容器从网络断开
---

# docker network disconnect

**描述：** 将容器从网络断开

**用法：** `docker network disconnect [OPTIONS] NETWORK CONTAINER`

## 描述

将容器从网络断开。容器必须正在运行才能将其从网络断开。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 强制将容器从网络断开 |

## 示例

```console
$ docker network disconnect multi-host-network container1
```
