---
title: docker compose top
description: 显示运行中的进程
---

# docker compose top

**描述：** 显示运行中的进程

**用法：** `docker compose top [SERVICES...]`

## 描述

显示运行中的进程

## 示例

```console
$ docker compose top
example_foo_1
UID    PID      PPID     C    STIME   TTY   TIME       CMD
root   142353   142331   2    15:33   ?     00:00:00   ping localhost -c 5
```
