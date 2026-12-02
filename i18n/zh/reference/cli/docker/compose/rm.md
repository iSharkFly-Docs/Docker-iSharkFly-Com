---
title: docker compose rm
description: 删除已停止的服务容器
---

# docker compose rm

**描述：** 删除已停止的服务容器

**用法：** `docker compose rm [OPTIONS] [SERVICE...]`

## 描述

删除已停止的服务容器。

默认情况下，不会删除附加到容器的匿名卷。您可以使用 `-v` 覆盖此行为。
要列出所有卷，请使用 `docker volume ls`。

任何不在卷中的数据都将丢失。

在不带选项的情况下运行该命令也会删除由 `docker compose run` 创建的一次性容器：

```console
$ docker compose rm
Going to remove djangoquickstart_web_run_1
Are you sure? [yN] y
Removing djangoquickstart_web_run_1 ... done
```

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 不询问确认删除 |
| `-s`, `--stop` |  | 在删除之前先停止容器（如果需要） |
| `-v`, `--volumes` |  | 删除附加到容器的任何匿名卷 |
