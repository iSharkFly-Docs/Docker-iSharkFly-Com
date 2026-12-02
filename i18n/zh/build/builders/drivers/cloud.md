---
title: Cloud 驱动程序
description: Cloud 驱动程序将 Buildx 连接到 Docker Build Cloud 中的托管构建器。
---

# Cloud 驱动程序

Buildx cloud 驱动程序连接到 Docker Build Cloud 中的托管 BuildKit 实例。Docker 负责配置和维护构建器基础设施、共享构建缓存以及原生的 `linux/amd64` 和 `linux/arm64` 节点。

cloud 驱动程序需要 Buildx 0.37.0 或更高版本以及对 Docker Build Cloud 的访问权限。

## 概要

在连接 Buildx 之前，请在 [Docker Build Cloud 控制面板](https://app.docker.com/build/)上创建一个云构建器。然后登录并连接到构建器：

```console
$ docker login
$ docker buildx create --driver cloud <ORG>/<BUILDER_NAME>
```

该命令将云构建器添加到你的本地 Buildx 配置中。它不会在 Docker Build Cloud 中创建构建器。

有关服务先决条件和身份验证，请参阅 [Docker Build Cloud 设置](/build-cloud/setup)。有关构建示例，请参阅[使用 Docker Build Cloud 构建](/build-cloud/usage)。
