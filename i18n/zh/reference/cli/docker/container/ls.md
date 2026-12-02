---
title: docker container ls
description: "列出容器"
---

# docker container ls

**描述：** 列出容器

**用法：** `docker container ls [OPTIONS]`

**别名：** `docker container list`、`docker container ps`、`docker ps`

## 描述

列出容器

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all` |  | 显示所有容器（默认仅显示运行中的容器） |
| `-f`, `--filter` |  | 根据提供的条件过滤输出 |
| `--format` |  | 使用自定义模板格式化输出：<br>'table': 以表格格式打印输出，包含列标题（默认）<br>'table TEMPLATE': 使用给定的 Go 模板以表格格式打印输出<br>'json': 以 JSON 格式打印<br>'TEMPLATE': 使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `-n`, `--last` | `-1` | 显示最近创建的 n 个容器（包括所有状态） |
| `-l`, `--latest` |  | 显示最近创建的容器（包括所有状态） |
| `--no-trunc` |  | 不截断输出 |
| `-q`, `--quiet` |  | 仅显示容器 ID |
| `-s`, `--size` |  | 显示总文件大小 |

## 示例

### 不截断输出 (--no-trunc) {#no-trunc}

运行 `docker ps --no-trunc` 显示 2 个链接的容器。

```console
$ docker ps --no-trunc

CONTAINER ID                                                     IMAGE                        COMMAND                CREATED              STATUS              PORTS               NAMES
ca5534a51dd04bbcebe9b23ba05f389466cf0c190f1f8f182d7eea92a9671d00 ubuntu:24.04                 bash                   17 seconds ago       Up 16 seconds       3300-3310/tcp       webapp
9ca9747b233100676a48cc7806131586213fa5dab86dd1972d6a8732e3a84a4d crosbymichael/redis:latest   /redis-server --dir    33 minutes ago       Up 33 minutes       6379/tcp            redis,webapp/db
```

### 显示运行中和已停止的容器 (-a, --all) {#all}

`docker ps` 命令默认仅显示运行中的容器。要查看所有容器，请使用 `--all`（或 `-a`）标志：

```console
$ docker ps -a
```

`docker ps` 会将暴露的端口分组到单个范围内（如果可能）。例如，暴露 TCP 端口 `100, 101, 102` 的容器在 `PORTS` 列中显示为 `100-102/tcp`。

### 显示容器的磁盘使用情况 (--size) {#size}

`docker ps --size`（或 `-s`）命令为每个容器显示两个不同的磁盘大小：

```console
$ docker ps --size

CONTAINER ID   IMAGE          COMMAND                  CREATED        STATUS       PORTS   NAMES        SIZE
e90b8831a4b8   nginx          "/bin/bash -c 'mkdir "   11 weeks ago   Up 4 hours           my_nginx     35.58 kB (virtual 109.2 MB)
00c6131c5e30   telegraf:1.5   "/entrypoint.sh"         11 weeks ago   Up 11 weeks          my_telegraf  0 B (virtual 209.5 MB)
```
  * "size" 信息显示每个容器用于 _可写_ 层的磁盘数据量
  * "virtual size" 是容器使用的只读 _镜像_ 数据和可写层所使用的总磁盘空间量。

有关更多信息，请参阅[磁盘上的容器大小](/engine/storage/drivers/#container-size-on-disk)部分。

### 过滤 (--filter) {#filter}

`--filter`（或 `-f`）标志的格式为 `key=value` 对。如果有多个过滤器，则传递多个标志（例如 `--filter "foo=bar" --filter "bif=baz"`）。

当前支持的过滤器有：

| 过滤器 | 描述 |
|:----------------------|:-------------------------------------------------------------------------------------------------------------------------------------|
| `id`                  | 容器的 ID |
| `name`                | 容器的名称 |
| `label`               | 表示键或键值对的任意字符串。表示为 `<key>` 或 `<key>=<value>` |
| `exited`              | 表示容器退出代码的整数。仅与 `--all` 一起使用时有效。 |
| `status`              | `created`、`restarting`、`running`、`removing`、`paused`、`exited` 或 `dead` 之一 |
| `ancestor`            | 过滤共享给定镜像作为祖先的容器。表示为 `<image-name>[:<tag>]`、`<image id>` 或 `<image@digest>` |
| `before` 或 `since`   | 过滤在给定容器 ID 或名称之前或之后创建的容器 |
| `volume`              | 过滤挂载了给定卷或绑定挂载的运行中容器。 |
| `network`             | 过滤连接到给定网络的运行中容器。 |
| `publish` 或 `expose` | 过滤发布或暴露给定端口的容器。表示为 `<port>[/<proto>]` 或 `<startport-endport>/[<proto>]` |
| `health`              | 根据健康检查状态过滤容器。`starting`、`healthy`、`unhealthy` 或 `none` 之一。 |
| `isolation`           | 仅限 Windows 守护进程。`default`、`process` 或 `hyperv` 之一。 |
| `is-task`             | 过滤作为服务"任务"的容器。布尔选项（`true` 或 `false`） |

#### label

`label` 过滤器根据是否存在 `label` 或 `label` 及其值来匹配容器。

以下过滤器匹配具有 `color` 标签的容器，无论其值如何。

```console
$ docker ps --filter "label=color"

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS               NAMES
673394ef1d4c        busybox             "top"               47 seconds ago      Up 45 seconds                           nostalgic_shockley
d85756f57265        busybox             "top"               52 seconds ago      Up 51 seconds                           high_albattani
```

以下过滤器匹配具有 `color` 标签且值为 `blue` 的容器。

```console
$ docker ps --filter "label=color=blue"

CONTAINER ID        IMAGE               COMMAND             CREATED              STATUS              PORTS               NAMES
d85756f57265        busybox             "top"               About a minute ago   Up About a minute                       high_albattani
```

#### name

`name` 过滤器匹配容器名称的全部或部分。

以下过滤器匹配所有名称包含 `nostalgic_stallman` 字符串的容器。

```console
$ docker ps --filter "name=nostalgic_stallman"

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS               NAMES
9b6247364a03        busybox             "top"               2 minutes ago       Up 2 minutes                            nostalgic_stallman
```

您可以按名称中的子字符串进行过滤，如下所示：

```console
$ docker ps --filter "name=nostalgic"

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS               NAMES
715ebfcee040        busybox             "top"               3 seconds ago       Up 1 second                             i_am_nostalgic
9b6247364a03        busybox             "top"               7 minutes ago       Up 7 minutes                            nostalgic_stallman
673394ef1d4c        busybox             "top"               38 minutes ago      Up 38 minutes                           nostalgic_shockley
```

#### exited

`exited` 过滤器按退出状态代码匹配容器。例如，要过滤成功退出的容器：

```console
$ docker ps -a --filter 'exited=0'

CONTAINER ID        IMAGE             COMMAND                CREATED             STATUS                   PORTS                      NAMES
ea09c3c82f6e        registry:latest   /srv/run.sh            2 weeks ago         Exited (0) 2 weeks ago   127.0.0.1:5000->5000/tcp   desperate_leakey
106ea823fe4e        fedora:latest     /bin/sh -c 'bash -l'   2 weeks ago         Exited (0) 2 weeks ago                              determined_albattani
48ee228c9464        fedora:20         bash                   2 weeks ago         Exited (0) 2 weeks ago                              tender_torvalds
```

#### 按退出信号过滤

您可以使用过滤器定位以状态 `137` 退出的容器，这意味着它们被 `SIGKILL(9)` 终止。

```console
$ docker ps -a --filter 'exited=137'

CONTAINER ID        IMAGE               COMMAND                CREATED             STATUS                       PORTS               NAMES
b3e1c0ed5bfe        ubuntu:latest       "sleep 1000"           12 seconds ago      Exited (137) 5 seconds ago                       grave_kowalevski
a2eb5558d669        redis:latest        "/entrypoint.sh redi   2 hours ago         Exited (137) 2 hours ago                         sharp_lalande
```

以下任何事件都会导致 `137` 状态：

* 容器的 `init` 进程被手动终止
* `docker kill` 终止容器
* Docker 守护进程重启，这会终止所有运行中的容器

#### status

`status` 过滤器按状态匹配容器。容器状态的可能值为：

| 状态 | 描述 |
| :----------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `created`    | 从未启动过的容器。 |
| `running`    | 运行中的容器，由 `docker start` 或 `docker run` 启动。 |
| `paused`     | 已暂停的容器。参见 `docker pause`。 |
| `restarting` | 由于该容器指定的重启策略而正在启动的容器。 |
| `exited`     | 不再运行的容器。例如，容器内的进程已完成，或者使用 `docker stop` 命令停止了容器。 |
| `removing`   | 正在被删除过程中的容器。参见 `docker rm`。 |
| `dead`       | "僵死"容器；例如，由于外部进程占用资源而只被部分删除的容器。`dead` 容器无法（重新）启动，只能删除。 |

例如，要过滤 `running` 容器：

```console
$ docker ps --filter status=running

CONTAINER ID        IMAGE                  COMMAND             CREATED             STATUS              PORTS               NAMES
715ebfcee040        busybox                "top"               16 minutes ago      Up 16 minutes                           i_am_nostalgic
d5c976d3c462        busybox                "top"               23 minutes ago      Up 23 minutes                           top
9b6247364a03        busybox                "top"               24 minutes ago      Up 24 minutes                           nostalgic_stallman
```

要过滤 `paused` 容器：

```console
$ docker ps --filter status=paused

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS                      PORTS               NAMES
673394ef1d4c        busybox             "top"               About an hour ago   Up About an hour (Paused)                       nostalgic_shockley
```

#### ancestor

`ancestor` 过滤器根据容器的镜像或其后代镜像来匹配容器。该过滤器支持以下镜像表示形式：

- `image`
- `image:tag`
- `image:tag@digest`
- `short-id`
- `full-id`

如果您不指定 `tag`，则使用 `latest` 标签。例如，要过滤使用最新 `ubuntu` 镜像的容器：

```console
$ docker ps --filter ancestor=ubuntu

CONTAINER ID        IMAGE               COMMAND             CREATED              STATUS              PORTS               NAMES
919e1179bdb8        ubuntu-c1           "top"               About a minute ago   Up About a minute                       admiring_lovelace
5d1e4a540723        ubuntu-c2           "top"               About a minute ago   Up About a minute                       admiring_sammet
82a598284012        ubuntu              "top"               3 minutes ago        Up 3 minutes                            sleepy_bose
bab2a34ba363        ubuntu              "top"               3 minutes ago        Up 3 minutes                            focused_yonath
```

根据 `ubuntu-c1` 镜像匹配容器，在这种情况下，它是 `ubuntu` 的子镜像：

```console
$ docker ps --filter ancestor=ubuntu-c1

CONTAINER ID        IMAGE               COMMAND             CREATED              STATUS              PORTS               NAMES
919e1179bdb8        ubuntu-c1           "top"               About a minute ago   Up About a minute                       admiring_lovelace
```

根据 `ubuntu` 版本 `24.04` 镜像匹配容器：

```console
$ docker ps --filter ancestor=ubuntu:24.04

CONTAINER ID        IMAGE               COMMAND             CREATED              STATUS              PORTS               NAMES
82a598284012        ubuntu:24.04        "top"               3 minutes ago        Up 3 minutes                            sleepy_bose
```

以下示例根据层 `d0e008c6cf02` 或在其层堆栈中包含此层的镜像来匹配容器。

```console
$ docker ps --filter ancestor=d0e008c6cf02

CONTAINER ID        IMAGE               COMMAND             CREATED              STATUS              PORTS               NAMES
82a598284012        ubuntu:24.04        "top"               3 minutes ago        Up 3 minutes                            sleepy_bose
```

#### 创建时间

##### before

`before` 过滤器仅显示在具有给定 ID 或名称的容器之前创建的容器。例如，有以下创建的容器：

```console
$ docker ps

CONTAINER ID        IMAGE       COMMAND       CREATED              STATUS              PORTS              NAMES
9c3527ed70ce        busybox     "top"         14 seconds ago       Up 15 seconds                          desperate_dubinsky
4aace5031105        busybox     "top"         48 seconds ago       Up 49 seconds                          focused_hamilton
6e63f6ff38b0        busybox     "top"         About a minute ago   Up About a minute                      distracted_fermat
```

使用 `before` 过滤将得到：

```console
$ docker ps -f before=9c3527ed70ce

CONTAINER ID        IMAGE       COMMAND       CREATED              STATUS              PORTS              NAMES
4aace5031105        busybox     "top"         About a minute ago   Up About a minute                      focused_hamilton
6e63f6ff38b0        busybox     "top"         About a minute ago   Up About a minute                      distracted_fermat
```

##### since

`since` 过滤器仅显示在具有给定 ID 或名称的容器之后创建的容器。例如，使用与 `before` 过滤器相同的容器：

```console
$ docker ps -f since=6e63f6ff38b0

CONTAINER ID        IMAGE       COMMAND       CREATED             STATUS              PORTS               NAMES
9c3527ed70ce        busybox     "top"         10 minutes ago      Up 10 minutes                           desperate_dubinsky
4aace5031105        busybox     "top"         10 minutes ago      Up 10 minutes                           focused_hamilton
```

#### volume

`volume` 过滤器仅显示挂载了特定卷或在特定路径挂载了卷的容器：

```console
$ docker ps --filter volume=remote-volume --format "table {{.ID}}\t{{.Mounts}}"

CONTAINER ID        MOUNTS
9c3527ed70ce        remote-volume

$ docker ps --filter volume=/data --format "table {{.ID}}\t{{.Mounts}}"

CONTAINER ID        MOUNTS
9c3527ed70ce        remote-volume
```

#### network

`network` 过滤器仅显示连接到具有给定名称或 ID 的网络的容器。

以下过滤器匹配所有连接到名称包含 `net1` 的网络的容器。

```console
$ docker run -d --net=net1 --name=test1 ubuntu top
$ docker run -d --net=net2 --name=test2 ubuntu top

$ docker ps --filter network=net1

CONTAINER ID        IMAGE       COMMAND       CREATED             STATUS              PORTS               NAMES
9d4893ed80fe        ubuntu      "top"         10 minutes ago      Up 10 minutes                           test1
```

网络过滤器同时匹配网络的名称和 ID。以下示例显示所有附加到 `net1` 网络的容器，使用网络 ID 作为过滤器：

```console
$ docker network inspect --format "{{.ID}}" net1

8c0b4110ae930dbe26b258de9bc34a03f98056ed6f27f991d32919bfe401d7c5

$ docker ps --filter network=8c0b4110ae930dbe26b258de9bc34a03f98056ed6f27f991d32919bfe401d7c5

CONTAINER ID        IMAGE       COMMAND       CREATED             STATUS              PORTS               NAMES
9d4893ed80fe        ubuntu      "top"         10 minutes ago      Up 10 minutes                           test1
```

#### publish 和 expose

`publish` 和 `expose` 过滤器仅显示具有给定端口号、端口范围和/或协议的已发布或已暴露端口的容器。未指定时，默认协议为 `tcp`。

以下过滤器匹配所有已发布端口 80 的容器：

```console
$ docker run -d --publish=80 busybox top
$ docker run -d --expose=8080 busybox top

$ docker ps -a

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS                   NAMES
9833437217a5        busybox             "top"               5 seconds ago       Up 4 seconds        8080/tcp                dreamy_mccarthy
fc7e477723b7        busybox             "top"               50 seconds ago      Up 50 seconds       0.0.0.0:32768->80/tcp   admiring_roentgen

$ docker ps --filter publish=80

CONTAINER ID        IMAGE               COMMAND             CREATED              STATUS              PORTS                   NAMES
fc7e477723b7        busybox             "top"               About a minute ago   Up About a minute   0.0.0.0:32768->80/tcp   admiring_roentgen
```

以下过滤器匹配所有暴露了 `8000-8080` 范围内 TCP 端口的容器：

```console
$ docker ps --filter expose=8000-8080/tcp

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS               NAMES
9833437217a5        busybox             "top"               21 seconds ago      Up 19 seconds       8080/tcp            dreamy_mccarthy
```

以下过滤器匹配所有暴露了 UDP 端口 `80` 的容器：

```console
$ docker ps --filter publish=80/udp

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS               NAMES
```

### 格式化输出 (--format) {#format}

格式化选项（`--format`）使用 Go 模板以美观的方式打印容器输出。

Go 模板的有效占位符如下所列：

| 占位符 | 描述 |
|:----------------|:------------------------------------------------------------------------------------------------|
| `.ID`           | 容器 ID |
| `.Image`        | 镜像 ID |
| `.Command`      | 带引号的命令 |
| `.CreatedAt`    | 容器创建的时间。 |
| `.RunningFor`   | 容器启动以来经过的时间。 |
| `.Ports`        | 暴露的端口。 |
| `.State`        | 容器状态（例如："created"、"running"、"exited"）。 |
| `.Status`       | 带有持续时间和健康状态详细信息的容器状态。 |
| `.HealthStatus` | 容器健康状态（"starting"、"healthy"、"unhealthy"；不可用时为空）。 |
| `.Size`         | 容器磁盘大小。 |
| `.Names`        | 容器名称。 |
| `.Labels`       | 分配给容器的所有标签。 |
| `.Label`        | 此容器的特定标签的值。例如 `'{{.Label "com.docker.swarm.cpu"}}'` |
| `.Mounts`       | 在此容器中挂载的卷的名称。 |
| `.Networks`     | 附加到此容器的网络的名称。 |

使用 `--format` 选项时，`ps` 命令要么完全按照模板声明的方式输出数据，要么在使用 `table` 指令时，也包括列标题。

以下示例使用不带标题的模板，输出所有运行中容器的 `ID` 和 `Command` 条目，以冒号（`:`）分隔：

```console
$ docker ps --format "{{.ID}}: {{.Command}}"

a87ecb4f327c: /bin/sh -c #(nop) MA
01946d9d34d8: /bin/sh -c #(nop) MA
c1d3b0166030: /bin/sh -c yum -y up
41d50ecd2f57: /bin/sh -c #(nop) MA
```

要以表格格式列出所有运行中的容器及其标签，您可以使用：

```console
$ docker ps --format "table {{.ID}}\t{{.Labels}}"

CONTAINER ID        LABELS
a87ecb4f327c        com.docker.swarm.node=ubuntu,com.docker.swarm.storage=ssd
01946d9d34d8
c1d3b0166030        com.docker.swarm.node=debian,com.docker.swarm.cpu=6
41d50ecd2f57        com.docker.swarm.node=fedora,com.docker.swarm.cpu=3,com.docker.swarm.storage=ssd
```

要以 JSON 格式列出所有运行中的容器，请使用 `json` 指令：

```console
$ docker ps --format json
{"Command":"\"/docker-entrypoint.…\"","CreatedAt":"2021-03-10 00:15:05 +0100 CET","ID":"a762a2b37a1d","Image":"nginx","Labels":"maintainer=NGINX Docker Maintainers <docker-maint@nginx.com>","LocalVolumes":"0","Mounts":"","Names":"boring_keldysh","Networks":"bridge","Ports":"80/tcp","RunningFor":"4 seconds ago","Size":"0B","State":"running","Status":"Up 3 seconds"}
```
