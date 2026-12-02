---
title: docker container port
description: "列出容器的端口映射或特定映射"
---

# docker container port

**描述：** 列出容器的端口映射或特定映射

**用法：** `docker container port CONTAINER [PRIVATE_PORT[/PROTO]]`

**别名：** `docker port`

## 描述

列出容器的端口映射或特定映射

## 示例

### 显示所有映射的端口

您可以通过不指定 `PRIVATE_PORT` 来查找所有映射的端口，或者只查找特定的映射：

```console
$ docker ps

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS                                            NAMES
b650456536c7        busybox:latest      top                 54 minutes ago      Up 54 minutes       0.0.0.0:1234->9876/tcp, 0.0.0.0:4321->7890/tcp   test

$ docker port test

7890/tcp -> 0.0.0.0:4321
9876/tcp -> 0.0.0.0:1234

$ docker port test 7890/tcp

0.0.0.0:4321

$ docker port test 7890/udp

2014/06/24 11:53:36 Error: No public port '7890/udp' published for test

$ docker port test 7890

0.0.0.0:4321
```
