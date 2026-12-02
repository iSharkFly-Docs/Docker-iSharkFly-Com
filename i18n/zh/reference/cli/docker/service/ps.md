---
title: docker service ps
description: 列出一个或多个服务的任务
---

# docker service ps

**描述:** 列出一个或多个服务的任务

**用法:** `docker service ps [OPTIONS] SERVICE [SERVICE...]`

**编排器:** Swarm

## 描述

列出作为指定服务的一部分运行的任务。

> [!NOTE]
> 这是一个集群管理命令,必须在 swarm 管理节点上执行。要了解管理节点和工作节点,请参阅文档中的
> [Swarm 模式章节](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--filter` |  | 根据提供的条件过滤输出 |
| `--format` |  | 使用 Go 模板美化打印任务 |
| `--no-resolve` |  | 不要将 ID 映射到名称 |
| `--no-trunc` |  | 不截断输出 |
| `-q`, `--quiet` |  | 仅显示任务 ID |

## 示例

### 列出作为服务一部分的任务

以下命令显示作为 `redis` 服务一部分的所有任务:

```console
$ docker service ps redis

ID             NAME      IMAGE        NODE      DESIRED STATE  CURRENT STATE          ERROR  PORTS
0qihejybwf1x   redis.1   redis:7.4.0  manager1  Running        Running 8 seconds
bk658fpbex0d   redis.2   redis:7.4.0  worker2   Running        Running 9 seconds
5ls5s5fldaqg   redis.3   redis:7.4.0  worker1   Running        Running 9 seconds
8ryt076polmc   redis.4   redis:7.4.0  worker1   Running        Running 9 seconds
1x0v8yomsncd   redis.5   redis:7.4.0  manager1  Running        Running 8 seconds
71v7je3el7rr   redis.6   redis:7.4.0  worker2   Running        Running 9 seconds
4l3zm9b7tfr7   redis.7   redis:7.4.0  worker2   Running        Running 9 seconds
9tfpyixiy2i7   redis.8   redis:7.4.0  worker1   Running        Running 9 seconds
3w1wu13yupln   redis.9   redis:7.4.0  manager1  Running        Running 8 seconds
8eaxrb2fqpbn   redis.10  redis:7.4.0  manager1  Running        Running 8 seconds
```

除了运行的任务之外,输出还显示任务历史记录。例如,在更新服务以使用 `redis:7.4.1` 镜像后,输出可能如下所示:

```console
$ docker service ps redis

ID            NAME         IMAGE        NODE      DESIRED STATE  CURRENT STATE                   ERROR  PORTS
50qe8lfnxaxk  redis.1      redis:7.4.1  manager1  Running        Running 6 seconds ago
ky2re9oz86r9   \_ redis.1  redis:7.4.0  manager1  Shutdown       Shutdown 8 seconds ago
3s46te2nzl4i  redis.2      redis:7.4.1  worker2   Running        Running less than a second ago
nvjljf7rmor4   \_ redis.2  redis:7.4.1  worker2   Shutdown       Rejected 23 seconds ago        "No such image: redis@sha256:6…"
vtiuz2fpc0yb   \_ redis.2  redis:7.4.0  worker2   Shutdown       Shutdown 1 second ago
jnarweeha8x4  redis.3      redis:7.4.1  worker1   Running        Running 3 seconds ago
vs448yca2nz4   \_ redis.3  redis:7.4.0  worker1   Shutdown       Shutdown 4 seconds ago
jf1i992619ir  redis.4      redis:7.4.1  worker1   Running        Running 10 seconds ago
blkttv7zs8ee   \_ redis.4  redis:7.4.0  worker1   Shutdown       Shutdown 11 seconds ago
```

任务历史记录中的项目数量由初始化 swarm 时设置的 `--task-history-limit` 选项确定。您可以使用 [`docker swarm update`](/reference/cli/docker/swarm/update) 命令更改任务历史记录保留限制。

部署服务时,docker 解析服务镜像的摘要,并将服务固定到该摘要。摘要默认不显示,但如果使用 `--no-trunc`,则会打印。`--no-trunc` 选项还显示未截断的任务 ID 和错误消息,如以下示例所示:

```console
$ docker service ps --no-trunc redis

ID                          NAME         IMAGE                                                                                NODE      DESIRED STATE  CURRENT STATE            ERROR                                                                                           PORTS
50qe8lfnxaxksi9w2a704wkp7   redis.1      redis:7.4.1@sha256:6a692a76c2081888b589e26e6ec835743119fe453d67ecf03df7de5b73d69842  manager1  Running        Running 5 minutes ago
ky2re9oz86r9556i2szb8a8af   \_ redis.1   redis:7.4.0@sha256:f8829e00d95672c48c60f468329d6693c4bdd28d1f057e755f8ba8b40008682e  worker2   Shutdown       Shutdown 5 minutes ago
bk658fpbex0d57cqcwoe3jthu   redis.2      redis:7.4.1@sha256:6a692a76c2081888b589e26e6ec835743119fe453d67ecf03df7de5b73d69842  worker2   Running        Running 5 seconds
nvjljf7rmor4htv7l8rwcx7i7   \_ redis.2   redis:7.4.1@sha256:6a692a76c2081888b589e26e6ec835743119fe453d67ecf03df7de5b73d69842  worker2   Shutdown       Rejected 5 minutes ago   "No such image: redis@sha256:6a692a76c2081888b589e26e6ec835743119fe453d67ecf03df7de5b73d69842"
```

### 过滤 (--filter) {#filter}

过滤标志 (`-f` 或 `--filter`) 的格式为 `key=value` 对。如果有多个过滤器,则传递多个标志(例如 `--filter "foo=bar" --filter "bif=baz"`)。多个过滤器标志组合为 `OR` 过滤器。例如,`-f name=redis.1 -f name=redis.7` 返回 `redis.1` 和 `redis.7` 任务。

当前支持的过滤器有:

* [id](#id)
* [name](#name)
* [node](#node)
* [desired-state](#desired-state)


#### id

`id` 过滤器匹配任务 ID 的全部或前缀。

```console
$ docker service ps -f "id=8" redis

ID             NAME      IMAGE        NODE      DESIRED STATE  CURRENT STATE      ERROR  PORTS
8ryt076polmc   redis.4   redis:7.4.1  worker1   Running        Running 9 seconds
8eaxrb2fqpbn   redis.10  redis:7.4.1  manager1  Running        Running 8 seconds
```

#### name

`name` 过滤器匹配任务名称。

```console
$ docker service ps -f "name=redis.1" redis

ID            NAME     IMAGE        NODE      DESIRED STATE  CURRENT STATE      ERROR  PORTS
qihejybwf1x5  redis.1  redis:7.4.1  manager1  Running        Running 8 seconds
```


#### node

`node` 过滤器匹配节点名称或节点 ID。

```console
$ docker service ps -f "node=manager1" redis

ID            NAME      IMAGE        NODE      DESIRED STATE  CURRENT STATE      ERROR  PORTS
0qihejybwf1x  redis.1   redis:7.4.1  manager1  Running        Running 8 seconds
1x0v8yomsncd  redis.5   redis:7.4.1  manager1  Running        Running 8 seconds
3w1wu13yupln  redis.9   redis:7.4.1  manager1  Running        Running 8 seconds
8eaxrb2fqpbn  redis.10  redis:7.4.1  manager1  Running        Running 8 seconds
```

#### desired-state

`desired-state` 过滤器可以采用值 `running`、`shutdown` 或 `accepted`。

### 格式化输出 (--format) {#format}

格式化选项 (`--format`) 使用 Go 模板美化打印任务输出。

Go 模板的有效占位符如下:

| 占位符     | 描述                                                      |
|-----------------|------------------------------------------------------------------|
| `.ID`           | 任务 ID                                                          |
| `.Name`         | 任务名称                                                        |
| `.Image`        | 任务镜像                                                       |
| `.Node`         | 节点 ID                                                          |
| `.DesiredState` | 任务的期望状态 (`running`, `shutdown`, 或 `accepted`) |
| `.CurrentState` | 任务的当前状态                                        |
| `.Error`        | 错误                                                            |
| `.Ports`        | 任务发布的端口                                             |

使用 `--format` 选项时,`service ps` 命令将完全按照模板声明输出数据,或者在使用 `table` 指令时,也包括列标题。

以下示例使用不带标题的模板,并输出所有任务的 `Name` 和 `Image` 条目,用冒号 (`:`) 分隔:

```console
$ docker service ps --format "{{.Name}}: {{.Image}}" top

top.1: busybox
top.2: busybox
top.3: busybox
```
