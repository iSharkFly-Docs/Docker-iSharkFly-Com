---
title: 导出器概述
description: 构建导出器定义构建结果的输出格式
---

# 导出器概述

导出器将您的构建结果保存到指定的输出类型。您可以使用 [`--output` CLI 选项](/reference/cli/docker/buildx/build#output)指定要使用的导出器。Buildx 支持以下导出器:

- `image`: 将构建结果导出到容器镜像。
- `registry`: 将构建结果导出到容器镜像,并将其推送到指定的注册表。
- `local`: 将构建根文件系统导出到本地目录。
- `tar`: 将构建根文件系统打包到本地 tarball。
- `oci`: 将构建结果以 [OCI 镜像布局](https://github.com/opencontainers/image-spec/blob/v1.0.1/image-layout.md)格式导出到本地文件系统。
- `docker`: 将构建结果以 [Docker 镜像规范 v1.2.0](https://github.com/moby/moby/blob/v25.0.0/image/spec/v1.2.md) 格式导出到本地文件系统。
- `cacheonly`: 不导出构建输出,但运行构建并创建缓存。

## 使用导出器

要指定导出器,请使用以下命令语法:

```console
$ docker buildx build --tag <registry>/<image> \
  --output type=<TYPE> .
```

大多数常见用例不需要您明确指定要使用的导出器。只有当您打算自定义输出或想要将其保存到磁盘时,才需要指定导出器。`--load` 和 `--push` 选项允许 Buildx 推断要使用的导出器设置。

例如,如果您将 `--push` 选项与 `--tag` 结合使用,Buildx 会自动使用 `image` 导出器,并配置导出器将结果推送到指定的注册表。

要充分利用 BuildKit 提供的各种导出器的灵活性,您可以使用 `--output` 标志来配置导出器选项。

## 使用案例

每种导出器类型都是为不同的用例设计的。以下部分描述了一些常见场景,以及如何使用导出器生成所需的输出。

### 加载到镜像存储

Buildx 通常用于构建可以加载到镜像存储的容器镜像。这就是 `docker` 导出器的用武之地。以下示例显示了如何使用 `docker` 导出器构建镜像,并使用 `--output` 选项将该镜像加载到本地镜像存储:

```console
$ docker buildx build \
  --output type=docker,name=<registry>/<image> .
```

如果您提供 `--tag` 和 `--load` 选项,Buildx CLI 将自动使用 `docker` 导出器并将其加载到镜像存储:

```console
$ docker buildx build --tag <registry>/<image> --load .
```

使用 `docker` 驱动程序构建的镜像会自动加载到本地镜像存储。

加载到镜像存储的镜像在构建完成后立即可用于 `docker run`,并且当您运行 `docker images` 命令时,您会在镜像列表中看到它们。

#### 从 Docker Build Cloud 加载结果

使用 [cloud 驱动程序](/build/builders/drivers/cloud)的构建在远程 Docker Build Cloud 工作节点上运行。您仍然可以将镜像加载到 Docker Engine 中,使其可用于 `docker run` 和 `docker images`,而无需先将其推送到注册表。

[目标 Docker 上下文](/engine/manage-resources/contexts)确定哪个 Docker Engine 镜像存储接收镜像。本地上下文将其加载到本地镜像存储。远程上下文将其加载到远程 Docker 守护进程的镜像存储。

当您不指定输出时,Buildx 会将未标记的构建结果留在云构建缓存中,而不会将其加载到 Docker Engine。如果您使用 `--tag`,当构建针对单个平台并在一个云节点上运行时,Buildx 会自动加载镜像。使用 `--load` 明确请求加载。`--load` 标志是 `--output type=docker` 的简写。

要在构建缓存中留下标记的结果,请使用 `--output type=cacheonly`。设置 `default-load=false` 不会关闭没有明确输出的标记云构建的自动加载。

当直接加载不可用时,Buildx 使用标准导出器路径。这包括多节点或多平台构建、对多个不同镜像输出的请求、针对不同 Docker 上下文的输出以及写入文件、标准输出或目录的输出。如果目标上下文不支持直接加载,标准路径也适用。

### 推送到注册表

要将构建的镜像推送到容器注册表,您可以使用 `registry` 或 `image` 导出器。

当您将 `--push` 选项传递给 Buildx CLI 时,您指示 BuildKit 将构建的镜像推送到指定的注册表:

```console
$ docker buildx build --tag <registry>/<image> --push .
```

在底层,这使用 `image` 导出器,并设置 `push` 参数。这与使用 `--output` 选项的以下长格式命令相同:

```console
$ docker buildx build \
  --output type=image,name=<registry>/<image>,push=true .
```

您还可以使用 `registry` 导出器,它执行相同的操作:

```console
$ docker buildx build \
  --output type=registry,name=<registry>/<image> .
```

### 将镜像布局导出到文件

您可以使用 `oci` 或 `docker` 导出器将构建结果保存到本地文件系统上的镜像布局。这两个导出器都会生成一个包含相应镜像布局的 tar 归档文件。`dest` 参数定义 tarball 的目标输出路径。

```console
$ docker buildx build --output type=oci,dest=./image.tar .
[+] Building 0.8s (7/7) FINISHED
 ...
 => exporting to oci image format                                                                     0.0s
 => exporting layers                                                                                  0.0s
 => exporting manifest sha256:c1ef01a0a0ef94a7064d5cbce408075730410060e253ff8525d1e5f7e27bc900        0.0s
 => exporting config sha256:eadab326c1866dd247efb52cb715ba742bd0f05b6a205439f107cf91b3abc853          0.0s
 => sending tarball                                                                                   0.0s
$ mkdir -p out && tar -C out -xf ./image.tar
$ tree out
out
├── blobs
│   └── sha256
│       ├── 9b18e9b68314027565b90ff6189d65942c0f7986da80df008b8431276885218e
│       ├── c78795f3c329dbbbfb14d0d32288dea25c3cd12f31bd0213be694332a70c7f13
│       ├── d1cf38078fa218d15715e2afcf71588ee482352d697532cf316626164699a0e2
│       ├── e84fa1df52d2abdfac52165755d5d1c7621d74eda8e12881f6b0d38a36e01775
│       └── fe9e23793a27fe30374308988283d40047628c73f91f577432a0d05ab0160de7
├── index.json
├── manifest.json
└── oci-layout
```

### 导出文件系统

如果您不想从构建结果构建镜像,而是导出构建的文件系统,您可以使用 `local` 和 `tar` 导出器。

`local` 导出器将文件系统解包到指定位置的目录结构中。`tar` 导出器创建一个 tarball 归档文件。

```console
$ docker buildx build --output type=local,dest=<path/to/output> .
```

`local` 导出器在[多阶段构建](/build/building/multi-stage)中很有用,因为它允许您仅导出最少数量的构建工件,例如自包含的二进制文件。

### 仅缓存导出

如果您只想运行构建而不导出任何输出,可以使用 `cacheonly` 导出器。例如,如果您想运行测试构建,这可能很有用。或者,如果您想先运行构建,然后使用后续命令创建导出。`cacheonly` 导出器创建一个构建缓存,因此任何后续构建都是即时的。

```console
$ docker buildx build --output type=cacheonly
```

如果您不指定导出器,并且不提供自动选择适当导出器的 `--load` 等简写选项,Buildx 默认使用 `cacheonly` 导出器。除非您使用 `docker` 驱动程序进行构建,在这种情况下您使用 `docker` 导出器。

当使用 `cacheonly` 作为默认值时,Buildx 会记录警告消息:

```console
$ docker buildx build .
WARNING: No output specified with docker-container driver.
         Build result will only remain in the build cache.
         To push result image into registry use --push or
         to load image into docker use --load
```

## 多个导出器

> **需要:** Docker Buildx [0.13.0](https://github.com/docker/buildx/releases/tag/v0.13.0) 及更高版本

您可以通过多次指定 `--output` 标志为任何给定的构建使用多个导出器。这需要 **Buildx 和 BuildKit** 版本 0.13.0 或更高版本。

以下示例运行单个构建,使用三个不同的导出器:

- `registry` 导出器将镜像推送到注册表
- `local` 导出器将构建结果提取到本地文件系统
- `--load` 标志(`docker` 导出器的简写)将结果加载到本地镜像存储。

```console
$ docker buildx build \
  --output type=registry,tag=<registry>/<image> \
  --output type=local,dest=<path/to/output> \
  --load .
```

## 配置选项

本节描述导出器可用的一些配置选项。

此处描述的选项至少对两个或更多导出器类型是通用的。此外,不同的导出器类型也支持特定的参数。有关哪些配置参数适用的更多信息,请参阅有关每个导出器的详细页面。

此处描述的常见参数是:

- [压缩](#compression)
- [OCI 媒体类型](#oci-media-types)

### 压缩

当您导出压缩输出时,您可以配置要使用的确切压缩算法和级别。虽然默认值提供了良好的开箱即用体验,但您可以调整参数以优化存储与计算成本。更改压缩参数可以减少所需的存储空间,并改善镜像下载时间,但会增加构建时间。

要选择压缩算法,您可以使用 `compression` 选项。例如,要使用 `compression=zstd` 构建 `image`:

```console
$ docker buildx build \
  --output type=image,name=<registry>/<image>,push=true,compression=zstd .
```

使用 `compression-level=<value>` 选项与 `compression` 参数一起为支持它的算法选择压缩级别:

- `gzip` 和 `estargz` 为 0-9
- `zstd` 为 0-22

作为一般规则,数字越高,生成的文件越小,压缩运行的时间越长。

使用 `force-compression=true` 选项强制重新压缩从先前镜像导入的层,如果请求的压缩算法与先前的压缩算法不同。

> [!NOTE]
>
> `gzip` 和 `estargz` 压缩方法使用 [`compress/gzip` 包](https://pkg.go.dev/compress/gzip),而 `zstd` 使用 [`github.com/klauspost/compress/zstd` 包](https://github.com/klauspost/compress/tree/master/zstd)。

#### zstd 压缩级别

当您指定 `compression=zstd` 时,`compression-level` 参数接受从 0 到 22 的值。BuildKit 将这些值映射到四个内部压缩级别:

| compression-level | 内部级别 | 大约的 zstd 级别 | 描述 |
| ----------------- | -------------- | ---------------------- | ------------------------------------- |
| 0-2               | Fastest        | ~1                     | 最快的压缩,文件大小较大 |
| 3-6 (默认)     | Default        | ~3                     | 平衡的压缩和速度 |
| 7-8               | Better         | ~7                     | 更好的压缩,较慢 |
| 9-22              | Best           | ~11                    | 最佳压缩,最慢 |

例如,设置 `compression-level=5` 和 `compression-level=6` 产生相同的压缩输出,因为两者都映射到"Default"内部级别。

### OCI 媒体类型

`image`、`registry`、`oci` 和 `docker` 导出器创建容器镜像。`image`、`registry` 和 `oci` 导出器默认使用 OCI 媒体类型,而 `docker` 导出器默认使用 Docker 媒体类型。

使用 `oci-mediatypes=false` 为镜像导出请求 Docker 媒体类型:

```console
$ docker buildx build \
  --output type=image,name=<registry>/<image>,push=true,oci-mediatypes=false .
```

要明确请求 OCI 媒体类型,请设置 `oci-mediatypes=true`。

```console
$ docker buildx build \
  --output type=image,name=<registry>/<image>,push=true,oci-mediatypes=true .
```

## 下一步

阅读有关每个导出器的信息以了解它们的工作原理以及如何使用它们:

- [镜像和注册表导出器](/build/exporters/image-registry)
- [OCI 和 Docker 导出器](/build/exporters/oci-docker)
- [本地和 tar 导出器](/build/exporters/local-tar)
