---
title: docker container start
description: "启动一个或多个已停止的容器"
---

# docker container start

**描述：** 启动一个或多个已停止的容器

**用法：** `docker container start [OPTIONS] CONTAINER [CONTAINER...]`

**别名：** `docker start`

## 描述

启动一个或多个已停止的容器

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--attach` |  | 附加 STDOUT/STDERR 并转发信号 |
| `--checkpoint` |  | **实验性（守护进程）** 从此检查点恢复 |
| `--checkpoint-dir` |  | **实验性（守护进程）** 使用自定义检查点存储目录 |
| `--detach-keys` |  | 覆盖用于分离容器的键序列 |
| `-i`, `--interactive` |  | 附加容器的 STDIN |

## 示例

```console
$ docker start my_container
```
