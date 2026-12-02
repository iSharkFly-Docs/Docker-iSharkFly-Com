---
title: docker container run
description: 从镜像创建并运行一个新容器
---

# docker container run

**描述：** 从镜像创建并运行一个新容器

**用法：** `docker container run [OPTIONS] IMAGE [COMMAND] [ARG...]`

**别名：** `docker run`

## 描述

`docker run` 命令在新容器中运行命令，如果需要会拉取镜像并启动容器。

您可以使用 `docker start` 重新启动已停止的容器，保留所有之前的更改。
使用 `docker ps -a` 查看所有容器列表，包括已停止的容器。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--add-host` |  | 添加自定义主机到 IP 的映射（host:ip） |
| `--annotation` |  | API 1.43+ 为容器添加注解（传递给 OCI 运行时） |
| `-a`, `--attach` |  | 连接到 STDIN、STDOUT 或 STDERR |
| `--blkio-weight` |  | 块 IO（相对权重），介于 10 和 1000 之间，或 0 表示禁用（默认 0） |
| `--blkio-weight-device` |  | 块 IO 权重（相对设备权重） |
| `--cap-add` |  | 添加 Linux 能力 |
| `--cap-drop` |  | 删除 Linux 能力 |
| `--cgroup-parent` |  | 容器的可选父 cgroup |
| `--cgroupns` |  | API 1.41+ 要使用的 Cgroup 命名空间（host\|private）<br>'host':    在 Docker 宿主机的 cgroup 命名空间中运行容器<br>'private': 在容器自己的私有 cgroup 命名空间中运行<br>'':        使用守护进程上 default-cgroupns-mode 选项配置的 cgroup 命名空间（默认） |
| `--cidfile` |  | 将容器 ID 写入文件 |
| `--cpu-count` |  | CPU 数量（仅限 Windows） |
| `--cpu-percent` |  | CPU 百分比（仅限 Windows） |
| `--cpu-period` |  | 限制 CPU CFS（完全公平调度器）周期 |
| `--cpu-quota` |  | 限制 CPU CFS（完全公平调度器）配额 |
| `--cpu-rt-period` |  | API 1.25+ 限制 CPU 实时周期（微秒） |
| `--cpu-rt-runtime` |  | API 1.25+ 限制 CPU 实时运行时间（微秒） |
| `-c`, `--cpu-shares` |  | CPU 份额（相对权重） |
| `--cpus` |  | API 1.25+ CPU 数量 |
| `--cpuset-cpus` |  | 允许执行的 CPU（0-3, 0,1） |
| `--cpuset-mems` |  | 允许执行的内存节点（0-3, 0,1） |
| `-d`, `--detach` |  | 在后台运行容器并打印容器 ID |
| `--detach-keys` |  | 覆盖用于分离容器的按键序列 |
| `--device` |  | 向容器添加宿主机设备 |
| `--device-cgroup-rule` |  | 向 cgroup 允许的设备列表添加规则 |
| `--device-read-bps` |  | 限制从设备读取的速率（字节/秒） |
| `--device-read-iops` |  | 限制从设备读取的速率（IO/秒） |
| `--device-write-bps` |  | 限制写入设备的速率（字节/秒） |
| `--device-write-iops` |  | 限制写入设备的速率（IO/秒） |
| `--dns` |  | 设置自定义 DNS 服务器 |
| `--dns-option` |  | 设置 DNS 选项 |
| `--dns-search` |  | 设置自定义 DNS 搜索域 |
| `--domainname` |  | 容器 NIS 域名 |
| `--entrypoint` |  | 覆盖镜像的默认 ENTRYPOINT |
| `-e`, `--env` |  | 设置环境变量 |
| `--env-file` |  | 从文件读取环境变量 |
| `--expose` |  | 暴露一个端口或端口范围 |
| `--gpus` |  | API 1.40+ 要添加到容器的 GPU 设备（'all' 表示传递所有 GPU） |
| `--group-add` |  | 添加要加入的额外组 |
| `--health-cmd` |  | 运行以检查健康状况的命令 |
| `--health-interval` |  | 运行检查的时间间隔（ms\|s\|m\|h）（默认 0s） |
| `--health-retries` |  | 报告不健康所需的连续失败次数 |
| `--health-start-interval` |  | API 1.44+ 启动期间运行检查的时间间隔（ms\|s\|m\|h）（默认 0s） |
| `--health-start-period` |  | API 1.29+ 容器初始化的启动期，之后才开始计算健康重试次数（ms\|s\|m\|h）（默认 0s） |
| `--health-timeout` |  | 允许单次检查运行的最长时间（ms\|s\|m\|h）（默认 0s） |
| `--help` |  | 打印用法 |
| `-h`, `--hostname` |  | 容器主机名 |
| `--init` |  | API 1.25+ 在容器内运行一个 init 进程，用于转发信号和回收进程 |
| `-i`, `--interactive` |  | 即使未连接也保持 STDIN 打开 |
| `--io-maxbandwidth` |  | 系统驱动器的最大 IO 带宽限制（仅限 Windows） |
| `--io-maxiops` |  | 系统驱动器的最大 IOps 限制（仅限 Windows） |
| `--ip` | `<nil>` | IPv4 地址（例如 172.30.100.104） |
| `--ip6` | `<nil>` | IPv6 地址（例如 2001:db8::33） |
| `--ipc` |  | 要使用的 IPC 模式 |
| `--isolation` |  | 容器隔离技术 |
| `-l`, `--label` |  | 在容器上设置元数据 |
| `--label-file` |  | 读取以行分隔的标签文件 |
| `--link` |  | 添加到另一个容器的链接 |
| `--link-local-ip` |  | 容器 IPv4/IPv6 链路本地地址 |
| `--log-driver` |  | 容器的日志驱动程序 |
| `--log-opt` |  | 日志驱动程序选项 |
| `--mac-address` |  | 容器 MAC 地址（例如 92:d0:c6:0a:29:33） |
| `-m`, `--memory` |  | 内存限制 |
| `--memory-reservation` |  | 内存软限制 |
| `--memory-swap` |  | 交换限制等于内存加交换：'-1' 表示启用无限交换 |
| `--memory-swappiness` | `-1` | 调整容器内存交换倾向（0 到 100） |
| `--mount` |  | 将文件系统挂载附加到容器 |
| `--name` |  | 为容器分配名称 |
| `--network` |  | 将容器连接到网络 |
| `--network-alias` |  | 为容器添加网络范围的别名 |
| `--no-healthcheck` |  | 禁用任何容器指定的 HEALTHCHECK |
| `--oom-kill-disable` |  | 禁用 OOM Killer |
| `--oom-score-adj` |  | 调整宿主机的 OOM 偏好（-1000 到 1000） |
| `--pid` |  | 要使用的 PID 命名空间 |
| `--pids-limit` |  | 调整容器 pids 限制（设置 -1 表示无限制） |
| `--platform` |  | API 1.32+ 如果服务器支持多平台，则设置平台 |
| `--privileged` |  | 给予此容器扩展权限 |
| `-p`, `--publish` |  | 将容器的端口发布到宿主机 |
| `-P`, `--publish-all` |  | 将所有暴露的端口发布到随机端口 |
| `--pull` | `missing` | 运行前拉取镜像（`always`、`missing`、`never`） |
| `-q`, `--quiet` |  | 抑制拉取输出 |
| `--read-only` |  | 将容器的根文件系统挂载为只读 |
| `--restart` | `no` | 容器退出时应用的重启策略 |
| `--rm` |  | 容器退出时自动删除容器及其关联的匿名卷 |
| `--runtime` |  | 此容器使用的运行时 |
| `--security-opt` |  | 安全选项 |
| `--shm-size` |  | /dev/shm 的大小 |
| `--sig-proxy` | `true` | 将接收到的信号代理到进程 |
| `--stop-signal` |  | 停止容器的信号 |
| `--stop-timeout` |  | API 1.25+ 停止容器的超时时间（秒） |
| `--storage-opt` |  | 容器的存储驱动程序选项 |
| `--sysctl` |  | Sysctl 选项 |
| `--tmpfs` |  | 挂载 tmpfs 目录 |
| `-t`, `--tty` |  | 分配伪 TTY |
| `--ulimit` |  | Ulimit 选项 |
| `--umask` | `<nil>` | API 1.56+ 设置容器的 umask |
| `--use-api-socket` |  | 绑定挂载 Docker API socket 和所需的认证 |
| `-u`, `--user` |  | 用户名或 UID（格式：<name\|uid>[:<group\|gid>]） |
| `--userns` |  | 要使用的用户命名空间 |
| `--uts` |  | 要使用的 UTS 命名空间 |
| `-v`, `--volume` |  | 绑定挂载卷 |
| `--volume-driver` |  | 容器的可选卷驱动程序 |
| `--volumes-from` |  | 从指定的容器挂载卷 |
| `-w`, `--workdir` |  | 容器内的工作目录 |

## 示例

### 分配名称（--name） {#name}

`--name` 标志允许您为容器指定自定义标识符。以下示例使用 `nginx:alpine` 镜像在[分离模式](#detach)下运行名为 `test` 的容器。

```console
$ docker run --name test -d nginx:alpine
4bed76d3ad428b889c56c1ecc2bf2ed95cb08256db22dc5ef5863e1d03252a19
$ docker ps
CONTAINER ID   IMAGE          COMMAND                  CREATED        STATUS                  PORTS     NAMES
4bed76d3ad42   nginx:alpine   "/docker-entrypoint.…"   1 second ago   Up Less than a second   80/tcp    test
```

您可以在其他命令中通过名称引用容器。例如，以下命令停止并删除名为 `test` 的容器：

```console
$ docker stop test
test
$ docker rm test
test
```

如果您不使用 `--name` 标志指定自定义名称，守护进程会为容器分配一个随机生成的名称，例如 `vibrant_cannon`。使用自定义定义的名称可以提供一个容易记住的容器 ID。

此外，如果您将容器连接到用户定义的桥接网络，同一网络上的其他容器可以通过 DNS 按名称引用该容器。

```console
$ docker network create mynet
cb79f45948d87e389e12013fa4d969689ed2c3316985dd832a43aaec9a0fe394
$ docker run --name test --net mynet -d nginx:alpine
58df6ecfbc2ad7c42d088ed028d367f9e22a5f834d7c74c66c0ab0485626c32a
$ docker run --net mynet busybox:latest ping test
PING test (172.18.0.2): 56 data bytes
64 bytes from 172.18.0.2: seq=0 ttl=64 time=0.073 ms
64 bytes from 172.18.0.2: seq=1 ttl=64 time=0.411 ms
64 bytes from 172.18.0.2: seq=2 ttl=64 time=0.319 ms
64 bytes from 172.18.0.2: seq=3 ttl=64 time=0.383 ms
...
```

### 捕获容器 ID（--cidfile） {#cidfile}

为了帮助自动化，您可以让 Docker 将容器 ID 写入您选择的文件。这类似于某些程序可能将其进程 ID 写入文件的方式（您可能见过它们作为 PID 文件）：

```console
$ docker run --cidfile /tmp/docker_test.cid ubuntu echo "test"
```

这将创建一个容器并将 `test` 打印到控制台。`cidfile` 标志使 Docker 尝试创建一个新文件并将容器 ID 写入其中。如果文件已存在，Docker 会返回错误。当 `docker run` 退出时，Docker 会关闭此文件。

### PID 设置（--pid） {#pid}

```text
--pid=""  : 设置容器的 PID（进程）命名空间模式，
             'container:<name|id>': 加入另一个容器的 PID 命名空间
             'host': 在容器内使用宿主机的 PID 命名空间
```

默认情况下，所有容器都启用了 PID 命名空间。

PID 命名空间提供进程的隔离。PID 命名空间移除了系统进程的视图，并允许进程 ID 被重用，包括 PID 1。

在某些情况下，您希望容器共享宿主机的进程命名空间，允许容器内的进程查看系统上的所有进程。例如，您可以构建一个带有调试工具（如 `strace` 或 `gdb`）的容器，但希望在调试容器内的进程时使用这些工具。

#### 示例：在容器中运行 htop

要在与宿主机共享进程命名空间的容器中运行 `htop`：

1. 使用 `--pid=host` 选项运行 alpine 容器：

   ```console
   $ docker run --rm -it --pid=host alpine
   ```

2. 在容器中安装 `htop`：

   ```console
   / # apk add --quiet htop
   ```

3. 调用 `htop` 命令。

   ```console
   / # htop
   ```

#### 示例：加入另一个容器的 PID 命名空间

加入另一个容器的 PID 命名空间对于调试该容器很有用。

1. 启动一个运行 Redis 服务器的容器：

   ```console
   $ docker run --rm --name my-nginx -d nginx:alpine
   ```

2. 运行一个 Alpine 容器，将 `--pid` 命名空间附加到 `my-nginx` 容器：

   ```console
   $ docker run --rm -it --pid=container:my-nginx \
     --cap-add SYS_PTRACE \
     --security-opt seccomp=unconfined \
     alpine
   ```

3. 在 Alpine 容器中安装 `strace`：

   ```console
   / # apk add strace
   ```

4. 附加到进程 1，即 `my-nginx` 容器的进程 ID：

   ```console
   / # strace -p 1
   strace: Process 1 attached
   ```

### 为容器禁用命名空间重映射（--userns） {#userns}

如果您在守护进程上启用了用户命名空间，默认情况下所有容器都会启用用户命名空间。要为特定容器禁用用户命名空间重映射，您可以将 `--userns` 标志设置为 `host`。

```console
docker run --userns=host hello-world
```

`host` 是 `--userns` 标志的唯一有效值。

有关更多信息，请参阅[使用用户命名空间隔离容器](/engine/security/userns-remap)。

### UTS 设置（--uts） {#uts}

```text
--uts=""  : 设置容器的 UTS 命名空间模式
            'host': 在容器内使用宿主机的 UTS 命名空间
```

UTS 命名空间用于设置主机名和对该命名空间中运行的进程可见的域。默认情况下，所有容器（包括使用 `--network=host` 的容器）都有自己的 UTS 命名空间。将 `--uts` 设置为 `host` 会导致容器使用与宿主机相同的 UTS 命名空间。

> [!NOTE]
> Docker 不允许将 `--hostname` 和 `--domainname` 标志与 `--uts=host` 组合使用。这是为了防止在宿主机的 UTS 命名空间中运行的容器尝试更改宿主机的配置。

如果您希望容器的主机名随宿主机主机名的变化而变化，您可能希望与宿主机共享 UTS 命名空间。更高级的用例是从容器更改宿主机的主机名。

### IPC 设置（--ipc） {#ipc}

```text
--ipc="MODE"  : 设置容器的 IPC 模式
```

`--ipc` 标志接受以下值：

| 值                         | 描述                                                                       |
|:---------------------------|:----------------------------------------------------------------------------------|
| ""                         | 使用守护进程的默认值。                                                             |
| "none"                     | 拥有私有 IPC 命名空间，不挂载 /dev/shm。                             |
| "private"                  | 拥有私有 IPC 命名空间。                                                        |
| "shareable"                | 拥有私有 IPC 命名空间，可以与其他容器共享。  |
| "container:<_name-or-ID_>" | 加入另一个（"shareable"）容器的 IPC 命名空间。                             |
| "host"                     | 使用宿主机系统的 IPC 命名空间。                                              |

如果未指定，将使用守护进程默认值，可以是 `"private"` 或 `"shareable"`，取决于守护进程版本和配置。

[System V 进程间通信（IPC）](https://linux.die.net/man/5/ipc)命名空间提供命名共享内存段、信号量和消息队列的隔离。

共享内存段用于以内存速度加速进程间通信，而不是通过管道或网络栈。共享内存通常被数据库和定制构建的高性能应用程序（通常是 C/OpenMPI、使用 boost 库的 C++）用于科学计算和金融服务行业。如果这些类型的应用程序被拆分为多个容器，您可能需要共享容器的 IPC 机制，对主（即"捐赠者"）容器使用 `"shareable"` 模式，对其他容器使用 `"container:<donor-name-or-ID>"`。

### 提升容器权限（--privileged） {#privileged}

`--privileged` 标志为容器提供以下能力：

- 启用所有 Linux 内核能力
- 禁用默认的 seccomp 配置文件
- 禁用默认的 AppArmor 配置文件
- 禁用 SELinux 进程标签
- 授予对所有宿主机设备的访问权限
- 使 `/sys` 可读写
- 使 cgroups 挂载可读写

换句话说，容器几乎可以做宿主机能做的所有事情。此标志的存在是为了允许特殊用例，例如在 Docker 中运行 Docker。

> [!WARNING]
> 请谨慎使用 `--privileged` 标志。
> 带有 `--privileged` 的容器不是安全沙箱化的进程。
> 此模式下的容器可以在宿主机上获得 root shell 并控制系统。
>
> 对于大多数用例，此标志不应该是首选解决方案。
> 如果您的容器需要提升的权限，
> 您应该优先显式授予必要的权限，
> 例如使用 `--cap-add` 添加单个内核能力。
>
> 有关更多信息，请参阅
> [运行时权限和 Linux 能力](/engine/containers/run#runtime-privilege-and-linux-capabilities)
{ .warning }

以下示例不起作用，因为默认情况下，Docker 会删除大多数潜在危险的内核能力，包括 `CAP_SYS_ADMIN`（挂载文件系统所需）。

```console
$ docker run -t -i --rm ubuntu bash
root@bc338942ef20:/# mount -t tmpfs none /mnt
mount: permission denied
```

当您添加 `--privileged` 标志时它可以工作：

```console
$ docker run -t -i --privileged ubuntu bash
root@50e3f57e16e6:/# mount -t tmpfs none /mnt
root@50e3f57e16e6:/# df -h
Filesystem      Size  Used Avail Use% Mounted on
none            1.9G     0  1.9G   0% /mnt
```

### 设置工作目录（-w, --workdir） {#workdir}

```console
$ docker run -w /path/to/dir/ ubuntu pwd
```

`-w` 选项在指定的目录内运行执行的命令，在此示例中为 `/path/to/dir/`。如果路径不存在，Docker 会在容器内创建它。

### 为每个容器设置存储驱动程序选项（--storage-opt） {#storage-opt}

```console
$ docker run -it --storage-opt size=120G fedora /bin/bash
```

这（size）在创建时将容器文件系统大小限制为 120G。此选项仅适用于 `btrfs`、`overlay2`、`windowsfilter` 和 `zfs` 存储驱动程序。

对于 `overlay2` 存储驱动程序，只有当后端文件系统是 `xfs` 并使用 `pquota` 挂载选项挂载时，size 选项才可用。在这些条件下，您可以传递任何小于后端文件系统大小的 size。

对于 `windowsfilter`、`btrfs` 和 `zfs` 存储驱动程序，您不能传递小于默认 BaseFS 大小的 size。

### 挂载 tmpfs（--tmpfs） {#tmpfs}

`--tmpfs` 标志允许您创建 `tmpfs` 挂载。

您可以传递给 `--tmpfs` 的选项与 Linux `mount -t tmpfs -o` 命令相同。以下示例使用 `rw`、`noexec`、`nosuid`、`size=65536k` 选项将空的 `tmpfs` 挂载到容器中。

```console
$ docker run -d --tmpfs /run:rw,noexec,nosuid,size=65536k my_image
```

有关更多信息，请参阅 [tmpfs 挂载](https://docs.docker.com/storage/tmpfs/)。

### 挂载卷（-v） {#volume}

```console
$ docker  run  -v $(pwd):$(pwd) -w $(pwd) -i -t  ubuntu pwd
```

上面的示例使用 `-v` 标志将当前目录以相同路径挂载到容器中，将其设置为工作目录，然后在容器内运行 `pwd` 命令。

从 Docker Engine 23 版本开始，您可以在宿主机上使用相对路径。

```console
$ docker  run  -v ./content:/content -w /content -i -t  ubuntu pwd
```

上面的示例使用 `-v` 标志将当前目录中的 `content` 目录挂载到容器的 `/content` 路径，将其设置为工作目录，然后在容器内运行 `pwd` 命令。

```console
$ docker run -v /doesnt/exist:/foo -w /foo -i -t ubuntu bash
```

当绑定挂载卷的宿主机目录不存在时，Docker 会自动在宿主机上为您创建此目录。在上面的示例中，Docker 会在启动容器之前创建 `/doesnt/exist` 文件夹。

### 只读挂载卷（--read-only） {#read-only}

```console
$ docker run --read-only -v /icanwrite busybox touch /icanwrite/here
```

您可以将卷与 `--read-only` 标志结合使用来控制容器写入文件的位置。`--read-only` 标志将容器的根文件系统挂载为只读，禁止写入容器指定卷以外的位置。

```console
$ docker run -t -i -v /var/run/docker.sock:/var/run/docker.sock -v /path/to/static-docker-binary:/usr/bin/docker busybox sh
```

通过绑定挂载 Docker Unix socket 和静态链接的 Docker 二进制文件（请参阅[获取 Linux 二进制文件](/engine/install/binaries#install-static-binaries)），您可以让容器完全访问创建和操作宿主机的 Docker 守护进程。

在 Windows 上，您必须使用 Windows 风格的路径语义指定路径。

```powershell
PS C:\> docker run -v c:\foo:c:\dest microsoft/nanoserver cmd /s /c type c:\dest\somefile.txt
Contents of file

PS C:\> docker run -v c:\foo:d: microsoft/nanoserver cmd /s /c type d:\somefile.txt
Contents of file
```

以下示例在使用基于 Windows 的容器时会失败，因为容器内卷或绑定挂载的目标必须是以下之一：不存在或空的目录；或 `C:` 以外的驱动器。此外，绑定挂载的源必须是本地目录，而不是文件。

```powershell
net use z: \\remotemachine\share
docker run -v z:\foo:c:\dest ...
docker run -v \\uncpath\to\directory:c:\dest ...
docker run -v c:\foo\somefile.txt:c:\dest ...
docker run -v c:\foo:c: ...
docker run -v c:\foo:c:\existing-directory-with-contents ...
```

有关卷的深入信息，请参阅[在容器中管理数据](https://docs.docker.com/storage/volumes/)

### 使用 --mount 标志添加绑定挂载或卷 {#mount}

`--mount` 标志允许您在容器中挂载卷、宿主机目录和 `tmpfs` 挂载。

`--mount` 标志支持 `-v` 或 `--volume` 标志支持的大多数选项，但使用不同的语法。有关 `--mount` 标志的深入信息，以及 `--volume` 和 `--mount` 之间的比较，请参阅[绑定挂载](https://docs.docker.com/storage/bind-mounts/)。

尽管没有计划弃用 `--volume`，但建议使用 `--mount`。

示例：

```console
$ docker run --read-only --mount type=volume,target=/icanwrite busybox touch /icanwrite/here
```

```console
$ docker run -t -i --mount type=bind,src=/data,dst=/data busybox sh
```

### 发布或暴露端口（-p, --expose） {#publish}

```console
$ docker run -p 127.0.0.1:80:8080/tcp nginx:alpine
```

这将容器的端口 `8080` 绑定到宿主机 `127.0.0.1` 上的 TCP 端口 `80`。您还可以指定 `udp` 和 `sctp` 端口。[网络概述页面](https://docs.docker.com/network/)详细解释了如何使用 Docker 发布端口。

> [!NOTE]
> 如果您在发布容器端口时不指定 IP 地址（即 `-p 80:80` 而不是 `-p 127.0.0.1:80:80`），Docker 默认在所有接口（地址 `0.0.0.0`）上发布端口。这些端口可从外部访问。这也适用于您配置 UFW 阻止此特定端口的情况，因为 Docker 管理其自己的 iptables 规则。[阅读更多](https://docs.docker.com/network/packet-filtering-firewalls/)

```console
$ docker run --expose 80 nginx:alpine
```

这将暴露容器的端口 `80`，但不将端口发布到宿主机系统的接口。

### 发布所有暴露的端口（-P, --publish-all） {#publish-all}

```console
$ docker run -P nginx:alpine
```

`-P` 或 `--publish-all` 标志将所有暴露的端口发布到宿主机。Docker 将每个暴露的端口绑定到宿主机上的随机端口。

`-P` 标志仅发布显式标记为暴露的端口号，使用 Dockerfile `EXPOSE` 指令或 `docker run` 命令的 `--expose` 标志。

端口范围在由 `/proc/sys/net/ipv4/ip_local_port_range` 定义的*临时端口范围*内。使用 `-p` 标志显式映射单个端口或端口范围。

### 设置拉取策略（--pull） {#pull}

使用 `--pull` 标志在创建（和运行）容器时设置镜像拉取策略。

`--pull` 标志可以取以下值之一：

| 值               | 描述                                                                                                       |
|:--------------------|:------------------------------------------------------------------------------------------------------------------|
| `missing`（默认） | 如果在镜像缓存中未找到镜像则拉取镜像，否则使用缓存的镜像。                         |
| `never`             | 不拉取镜像，即使它缺失，如果镜像不在镜像缓存中则产生错误。 |
| `always`            | 在创建容器之前始终执行拉取。                                                              |

从镜像创建（和运行）容器时，守护进程检查镜像是否存在于本地镜像缓存中。如果镜像缺失，会向 CLI 返回错误，允许它启动拉取。

默认值（`missing`）是仅在镜像不存在于守护进程的镜像缓存中时才拉取镜像。此默认值允许您运行仅在本地存在的镜像（例如，您从 Dockerfile 构建但尚未推送到仓库的镜像），并减少网络使用。

`always` 选项在创建容器之前始终启动拉取。此选项确保镜像是最新的，并防止您使用过时的镜像，但在您想要在推送之前测试本地构建的镜像的情况下可能不适用（因为拉取镜像会覆盖镜像缓存中的现有镜像）。

`never` 选项在创建容器时禁用（隐式）拉取镜像，仅使用镜像缓存中可用的镜像。如果找不到指定的镜像，会产生错误，并且不会创建容器。此选项在网络不可用或防止在创建容器时隐式拉取镜像的情况下很有用。

以下示例显示 `docker run` 设置 `--pull=never` 选项，由于镜像在镜像缓存中缺失而产生错误：

```console
$ docker run --pull=never hello-world
docker: Error response from daemon: No such image: hello-world:latest.
```

### 设置环境变量（-e, --env, --env-file） {#env}

```console
$ docker run -e MYVAR1 --env MYVAR2=foo --env-file ./env.list ubuntu bash
```

使用 `-e`、`--env` 和 `--env-file` 标志在您运行的容器中设置简单（非数组）环境变量，或覆盖您正在运行的镜像的 Dockerfile 中定义的变量。

您可以在运行容器时定义变量及其值：

```console
$ docker run --env VAR1=value1 --env VAR2=value2 ubuntu env | grep VAR
VAR1=value1
VAR2=value2
```

您还可以使用导出到本地环境的变量：

```console
export VAR1=value1
export VAR2=value2

$ docker run --env VAR1 --env VAR2 ubuntu env | grep VAR
VAR1=value1
VAR2=value2
```

运行命令时，Docker CLI 客户端检查变量在本地环境中的值并将其传递给容器。如果没有提供 `=` 并且该变量未在本地环境中导出，则该变量在容器中未设置。

您还可以从文件加载环境变量。此文件应使用语法 `<variable>=value`（将变量设置为给定值）或 `<variable>`（从本地环境获取值），以及 `#` 用于注释。以 `#` 开头的行被视为行注释并被忽略，而出现在行中其他位置的 `#` 被视为变量值的一部分。

```console
$ cat env.list
# This is a comment
VAR1=value1
VAR2=value2
USER

$ docker run --env-file env.list ubuntu env | grep -E 'VAR|USER'
VAR1=value1
VAR2=value2
USER=jonzeolla
```

### 在容器上设置元数据（-l, --label, --label-file） {#label}

标签是应用于容器的 `key=value` 元数据对。要用两个标签标记容器：

```console
$ docker run -l my-label --label com.example.foo=bar ubuntu bash
```

`my-label` 键没有指定值，因此标签默认为空字符串（`""`）。要添加多个标签，请重复使用标签标志（`-l` 或 `--label`）。

`key=value` 必须是唯一的，以避免覆盖标签值。如果您指定具有相同键但不同值的标签，每个后续值都会覆盖前一个值。Docker 使用您提供的最后一个 `key=value`。

使用 `--label-file` 标志从文件加载多个标签。用 EOL 标记分隔文件中的每个标签。以下示例从当前目录中的标签文件加载标签：

```console
$ docker run --label-file ./labels ubuntu bash
```

label-file 格式类似于加载环境变量的格式。（与环境变量不同，标签对在容器内运行的进程不可见。）以下示例显示 label-file 格式：

```console
com.example.label1="a label"

# this is a comment
com.example.label2=another\ label
com.example.label3
```

您可以通过提供多个 `--label-file` 标志来加载多个 label-file。

有关使用标签的其他信息，请参阅[标签](https://docs.docker.com/config/labels-custom-metadata/)。

### 将容器连接到网络（--network） {#network}

要启动容器并将其连接到网络，请使用 `--network` 选项。

如果您想将正在运行的容器添加到网络，请使用 `docker network connect` 子命令。

您可以将多个容器连接到同一网络。连接后，容器可以仅使用另一个容器的 IP 地址或名称进行通信。对于支持多主机连接的 `overlay` 网络或自定义插件，连接到同一多主机网络但从不同引擎启动的容器也可以这样通信。

> [!NOTE]
> 默认桥接网络仅允许容器使用内部 IP 地址相互通信。用户创建的桥接网络使用容器名称提供容器之间的 DNS 解析。

您可以使用 `docker network disconnect` 命令将容器从网络断开连接。

以下命令创建一个名为 `my-net` 的网络，并将 `busybox` 容器添加到 `my-net` 网络。

```console
$ docker network create my-net
$ docker run -itd --network=my-net busybox
```

在用户定义的网络上启动容器时，您还可以使用 `--ip` 和 `--ip6` 标志选择容器的 IP 地址。要为容器分配静态 IP，您必须为网络指定子网块。

```console
$ docker network create --subnet 192.0.2.0/24 my-net
$ docker run -itd --network=my-net --ip=192.0.2.69 busybox
```

要将容器连接到多个网络，请重复使用 `--network` 选项。

```console
$ docker network create --subnet 192.0.2.0/24 my-net1
$ docker network create --subnet 192.0.3.0/24 my-net2
$ docker run -itd --network=my-net1 --network=my-net2 busybox
```

要在连接到多个网络时指定选项，请使用 `--network` 标志的扩展语法。可以在扩展 `--network` 语法中指定的逗号分隔选项有：

| 选项          | 顶级等效项                  | 描述                                                                             |
|-----------------|---------------------------------------|-----------------------------------------------------------------------------------------|
| `name`          |                                       | 网络名称（必需）                                                     |
| `alias`         | `--network-alias`                     | 为容器添加网络范围的别名                                              |
| `ip`            | `--ip`                                | IPv4 地址（例如 172.30.100.104）                                                     |
| `ip6`           | `--ip6`                               | IPv6 地址（例如 2001:db8::33）                                       |
| `mac-address`   | `--mac-address`                       | 容器 MAC 地址（例如 92:d0:c6:0a:29:33）                                         |
| `link-local-ip` | `--link-local-ip`                     | 容器 IPv4/IPv6 链路本地地址                                                |
| `driver-opt`    | `docker network connect --driver-opt` | 网络驱动程序选项                                                                  |
| `gw-priority`   |                                       | 最高的 gw-priority 提供默认网关。接受正值和负值。 |

```console
$ docker network create --subnet 192.0.2.0/24 my-net1
$ docker network create --subnet 192.0.3.0/24 my-net2
$ docker run -itd --network=name=my-net1,ip=192.0.2.42 --network=name=my-net2,ip=192.0.3.42 busybox
```

以 `net.ipv4.`、`net.ipv6.` 或 `net.mpls.` 开头的 `sysctl` 设置可以使用 `driver-opt` 标签 `com.docker.network.endpoint.sysctls` 按接口设置。接口名称必须是字符串 `IFNAME`。

要为接口设置多个 `sysctl`，请引用整个 `driver-opt` 字段，如果需要，记得为 shell 转义引号。例如，如果到 `my-net` 的接口名为 `eth0`，以下示例设置 sysctls `net.ipv4.conf.eth0.log_martians=1` 和 `net.ipv4.conf.eth0.forwarding=0`，并分配 IPv4 地址 `192.0.2.42`。

```console
$ docker network create --subnet 192.0.2.0/24 my-net
$ docker run -itd --network=name=my-net,\"driver-opt=com.docker.network.endpoint.sysctls=net.ipv4.conf.IFNAME.log_martians=1,net.ipv4.conf.IFNAME.forwarding=0\",ip=192.0.2.42 busybox
```

> [!NOTE]
> 网络驱动程序可能会限制可以修改的 sysctl 设置，为了保护网络的运行，将来可能会添加新的限制。

有关使用 `run` 命令将容器连接到网络的更多信息，请参阅 [Docker 网络概述](https://docs.docker.com/network/)。

### 从容器挂载卷（--volumes-from） {#volumes-from}

```console
$ docker run --volumes-from 777f7dc92da7 --volumes-from ba8c0c54f0f2:ro -i -t ubuntu pwd
```

`--volumes-from` 标志从引用的容器挂载所有定义的卷。您可以通过重复 `--volumes-from` 参数指定多个容器。容器 ID 可以选择性地以 `:ro` 或 `:rw` 为后缀，以分别以只读或读写模式挂载卷。默认情况下，Docker 以与引用容器相同的模式（读写或只读）挂载卷。

SELinux 等标签系统要求在挂载到容器中的卷内容上放置适当的标签。没有标签，安全系统可能会阻止容器内运行的进程使用该内容。默认情况下，Docker 不会更改操作系统设置的标签。

要更改容器上下文中的标签，您可以在卷挂载中添加两个后缀之一 `:z` 或 `:Z`。这些后缀告诉 Docker 重新标记共享卷上的文件对象。`z` 选项告诉 Docker 两个容器共享卷内容。因此，Docker 使用共享内容标签标记内容。共享卷标签允许所有容器读/写内容。`Z` 选项告诉 Docker 使用私有非共享标签标记内容。只有当前容器可以使用私有卷。

### 分离模式（-d, --detach） {#detach}

`--detach`（或 `-d`）标志将容器作为后台进程启动，不占用您的终端窗口。按设计，以分离模式启动的容器在用于运行容器的根进程退出时退出，除非您还指定 `--rm` 选项。如果您将 `-d` 与 `--rm` 一起使用，容器在退出或守护进程退出时（以先发生者为准）被删除。

不要将 `service x start` 命令传递给分离的容器。例如，此命令尝试启动 `nginx` 服务。

```console
$ docker run -d -p 80:80 my_image service nginx start
```

这成功在容器内启动了 `nginx` 服务。但是，它不符合分离容器范式，因为根进程（`service nginx start`）返回，分离的容器按设计停止。结果，`nginx` 服务启动但无法使用。相反，要启动像 `nginx` Web 服务器这样的进程，请执行以下操作：

```console
$ docker run -d -p 80:80 my_image nginx -g 'daemon off;'
```

要与分离的容器进行输入/输出，请使用网络连接或共享卷。这些是必需的，因为容器不再监听运行 `docker run` 的命令行。

### 覆盖分离序列（--detach-keys） {#detach-keys}

使用 `--detach-keys` 选项覆盖 Docker 分离键序列。如果 Docker 默认序列与您用于其他应用程序的键序列冲突，这很有用。有两种方法可以定义您自己的分离键序列，作为每个容器的覆盖或作为整个配置的配置属性。

要覆盖单个容器的序列，请使用 `docker attach` 命令的 `--detach-keys="<sequence>"` 标志。`<sequence>` 的格式是字母 [a-Z]，或 `ctrl-` 与以下任意组合：

* `a-z`（单个小写字母字符）
* `@`（at 符号）
* `[`（左方括号）
* `\\`（两个反斜杠）
* `_`（下划线）
* `^`（插入符号）

这些 `a`、`ctrl-a`、`X` 或 `ctrl-\\` 值都是有效键序列的示例。要为所有容器配置不同的默认键序列，请参阅[**配置文件**部分](/reference/cli/docker/#configuration-files)。

### 向容器添加宿主机设备（--device） {#device}

```console
$ docker run -it --rm \
    --device=/dev/sdc:/dev/xvdc \
    --device=/dev/sdd \
    --device=/dev/zero:/dev/foobar \
    ubuntu ls -l /dev/{xvdc,sdd,foobar}

brw-rw---- 1 root disk 8, 2 Feb  9 16:05 /dev/xvdc
brw-rw---- 1 root disk 8, 3 Feb  9 16:05 /dev/sdd
crw-rw-rw- 1 root root 1, 5 Feb  9 16:05 /dev/foobar
```

通常需要直接向容器暴露设备。`--device` 选项可以实现这一点。例如，向其他非特权容器（没有 `--privileged` 标志）添加特定的块存储设备或环回设备或音频设备，并让应用程序直接访问它。

默认情况下，容器能够对这些设备进行 `read`、`write` 和 `mknod`。这可以通过在每个 `--device` 标志中使用第三个 `:rwm` 选项集来覆盖。如果容器以特权模式运行，则 Docker 忽略指定的权限。

```console
$ docker run --device=/dev/sda:/dev/xvdc --rm -it ubuntu fdisk  /dev/xvdc

Command (m for help): q
$ docker run --device=/dev/sda:/dev/xvdc:r --rm -it ubuntu fdisk  /dev/xvdc
You will not be able to write the partition table.

Command (m for help): q

$ docker run --device=/dev/sda:/dev/xvdc:rw --rm -it ubuntu fdisk  /dev/xvdc

Command (m for help): q

$ docker run --device=/dev/sda:/dev/xvdc:m --rm -it ubuntu fdisk  /dev/xvdc
fdisk: unable to open /dev/xvdc: Operation not permitted
```

> [!NOTE]
> `--device` 选项不能安全地与临时设备一起使用。您不应该使用 `--device` 将可能被移除的块设备添加到不受信任的容器。

对于 Windows，传递给 `--device` 选项的字符串格式为 `--device=<IdType>/<Id>`。从 Windows Server 2019 和 Windows 10 October 2018 Update 开始，Windows 仅支持 `class` 类型的 IdType 和作为[设备接口类 GUID](https://docs.microsoft.com/en-us/windows-hardware/drivers/install/overview-of-device-interface-classes) 的 Id。请参阅 [Windows 容器文档](https://docs.microsoft.com/en-us/virtualization/windowscontainers/deploy-containers/hardware-devices-in-containers)中定义的表格，了解容器支持的设备接口类 GUID 列表。

如果您为进程隔离的 Windows 容器指定此选项，Docker 会使所有实现请求的设备接口类 GUID 的设备在容器中可用。例如，以下命令使宿主机上的所有 COM 端口在容器中可见。

```powershell
PS C:\> docker run --device=class/86E0D1E0-8089-11D0-9CE4-08003E301F73 mcr.microsoft.com/windows/servercore:ltsc2019
```

> [!NOTE]
> `--device` 选项仅在进程隔离的 Windows 容器上支持，如果容器隔离是 `hyperv`，则会产生错误。

#### CDI 设备

[容器设备接口（CDI）](https://github.com/cncf-tags/container-device-interface/blob/main/SPEC.md)是容器运行时创建能够与第三方设备交互的容器的标准化机制。

CDI 目前仅支持 Linux 容器，自 Docker Engine 28.3.0 起默认启用。

使用 CDI，设备配置使用 JSON 或 YAML 文件以声明方式定义。除了使容器能够与设备节点交互外，它还允许您为设备指定其他配置，例如环境变量、宿主机挂载（如共享对象）和可执行钩子。

您可以使用 `--device` 标志通过设备的完全限定名称引用 CDI 设备，如以下示例所示：

```console
$ docker run --device=vendor.com/class=device-name --rm -it ubuntu
```

这将启动一个 `ubuntu` 容器，访问指定的 CDI 设备 `vendor.com/class=device-name`，假设：

- 请求设备的有效 CDI 规范（JSON 或 YAML 文件）在运行守护进程的系统上可用，位于配置的 CDI 规范目录之一中。
- CDI 功能已在守护进程中启用；请参阅[启用 CDI 设备](/reference/cli/dockerd#configure-cdi-devices)。

### 附加到 STDIN/STDOUT/STDERR（-a, --attach） {#attach}

`--attach`（或 `-a`）标志告诉 `docker run` 绑定到容器的 `STDIN`、`STDOUT` 或 `STDERR`。这使得可以根据需要操作输出和输入。您可以指定要连接到三个标准流（`STDIN`、`STDOUT`、`STDERR`）中的哪个，如下所示：

```console
$ docker run -a stdin -a stdout -i -t ubuntu /bin/bash
```

以下示例通过仅附加到容器的 `STDIN` 将数据管道传输到容器并打印容器的 ID。

```console
$ echo "test" | docker run -i -a stdin ubuntu cat -
```

以下示例不会向控制台打印任何内容，除非有错误，因为输出仅附加到容器的 `STDERR`。容器的日志仍然存储写入 `STDERR` 和 `STDOUT` 的内容。

```console
$ docker run -a stderr ubuntu echo test
```

以下示例展示了使用 `--attach` 将文件管道传输到容器的方法。该命令在构建完成后打印容器的 ID，您可以使用 `docker logs` 检索构建日志。如果您需要将文件或其他内容管道传输到容器并在容器运行完成后检索容器的 ID，这很有用。

```console
$ cat somefile | docker run -i -a stdin mybuilder dobuild
```

> [!NOTE]
> Linux 对在容器内作为 PID 1 运行的进程进行特殊处理：它忽略任何具有默认操作的信号。因此，进程不会在 `SIGINT` 或 `SIGTERM` 时终止，除非它被编码为这样做。

另请参阅 [`docker cp` 命令](/reference/cli/docker/container/cp)。

### 保持 STDIN 打开（-i, --interactive） {#interactive}

`--interactive`（或 `-i`）标志保持容器的 `STDIN` 打开，让您通过标准输入向容器发送输入。

```console
$ echo hello | docker run --rm -i busybox cat
hello
```

`-i` 标志最常与 `--tty` 标志一起使用，将容器的 I/O 流绑定到伪终端，为容器创建交互式终端会话。有关更多示例，请参阅[分配伪 TTY](#tty)。

```console
$ docker run -it debian
root@10a3e71492b0:/# factor 90
90: 2 3 3 5
root@10a3e71492b0:/# exit
exit
```

单独使用 `-i` 标志允许组合，例如将输入管道传输到容器：

```console
$ docker run --rm -i busybox echo "foo bar baz" \
  | docker run --rm -i busybox awk '{ print $2 }' \
  | docker run --rm -i busybox rev
rab
```

### 指定 init 进程 {#init}

您可以使用 `--init` 标志指示应使用 init 进程作为容器中的 PID 1。指定 init 进程可确保在创建的容器内执行 init 系统的通常职责，例如回收僵尸进程。

使用的默认 init 进程是在 Docker 守护进程进程的系统路径中找到的第一个 `docker-init` 可执行文件。默认安装中包含的这个 `docker-init` 二进制文件由 [tini](https://github.com/krallin/tini) 支持。

### 分配伪 TTY（-t, --tty） {#tty}

`--tty`（或 `-t`）标志将伪 TTY 附加到容器，将您的终端连接到容器的 I/O 流。为容器分配伪 TTY 意味着您可以访问 TTY 设备提供的输入和输出功能。

例如，以下命令在 `debian` 容器中运行 `passwd` 命令，为 `root` 用户设置新密码。

```console
$ docker run -i debian passwd root
New password: karjalanpiirakka9
Retype new password: karjalanpiirakka9
passwd: password updated successfully
```

如果您仅使用 `-i` 标志（允许您向容器的 `STDIN` 发送文本）运行此命令，`passwd` 提示会以明文显示密码。但是，如果您尝试相同的操作但添加 `-t` 标志，密码会被隐藏：

```console
$ docker run -it debian passwd root
New password:
Retype new password:
passwd: password updated successfully
```

这是因为 `passwd` 可以使用回显关闭 TTY 功能抑制字符输出到终端。

您可以在没有 `-i` 标志的情况下使用 `-t` 标志。这仍然会为容器分配伪 TTY，但无法写入 `STDIN`。这可能有用的唯一情况是容器的输出需要 TTY 环境。

### 指定自定义 cgroups {#cgroup-parent}

使用 `--cgroup-parent` 标志，您可以传递特定的 cgroup 以在其中运行容器。这允许您自行创建和管理 cgroups。您可以为这些 cgroups 定义自定义资源，并将容器放在共同的父组下。

### 使用动态创建的设备（--device-cgroup-rule） {#device-cgroup-rule}

Docker 在创建时分配容器可用的设备。分配的设备被添加到 cgroup.allow 文件中，并在容器运行时创建到容器中。当您需要向正在运行的容器添加新设备时，这会带来问题。

一种解决方案是向容器添加更宽松的规则，允许它访问更广泛范围的设备。例如，假设容器需要访问主设备号为 `42` 且任意次设备号的字符设备（随着新设备出现而添加），添加以下规则：

```console
$ docker run -d --device-cgroup-rule='c 42:* rmw' --name my-container my-image
```

然后，用户可以要求 `udev` 在设备添加时执行一个脚本，该脚本将 `docker exec my-container mknod newDevX c 42 <minor>` 所需的设备。

> [!NOTE]
> 您仍然需要在 `docker run` / `docker create` 命令中显式添加最初存在的设备。

### 访问 NVIDIA GPU {#gpus}

`--gpus` 标志允许您访问 NVIDIA GPU 资源。首先您需要安装 [nvidia-container-runtime](https://nvidia.github.io/nvidia-container-runtime/)。

> [!NOTE]
> 您也可以使用 `--device` 标志将 GPU 指定为 CDI 设备，请参阅 [CDI 设备](#cdi-devices)。

阅读[指定容器资源](https://docs.docker.com/config/containers/resource_constraints/)了解更多信息。

要使用 `--gpus`，请指定要使用哪些 GPU（或全部）。如果您不提供值，Docker 将使用所有可用的 GPU。以下示例暴露所有可用的 GPU。

```console
$ docker run -it --rm --gpus all ubuntu nvidia-smi
```

使用 `device` 选项指定 GPU。以下示例暴露特定 GPU。

```console
$ docker run -it --rm --gpus device=GPU-3a23c669-1f69-c64e-cf85-44e9b07e7a2a ubuntu nvidia-smi
```

以下示例暴露第一个和第三个 GPU。

```console
$ docker run -it --rm --gpus '"device=0,2"' ubuntu nvidia-smi
```

### 重启策略（--restart） {#restart}

使用 `--restart` 标志指定容器的*重启策略*。重启策略控制 Docker 守护进程在退出后是否重启容器。Docker 支持以下重启策略：

| 标志                       | 描述                                                                                                                                                                                                                                                                                                                                                           |
| :------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `no`                       | 不自动重启容器。（默认）                                                                                                                                                                                                                                                  |
| `on-failure[:max-retries]` | 如果容器由于错误退出（表现为非零退出代码），则重启容器。可选地，使用 `:max-retries` 选项限制 Docker 守护进程尝试重启容器的次数。`on-failure` 策略仅在容器以失败退出时提示重启。如果守护进程重启，它不会重启容器。 |
| `always`                   | 如果容器停止则始终重启。如果手动停止，仅在 Docker 守护进程重启或容器本身手动重启时才会重启。                                                                                                                                                                                                    |
| `unless-stopped`           | 类似于 `always`，除了当容器停止（手动或其他方式）时，即使在 Docker 守护进程重启后也不会重启。                                                                                                                                                                                                         |

```console
$ docker run --restart=always redis
```

这将使用 **always** 重启策略运行 `redis` 容器。如果容器退出，Docker 会重启它。

当容器上的重启策略处于活动状态时，它在 [`docker ps`](/reference/cli/docker/container/ls) 中显示为 `Up` 或 `Restarting`。使用 [`docker events`](/reference/cli/docker/system/events) 查看生效的重启策略也很有用。

在每次重启之前添加递增的延迟（从 100 毫秒开始，每次翻倍），以防止服务器过载。这意味着守护进程等待 100 毫秒，然后是 200 毫秒、400、800、1600 等，直到达到 `on-failure` 限制、最大延迟 1 分钟，或者您 `docker stop` 或 `docker rm -f` 容器。

如果容器成功重启（容器启动并运行至少 10 秒），延迟将重置为其默认值 100 毫秒。

#### 指定重启尝试限制

您可以指定使用 **on-failure** 策略时 Docker 尝试重启容器的最大次数。默认情况下，Docker 永不停止尝试重启容器。

以下示例使用 **on-failure** 重启策略和最大重启计数 10 运行 `redis` 容器。

```console
$ docker run --restart=on-failure:10 redis
```

如果 `redis` 容器连续以非零退出状态退出超过 10 次，Docker 将停止尝试重启容器。提供最大重启限制仅对 **on-failure** 策略有效。

#### 检查容器重启

可以使用 [`docker inspect`](/reference/cli/docker/inspect) 命令获取容器的（尝试的）重启次数。例如，获取名为 "my-container" 的容器的重启次数；

```console
$ docker inspect -f "{{ .RestartCount }}" my-container
2
```

或者，获取容器上次（重新）启动的时间；

```console
$ docker inspect -f "{{ .State.StartedAt }}" my-container
2015-03-04T23:47:07.691840179Z
```

将 `--restart`（重启策略）与 `--rm`（清理）标志组合会导致错误。在容器重启时，附加的客户端会断开连接。

### 清理（--rm） {#rm}

默认情况下，即使容器退出后，容器的文件系统仍然存在。这使调试变得更容易，因为您可以检查容器的最终状态并保留所有数据。

如果您正在运行短期**前台**进程，这些容器文件系统可能会开始堆积。如果您希望 Docker 在容器退出时自动清理容器并删除文件系统，请使用 `--rm` 标志：

```text
--rm: 容器退出时自动删除容器及其关联的匿名卷
```

> [!NOTE]
> 如果您设置 `--rm` 标志，Docker 还会在容器删除时删除与容器关联的匿名卷。这类似于运行 `docker rm -v my-container`。只有未指定名称的卷才会被删除。例如，运行以下命令时，卷 `/foo` 会被删除，但 `/bar` 不会：
>
> ```console
> $ docker run --rm -v /foo -v awesome:/bar busybox top
> ```
>
> 通过 `--volumes-from` 继承的卷使用相同的逻辑删除：如果原始卷使用名称指定，则不会被删除。

### 向容器 hosts 文件添加条目（--add-host） {#add-host}

您可以使用一个或多个 `--add-host` 标志将其他主机添加到容器的 `/etc/hosts` 文件中。此示例为名为 `my-hostname` 的主机添加静态地址：

```console
$ docker run --add-host=my-hostname=8.8.8.8 --rm -it alpine

/ # ping my-hostname
PING my-hostname (8.8.8.8): 56 data bytes
64 bytes from 8.8.8.8: seq=0 ttl=37 time=93.052 ms
64 bytes from 8.8.8.8: seq=1 ttl=37 time=92.467 ms
64 bytes from 8.8.8.8: seq=2 ttl=37 time=92.252 ms
^C
--- my-hostname ping statistics ---
4 packets transmitted, 4 packets received, 0% packet loss
round-trip min/avg/max = 92.209/92.495/93.052 ms
```

您可以用方括号包裹 IPv6 地址：

```console
$ docker run --add-host my-hostname=[2001:db8::33] --rm -it alpine
```

`--add-host` 标志支持特殊的 `host-gateway` 值，该值解析为宿主机的内部 IP 地址。当您希望容器连接到宿主机上运行的服务时，这很有用。

惯例是使用 `host.docker.internal` 作为引用 `host-gateway` 的主机名。Docker Desktop 自动解析此主机名，请参阅[在 Docker Desktop 上探索网络操作指南](/desktop/features/networking/networking-how-tos#connect-a-container-to-a-service-on-the-host)和[配置主机网关 IP](/reference/cli/dockerd#configure-host-gateway-ip)。

以下示例展示了特殊 `host-gateway` 值的工作方式。该示例运行一个 HTTP 服务器，通过 `host.docker.internal` 主机名（解析为宿主机的内部 IP）将文件从宿主机提供给容器。

```console
$ echo "hello from host!" > ./hello
$ python3 -m http.server 8000
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
$ docker run \
  --add-host host.docker.internal=host-gateway \
  curlimages/curl -s host.docker.internal:8000/hello
hello from host!
```

`--add-host` 标志也接受 `:` 分隔符，例如：

```console
$ docker run --add-host=my-hostname:8.8.8.8 --rm -it alpine
```

### 日志驱动程序（--log-driver） {#log-driver}

容器可以有与 Docker 守护进程不同的日志驱动程序。使用 `docker run` 命令的 `--log-driver=<DRIVER>` 配置容器的日志驱动程序。

要了解支持的日志驱动程序及其使用方法，请参阅[配置日志驱动程序](/engine/logging/configure)。

要禁用容器的日志记录，请将 `--log-driver` 标志设置为 `none`：

```console
$ docker run --log-driver=none -d nginx:alpine
5101d3b7fe931c27c2ba0e65fd989654d297393ad65ae238f20b97a020e7295b
$ docker logs 5101d3b
Error response from daemon: configured logging driver does not support reading
```

### 在容器中设置 ulimits（--ulimit） {#ulimit}

由于在容器中设置 `ulimit` 设置需要默认容器中不可用的额外权限，您可以使用 `--ulimit` 标志设置这些。以 `<type>=<soft limit>[:<hard limit>]` 格式指定 `--ulimit` 的软限制和硬限制。例如：

```console
$ docker run --ulimit nofile=1024:1024 --rm debian sh -c "ulimit -n"
1024
```

> [!NOTE]
> 如果您不提供硬限制值，Docker 会将软限制值用于两个值。如果您不提供任何值，它们将从守护进程上设置的默认 `ulimits` 继承。

> [!NOTE]
> `as` 选项已弃用。
> 换句话说，不支持以下脚本：
>
> ```console
> $ docker run -it --ulimit as=1024 fedora /bin/bash
> ```

#### `--ulimit` 支持的选项：

| 选项       | 描述                                               |
|:-------------|:----------------------------------------------------------|
| `core`       | 创建的核心文件的最大大小（`RLIMIT_CORE`）        |
| `cpu`        | CPU 时间限制（秒）（`RLIMIT_CPU`）                  |
| `data`       | 最大数据段大小（`RLIMIT_DATA`）                 |
| `fsize`      | 最大文件大小（`RLIMIT_FSIZE`）                        |
| `locks`      | 最大文件锁数量（`RLIMIT_LOCKS`）             |
| `memlock`    | 最大锁定内存地址空间（`RLIMIT_MEMLOCK`） |
| `msgqueue`   | POSIX 消息队列中的最大字节数（`RLIMIT_MSGQUEUE`） |
| `nice`       | 最大 nice 优先级调整（`RLIMIT_NICE`）          |
| `nofile`     | 最大打开文件描述符数量（`RLIMIT_NOFILE`） |
| `nproc`      | 最大可用进程数（`RLIMIT_NPROC`）    |
| `rss`        | 最大常驻集大小（`RLIMIT_RSS`）                  |
| `rtprio`     | 最大实时调度优先级（`RLIMIT_RTPRIO`）   |
| `rttime`     | 最大实时执行时间（`RLIMIT_RTTIME`）        |
| `sigpending` | 最大挂起信号数量（`RLIMIT_SIGPENDING`）   |
| `stack`      | 最大栈大小（`RLIMIT_STACK`）                       |

Docker 将值发送到适当的操作系统 `syscall` 而不执行任何字节转换。设置值时请考虑这一点。

#### 关于 `nproc` 的使用

使用 `ulimit` 标志设置 `nproc` 时要小心，因为 Linux 使用 `nproc` 设置用户（而不是容器）可用的最大进程数。例如，使用 `daemon` 用户启动四个容器：

```console
$ docker run -d -u daemon --ulimit nproc=3 busybox top

$ docker run -d -u daemon --ulimit nproc=3 busybox top

$ docker run -d -u daemon --ulimit nproc=3 busybox top

$ docker run -d -u daemon --ulimit nproc=3 busybox top
```

第 4 个容器失败并报告 "[8] System error: resource temporarily unavailable" 错误。这是因为调用者设置了 `nproc=3`，导致前三个容器用完了为 `daemon` 用户设置的三个进程配额。

### 设置容器的 umask（--umask） {#umask}

`--umask` 标志设置容器进程的 umask，控制容器内创建的文件和目录的默认权限。该值必须以八进制表示法指定。前导零是可选的。例如，umask 为 `022` 会创建具有 `644` 权限（`-rw-r--r--`）的新文件和具有 `755` 权限（`drwxr-xr-x`）的新目录。

如果您不设置 `--umask` 标志，OCI 运行时会应用其自己的默认 umask。默认 OCI 运行时（runc）使用默认 umask `0022`，但此值是实现定义的，可能因 OCI 运行时而异：

```console
$ docker run --rm busybox sh -c umask
0022
```

当设置 `--umask` 标志时，该值包含在用于容器入口点、使用 `docker exec` 启动的进程以及健康检查的 OCI 进程配置中。OCI 运行时是否遵守该值取决于运行时；runc 遵守 `docker exec` 和健康检查的配置 umask。

要设置自定义 umask，请使用带有八进制值的 `--umask` 标志：

```console
$ docker run --rm --umask 077 busybox sh -c umask
0077
```

umask 也适用于稍后使用 `docker exec` 启动的进程：

```console
$ docker run --rm -d --name umask-test --umask 077 busybox sleep 60
$ docker exec umask-test sh -c umask
0077
```

将 umask 设置为 `0` 不会屏蔽任何权限位，因此文件和目录保持其完整权限。以下示例在容器内创建文件和目录：

```console
$ docker run --rm --umask 0 busybox sh -c 'touch file && mkdir dir && stat -c "%a %n" file dir'
666 file
777 dir
```

### 使用信号停止容器（--stop-signal） {#stop-signal}

`--stop-signal` 标志向容器发送系统调用信号以退出。此信号可以是格式为 `SIG<NAME>` 的信号名称，例如 `SIGKILL`，或者是与内核 syscall 表中位置匹配的无符号数字，例如 `9`。

默认值由镜像中的 [`STOPSIGNAL`](/reference/dockerfile#stopsignal) 定义，如果镜像没有定义 `STOPSIGNAL` 则为 `SIGTERM`。

### 可选安全选项（--security-opt） {#security-opt}

| 选项                                    | 描述                                                                                                                                                                                                      |
|:------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `--security-opt="label=user:USER"`        | 为容器设置标签用户                                                                                                                                                                             |
| `--security-opt="label=role:ROLE"`        | 为容器设置标签角色                                                                                                                                                                             |
| `--security-opt="label=type:TYPE"`        | 为容器设置标签类型                                                                                                                                                                             |
| `--security-opt="label=level:LEVEL"`      | 为容器设置标签级别                                                                                                                                                                            |
| `--security-opt="label=disable"`          | 关闭容器的标签限制                                                                                                                                                                     |
| `--security-opt="apparmor=PROFILE"`       | 设置要应用于容器的 apparmor 配置文件                                                                                                                                                          |
| `--security-opt="no-new-privileges=true"` | 禁止容器进程获得新权限                                                                                                                                                          |
| `--security-opt="seccomp=unconfined"`     | 关闭容器的 seccomp 限制                                                                                                                                                                   |
| `--security-opt="seccomp=builtin"`        | 为容器使用默认（内置）seccomp 配置文件。这可用于为在设置了自定义默认配置文件或禁用 seccomp（"unconfined"）的守护进程上运行的容器启用 seccomp。 |
| `--security-opt="seccomp=profile.json"`   | 用作 seccomp 过滤器的白名单 syscalls seccomp Json 文件                                                                                                                           |
| `--security-opt="systempaths=unconfined"` | 关闭容器系统路径（屏蔽路径、只读路径）的限制                                                                           |

`--security-opt` 标志允许您覆盖容器的默认标签方案。在以下命令中指定级别允许您在容器之间共享相同的内容。

```console
$ docker run --security-opt label=level:s0:c100,c200 -it fedora bash
```

> [!NOTE]
> 不支持 MLS 标签的自动翻译。

要完全禁用容器的安全标签，您可以使用 `label=disable`：

```console
$ docker run --security-opt label=disable -it ubuntu bash
```

如果您想对容器内的进程实施更严格的安全策略，可以指定自定义 `type` 标签。以下示例运行一个仅允许监听 Apache 端口的容器：

```console
$ docker run --security-opt label=type:svirt_apache_t -it ubuntu bash
```

> [!NOTE]
> 您需要编写定义 `svirt_apache_t` 类型的策略。

要防止容器进程获得额外权限，您可以使用以下命令：

```console
$ docker run --security-opt no-new-privileges -it ubuntu bash
```

这意味着像 `su` 或 `sudo` 这样提升权限的命令将不再工作。它还导致任何 seccomp 过滤器在权限被删除后应用，这可能意味着您可以拥有更严格的过滤器集。有关更多详细信息，请参阅[内核文档](https://www.kernel.org/doc/Documentation/prctl/no_new_privs.txt)。

在 Windows 上，您可以使用 `--security-opt` 标志指定 `credentialspec` 选项。`credentialspec` 必须采用 `file://spec.txt` 或 `registry://keyname` 格式。

### 使用超时停止容器（--stop-timeout） {#stop-timeout}

`--stop-timeout` 标志设置发送预定义（见 `--stop-signal`）系统调用信号后等待容器停止的秒数。如果超时后容器仍未退出，则使用 `SIGKILL` 信号强制终止。

如果您将 `--stop-timeout` 设置为 `-1`，则不应用超时，守护进程无限期等待容器退出。

守护进程确定默认值，对于 Linux 容器是 10 秒，对于 Windows 容器是 30 秒。

### 指定容器的隔离技术（--isolation） {#isolation}

此选项在您在 Windows 上运行 Docker 容器时很有用。`--isolation=<value>` 选项设置容器的隔离技术。在 Linux 上，唯一支持的是使用 Linux 命名空间的 `default` 选项。这两个命令在 Linux 上是等效的：

```console
$ docker run -d busybox top
$ docker run -d --isolation default busybox top
```

在 Windows 上，`--isolation` 可以取以下值之一：

| 值     | 描述                                                                                |
|:----------|:-------------------------------------------------------------------------------------------|
| `default` | 使用 Docker 守护进程的 `--exec-opt` 或系统默认值指定的值（见下文）。 |
| `process` | 共享内核命名空间隔离。                                                         |
| `hyperv`  | Hyper-V 虚拟机监控程序分区隔离。                                              |

Windows 服务器操作系统上的默认隔离是 `process`，Windows 客户端操作系统（如 Windows 10）上是 `hyperv`。进程隔离性能更好，但要求镜像和宿主机使用相同的内核版本。

在 Windows 服务器上，假设默认配置，这些命令是等效的，结果是 `process` 隔离：

```powershell
PS C:\> docker run -d microsoft/nanoserver powershell echo process
PS C:\> docker run -d --isolation default microsoft/nanoserver powershell echo process
PS C:\> docker run -d --isolation process microsoft/nanoserver powershell echo process
```

如果您在 Docker `daemon` 上设置了 `--exec-opt isolation=hyperv` 选项，或者正在针对基于 Windows 客户端的守护进程运行，这些命令是等效的，结果是 `hyperv` 隔离：

```powershell
PS C:\> docker run -d microsoft/nanoserver powershell echo hyperv
PS C:\> docker run -d --isolation default microsoft/nanoserver powershell echo hyperv
PS C:\> docker run -d --isolation hyperv microsoft/nanoserver powershell echo hyperv
```

### 指定容器可用内存的硬限制（-m, --memory） {#memory}

这些参数始终设置容器可用内存的上限。Linux 在 cgroup 上设置此值，容器中的应用程序可以在 `/sys/fs/cgroup/memory/memory.limit_in_bytes` 查询它。

在 Windows 上，这会根据您使用的隔离类型对容器产生不同的影响。

- 使用 `process` 隔离，Windows 报告宿主机系统的全部内存，而不是对容器内运行的应用程序的限制

    ```powershell
    PS C:\> docker run -it -m 2GB --isolation=process microsoft/nanoserver powershell Get-ComputerInfo *memory*

    CsTotalPhysicalMemory      : 17064509440
    CsPhyicallyInstalledMemory : 16777216
    OsTotalVisibleMemorySize   : 16664560
    OsFreePhysicalMemory       : 14646720
    OsTotalVirtualMemorySize   : 19154928
    OsFreeVirtualMemory        : 17197440
    OsInUseVirtualMemory       : 1957488
    OsMaxProcessMemorySize     : 137438953344
    ```

- 使用 `hyperv` 隔离，Windows 创建一个足够大的实用程序 VM 来容纳内存限制，加上托管容器所需的最小操作系统。该大小报告为"Total Physical Memory"。

    ```powershell
    PS C:\> docker run -it -m 2GB --isolation=hyperv microsoft/nanoserver powershell Get-ComputerInfo *memory*

    CsTotalPhysicalMemory      : 2683355136
    CsPhyicallyInstalledMemory :
    OsTotalVisibleMemorySize   : 2620464
    OsFreePhysicalMemory       : 2306552
    OsTotalVirtualMemorySize   : 2620464
    OsFreeVirtualMemory        : 2356692
    OsInUseVirtualMemory       : 263772
    OsMaxProcessMemorySize     : 137438953344
    ```

### 在运行时配置命名空间内核参数（sysctls）（--sysctl） {#sysctl}

`--sysctl` 在容器中设置命名空间内核参数（sysctls）。例如，要在容器网络命名空间中开启 IP 转发，请运行此命令：

```console
$ docker run --sysctl net.ipv4.ip_forward=1 someimage
```

> [!NOTE]
> 并非所有 sysctls 都是命名空间的。Docker 不支持更改容器内也会修改宿主机系统的 sysctls。随着内核的发展，我们期望看到更多的 sysctls 变成命名空间的。


#### 当前支持的 sysctls

IPC 命名空间：

- `kernel.msgmax`、`kernel.msgmnb`、`kernel.msgmni`、`kernel.sem`、
  `kernel.shmall`、`kernel.shmmax`、`kernel.shmmni`、`kernel.shm_rmid_forced`。
- 以 `fs.mqueue.*` 开头的 Sysctls
- 如果您使用 `--ipc=host` 选项，这些 sysctls 不允许使用。

网络命名空间：

- 以 `net.*` 开头的 Sysctls
- 如果您使用 `--network=host` 选项，使用这些 sysctls 不允许。
