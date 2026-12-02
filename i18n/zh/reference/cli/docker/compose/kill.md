---
title: docker compose kill
description: 强制停止服务容器
---

# docker compose kill

**描述：** 强制停止服务容器

**用法：** `docker compose kill [OPTIONS] [SERVICE...]`

## 描述

通过发送 `SIGKILL` 信号强制停止正在运行的容器。可选择性地传递信号，例如：

```console
$ docker compose kill -s SIGINT
```

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--remove-orphans` |  | 删除 Compose 文件中未定义的服务的容器 |
| `-s`, `--signal` | `SIGKILL` | 要发送到容器的信号 |
