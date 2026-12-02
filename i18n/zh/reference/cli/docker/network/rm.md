---
title: docker network rm
description: 移除一个或多个网络
---

# docker network rm

**描述：** 移除一个或多个网络

**用法：** `docker network rm NETWORK [NETWORK...]`

**别名：** `docker network remove`

## 描述

通过名称或标识符移除一个或多个网络。要移除网络，必须先断开连接到该网络的所有容器。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 如果网络不存在则不报错 |

## 示例

### 移除网络

要移除名为 'my-network' 的网络：

```console
$ docker network rm my-network
```

### 移除多个网络

要在单个 `docker network rm` 命令中删除多个网络，请提供多个网络名称或 ID。以下示例删除 ID 为 `3695c422697f` 的网络和名为 `my-network` 的网络：

```console
$ docker network rm 3695c422697f my-network
```

当您指定多个网络时，命令会依次尝试删除每个网络。如果删除一个网络失败，命令会继续列表中的下一个并尝试删除它。命令会报告每次删除的成功或失败。
