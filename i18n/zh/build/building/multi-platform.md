---
title: 多平台构建
description: 介绍什么是多平台构建以及如何使用 Docker Buildx 执行它们。
---

# 多平台构建

多平台构建是指针对多个不同操作系统或 CPU 架构组合的单次构建调用。在构建镜像时，这使您可以创建一个可以在多个平台上运行的镜像，例如 `linux/amd64`、`linux/arm64` 和 `windows/amd64`。

## 为什么需要多平台构建？

Docker 通过将应用程序及其依赖项打包到容器中来解决"在我的机器上可以运行"的问题。这使得在不同环境（如开发、测试和生产）中运行相同的应用程序变得容易。

但容器化本身只解决了部分问题。容器共享主机内核，这意味着容器内运行的代码必须与主机的架构兼容。这就是为什么您不能在 arm64 主机上运行 `linux/amd64` 容器（除非使用仿真），或者在 Linux 主机上运行 Windows 容器。

多平台构建通过将同一应用程序的多个变体打包到单个镜像中来解决这个问题。这使您可以在不同类型的硬件上运行相同的镜像，例如运行 x86-64 的开发机器或云中基于 ARM 的 Amazon EC2 实例，而无需仿真。

### 单平台镜像和多平台镜像之间的区别

多平台镜像与单平台镜像具有不同的结构。单平台镜像包含一个指向单个配置和一组层的单个清单。多平台镜像包含一个清单列表，指向多个清单，每个清单都指向不同的配置和层集。

![多平台镜像结构](/assets/build/images/single-vs-multiplatform-image.svg)

当您将多平台镜像推送到注册中心时，注册中心会存储清单列表和所有单独的清单。当您拉取镜像时，注册中心会返回清单列表，Docker 会根据主机的架构自动选择正确的变体。例如，如果您在基于 ARM 的 Raspberry Pi 上运行多平台镜像，Docker 会选择 `linux/arm64` 变体。如果您在 x86-64 笔记本电脑上运行相同的镜像，Docker 会选择 `linux/amd64` 变体（如果您使用 Linux 容器）。

## 先决条件

多平台镜像需要支持清单列表的镜像存储。Docker Desktop 和 Docker Engine 29.0+ 默认使用 [containerd 镜像存储](/desktop/features/containerd)，它开箱即用支持多平台镜像。如果您使用这些版本之一，则无需额外设置。

如果您使用的是较旧版本的 Docker Engine，或者从仍使用经典存储驱动程序的较旧版本升级，您有两个选项：

- 使用[守护进程配置文件](/engine/storage/containerd)启用 containerd 镜像存储。
- 使用 `docker-container` 驱动程序创建自定义构建器（请参阅以下部分）。

### 自定义构建器

作为使用 containerd 镜像存储的替代方案，您可以创建使用 `docker-container` 驱动程序的自定义构建器。此驱动程序支持多平台构建，但生成的镜像不会加载到您的 Docker Engine 镜像存储中。您可以使用 `docker build --push` 直接将它们推送到容器注册中心。

```console
$ docker buildx create \
  --name container-builder \
  --driver docker-container \
  --bootstrap --use
```

> [!NOTE]
> 使用 `docker-container` 驱动程序的构建不会自动加载到您的 Docker Engine 镜像存储中。有关更多信息，请参阅[构建驱动程序](/build/builders/drivers/)。

如果您使用的是独立的 Docker Engine，并且需要使用仿真构建多平台镜像，官方 BuildKit 发布版捆绑了 QEMU 用户模式仿真器，因此在大多数情况下您不需要手动安装 QEMU。如果仿真失败，例如使用不附带捆绑仿真器的第三方 BuildKit 包，请参阅[手动安装 QEMU](#install-qemu-manually)。

## 构建多平台镜像

触发构建时，使用 `--platform` 标志定义构建输出的目标平台，例如 `linux/amd64` 和 `linux/arm64`：

```console
$ docker buildx build --platform linux/amd64,linux/arm64 .
```

## 策略

您可以使用三种不同的策略构建多平台镜像，具体取决于您的用例：

1. 通过 [QEMU](#qemu) 使用仿真
2. 使用具有[多个本地节点](#multiple-native-nodes)的构建器
3. 使用多阶段构建进行[交叉编译](#cross-compilation)

### QEMU

在 QEMU 仿真下构建多平台镜像是最简单的入门方法，如果您的构建器已经支持它。使用仿真不需要对 Dockerfile 进行任何更改，BuildKit 会自动检测可用于仿真的架构。

> [!NOTE]
>
> 使用 QEMU 进行仿真可能比本地构建慢得多，特别是对于计算密集型任务，如编译和压缩或解压缩。
>
> 如果可能，请使用[多个本地节点](#multiple-native-nodes)或[交叉编译](#cross-compilation)。

Docker Desktop 默认支持在仿真下运行和构建多平台镜像。无需配置，因为构建器使用 Docker Desktop VM 中捆绑的 QEMU。

#### 手动安装 QEMU

如果 BuildKit 捆绑的 QEMU 仿真器不适用于您的构建，例如使用不附带它们的第三方 BuildKit 包，您可以在主机操作系统上安装 QEMU 并注册可执行文件类型。安装 QEMU 的先决条件是：

- Linux 内核版本 4.8 或更高版本
- `binfmt-support` 版本 2.1.7 或更高版本
- QEMU 二进制文件必须静态编译并使用 `fix_binary` 标志注册

使用 [`tonistiigi/binfmt`](https://github.com/tonistiigi/binfmt) 镜像通过单个命令在主机上安装 QEMU 并注册可执行文件类型：

```console
$ docker run --privileged --rm tonistiigi/binfmt --install all
```

这会安装 QEMU 二进制文件并使用 [`binfmt_misc`](https://en.wikipedia.org/wiki/Binfmt_misc) 注册它们，使 QEMU 能够执行非本地文件格式以进行仿真。

一旦在主机操作系统上安装了 QEMU 并注册了可执行文件类型，它们就会在容器内透明地工作。您可以通过检查 `/proc/sys/fs/binfmt_misc/qemu-*` 中的标志是否包含 `F` 来验证您的注册。

### 多个本地节点

使用多个本地节点可以为 QEMU 无法处理的更复杂情况提供更好的支持，并且还能提供更好的性能。

您可以使用 `--append` 标志向构建器添加额外的节点。

以下命令从名为 `node-amd64` 和 `node-arm64` 的 Docker 上下文创建多节点构建器。此示例假设您已经添加了这些上下文。

```console
$ docker buildx create --use --name mybuild node-amd64
mybuild
$ docker buildx create --append --name mybuild node-arm64
$ docker buildx build --platform linux/amd64,linux/arm64 .
```

虽然这种方法比仿真有优势，但管理多节点构建器会引入设置和管理构建器集群的一些开销。或者，您可以使用 Docker Build Cloud，这是一项在 Docker 基础设施上提供托管多节点构建器的服务。使用 Docker Build Cloud，您可以获得本地多平台 ARM 和 X86 构建器，而无需维护它们的负担。使用云构建器还提供额外的好处，例如共享构建缓存。

注册 Docker Build Cloud 后，将构建器添加到本地环境并开始构建。

```console
$ docker buildx create --driver cloud <ORG>/<BUILDER_NAME>
cloud-<ORG>-<BUILDER_NAME>
$ docker build \
  --builder cloud-<ORG>-<BUILDER_NAME> \
  --platform linux/amd64,linux/arm64,linux/arm/v7 \
  --tag <IMAGE_NAME> \
  --push .
```

有关更多信息，请参阅 [Docker Build Cloud](/build-cloud/)。

### 交叉编译

根据您的项目，如果您使用的编程语言对交叉编译有良好的支持，您可以利用多阶段构建从构建器的本地架构为目标平台构建二进制文件。特殊的构建参数，如 `BUILDPLATFORM` 和 `TARGETPLATFORM`，会自动在您的 Dockerfile 中可用。

在以下示例中，`FROM` 指令使用 `--platform=$BUILDPLATFORM` 选项固定到构建器的本地平台，以防止仿真启动。然后，预定义的 `$BUILDPLATFORM` 和 `$TARGETPLATFORM` 构建参数在 `RUN` 指令中进行插值。在这种情况下，这些值只是通过 `echo` 打印到 stdout，但这说明了如何将它们传递给编译器以进行交叉编译。

```dockerfile
# syntax=docker/dockerfile:1
FROM --platform=$BUILDPLATFORM golang:alpine AS build
ARG TARGETPLATFORM
ARG BUILDPLATFORM
RUN echo "I am running on $BUILDPLATFORM, building for $TARGETPLATFORM" > /log
FROM alpine
COPY --from=build /log /log
```

## 示例

以下是一些多平台构建的示例：

- [使用仿真的简单多平台构建](#simple-multi-platform-build-using-emulation)
- [使用 Docker Build Cloud 的多平台 Neovim 构建](#multi-platform-neovim-build-using-docker-build-cloud)
- [交叉编译 Go 应用程序](#cross-compiling-a-go-application)

### 使用仿真的简单多平台构建

此示例演示如何使用 QEMU 仿真构建简单的多平台镜像。镜像包含一个打印容器架构的单个文件。

先决条件：

- Docker Desktop，或安装了 [QEMU](#install-qemu-manually) 的 Docker Engine

步骤：

1. 创建一个空目录并导航到它：

   ```console
   $ mkdir multi-platform
   $ cd multi-platform
   ```

2. 创建一个简单的 Dockerfile，打印容器的架构：

   ```dockerfile
   # syntax=docker/dockerfile:1
   FROM alpine
   RUN uname -m > /arch
   ```

3. 为 `linux/amd64` 和 `linux/arm64` 构建镜像：

   ```console
   $ docker build --platform linux/amd64,linux/arm64 -t multi-platform .
   ```

4. 运行镜像并打印架构：

   ```console
   $ docker run --rm multi-platform cat /arch
   ```

   - 如果您在 x86-64 机器上运行，您应该看到 `x86_64`。
   - 如果您在 ARM 机器上运行，您应该看到 `aarch64`。

### 使用 Docker Build Cloud 的多平台 Neovim 构建

此示例演示如何使用 Docker Build Cloud 运行多平台构建，以编译和导出 `linux/amd64` 和 `linux/arm64` 平台的 [Neovim](https://github.com/neovim/neovim) 二进制文件。

Docker Build Cloud 提供托管的多节点构建器，支持本地多平台构建，无需仿真，使 CPU 密集型任务（如编译）快得多。

先决条件：

- 您已[注册 Docker Build Cloud 并创建构建器](/build-cloud/setup)

步骤：

1. 创建一个空目录并导航到它：

   ```console
   $ mkdir docker-build-neovim
   $ cd docker-build-neovim
   ```

2. 创建一个构建 Neovim 的 Dockerfile。

   ```dockerfile
   # syntax=docker/dockerfile:1
   FROM debian:bookworm AS build
   WORKDIR /work
   RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
       --mount=type=cache,target=/var/lib/apt,sharing=locked \
       apt-get update && apt-get install -y \
       build-essential \
       cmake \
       curl \
       gettext \
       ninja-build \
       unzip
   ADD https://github.com/neovim/neovim.git#stable .
   RUN make CMAKE_BUILD_TYPE=RelWithDebInfo

   FROM scratch
   COPY --from=build /work/build/bin/nvim /
   ```

3. 使用 Docker Build Cloud 为 `linux/amd64` 和 `linux/arm64` 构建镜像：

   ```console
   $ docker build \
      --builder <cloud-builder> \
      --platform linux/amd64,linux/arm64 \
      --output ./bin .
   ```

   此命令使用云构建器构建镜像并将二进制文件导出到 `bin` 目录。

4. 验证是否为两个平台构建了二进制文件。您应该看到 `linux/amd64` 和 `linux/arm64` 的 `nvim` 二进制文件。

   ```console
   $ tree ./bin
   ./bin
   ├── linux_amd64
   │   └── nvim
   └── linux_arm64
       └── nvim

   3 directories, 2 files
   ```

### 交叉编译 Go 应用程序

此示例演示如何使用多阶段构建为多个平台交叉编译 Go 应用程序。该应用程序是一个简单的 HTTP 服务器，它侦听端口 8080 并返回容器的架构。此示例使用 Go，但相同的原则适用于支持交叉编译的其他编程语言。

Docker 构建的交叉编译通过利用 BuildKit 中预定义的一系列构建参数来工作，这些参数为您提供有关构建器和构建目标平台的信息。您可以使用这些预定义参数将平台信息传递给编译器。

在 Go 中，您可以使用 `GOOS` 和 `GOARCH` 环境变量来指定要为其构建的目标平台。

先决条件：

- Docker Desktop 或 Docker Engine

步骤：

1. 创建一个空目录并导航到它：

   ```console
   $ mkdir go-server
   $ cd go-server
   ```

2. 创建一个构建 Go 应用程序的基础 Dockerfile：

   ```dockerfile
   # syntax=docker/dockerfile:1
   FROM golang:alpine AS build
   WORKDIR /app
   ADD https://github.com/dvdksn/buildme.git#eb6279e0ad8a10003718656c6867539bd9426ad8 .
   RUN go build -o server .

   FROM alpine
   COPY --from=build /app/server /server
   ENTRYPOINT ["/server"]
   ```

   此 Dockerfile 还不能使用交叉编译构建多平台。如果您尝试使用 `docker build` 构建此 Dockerfile，构建器将尝试使用仿真为指定的平台构建镜像。

3. 要添加交叉编译支持，请更新 Dockerfile 以使用预定义的 `BUILDPLATFORM`、`TARGETOS` 和 `TARGETARCH` 构建参数。
   - 使用 `--platform=$BUILDPLATFORM` 选项将 `golang` 镜像固定到构建器的平台。
   - 为 Go 编译阶段添加 `ARG` 指令，以使 `TARGETOS` 和 `TARGETARCH` 构建参数可用于此阶段中的命令。
   - 将 `GOOS` 和 `GOARCH` 环境变量设置为 `TARGETOS` 和 `TARGETARCH` 的值。Go 编译器使用这些变量进行交叉编译。

   <Tabs :tabs="[{label:'更新的 Dockerfile',value:'Updated Dockerfile'},{label:'旧的 Dockerfile',value:'Old Dockerfile'},{label:'差异',value:'Diff'}]">

   <TabItem value="Updated Dockerfile">

   ```dockerfile
   # syntax=docker/dockerfile:1
   FROM --platform=$BUILDPLATFORM golang:alpine AS build
   ARG TARGETOS
   ARG TARGETARCH
   WORKDIR /app
   ADD https://github.com/dvdksn/buildme.git#eb6279e0ad8a10003718656c6867539bd9426ad8 .
   RUN GOOS=${TARGETOS} GOARCH=${TARGETARCH} go build -o server .

   FROM alpine
   COPY --from=build /app/server /server
   ENTRYPOINT ["/server"]
   ```

   </TabItem>

   <TabItem value="Old Dockerfile">

   ```dockerfile
   # syntax=docker/dockerfile:1
   FROM golang:alpine AS build
   WORKDIR /app
   ADD https://github.com/dvdksn/buildme.git#eb6279e0ad8a10003718656c6867539bd9426ad8 .
   RUN go build -o server .

   FROM alpine
   COPY --from=build /app/server /server
   ENTRYPOINT ["/server"]
   ```

   </TabItem>

   <TabItem value="Diff">

   ```diff
   # syntax=docker/dockerfile:1
   -FROM golang:alpine AS build
   +FROM --platform=$BUILDPLATFORM golang:alpine AS build
   +ARG TARGETOS
   +ARG TARGETARCH
   WORKDIR /app
   ADD https://github.com/dvdksn/buildme.git#eb6279e0ad8a10003718656c6867539bd9426ad8 .
   -RUN go build -o server .
   +RUN GOOS=${TARGETOS} GOARCH=${TARGETARCH} go build -o server .

   FROM alpine
   COPY --from=build /app/server /server
   ENTRYPOINT ["/server"]
   ```

   </TabItem>

   </Tabs>

4. 为 `linux/amd64` 和 `linux/arm64` 构建镜像：

   ```console
   $ docker build --platform linux/amd64,linux/arm64 -t go-server .
   ```

此示例展示了如何使用 Docker 构建为多个平台交叉编译 Go 应用程序。如何进行交叉编译的具体步骤可能因您使用的编程语言而异。请参阅您的编程语言的文档，以了解有关为不同平台交叉编译的更多信息。

> [!TIP]
> 您可能还想查看 [xx - Dockerfile 交叉编译助手](https://github.com/tonistiigi/xx)。`xx` 是一个包含实用脚本的 Docker 镜像，可以使使用 Docker 构建进行交叉编译更容易。
