---
title: docker offload rm
description: 移除 Docker Offload 云沙盒
---

# docker offload rm

**描述：** 移除 Docker Offload 云沙盒

**用法：** `docker offload rm [OPTIONS]`

## 描述

云沙盒及其中的所有内容都会被删除，无论是运行中还是暂停状态。账户上的每台机器都使用同一个沙盒，因此 `rm` 会为所有机器删除它。要保留沙盒以备后用，请改用 `docker offload stop`。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 不询问确认直接移除 |

## 示例

### 移除沙盒

首先询问确认：

```console
$ docker offload rm
```

### 不确认直接移除沙盒

```console
$ docker offload rm --force
```
