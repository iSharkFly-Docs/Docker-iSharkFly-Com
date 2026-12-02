---
title: 运行容器
description: 使用 Docker CLI 运行和配置容器
---

# 运行容器

Docker 在隔离的容器中运行进程。容器是在主机上运行的进程。主机可以是本地的或远程的。当您执行 `docker run` 时,运行的容器进程是隔离的,它拥有自己的文件系统、自己的网络以及与主机分离的独立进程树。

本页详细介绍如何使用 `docker run` 命令运行容器。

## 通用形式

`docker run` 命令采用以下形式:

```console
$ docker run [OPTIONS] IMAGE[:TAG|@DIGEST] [COMMAND] [ARG...]
```

`docker run` 命令必须指定一个[镜像引用](#image-references)来创建容器。

### 镜像引用

镜像引用是镜像的名称和版本。您可以使用镜像引用基于镜像创建或运行容器。

- `docker run IMAGE[:TAG][@DIGEST]`
- `docker create IMAGE[:TAG][@DIGEST]`

镜像标签是镜像版本,省略时默认为 `latest`。使用标签从镜像的特定版本运行容器。例如,要运行 `ubuntu` 镜像的 `26.04` 版本:`docker run ubuntu:26.04`。

#### 镜像摘要

使用 v2 或更高版本镜像格式的镜像具有称为摘要的内容可寻址标识符。只要用于生成镜像的输入不变,摘要值就是可预测的。

以下示例从带有 `sha256:9cacb71397b640eca97488cf08582ae4e4068513101088e9f96c9814bfda95e0` 摘要的 `alpine` 镜像运行容器:

```console
$ docker run alpine@sha256:9cacb71397b640eca97488cf08582ae4e4068513101088e9f96c9814bfda95e0 date
```

### 选项

`[OPTIONS]` 允许您为容器配置选项。例如,您可以给容器命名(`--name`),或将其作为后台进程运行(`-d`)。您还可以设置选项来控制资源约束和网络等内容。

### 命令和参数

您可以使用 `[COMMAND]` 和 `[ARG...]` 位置参数来指定容器启动时要运行的命令和参数。例如,您可以指定 `sh` 作为 `[COMMAND]`,结合 `-i` 和 `-t` 标志,在容器中启动交互式 shell(如果您选择的镜像在 `PATH` 上有 `sh` 可执行文件)。

```console
$ docker run -it IMAGE sh
```

> [!NOTE]
> 根据您的 Docker 系统配置,您可能需要在 `docker run` 命令前加上 `sudo`。为了避免在使用 `docker` 命令时使用 `sudo`,您的系统管理员可以创建一个名为 `docker` 的 Unix 组并将用户添加到其中。有关此配置的更多信息,请参阅您操作系统的 Docker 安装文档。

## 前台和后台

当您启动容器时,默认情况下容器在前台运行。如果您想让容器在后台运行,可以使用 `--detach`(或 `-d`)标志。这会启动容器而不占用您的终端窗口。

```console
$ docker run -d <IMAGE>
```

当容器在后台运行时,您可以使用其他 CLI 命令与容器交互。例如,`docker logs` 可以查看容器的日志,而 `docker attach` 可以将其带到前台。

```console
$ docker run -d nginx
0246aa4d1448a401cabd2ce8f242192b6e7af721527e48a810463366c7ff54f1
$ docker ps
CONTAINER ID   IMAGE     COMMAND                  CREATED         STATUS        PORTS     NAMES
0246aa4d1448   nginx     "/docker-entrypoint.…"   2 seconds ago   Up 1 second   80/tcp    pedantic_liskov
$ docker logs -n 5 0246aa4d1448
2023/11/06 15:58:23 [notice] 1#1: start worker process 33
2023/11/06 15:58:23 [notice] 1#1: start worker process 34
2023/11/06 15:58:23 [notice] 1#1: start worker process 35
2023/11/06 15:58:23 [notice] 1#1: start worker process 36
2023/11/06 15:58:23 [notice] 1#1: start worker process 37
$ docker attach 0246aa4d1448
^C
2023/11/06 15:58:40 [notice] 1#1: signal 2 (SIGINT) received, exiting
...
```

有关与前台和后台模式相关的 `docker run` 标志的更多信息,请参阅:

- [`docker run --detach`](/reference/cli/docker/container/run#detach): 在后台运行容器
- [`docker run --attach`](/reference/cli/docker/container/run#attach): 附加到 `stdin`、`stdout` 和 `stderr`
- [`docker run --tty`](/reference/cli/docker/container/run#tty): 分配伪 TTY
- [`docker run --interactive`](/reference/cli/docker/container/run#interactive): 即使未附加也保持 `stdin` 打开

有关重新附加到后台容器的更多信息,请参阅 [`docker attach`](/reference/cli/docker/container/attach)。

## 容器识别

您可以通过三种方式识别容器:

| 标识符类型            | 示例值                                                              |
|:----------------------|:-------------------------------------------------------------------|
| UUID 长标识符         | `f78375b1c487e03c9438c729345e54db9d20cfa2ac1fc3494b6eb60872e74778` |
| UUID 短标识符         | `f78375b1c487`                                                     |
| 名称                  | `evil_ptolemy`                                                     |

UUID 标识符是守护进程分配给容器的随机 ID。

守护进程会自动为容器生成随机字符串名称。您也可以使用[`--name` 标志](/reference/cli/docker/container/run#name)定义自定义名称。定义 `name` 可以是为容器添加含义的便捷方式。如果您指定了 `name`,则可以在用户定义的网络中引用容器时使用它。这适用于后台和前台 Docker 容器。

容器标识符与镜像引用不同。镜像引用指定运行容器时要使用的镜像。您不能运行 `docker exec nginx:alpine sh` 在基于 `nginx:alpine` 镜像的容器中打开 shell,因为 `docker exec` 期望的是容器标识符(名称或 ID),而不是镜像。

虽然容器使用的镜像不是容器的标识符,但您可以使用 `--filter` 标志找出使用镜像的容器的 ID。例如,以下 `docker ps` 命令获取基于 `nginx:alpine` 镜像的所有正在运行的容器的 ID:

```console
$ docker ps -q --filter ancestor=nginx:alpine
```

有关使用过滤器的更多信息,请参阅[过滤](https://docs.docker.com/config/filter/)。

## 容器网络

容器默认启用网络,并且可以建立出站连接。如果您运行多个需要相互通信的容器,可以创建自定义网络并将容器附加到该网络。

当多个容器附加到同一自定义网络时,它们可以使用容器名称作为 DNS 主机名相互通信。以下示例创建一个名为 `my-net` 的自定义网络,并运行两个附加到该网络的容器。

```console
$ docker network create my-net
$ docker run -d --name web --network my-net nginx:alpine
$ docker run --rm -it --network my-net busybox
/ # ping web
PING web (172.18.0.2): 56 data bytes
64 bytes from 172.18.0.2: seq=0 ttl=64 time=0.326 ms
64 bytes from 172.18.0.2: seq=1 ttl=64 time=0.257 ms
64 bytes from 172.18.0.2: seq=2 ttl=64 time=0.281 ms
^C
--- web ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max = 0.257/0.288/0.326 ms
```

有关容器网络的更多信息,请参阅[网络概述](https://docs.docker.com/network/)。

## 文件系统挂载

默认情况下,容器中的数据存储在临时的可写容器层中。删除容器也会删除其数据。如果您想对容器使用持久数据,可以使用文件系统挂载将数据持久地存储在主机系统上。文件系统挂载还可以让您在容器和主机之间共享数据。

Docker 支持两大类挂载:

- 卷挂载
- 绑定挂载

卷挂载非常适合为容器持久存储数据以及在容器之间共享数据。另一方面,绑定挂载用于在容器和主机之间共享数据。

您可以使用 `docker run` 命令的 `--mount` 标志向容器添加文件系统挂载。

以下部分展示了如何创建卷和绑定挂载的基本示例。有关更深入的示例和描述,请参阅文档中的[存储部分](https://docs.docker.com/storage/)。

### 卷挂载

创建卷挂载:

```console
$ docker run --mount source=<VOLUME_NAME>,target=[PATH] [IMAGE] [COMMAND...]
```

在这种情况下,`--mount` 标志接受两个参数:`source` 和 `target`。`source` 参数的值是卷的名称。`target` 的值是容器内卷的挂载位置。创建卷后,写入卷的任何数据都会被持久化,即使停止或删除容器:

```console
$ docker run --rm --mount source=my_volume,target=/foo busybox \
  echo "hello, volume!" > /foo/hello.txt
$ docker run --mount source=my_volume,target=/bar busybox
  cat /bar/hello.txt
hello, volume!
```

`target` 必须始终是绝对路径,例如 `/src/docs`。绝对路径以 `/`(正斜杠)开头。卷名必须以字母数字字符开头,后跟 `a-z0-9`、`_`(下划线)、`.`(句点)或 `-`(连字符)。

### 绑定挂载

创建绑定挂载:

```console
$ docker run -it --mount type=bind,source=[PATH],target=[PATH] busybox
```

在这种情况下,`--mount` 标志接受三个参数。类型(`bind`)和两个路径。`source` 路径是您想要绑定挂载到容器中的主机上的位置。`target` 路径是容器内的挂载目标。

默认情况下,绑定挂载要求源路径在守护进程主机上存在。如果源路径不存在,会返回错误。要在守护进程主机上创建不存在的源路径,请使用 `bind-create-src` 选项:

```console
$ docker run -it --mount type=bind,source=[PATH],target=[PATH],bind-create-src busybox
```

默认情况下,绑定挂载是读写的,这意味着您可以从容器中读取和写入文件到挂载的位置。您所做的更改(例如添加或编辑文件)会反映在主机文件系统上:

```console
$ docker run -it --mount type=bind,source=.,target=/foo busybox
/ # echo "hello from container" > /foo/hello.txt
/ # exit
$ cat hello.txt
hello from container
```

## 退出状态

`docker run` 的退出码提供有关容器为何无法运行或为何退出的信息。以下部分描述不同容器退出码值的含义。

### 125

退出码 `125` 表示错误出在 Docker 守护进程本身。

```console
$ docker run --foo busybox; echo $?

flag provided but not defined: --foo
See 'docker run --help'.
125
```

### 126

退出码 `126` 表示指定的容器命令无法被调用。以下示例中的容器命令是:`/etc`。

```console
$ docker run busybox /etc; echo $?

docker: Error response from daemon: Container command '/etc' could not be invoked.
126
```

### 127

退出码 `127` 表示找不到容器命令。

```console
$ docker run busybox foo; echo $?

docker: Error response from daemon: Container command 'foo' not found or does not exist.
127
```

### 其他退出码

除 `125`、`126` 和 `127` 之外的任何退出码都表示所提供容器命令的退出码。

```console
$ docker run busybox /bin/sh -c 'exit 3'
$ echo $?
3
```

## 资源的运行时约束

操作员还可以调整容器的性能参数:

| 选项                       | 描述                                                                                                                                                                                                                                                                                 |
|:---------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `-m`, `--memory=""`        | 内存限制(格式:`<number>[<unit>]`)。Number 是正整数。Unit 可以是 `b`、`k`、`m` 或 `g` 之一。最小值为 6M。                                                                                                                                                                        |
| `--memory-swap=""`         | 总内存限制(内存 + 交换,格式:`<number>[<unit>]`)。Number 是正整数。Unit 可以是 `b`、`k`、`m` 或 `g` 之一。                                                                                                                                                                  |
| `--memory-reservation=""`  | 内存软限制(格式:`<number>[<unit>]`)。Number 是正整数。Unit 可以是 `b`、`k`、`m` 或 `g` 之一。                                                                                                                                                                                  |
| `-c`, `--cpu-shares=0`     | CPU 份额(相对权重)                                                                                                                                                                                                                                                                             |
| `--cpus=0.000`             | CPU 数量。Number 是分数。0.000 表示无限制。                                                                                                                                                                                                                                                     |
| `--cpu-period=0`           | 限制 CPU CFS(完全公平调度器)周期                                                                                                                                                                                                                                                                     |
| `--cpuset-cpus=""`         | 允许执行的 CPU(0-3, 0,1)                                                                                                                                                                                                                                                              |
| `--cpuset-mems=""`         | 允许执行的内存节点(MEM)(0-3, 0,1)。仅在 NUMA 系统上有效。                                                                                                                                                                                                                                                              |
| `--cpu-quota=0`            | 限制 CPU CFS(完全公平调度器)配额                                                                                                                                                                                                                                                                      |
| `--cpu-rt-period=0`        | 限制 CPU 实时周期。以微秒为单位。需要设置父 cgroup 且不能高于父级。还要检查 rtprio ulimits。                                                                                                                                                                                             |
| `--cpu-rt-runtime=0`       | 限制 CPU 实时运行时。以微秒为单位。需要设置父 cgroup 且不能高于父级。还要检查 rtprio ulimits。                                                                                                                                                                                            |
| `--blkio-weight=0`         | 块 IO 权重(相对权重)接受 10 到 1000 之间的权重值。                                                                                                                                                                                                                                                                            |
| `--blkio-weight-device=""` | 块 IO 权重(相对设备权重,格式:`DEVICE_NAME:WEIGHT`)                                                                                                                                                                                                                                                                   |
| `--device-read-bps=""`     | 限制从设备的读取速率(格式:`<device-path>:<number>[<unit>]`)。Number 是正整数。Unit 可以是 `kb`、`mb` 或 `gb` 之一。                                                                                                                                                                          |
| `--device-write-bps=""`    | 限制到设备的写入速率(格式:`<device-path>:<number>[<unit>]`)。Number 是正整数。Unit 可以是 `kb`、`mb` 或 `gb` 之一。                                                                                                                                                                           |
| `--device-read-iops="" `   | 限制从设备的读取速率(每秒 IO)(格式:`<device-path>:<number>`)。Number 是正整数。                                                                                                                                                                                                                                                          |
| `--device-write-iops="" `  | 限制到设备的写入速率(每秒 IO)(格式:`<device-path>:<number>`)。Number 是正整数。                                                                                                                                                                                                                                                           |
| `--oom-kill-disable=false` | 是否为容器禁用 OOM Killer。                                                                                                                                                                                                                                                                  |
| `--oom-score-adj=0`        | 调整容器的 OOM 偏好(-1000 到 1000)                                                                                                                                                                                                                                                                         |
| `--memory-swappiness=""`   | 调整容器的内存交换行为。接受 0 到 100 之间的整数。                                                                                                                                                                                                                                                                     |
| `--shm-size=""`            | `/dev/shm` 的大小。格式为 `<number><unit>`。`number` 必须大于 `0`。Unit 是可选的,可以是 `b`(字节)、`k`(千字节)、`m`(兆字节)或 `g`(千兆字节)。如果省略 unit,系统使用字节。如果完全省略大小,系统使用 `64m`。 |

### 用户内存约束

我们有四种方式设置用户内存使用:

<table>
  <thead>
    <tr>
      <th>选项</th>
      <th>结果</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="no-wrap">
          <strong>memory=inf, memory-swap=inf</strong> (默认)
      </td>
      <td>
        容器没有内存限制。容器可以根据需要使用尽可能多的内存。
      </td>
    </tr>
    <tr>
      <td class="no-wrap"><strong>memory=L&lt;inf, memory-swap=inf</strong></td>
      <td>
        (指定 memory 并将 memory-swap 设置为 <code>-1</code>) 容器不允许使用超过 L 字节的内存,但可以根据需要使用尽可能多的交换空间(如果主机支持交换内存)。
      </td>
    </tr>
    <tr>
      <td class="no-wrap"><strong>memory=L&lt;inf, memory-swap=2*L</strong></td>
      <td>
        (指定 memory 而不指定 memory-swap) 容器不允许使用超过 L 字节的内存,交换<i>加</i>内存使用量是其两倍。
      </td>
    </tr>
    <tr>
      <td class="no-wrap">
          <strong>memory=L&lt;inf, memory-swap=S&lt;inf, L&lt;=S</strong>
      </td>
      <td>
        (同时指定 memory 和 memory-swap) 容器不允许使用超过 L 字节的内存,交换<i>加</i>内存使用量由 S 限制。
      </td>
    </tr>
  </tbody>
</table>

示例:

```console
$ docker run -it ubuntu:26.04 /bin/bash
```

我们没有设置任何内存限制,这意味着容器中的进程可以根据需要使用尽可能多的内存和交换内存。

```console
$ docker run -it -m 300M --memory-swap -1 ubuntu:26.04 /bin/bash
```

我们设置了内存限制并禁用了交换内存限制,这意味着容器中的进程可以使用 300M 内存和根据需要尽可能多的交换内存(如果主机支持交换内存)。

```console
$ docker run -it -m 300M ubuntu:26.04 /bin/bash
```

我们仅设置了内存限制,这意味着容器中的进程可以使用 300M 内存和 300M 交换内存,默认情况下,总虚拟内存大小(`--memory-swap`)将设置为内存的两倍,在这种情况下,内存 + 交换将为 2*300M,因此进程也可以使用 300M 交换内存。

```console
$ docker run -it -m 300M --memory-swap 1G ubuntu:26.04 /bin/bash
```

我们同时设置了内存和交换内存,因此容器中的进程可以使用 300M 内存和 700M 交换内存。

内存预留是一种内存软限制,允许更大程度地共享内存。在正常情况下,容器可以根据需要使用尽可能多的内存,并且仅受使用 `-m`/`--memory` 选项设置的硬限制约束。设置内存预留后,Docker 会检测内存争用或低内存情况,并强制容器将其消耗限制在预留限制内。

始终将内存预留值设置为低于硬限制,否则硬限制优先。预留为 0 与不设置预留相同。默认情况下(未设置预留时),内存预留与硬内存限制相同。

内存预留是软限制功能,不保证不会超出限制。相反,该功能试图确保当内存严重争用时,基于预留提示/设置分配内存。

以下示例将内存(`-m`)限制为 500M 并将内存预留设置为 200M。

```console
$ docker run -it -m 500M --memory-reservation 200M ubuntu:26.04 /bin/bash
```

在此配置下,当容器消耗的内存超过 200M 且少于 500M 时,下一次系统内存回收会尝试将容器内存缩减到 200M 以下。

以下示例将内存预留设置为 1G 而没有硬内存限制。

```console
$ docker run -it --memory-reservation 1G ubuntu:26.04 /bin/bash
```

容器可以根据需要使用尽可能多的内存。内存预留设置确保容器不会长时间消耗过多内存,因为每次内存回收都会将容器的消耗缩减到预留值。

默认情况下,如果发生内存不足(OOM)错误,内核会杀死容器中的进程。要更改此行为,请使用 `--oom-kill-disable` 选项。仅在同时设置了 `-m/--memory` 选项的容器上禁用 OOM killer。如果未设置 `-m` 标志,这可能导致主机内存耗尽并需要杀死主机的系统进程以释放内存。

以下示例将内存限制为 100M 并为此容器禁用 OOM killer:

```console
$ docker run -it -m 100M --oom-kill-disable ubuntu:26.04 /bin/bash
```

以下示例说明了使用该标志的危险方式:

```console
$ docker run -it --oom-kill-disable ubuntu:26.04 /bin/bash
```

容器拥有无限内存,这可能导致主机内存耗尽并需要杀死系统进程以释放内存。可以更改 `--oom-score-adj` 参数以选择系统内存不足时将杀死哪些容器的优先级,负分数使它们不太可能被杀死,正分数更可能被杀死。

### 交换性约束

默认情况下,容器的内核可以换出一定百分比的匿名页面。要为容器设置此百分比,请指定介于 0 和 100 之间的 `--memory-swappiness` 值。值 0 关闭匿名页面交换。值 100 将所有匿名页面设置为可交换。默认情况下,如果您不使用 `--memory-swappiness`,内存交换值将从父级继承。

例如,您可以设置:

```console
$ docker run -it --memory-swappiness=0 ubuntu:26.04 /bin/bash
```

设置 `--memory-swappiness` 选项在您想要保留容器的工作集并避免交换性能损失时很有帮助。

### CPU 份额约束

默认情况下,所有容器获得相同比例的 CPU 周期。可以通过相对于所有其他运行容器的权重更改容器的 CPU 份额权重来修改此比例。

要从默认的 1024 修改比例,请使用 `-c` 或 `--cpu-shares` 标志将权重设置为 2 或更高。如果设置为 0,系统将忽略该值并使用默认值 1024。

该比例仅在运行 CPU 密集型进程时适用。当一个容器中的任务空闲时,其他容器可以使用剩余的 CPU 时间。实际的 CPU 时间量将根据系统上运行的容器数量而变化。

例如,考虑三个容器,一个的 cpu-share 为 1024,另外两个的 cpu-share 设置为 512。当所有三个容器中的进程都尝试使用 100% 的 CPU 时,第一个容器将获得总 CPU 时间的 50%。如果添加第四个 cpu-share 为 1024 的容器,第一个容器只能获得 33% 的 CPU。其余容器分别获得 16.5%、16.5% 和 33% 的 CPU。

在多核系统上,CPU 时间份额分布在所有 CPU 核心上。即使容器被限制为少于 100% 的 CPU 时间,它也可以使用每个单独 CPU 核心的 100%。

例如,考虑一个具有三个以上核心的系统。如果您启动一个容器 `{C0}` 使用 `-c=512` 运行一个进程,另一个容器 `{C1}` 使用 `-c=1024` 运行两个进程,这可能导致以下 CPU 份额划分:

    PID    container	CPU	CPU share
    100    {C0}		0	100% of CPU0
    101    {C1}		1	100% of CPU1
    102    {C1}		2	100% of CPU2

### CPU 周期约束

默认的 CPU CFS(完全公平调度器)周期为 100ms。我们可以使用 `--cpu-period` 设置 CPU 周期以限制容器的 CPU 使用。通常 `--cpu-period` 应与 `--cpu-quota` 一起使用。

示例:

```console
$ docker run -it --cpu-period=50000 --cpu-quota=25000 ubuntu:26.04 /bin/bash
```

如果有 1 个 CPU,这意味着容器每 50ms 可以获得 50% CPU 价值的运行时间。

除了使用 `--cpu-period` 和 `--cpu-quota` 设置 CPU 周期约束外,还可以使用浮点数指定 `--cpus` 以达到相同目的。例如,如果有 1 个 CPU,则 `--cpus=0.5` 将实现与设置 `--cpu-period=50000` 和 `--cpu-quota=25000`(50% CPU)相同的结果。

`--cpus` 的默认值为 `0.000`,这意味着没有限制。

有关更多信息,请参阅[关于带宽限制的 CFS 文档](https://www.kernel.org/doc/Documentation/scheduler/sched-bwc.txt)。

### Cpuset 约束

我们可以设置允许容器执行的 CPU。

示例:

```console
$ docker run -it --cpuset-cpus="1,3" ubuntu:26.04 /bin/bash
```

这意味着容器中的进程可以在 cpu 1 和 cpu 3 上执行。

```console
$ docker run -it --cpuset-cpus="0-2" ubuntu:26.04 /bin/bash
```

这意味着容器中的进程可以在 cpu 0、cpu 1 和 cpu 2 上执行。

我们可以设置允许容器执行的内存节点。仅在 NUMA 系统上有效。

示例:

```console
$ docker run -it --cpuset-mems="1,3" ubuntu:26.04 /bin/bash
```

此示例将容器中的进程限制为仅使用内存节点 1 和 3 的内存。

```console
$ docker run -it --cpuset-mems="0-2" ubuntu:26.04 /bin/bash
```

此示例将容器中的进程限制为仅使用内存节点 0、1 和 2 的内存。

### CPU 配额约束

`--cpu-quota` 标志限制容器的 CPU 使用。默认值 0 允许容器占用 100% 的 CPU 资源(1 个 CPU)。CFS(完全公平调度器)处理执行进程的资源分配,是内核使用的默认 Linux 调度器。将此值设置为 50000 可将容器限制为 50% 的 CPU 资源。对于多个 CPU,请根据需要调整 `--cpu-quota`。有关更多信息,请参阅[关于带宽限制的 CFS 文档](https://www.kernel.org/doc/Documentation/scheduler/sched-bwc.txt)。

### 块 IO 带宽(Blkio)约束

默认情况下,所有容器获得相同比例的块 IO 带宽(blkio)。此比例为 500。要修改此比例,请使用 `--blkio-weight` 标志相对于所有其他运行容器的权重更改容器的 blkio 权重。

> [!NOTE]
> blkio 权重设置仅适用于直接 IO。当前不支持缓冲 IO。

`--blkio-weight` 标志可以将权重设置为 10 到 1000 之间的值。例如,以下命令创建两个具有不同 blkio 权重的容器:

```console
$ docker run -it --name c1 --blkio-weight 300 ubuntu:26.04 /bin/bash
$ docker run -it --name c2 --blkio-weight 600 ubuntu:26.04 /bin/bash
```

如果您同时在两个容器中执行块 IO,例如:

```console
$ time dd if=/mnt/zerofile of=test.out bs=1M count=1024 oflag=direct
```

您会发现时间比例与两个容器的 blkio 权重比例相同。

`--blkio-weight-device="DEVICE_NAME:WEIGHT"` 标志设置特定设备权重。`DEVICE_NAME:WEIGHT` 是包含冒号分隔的设备名称和权重的字符串。例如,要将 `/dev/sda` 设备权重设置为 `200`:

```console
$ docker run -it \
    --blkio-weight-device "/dev/sda:200" \
    ubuntu
```

如果您同时指定 `--blkio-weight` 和 `--blkio-weight-device`,Docker 使用 `--blkio-weight` 作为默认权重,并使用 `--blkio-weight-device` 在特定设备上用新值覆盖此默认值。以下示例使用默认权重 `300` 并在 `/dev/sda` 上覆盖此默认值,将该权重设置为 `200`:

```console
$ docker run -it \
    --blkio-weight 300 \
    --blkio-weight-device "/dev/sda:200" \
    ubuntu
```

`--device-read-bps` 标志限制从设备的读取速率(每秒字节数)。例如,此命令创建一个容器并将从 `/dev/sda` 的读取速率限制为每秒 `1mb`:

```console
$ docker run -it --device-read-bps /dev/sda:1mb ubuntu
```

`--device-write-bps` 标志限制到设备的写入速率(每秒字节数)。例如,此命令创建一个容器并将到 `/dev/sda` 的写入速率限制为每秒 `1mb`:

```console
$ docker run -it --device-write-bps /dev/sda:1mb ubuntu
```

两个标志都采用 `<device-path>:<limit>[unit]` 格式的限制。读取和写入速率都必须是正整数。您可以以 `kb`(千字节)、`mb`(兆字节)或 `gb`(千兆字节)指定速率。

`--device-read-iops` 标志限制从设备的读取速率(每秒 IO)。例如,此命令创建一个容器并将从 `/dev/sda` 的读取速率限制为每秒 `1000` IO:

```console
$ docker run -it --device-read-iops /dev/sda:1000 ubuntu
```

`--device-write-iops` 标志限制到设备的写入速率(每秒 IO)。例如,此命令创建一个容器并将到 `/dev/sda` 的写入速率限制为每秒 `1000` IO:

```console
$ docker run -it --device-write-iops /dev/sda:1000 ubuntu
```

两个标志都采用 `<device-path>:<limit>` 格式的限制。读取和写入速率都必须是正整数。

## 附加组

```console
--group-add: 添加要运行的附加组
```

默认情况下,docker 容器进程使用为指定用户查找的补充组运行。如果想向该组列表添加更多内容,则可以使用此标志:

```console
$ docker run --rm --group-add audio --group-add nogroup --group-add 777 busybox id

uid=0(root) gid=0(root) groups=10(wheel),29(audio),99(nogroup),777
```

## 运行时权限和 Linux 功能

| 选项           | 描述                                                                   |
|:---------------|:------------------------------------------------------------------------------|
| `--cap-add`    | 添加 Linux 功能                                                        |
| `--cap-drop`   | 删除 Linux 功能                                                       |
| `--privileged` | 为此容器授予扩展权限                                    |
| `--device=[]`  | 允许您在容器内运行设备而无需 `--privileged` 标志。 |

默认情况下,Docker 容器是"非特权的",例如不能在 Docker 容器内运行 Docker 守护进程。这是因为默认情况下容器不允许访问任何设备,但"特权"容器可以访问所有设备(请参阅 [cgroups devices](https://www.kernel.org/doc/Documentation/cgroup-v1/devices.txt) 文档)。

`--privileged` 标志为容器授予所有功能。当操作员执行 `docker run --privileged` 时,Docker 启用对主机上所有设备的访问,并重新配置 AppArmor 或 SELinux 以允许容器几乎与主机上在容器外运行的进程具有相同的访问权限。请谨慎使用此标志。有关 `--privileged` 标志的更多信息,请参阅 [`docker run` 参考](/reference/cli/docker/container/run#privileged)。

如果您想限制对特定设备的访问,可以使用 `--device` 标志。它允许您指定一个或多个将在容器内可访问的设备。

```console
$ docker run --device=/dev/snd:/dev/snd ...
```

默认情况下,容器将能够对这些设备进行 `read`、`write` 和 `mknod` 操作。这可以使用第三个 `:rwm` 选项集覆盖每个 `--device` 标志:

```console
$ docker run --device=/dev/sda:/dev/xvdc --rm -it ubuntu fdisk  /dev/xvdc

Command (m for help): q
$ docker run --device=/dev/sda:/dev/xvdc:r --rm -it ubuntu fdisk  /dev/xvdc
You will not be able to write the partition table.

Command (m for help): q

$ docker run --device=/dev/sda:/dev/xvdc:w --rm -it ubuntu fdisk  /dev/xvdc
    crash....

$ docker run --device=/dev/sda:/dev/xvdc:m --rm -it ubuntu fdisk  /dev/xvdc
fdisk: unable to open /dev/xvdc: Operation not permitted
```

除了 `--privileged` 之外,操作员可以使用 `--cap-add` 和 `--cap-drop` 对功能进行细粒度控制。默认情况下,Docker 有一个保留的默认功能列表。下表列出了默认允许并可以删除的 Linux 功能选项。

| 功能键               | 功能描述                                                                                                         |
|:----------------------|:-------------------------------------------------------------------------------------------------------------------------------|
| AUDIT_WRITE           | 将记录写入内核审计日志。                                                                                          |
| CHOWN                 | 对文件 UID 和 GID 进行任意更改(请参阅 chown(2))。                                                                   |
| DAC_OVERRIDE          | 绕过文件读取、写入和执行权限检查。                                                                        |
| FOWNER                | 绕过对通常需要进程的文件系统 UID 与文件的 UID 匹配的操作的权限检查。  |
| FSETID                | 修改文件时不清除 set-user-ID 和 set-group-ID 权限位。                                              |
| KILL                  | 绕过发送信号的权限检查。                                                                                  |
| MKNOD                 | 使用 mknod(2) 创建特殊文件。                                                                                           |
| NET_BIND_SERVICE      | 将套接字绑定到互联网域特权端口(端口号小于 1024)。                                               |
| NET_RAW               | 使用 RAW 和 PACKET 套接字。                                                                                                    |
| SETFCAP               | 设置文件功能。                                                                                                         |
| SETGID                | 对进程 GID 和补充 GID 列表进行任意操作。                                                       |
| SETPCAP               | 修改进程功能。                                                                                                   |
| SETUID                | 对进程 UID 进行任意操作。                                                                                  |
| SYS_CHROOT            | 使用 chroot(2),更改根目录。                                                                                          |

下表显示了默认情况下未授予并可能添加的功能。

| 功能键               | 功能描述                                                                                                         |
|:----------------------|:-------------------------------------------------------------------------------------------------------------------------------|
| AUDIT_CONTROL         | 启用和禁用内核审计;更改审计过滤器规则;检索审计状态和过滤规则。                |
| AUDIT_READ            | 允许通过多播 netlink 套接字读取审计日志。                                                                      |
| BLOCK_SUSPEND         | 允许阻止系统挂起。                                                                                              |
| BPF                   | 允许创建 BPF 映射、加载 BPF 类型格式(BTF)数据、检索 BPF 程序的 JIT 代码等。                    |
| CHECKPOINT_RESTORE    | 允许检查点/恢复相关操作。在内核 5.9 中引入。                                                        |
| DAC_READ_SEARCH       | 绕过文件读取权限检查以及目录读取和执行权限检查。                                           |
| IPC_LOCK              | 锁定内存(mlock(2)、mlockall(2)、mmap(2)、shmctl(2))。                                                                       |
| IPC_OWNER             | 绕过对 System V IPC 对象的操作的权限检查。                                                               |
| LEASE                 | 在任意文件上建立租约(请参阅 fcntl(2))。                                                                            |
| LINUX_IMMUTABLE       | 设置 FS_APPEND_FL 和 FS_IMMUTABLE_FL i-node 标志。                                                                         |
| MAC_ADMIN             | 允许 MAC 配置或状态更改。为 Smack LSM 实现。                                                       |
| MAC_OVERRIDE          | 覆盖强制访问控制(MAC)。为 Smack Linux 安全模块(LSM)实现。                                |
| NET_ADMIN             | 执行各种与网络相关的操作。                                                                                    |
| NET_BROADCAST         | 进行套接字广播,并侦听多播。                                                                              |
| PERFMON               | 允许使用 perf_events、i915_perf 和其他内核子系统进行系统性能和可观察性特权操作      |
| SYS_ADMIN             | 执行一系列系统管理操作。                                                                           |
| SYS_BOOT              | 使用 reboot(2) 和 kexec_load(2),重新启动并加载新内核以供以后执行。                                             |
| SYS_MODULE            | 加载和卸载内核模块。                                                                                                |
| SYS_NICE              | 提高进程 nice 值(nice(2)、setpriority(2))并为任意进程更改 nice 值。                          |
| SYS_PACCT             | 使用 acct(2),打开或关闭进程记账。                                                                              |
| SYS_PTRACE            | 使用 ptrace(2) 跟踪任意进程。                                                                                     |
| SYS_RAWIO             | 执行 I/O 端口操作(iopl(2) 和 ioperm(2))。                                                                           |
| SYS_RESOURCE          | 覆盖资源限制。                                                                                                      |
| SYS_TIME              | 设置系统时钟(settimeofday(2)、stime(2)、adjtimex(2));设置实时(硬件)时钟。                                     |
| SYS_TTY_CONFIG        | 使用 vhangup(2);在虚拟终端上使用各种特权 ioctl(2) 操作。                                            |
| SYSLOG                | 执行特权 syslog(2) 操作。                                                                                       |
| WAKE_ALARM            | 触发将唤醒系统的东西。                                                                |

更多参考信息可在 [capabilities(7) - Linux man page](https://man7.org/linux/man-pages/man7/capabilities.7.html) 和 [Linux 内核源代码](https://github.com/torvalds/linux/blob/124ea650d3072b005457faed69909221c2905a1f/include/uapi/linux/capability.h)中获得。

两个标志都支持值 `ALL`,因此要允许容器使用除 `MKNOD` 之外的所有功能:

```console
$ docker run --cap-add=ALL --cap-drop=MKNOD ...
```

`--cap-add` 和 `--cap-drop` 标志接受带 `CAP_` 前缀指定的功能。因此以下示例是等效的:

```console
$ docker run --cap-add=SYS_ADMIN ...
$ docker run --cap-add=CAP_SYS_ADMIN ...
```

要与网络堆栈交互,而不是使用 `--privileged`,他们应该使用 `--cap-add=NET_ADMIN` 来修改网络接口。

```console
$ docker run -it --rm  ubuntu:26.04 ip link add dummy0 type dummy

RTNETLINK answers: Operation not permitted

$ docker run -it --rm --cap-add=NET_ADMIN ubuntu:26.04 ip link add dummy0 type dummy
```

要挂载基于 FUSE 的文件系统,您需要组合 `--cap-add` 和 `--device`:

```console
$ docker run --rm -it --cap-add SYS_ADMIN sshfs sshfs sven@10.10.10.20:/home/sven /mnt

fuse: failed to open /dev/fuse: Operation not permitted

$ docker run --rm -it --device /dev/fuse sshfs sshfs sven@10.10.10.20:/home/sven /mnt

fusermount: mount failed: Operation not permitted

$ docker run --rm -it --cap-add SYS_ADMIN --device /dev/fuse sshfs

# sshfs sven@10.10.10.20:/home/sven /mnt
The authenticity of host '10.10.10.20 (10.10.10.20)' can't be established.
ECDSA key fingerprint is 25:34:85:75:25:b0:17:46:05:19:04:93:b5:dd:5f:c6.
Are you sure you want to continue connecting (yes/no)? yes
sven@10.10.10.20's password:

root@30aa0cfaf1b5:/# ls -la /mnt/src/docker

total 1516
drwxrwxr-x 1 1000 1000   4096 Dec  4 06:08 .
drwxrwxr-x 1 1000 1000   4096 Dec  4 11:46 ..
-rw-rw-r-- 1 1000 1000     16 Oct  8 00:09 .dockerignore
-rwxrwxr-x 1 1000 1000    464 Oct  8 00:09 .drone.yml
drwxrwxr-x 1 1000 1000   4096 Dec  4 06:11 .git
-rw-rw-r-- 1 1000 1000    461 Dec  4 06:08 .gitignore
....
```

默认的 seccomp 配置文件将根据所选功能进行调整,以允许使用功能允许的设施,因此您不必调整此设置。

## 覆盖镜像默认值

当您从 [Dockerfile](/reference/dockerfile) 构建镜像或提交它时,您可以设置镜像作为容器启动时生效的许多默认参数。运行镜像时,可以使用 `docker run` 命令的标志覆盖这些默认值。

- [默认入口点](#default-entrypoint)
- [默认命令和选项](#default-command-and-options)
- [暴露端口](#exposed-ports)
- [环境变量](#environment-variables)
- [健康检查](#healthchecks)
- [用户](#user)
- [工作目录](#working-directory)

### 默认命令和选项

`docker run` 的命令语法支持可选地指定容器入口点的命令和参数,在以下概要示例中表示为 `[COMMAND]` 和 `[ARG...]`:

```console
$ docker run [OPTIONS] IMAGE[:TAG|@DIGEST] [COMMAND] [ARG...]
```

此命令是可选的,因为创建 `IMAGE` 的人可能已经使用 Dockerfile `CMD` 指令提供了默认的 `COMMAND`。运行容器时,只需指定新的 `COMMAND` 即可覆盖该 `CMD` 指令。

如果镜像还指定了 `ENTRYPOINT`,则 `CMD` 或 `COMMAND` 将作为参数附加到 `ENTRYPOINT`。

### 默认入口点

```text
--entrypoint="": 覆盖镜像设置的默认入口点
```

入口点是指运行容器时调用的默认可执行文件。容器的入口点使用 Dockerfile `ENTRYPOINT` 指令定义。它类似于指定默认命令,因为它指定,但区别在于您需要传递显式标志来覆盖入口点,而您可以使用位置参数覆盖默认命令。它定义了容器的默认行为,其想法是当您设置入口点时,您可以*像运行该二进制文件一样*运行容器,包括默认选项,并且您可以将更多选项作为命令传入。但在某些情况下,您可能想在容器内运行其他内容。这就是在运行时覆盖默认入口点派上用场的时候,使用 `docker run` 命令的 `--entrypoint` 标志。

`--entrypoint` 标志期望一个字符串值,表示要在容器启动时调用的二进制文件的名称或路径。以下示例向您展示如何在已设置为自动运行某些其他二进制文件(如 `/usr/bin/redis-server`)的容器中运行 Bash shell:

```console
$ docker run -it --entrypoint /bin/bash example/redis
```

以下示例展示了如何使用位置命令参数向自定义入口点传递附加参数:

```console
$ docker run -it --entrypoint /bin/bash example/redis -c ls -l
$ docker run -it --entrypoint /usr/bin/redis-cli example/redis --help
```

您可以通过传递空字符串来重置容器的入口点,例如:

```console
$ docker run -it --entrypoint="" mysql bash
```

> [!NOTE]
> 传递 `--entrypoint` 会清除镜像上设置的任何默认命令。也就是说,用于构建它的 Dockerfile 中的任何 `CMD` 指令。

### 暴露端口

默认情况下,运行容器时,容器的端口不会暴露给主机。这意味着您将无法访问容器可能正在侦听的任何端口。要使容器的端口可从主机访问,您需要发布端口。

您可以使用 `-P` 或 `-p` 标志启动容器以暴露其端口:

- `-P`(或 `--publish-all`)标志将所有暴露的端口发布到主机。Docker 将每个暴露的端口绑定到主机上的随机端口。

  `-P` 标志仅发布使用 Dockerfile `EXPOSE` 指令或 `docker run` 命令的 `--expose` 标志显式标记为暴露的端口号。

- `-p`(或 `--publish`)标志允许您显式将容器中的单个端口或端口范围映射到主机。

容器内的端口号(服务侦听的位置)不需要与容器外发布的端口号(客户端连接的位置)匹配。例如,容器内的 HTTP 服务可能正在侦听端口 80。在运行时,该端口可能绑定到主机上的 42800。要查找主机端口和暴露端口之间的映射,请使用 `docker port` 命令。

### 环境变量

创建 Linux 容器时,Docker 会自动设置一些环境变量。创建 Windows 容器时,Docker 不会设置任何环境变量。

为 Linux 容器设置以下环境变量:

| 变量       | 值                                                                                                |
|:-----------|:-----------------------------------------------------------------------------------------------------|
| `HOME`     | 基于 `USER` 的值设置                                                                     |
| `HOSTNAME` | 与容器关联的主机名                                                           |
| `PATH`     | 包括常用目录,例如 `/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin` |
| `TERM`     | 如果容器分配了伪 TTY,则为 `xterm`                                                   |


此外,您可以使用一个或多个 `-e` 标志在容器中设置任何环境变量。您甚至可以覆盖上面提到的变量,或在构建镜像时使用 Dockerfile `ENV` 指令定义的变量。

如果您在不指定值的情况下命名环境变量,则主机上命名变量的当前值将传播到容器的环境中:

```console
$ export today=Wednesday
$ docker run -e "deep=purple" -e today --rm alpine env

PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
HOSTNAME=d2219b854598
deep=purple
today=Wednesday
HOME=/root
```

```powershell
PS C:\> docker run --rm -e "foo=bar" microsoft/nanoserver cmd /s /c set
ALLUSERSPROFILE=C:\ProgramData
APPDATA=C:\Users\ContainerAdministrator\AppData\Roaming
CommonProgramFiles=C:\Program Files\Common Files
CommonProgramFiles(x86)=C:\Program Files (x86)\Common Files
CommonProgramW6432=C:\Program Files\Common Files
COMPUTERNAME=C2FAEFCC8253
ComSpec=C:\Windows\system32\cmd.exe
foo=bar
LOCALAPPDATA=C:\Users\ContainerAdministrator\AppData\Local
NUMBER_OF_PROCESSORS=8
OS=Windows_NT
Path=C:\Windows\system32;C:\Windows;C:\Windows\System32\Wbem;C:\Windows\System32\WindowsPowerShell\v1.0\;C:\Users\ContainerAdministrator\AppData\Local\Microsoft\WindowsApps
PATHEXT=.COM;.EXE;.BAT;.CMD
PROCESSOR_ARCHITECTURE=AMD64
PROCESSOR_IDENTIFIER=Intel64 Family 6 Model 62 Stepping 4, GenuineIntel
PROCESSOR_LEVEL=6
PROCESSOR_REVISION=3e04
ProgramData=C:\ProgramData
ProgramFiles=C:\Program Files
ProgramFiles(x86)=C:\Program Files (x86)
ProgramW6432=C:\Program Files
PROMPT=$P$G
PUBLIC=C:\Users\Public
SystemDrive=C:
SystemRoot=C:\Windows
TEMP=C:\Users\ContainerAdministrator\AppData\Local\Temp
TMP=C:\Users\ContainerAdministrator\AppData\Local\Temp
USERDOMAIN=User Manager
USERNAME=ContainerAdministrator
USERPROFILE=C:\Users\ContainerAdministrator
windir=C:\Windows
```

### 健康检查

`docker run` 命令的以下标志允许您控制容器健康检查的参数:

| 选项                       | 描述                                                                            |
|:---------------------------|:---------------------------------------------------------------------------------------|
| `--health-cmd`             | 要运行以检查健康状况的命令                                                         |
| `--health-interval`        | 运行检查之间的时间                                                         |
| `--health-retries`         | 报告不健康所需的连续失败次数                                        |
| `--health-timeout`         | 允许一次检查运行的最长时间                                                 |
| `--health-start-period`    | 容器初始化后开始健康重试倒计时之前的启动期  |
| `--health-start-interval`  | 启动期间运行检查之间的时间                                 |
| `--no-healthcheck`         | 禁用任何容器指定的 `HEALTHCHECK`                                          |

示例:

```console
$ docker run --name=test -d \
    --health-cmd='stat /etc/passwd || exit 1' \
    --health-interval=2s \
    busybox sleep 1d
$ sleep 2; docker inspect --format='{{.State.Health.Status}}' test
healthy
$ docker exec test rm /etc/passwd
$ sleep 2; docker inspect --format='{{json .State.Health}}' test
{
  "Status": "unhealthy",
  "FailingStreak": 3,
  "Log": [
    {
      "Start": "2016-05-25T17:22:04.635478668Z",
      "End": "2016-05-25T17:22:04.7272552Z",
      "ExitCode": 0,
      "Output": "  File: /etc/passwd\n  Size: 334       \tBlocks: 8          IO Block: 4096   regular file\nDevice: 32h/50d\tInode: 12          Links: 1\nAccess: (0664/-rw-rw-r--)  Uid: (    0/    root)   Gid: (    0/    root)\nAccess: 2015-12-05 22:05:32.000000000\nModify: 2015..."
    },
    {
      "Start": "2016-05-25T17:22:06.732900633Z",
      "End": "2016-05-25T17:22:06.822168935Z",
      "ExitCode": 0,
      "Output": "  File: /etc/passwd\n  Size: 334       \tBlocks: 8          IO Block: 4096   regular file\nDevice: 32h/50d\tInode: 12          Links: 1\nAccess: (0664/-rw-rw-r--)  Uid: (    0/    root)   Gid: (    0/    root)\nAccess: 2015-12-05 22:05:32.000000000\nModify: 2015..."
    },
    {
      "Start": "2016-05-25T17:22:08.823956535Z",
      "End": "2016-05-25T17:22:08.897359124Z",
      "ExitCode": 1,
      "Output": "stat: can't stat '/etc/passwd': No such file or directory\n"
    },
    {
      "Start": "2016-05-25T17:22:10.898802931Z",
      "End": "2016-05-25T17:22:10.969631866Z",
      "ExitCode": 1,
      "Output": "stat: can't stat '/etc/passwd': No such file or directory\n"
    },
    {
      "Start": "2016-05-25T17:22:12.971033523Z",
      "End": "2016-05-25T17:22:13.082015516Z",
      "ExitCode": 1,
      "Output": "stat: can't stat '/etc/passwd': No such file or directory\n"
    }
  ]
}
```

健康状态也显示在 `docker ps` 输出中。

### 用户

容器内的默认用户是 `root`(uid = 0)。您可以使用 Dockerfile `USER` 指令设置运行第一个进程的默认用户。启动容器时,可以通过传递 `-u` 选项来覆盖 `USER` 指令。

```text
-u="", --user="": 设置用于指定命令的用户名或 UID,以及可选的组名或 GID。
```

以下示例都是有效的:

```text
--user=[ user | user:group | uid | uid:gid | user:gid | uid:group ]
```

> [!NOTE]
> 如果您传递数字用户 ID,它必须在 0-2147483647 范围内。如果您传递用户名,该用户必须存在于容器中。

### 工作目录

在容器内运行二进制文件的默认工作目录是根目录(`/`)。镜像的默认工作目录使用 Dockerfile `WORKDIR` 命令设置。您可以使用 `docker run` 命令的 `-w`(或 `--workdir`)标志覆盖镜像的默认工作目录:

```text
$ docker run --rm -w /my/workdir alpine pwd
/my/workdir
```

如果目录在容器中不存在,则会创建它。
