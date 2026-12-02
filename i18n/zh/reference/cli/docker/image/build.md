---
title: docker image build
description: 从 Dockerfile 构建镜像
---

# docker image build

**描述：** 从 Dockerfile 构建镜像

**用法：** `docker image build [OPTIONS] PATH | URL | -`

**别名：** `docker build`, `docker builder build`

## 描述

> [!IMPORTANT]
> 此页面指的是 `docker build` 的**传统实现**，
> 使用传统（BuildKit 之前）的构建后端。
> 此配置仅在构建 Windows 容器时相关。
>
> 有关使用 Buildx 的默认 `docker build` 的信息，
> 请参阅 [`docker buildx build`](/reference/cli/docker/buildx/build)。

使用传统构建器构建时，镜像通过运行一系列 [commit](/reference/cli/docker/container/commit) 从 Dockerfile 创建。与使用 BuildKit 相比，此过程效率低且速度慢，这就是为什么除了构建 Windows 容器之外，所有用例都不推荐使用这种构建策略。它仍然对构建 Windows 容器很有用，因为 BuildKit 尚未对 Windows 完全功能对等。

使用 `docker build` 调用的构建默认使用 Buildx（和 BuildKit），除非：

- 您在 Windows 容器模式下运行 Docker Engine
- 您通过设置环境变量 `DOCKER_BUILDKIT=0` 显式退出使用 BuildKit。

此页面上的描述仅涵盖传统构建器独有的信息，以及传统构建器中的行为与 BuildKit 中行为不同的情况。有关传统构建器和 BuildKit 之间通用的功能和标志（例如 `--tag` 和 `--target`）的信息，请参阅 [`docker buildx build`](/reference/cli/docker/buildx/build) 的文档。

### 传统构建器的构建上下文

构建上下文是您在调用构建命令时传递的位置参数。在以下示例中，上下文是 `.`，表示当前工作目录。

```console
$ docker build .
```

使用传统构建器时，构建上下文会完整地发送到守护进程。使用 BuildKit 时，只传输构建中使用的文件。传统构建器不会预先计算需要哪些文件。这意味着对于具有大型上下文的构建，即使您只使用上下文中包含的文件的子集，上下文传输也可能需要很长时间。

因此，使用传统构建器时，仔细考虑您在指定的上下文中包含哪些文件尤为重要。使用 [`.dockerignore`](/build/concepts/context#dockerignore-files) 文件来排除构建中不需要的文件和目录，使其不会作为构建上下文的一部分发送。

#### 访问构建上下文之外的路径

如果您尝试在 Dockerfile 中使用相对路径访问构建上下文之外的文件，传统构建器将报错。

```dockerfile
FROM alpine
COPY ../../some-dir .
```

```console
$ docker build .
...
Step 2/2 : COPY ../../some-dir .
COPY failed: forbidden path outside the build context: ../../some-dir ()
```

另一方面，BuildKit 会剥离遍历构建上下文之外的前导相对路径。重用前面的示例，路径 `COPY ../../some-dir .` 在 BuildKit 中评估为 `COPY some-dir .`。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--add-host` |  | 添加自定义主机到 IP 的映射（`host:ip`） |
| `--build-arg` |  | 设置构建时变量 |
| `--cache-from` |  | 作为缓存源考虑的镜像 |
| `--cgroup-parent` |  | 为构建期间的 `RUN` 指令设置父 cgroup |
| `--compress` |  | 使用 gzip 压缩构建上下文 |
| `--cpu-period` |  | 限制 CPU CFS（完全公平调度器）周期 |
| `--cpu-quota` |  | 限制 CPU CFS（完全公平调度器）配额 |
| `-c`, `--cpu-shares` |  | CPU 份额（相对权重） |
| `--cpuset-cpus` |  | 允许执行的 CPU（0-3, 0,1） |
| `--cpuset-mems` |  | 允许执行的内存（0-3, 0,1） |
| `-f`, `--file` |  | Dockerfile 的名称（默认为 `PATH/Dockerfile`） |
| `--force-rm` |  | 始终删除中间容器 |
| `--iidfile` |  | 将镜像 ID 写入文件 |
| `--isolation` |  | 容器隔离技术 |
| `--label` |  | 为镜像设置元数据 |
| `-m`, `--memory` |  | 内存限制 |
| `--memory-swap` |  | 交换限制等于内存加交换：-1 以启用无限交换 |
| `--network` |  | API 1.25+ 为构建期间的 RUN 指令设置网络模式 |
| `--no-cache` |  | 构建镜像时不使用缓存 |
| `--platform` |  | API 1.38+ 如果服务器支持多平台，则设置平台 |
| `--pull` |  | 始终尝试拉取镜像的较新版本 |
| `-q`, `--quiet` |  | 抑制构建输出并在成功时打印镜像 ID |
| `--rm` | `true` | 成功构建后删除中间容器 |
| `--security-opt` |  | 安全选项 |
| `--shm-size` |  | `/dev/shm` 的大小 |
| `--squash` |  | API 1.25+ **实验性（守护进程）** 将新构建的层压缩为单个新层 |
| `-t`, `--tag` |  | 以 `name:tag` 格式命名和可选标签 |
| `--target` |  | 设置要构建的目标构建阶段 |
| `--ulimit` |  | Ulimit 选项 |

## 示例

### 为容器指定隔离技术（--isolation） {#isolation}

此选项在您在 Windows 上运行 Docker 容器的情况下很有用。`--isolation=<value>` 选项设置容器的隔离技术。在 Linux 上，唯一支持的是 `default` 选项，它使用 Linux 命名空间。在 Microsoft Windows 上，您可以指定以下值：


| 值 | 描述 |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `default` | 使用 Docker 守护进程的 `--exec-opt` 指定的值。如果 `daemon` 未指定隔离技术，Microsoft Windows 使用 `process` 作为其默认值。 |
| `process` | 仅命名空间隔离。 |
| `hyperv`  | 基于 Hyper-V 虚拟机管理程序分区的隔离。 |

### 可选的安全选项（--security-opt） {#security-opt}

此标志仅在运行 Windows 的守护进程上受支持，并且仅支持 `credentialspec` 选项。`credentialspec` 必须采用 `file://spec.txt` 或 `registry://keyname` 格式。

### 压缩镜像的层（--squash）（实验性） {#squash}

#### 概述

> [!NOTE]
> `--squash` 选项是一个实验性功能，不应被视为稳定。

构建镜像后，此标志将新层压缩到单个新层的新镜像中。压缩不会破坏任何现有镜像，而是创建一个包含压缩层内容的新镜像。这有效地使它看起来像所有 `Dockerfile` 命令都是用单个层创建的。`--squash` 标志保留构建缓存。

如果您的 Dockerfile 产生多个修改相同文件的层，则压缩层可能是有益的。例如，在一个步骤中创建并在另一个步骤中删除的文件。对于其他用例，压缩镜像实际上可能对性能产生负面影响。当拉取由多个层组成的镜像时，守护进程可以并行拉取层，并允许在镜像之间共享层（节省空间）。

对于大多数用例，多阶段构建是更好的选择，因为它们对您的构建提供更细粒度的控制，并且可以利用构建器中的未来优化。有关更多信息，请参阅[多阶段构建](/build/building/multi-stage)部分。

#### 已知限制

`--squash` 选项有许多已知限制：

- 压缩层时，生成的镜像无法利用与其他镜像的层共享，并且可能使用更多空间。仍然支持共享基础镜像。
- 使用此选项时，由于存储两个镜像副本（一个用于具有所有缓存层完整的构建缓存，另一个用于压缩版本），您可能会看到使用的空间大大增加。
- 虽然压缩层可能会产生较小的镜像，但它可能会对性能产生负面影响，因为提取单个层需要更长的时间，并且您无法并行下载单个层。
- 当尝试压缩不对文件系统进行更改的镜像（例如，Dockerfile 仅包含 `ENV` 指令）时，压缩步骤将失败（请参阅 [issue #33823](https://github.com/moby/moby/issues/33823)）。

#### 先决条件

此页面上的示例使用 Docker 23.03 中的实验模式。

您可以通过在启动 Docker 守护进程时使用 `--experimental` 标志或在 `daemon.json` 配置文件中设置 `experimental: true` 来启用实验模式。

默认情况下，实验模式处于禁用状态。要查看 Docker 守护进程的当前配置，请使用 `docker version` 命令并检查 `Engine` 部分中的 `Experimental` 行：

```console
Client: Docker Engine - Community
 Version:           28.5.1
 API version:       1.51
 Go version:        go1.24.8
 Git commit:        e180ab8
 Built:             Wed Oct  8 12:16:17 2025
 OS/Arch:           darwin/arm64
 Context:           desktop-linux

Server: Docker Engine - Community
 Engine:
  Version:          28.5.1
  API version:      1.51 (minimum version 1.24)
  Go version:       go1.24.8
  Git commit:       f8215cc
  Built:            Wed Oct  8 12:18:25 2025
  OS/Arch:          linux/arm64
  Experimental:     true
 [...]
```

#### 使用 `--squash` 标志构建镜像

以下是使用 `--squash` 标志构建的示例。下面是 `Dockerfile`：

```dockerfile
FROM busybox
RUN echo hello > /hello
RUN echo world >> /hello
RUN touch remove_me /remove_me
ENV HELLO=world
RUN rm /remove_me
```

接下来，使用 `--squash` 标志构建名为 `test` 的镜像。

```console
$ docker build --squash -t test .
```

构建完成后，历史记录如下所示。历史记录可能显示层的名称为 `<missing>`，并且有一个新层带有 COMMENT `merge`。

```console
$ docker history test

IMAGE               CREATED             CREATED BY                                      SIZE                COMMENT
4e10cb5b4cac        3 seconds ago                                                       12 B                merge sha256:88a7b0112a41826885df0e7072698006ee8f621c6ab99fca7fe9151d7b599702 to sha256:47bcc53f74dc94b1920f0b34f6036096526296767650f223433fe65c35f149eb
<missing>           5 minutes ago       /bin/sh -c rm /remove_me                        0 B
<missing>           5 minutes ago       /bin/sh -c #(nop) ENV HELLO=world               0 B
<missing>           5 minutes ago       /bin/sh -c touch remove_me /remove_me           0 B
<missing>           5 minutes ago       /bin/sh -c echo world >> /hello                 0 B
<missing>           6 minutes ago       /bin/sh -c echo hello > /hello                  0 B
<missing>           7 weeks ago         /bin/sh -c #(nop) CMD ["sh"]                    0 B
<missing>           7 weeks ago         /bin/sh -c #(nop) ADD file:47ca6e777c36a4cfff   1.113 MB
```

测试镜像，检查 `/remove_me` 是否消失，确保 `hello\nworld` 在 `/hello` 中，确保 `HELLO` 环境变量的值为 `world`。
