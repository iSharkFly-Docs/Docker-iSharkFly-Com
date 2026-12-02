---
title: docker image pull
description: 从仓库下载镜像
---

# docker image pull

**描述：** 从仓库下载镜像

**用法：** `docker image pull [OPTIONS] NAME[:TAG|@DIGEST]`

**别名：** `docker pull`

## 描述

您的大多数镜像将在 [Docker Hub](https://hub.docker.com) 仓库的基础镜像之上创建。

[Docker Hub](https://hub.docker.com) 包含许多预构建的镜像，您可以 `pull` 并尝试，而无需定义和配置自己的镜像。

要下载特定镜像或一组镜像（即仓库），请使用 `docker pull`。

### 代理配置

如果您在 HTTP 代理服务器后面，例如在企业环境中，您可能需要配置 Docker 守护进程以使用代理服务器进行拉取和推送镜像等操作。有关详细信息，请参阅 [dockerd 命令行参考](/reference/cli/dockerd#proxy-configuration)。

### 并发下载

默认情况下，Docker 守护进程一次下载镜像的三层。如果您的带宽连接较低，这可能会导致超时问题，您可能希望通过 `--max-concurrent-downloads` 守护进程选项降低此值。有关更多详细信息，请参阅[守护进程文档](/reference/cli/dockerd)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all-tags` |  | 下载仓库中所有标记的镜像 |
| `--platform` |  | API 1.32+ 如果服务器支持多平台，则设置平台 |
| `-q`, `--quiet` |  | 抑制详细输出 |

## 示例

### 从 Docker Hub 拉取镜像

要下载特定镜像或一组镜像（即仓库），请使用 `docker image pull`（或 `docker pull` 简写）。如果未提供标签，Docker Engine 使用 `:latest` 标签作为默认值。此示例拉取 `debian:latest` 镜像：

```console
$ docker image pull debian

Using default tag: latest
latest: Pulling from library/debian
e756f3fdd6a3: Pull complete
Digest: sha256:3f1d6c17773a45c97bd8f158d665c9709d7b29ed7917ac934086ad96f92e4510
Status: Downloaded newer image for debian:latest
docker.io/library/debian:latest
```

Docker 镜像可以由多层组成。在上面的示例中，镜像由单个层组成；`e756f3fdd6a3`。

镜像可以重用层。例如，`debian:bookworm` 镜像与 `debian:latest` 共享其层。因此，拉取 `debian:bookworm` 镜像只会拉取其元数据，而不会拉取其层，因为该层已经存在于本地：

```console
$ docker image pull debian:bookworm

bookworm: Pulling from library/debian
Digest: sha256:3f1d6c17773a45c97bd8f158d665c9709d7b29ed7917ac934086ad96f92e4510
Status: Downloaded newer image for debian:bookworm
docker.io/library/debian:bookworm
```

要查看本地存在哪些镜像，请使用 [`docker images`](/reference/cli/docker/image/ls) 命令：

```console
$ docker images

REPOSITORY   TAG        IMAGE ID       CREATED        SIZE
debian       bookworm   4eacea30377a   8 days ago     124MB
debian       latest     4eacea30377a   8 days ago     124MB
```

Docker 使用内容可寻址镜像存储，镜像 ID 是涵盖镜像配置和层的 SHA256 摘要。在上面的示例中，`debian:bookworm` 和 `debian:latest` 具有相同的镜像 ID，因为它们是用不同名称标记的同一镜像。因为它们是同一镜像，所以它们的层仅存储一次，不会消耗额外的磁盘空间。

有关镜像、层和内容可寻址存储的更多信息，请参阅[了解镜像、容器和存储驱动程序](/engine/storage/drivers/)。


### 按摘要拉取镜像（不可变标识符）

到目前为止，您已经按名称（和"标签"）拉取镜像。使用名称和标签是处理镜像的便捷方式。使用标签时，您可以再次 `docker pull` 镜像以确保您拥有该镜像的最新版本。例如，`docker pull ubuntu:24.04` 拉取 Ubuntu 24.04 镜像的最新版本。

在某些情况下，您不希望镜像更新到较新版本，而是希望使用镜像的固定版本。Docker 使您能够按摘要拉取镜像。按摘要拉取镜像时，您可以准确指定要拉取镜像的哪个版本。这样做允许您将镜像"固定"到该版本，并保证您使用的镜像始终相同。

要知道镜像的摘要，首先拉取镜像。让我们从 Docker Hub 拉取最新的 `ubuntu:24.04` 镜像：

```console
$ docker pull ubuntu:24.04

24.04: Pulling from library/ubuntu
125a6e411906: Pull complete
Digest: sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
Status: Downloaded newer image for ubuntu:24.04
docker.io/library/ubuntu:24.04
```

拉取完成后，Docker 会打印镜像的摘要。在上面的示例中，镜像的摘要是：

```console
sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
```

推送到仓库时，Docker 也会打印镜像的摘要。如果您想固定到刚刚推送的镜像版本，这可能很有用。

在拉取镜像时，摘要代替标签，例如，要按摘要拉取上面的镜像，请运行以下命令：

```console
$ docker pull ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30

docker.io/library/ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30: Pulling from library/ubuntu
Digest: sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
Status: Image is up to date for ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
docker.io/library/ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
```

摘要也可以在 Dockerfile 的 `FROM` 中使用，例如：

```dockerfile
FROM ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
LABEL org.opencontainers.image.authors="some maintainer <maintainer@example.com>"
```

> [!NOTE]
> 使用此功能将镜像"固定"到时间中的特定版本。因此，Docker 不会拉取镜像的更新版本，其中可能包括安全更新。如果您想拉取更新的镜像，您需要相应地更改摘要。


### 从不同的仓库拉取

默认情况下，`docker pull` 从 [Docker Hub](https://hub.docker.com) 拉取镜像。也可以手动指定要从中拉取的仓库的路径。例如，如果您设置了本地仓库，则可以指定其路径从中拉取。仓库路径类似于 URL，但不包含协议说明符（`https://`）。

以下命令从侦听端口 5000（`myregistry.local:5000`）的本地仓库拉取 `testing/test-image` 镜像：

```console
$ docker image pull myregistry.local:5000/testing/test-image
```

仓库凭据由 [docker login](/reference/cli/docker/login) 管理。

Docker 使用 `https://` 协议与仓库通信，除非允许通过不安全连接访问仓库。有关更多信息，请参阅[不安全的仓库](/reference/cli/dockerd#insecure-registries)部分。


### 拉取具有多个镜像的仓库（-a, --all-tags） {#all-tags}

默认情况下，`docker pull` 从仓库拉取单个镜像。仓库可以包含多个镜像。要从仓库拉取所有镜像，请在使用 `docker pull` 时提供 `-a`（或 `--all-tags`）选项。

此命令从 `ubuntu` 仓库拉取所有镜像：

```console
$ docker image pull --all-tags ubuntu

Pulling repository ubuntu
ad57ef8d78d7: Download complete
105182bb5e8b: Download complete
511136ea3c5a: Download complete
73bd853d2ea5: Download complete
....

Status: Downloaded newer image for ubuntu
```

拉取完成后，使用 `docker image ls` 命令（或 `docker images` 简写）查看已拉取的镜像。以下示例显示了本地存在的所有 `ubuntu` 镜像：

```console
$ docker image ls --filter reference=ubuntu
REPOSITORY   TAG       IMAGE ID       CREATED        SIZE
ubuntu       22.04     8a3cdc4d1ad3   3 weeks ago    77.9MB
ubuntu       jammy     8a3cdc4d1ad3   3 weeks ago    77.9MB
ubuntu       24.04     35a88802559d   6 weeks ago    78.1MB
ubuntu       latest    35a88802559d   6 weeks ago    78.1MB
ubuntu       noble     35a88802559d   6 weeks ago    78.1MB
```

### 取消拉取

终止 `docker pull` 进程，例如在终端中运行时按 `CTRL-c`，将终止拉取操作。

```console
$ docker pull ubuntu

Using default tag: latest
latest: Pulling from library/ubuntu
a3ed95caeb02: Pulling fs layer
236608c7b546: Pulling fs layer
^C
```

当守护进程和客户端（发起拉取）之间的连接因任何原因被切断或丢失，或者命令被手动终止时，Engine 会终止拉取操作。
