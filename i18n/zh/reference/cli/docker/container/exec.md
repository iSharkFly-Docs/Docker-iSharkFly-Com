---
title: docker container exec
description: 在正在运行的容器中执行命令
---

# docker container exec

**描述：** 在正在运行的容器中执行命令

**用法：** `docker container exec [OPTIONS] CONTAINER COMMAND [ARG...]`

**别名：** `docker exec`

## 描述

`docker exec` 命令在正在运行的容器中运行新命令。

您使用 `docker exec` 指定的命令仅在容器的主进程（`PID 1`）运行时运行，如果容器重新启动，它不会重新启动。

该命令在容器的默认工作目录中运行。

该命令必须是可执行文件。链式或引用的命令不起作用。

- 这有效：`docker exec -it my_container sh -c "echo a && echo b"`
- 这不起作用：`docker exec -it my_container "echo a && echo b"`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--detach` |  | 分离模式：在后台运行命令 |
| `--detach-keys` |  | 覆盖用于分离容器的键序列 |
| `-e`, `--env` |  | API 1.25+ 设置环境变量 |
| `--env-file` |  | API 1.25+ 读入环境变量文件 |
| `-i`, `--interactive` |  | 即使未连接也保持 STDIN 打开 |
| `--privileged` |  | 为命令授予扩展权限 |
| `-t`, `--tty` |  | 分配伪 TTY |
| `-u`, `--user` |  | 用户名或 UID（格式：`<name\|uid>[:<group\|gid>]`） |
| `-w`, `--workdir` |  | API 1.35+ 容器内的工作目录 |

## 示例

### 在正在运行的容器上运行 `docker exec`

首先，启动一个容器。

```console
$ docker run --name mycontainer -d -i -t alpine /bin/sh
```

这将从 `alpine` 镜像创建并启动一个名为 `mycontainer` 的容器，以 `sh` shell 作为其主进程。`-d` 选项（`--detach` 的简写）将容器设置为在后台以分离模式运行，并附加伪 TTY（`-t`）。`-i` 选项设置为保持 `STDIN` 连接（`-i`），这可以防止 `sh` 进程立即退出。

接下来，在容器上执行命令。

```console
$ docker exec -d mycontainer touch /tmp/execWorks
```

这会在正在运行的容器 `mycontainer` 中在后台创建一个新文件 `/tmp/execWorks`。

接下来，在容器上执行交互式 `sh` shell。

```console
$ docker exec -it mycontainer sh
```

这将在容器 `mycontainer` 中启动一个新的 shell 会话。

### 为 exec 进程设置环境变量 (--env, -e) {#env}

接下来，在当前 bash 会话中设置环境变量。

`docker exec` 命令继承在创建容器时设置的环境变量。使用 `--env`（或 `-e` 简写）覆盖全局环境变量，或为 `docker exec` 启动的进程设置其他环境变量。

以下示例在容器 `mycontainer` 中创建一个新的 shell 会话，环境变量 `$VAR_A` 设置为 `1`，`$VAR_B` 设置为 `2`。这些环境变量仅对该 `docker exec` 命令启动的 `sh` 进程有效，并且对容器内运行的其他进程不可用。

```console
$ docker exec -e VAR_A=1 -e VAR_B=2 mycontainer env
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
HOSTNAME=f64a4851eb71
VAR_A=1
VAR_B=2
HOME=/root
```

### 提升容器权限 (--privileged) {#privileged}

请参阅 [`docker run --privileged`](/reference/cli/docker/container/run#privileged)。

### 为 exec 进程设置工作目录 (--workdir, -w) {#workdir}

默认情况下，`docker exec` 命令在创建容器时设置的相同工作目录中运行。

```console
$ docker exec -it mycontainer pwd
/
```

您可以使用 `--workdir` 选项（或 `-w` 简写）为要执行的命令指定替代工作目录：

```console
$ docker exec -it -w /root mycontainer pwd
/root
```

### 尝试在暂停的容器上运行 `docker exec`

如果容器已暂停，则 `docker exec` 命令将失败并显示错误：

```console
$ docker pause mycontainer
mycontainer

$ docker ps

CONTAINER ID   IMAGE     COMMAND     CREATED          STATUS                   PORTS     NAMES
482efdf39fac   alpine    "/bin/sh"   17 seconds ago   Up 16 seconds (Paused)             mycontainer

$ docker exec mycontainer sh

Error response from daemon: Container mycontainer is paused, unpause the container before exec

$ echo $?
1
```
