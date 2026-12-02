---
title: 构建驱动程序
description: 构建驱动程序是 BuildKit 后端如何以及在何处运行的配置。
---

# 构建驱动程序

构建驱动程序是 BuildKit 后端如何以及在何处运行的配置。驱动程序设置是可自定义的，允许对构建器进行细粒度控制。Buildx 支持以下驱动程序：

- `docker`：使用与 Docker 守护进程捆绑的 BuildKit 库。
- `docker-container`：使用 Docker 创建专用的 BuildKit 容器。
- `cloud`：连接到 Docker Build Cloud 中的托管构建器。
- `kubernetes`：在 Kubernetes 集群中创建 BuildKit Pod。
- `remote`：直接连接到手动管理的 BuildKit 守护进程。

不同的驱动程序支持不同的用例。默认的 `docker` 驱动程序优先考虑简单性和易用性。它对缓存和输出格式等高级功能的支持有限，并且不可配置。其他驱动程序提供更多灵活性，更适合处理高级场景。

下表概述了驱动程序之间的一些差异。

| 功能                    |  `docker`   | `docker-container` |     `cloud`      | `kubernetes` |      `remote`      |
| :---------------------- | :---------: | :----------------: | :--------------: | :----------: | :----------------: |
| **自动加载镜像**         |     ✅      |                    |   有条件        |              |                    |
| **缓存导出**            |     ✅\*     |         ✅         |        ✅        |      ✅      |         ✅         |
| **Tarball 输出**        |             |         ✅         |        ✅        |      ✅      |         ✅         |
| **多架构镜像**          |             |         ✅         |        ✅        |      ✅      |         ✅         |
| **BuildKit 配置**       |             |         ✅         | 由 Docker 管理   |      ✅      | 外部管理           |

\* _`docker` 驱动程序不支持所有缓存导出选项。有关更多信息，请参阅[缓存存储后端](/build/cache/backends/)。_

## 加载到本地镜像存储

`docker` 驱动程序会自动将镜像加载到本地镜像存储中。使用 Docker Build Cloud 时，如果你不指定输出，未标记的结果将保留在云构建缓存中。如果构建针对单个平台并在一个云节点上运行，则使用 `--tag` 会自动加载镜像。使用其他驱动程序时，如果不指定输出，构建结果将保留在构建缓存中。

要使用不会自动加载结果的驱动程序构建镜像，请在构建命令中使用 `--load` 标志：

   ```console
   $ docker buildx build --load -t <image> --builder=container .
   ...
   => exporting to oci image format                                                                                                      7.7s
   => => exporting layers                                                                                                                4.9s
   => => exporting manifest sha256:4e4ca161fa338be2c303445411900ebbc5fc086153a0b846ac12996960b479d3                                      0.0s
   => => exporting config sha256:adf3eec768a14b6e183a1010cb96d91155a82fd722a1091440c88f3747f1f53f                                        0.0s
   => => sending tarball                                                                                                                 2.8s
   => importing to docker
   ```

   使用此选项，构建完成后镜像将在镜像存储中可用：

   ```console
   $ docker image ls
   REPOSITORY                       TAG               IMAGE ID       CREATED             SIZE
   <image>                          latest            adf3eec768a1   2 minutes ago       197MB
   ```

### 默认加载

> **要求：** Docker Buildx [0.14.0](https://github.com/docker/buildx/releases/tag/v0.14.0) 及更高版本

你可以配置自定义构建驱动程序的行为类似于默认的 `docker` 驱动程序，并默认将镜像加载到本地镜像存储。为此，在创建构建器时设置 `default-load` 驱动程序选项：

```console
$ docker buildx create --driver-opt default-load=true
```

请注意，就像 `docker` 驱动程序一样，如果你使用 `--output` 指定不同的输出格式，除非你还明确指定 `--output type=docker` 或使用 `--load` 标志，否则结果不会加载到镜像存储中。

## 下一步

阅读有关每个驱动程序的信息：

- [Docker 驱动程序](/build/builders/drivers/docker)
- [Docker 容器驱动程序](/build/builders/drivers/docker-container)
- [Cloud 驱动程序](/build/builders/drivers/cloud)
- [Kubernetes 驱动程序](/build/builders/drivers/kubernetes)
- [Remote 驱动程序](/build/builders/drivers/remote)
