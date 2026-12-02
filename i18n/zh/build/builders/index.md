---
title: 构建器
description: 了解构建器以及如何管理它们
---

# 构建器

构建器是一个 BuildKit 守护进程，可用于运行构建。BuildKit 是解决 Dockerfile 中构建步骤以生成容器镜像或其他构建产物的构建引擎。

你可以创建和管理构建器、检查它们，甚至连接到远程运行的构建器。你可以使用 Docker CLI 与构建器交互。

## 默认构建器

Docker Engine 会自动创建一个成为构建默认后端的构建器。此构建器使用与守护进程捆绑的 BuildKit 库。此构建器不需要配置。

默认构建器直接绑定到 Docker 守护进程及其[上下文](/engine/manage-resources/contexts)。如果你更改 Docker 上下文，你的 `default` 构建器将指向新的 Docker 上下文。

## 构建驱动程序

Buildx 实现了[构建驱动程序](/build/builders/drivers/)的概念来引用不同的构建器配置。由守护进程创建的默认构建器使用 [`docker` 驱动程序](/build/builders/drivers/docker)。

Buildx 支持以下构建驱动程序：

- `docker`：使用与 Docker 守护进程捆绑的 BuildKit 库。
- `docker-container`：使用 Docker 创建专用的 BuildKit 容器。
- `kubernetes`：在 Kubernetes 集群中创建 BuildKit Pod。
- `remote`：直接连接到手动管理的 BuildKit 守护进程。

## 选定的构建器

选定的构建器是指运行构建命令时默认使用的构建器。

当你运行构建或以某种方式使用 CLI 与构建器交互时，可以使用可选的 `--builder` 标志或 `BUILDX_BUILDER` [环境变量](/build/building/variables#buildx_builder)按名称指定构建器。如果不指定构建器，则使用选定的构建器。

使用 `docker buildx ls` 命令查看可用的构建器实例。构建器名称旁边的星号（`*`）表示选定的构建器。

```console
$ docker buildx ls
NAME/NODE       DRIVER/ENDPOINT      STATUS   BUILDKIT PLATFORMS
default *       docker
  default       default              running  v0.11.6  linux/amd64, linux/amd64/v2, linux/amd64/v3, linux/386
my_builder      docker-container
  my_builder0   default              running  v0.11.6  linux/amd64, linux/amd64/v2, linux/amd64/v3, linux/386
```

### 选择不同的构建器

要在构建器之间切换，请使用 `docker buildx use <name>` 命令。

运行此命令后，当你调用构建时，你指定的构建器会被自动选中。

### `docker build` 和 `docker buildx build` 之间的区别

尽管 `docker build` 是 `docker buildx build` 的别名，但两个命令之间存在细微差异。使用 Buildx，构建客户端和守护进程（BuildKit）是解耦的。这意味着你可以从单个客户端使用多个构建器，甚至是远程构建器。

`docker build` 命令始终默认使用与 Docker Engine 捆绑的默认构建器，以确保与旧版本 Docker CLI 的向后兼容性。另一方面，`docker buildx build` 命令在将构建发送到 BuildKit 之前会检查你是否已将不同的构建器设置为默认构建器。

要将 `docker build` 命令与非默认构建器一起使用，必须显式指定构建器：

- 使用 `--builder` 标志：

  ```console
  $ docker build --builder my_builder .
  ```

- 或者使用 `BUILDX_BUILDER` 环境变量：

  ```console
  $ BUILDX_BUILDER=my_builder docker build .
  ```

<!-- vale Docker.We = NO -->

一般来说，我们建议在你想使用自定义构建器时使用 `docker buildx build` 命令。这可以确保你的[选定构建器](#选定的构建器)配置被正确解释。

<!-- vale Docker.We = YES -->

## 其他信息

- 有关如何与构建器交互和管理构建器的信息，请参阅[管理构建器](/build/builders/manage)
- 要了解不同类型的构建器，请参阅[构建驱动程序](/build/builders/drivers/)
