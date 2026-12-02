---
title: Docker Build Cloud
description: 查找有关 Docker Build Cloud 的文档，帮助您更快地构建容器镜像，无论是在本地还是在 CI 中
---

# Docker Build Cloud

> **订阅方式：** Pro、Team、Business

Docker Build Cloud 是一项服务，可让您在本地和 CI 中更快地构建容器镜像。构建在云基础设施上运行，针对您的工作负载进行了优化配置，无需配置。该服务使用远程构建缓存，确保在任何地方和所有团队成员都能快速构建。

## 探索文档

- [设置构建器](/build-cloud/setup): 将您的本地环境连接到云构建器。
- [使用 Docker Build Cloud 构建](/build-cloud/usage): 使用您的云构建器运行构建。
- [持续集成](/build-cloud/ci): 在您的 CI 流水线中使用 Docker Build Cloud。
- [构建器设置](/build-cloud/builder-settings): 管理云构建器的设置。
- [优化构建](/build-cloud/optimization): 在云中构建时提高性能。
- [发行说明](/build-cloud/release-notes): 查看 Docker Build Cloud 版本。

## Docker Build Cloud 的工作原理

使用 Docker Build Cloud 与运行常规构建没有什么不同。您使用 `docker buildx build` 以通常的方式调用构建。区别在于该构建在哪里以及如何执行。

默认情况下，当您调用构建命令时，构建会在与 Docker 守护程序捆绑的本地 BuildKit 实例上运行。使用 Docker Build Cloud，您将构建请求发送到在云中远程运行的 BuildKit 实例。
所有数据在传输过程中都经过加密。

远程构建器执行构建步骤，并将生成的构建输出发送到您指定的目标。例如，返回到您的本地 Docker Engine 镜像存储，或发送到镜像仓库。

与本地构建相比，Docker Build Cloud 提供了几个优势：

- 提高构建速度
- 共享构建缓存
- 原生多平台构建

最好的部分是：您无需担心管理构建器或基础设施。只需连接到您的构建器，然后开始构建。
为组织配置的每个云构建器都完全隔离到单个 Amazon EC2 实例，具有用于构建缓存的专用 EBS 卷，并在传输过程中进行加密。这意味着云构建器之间没有共享的进程或数据。

> [!NOTE]
> Docker Build Cloud 仅在美国东部地区可用。

## 获取 Docker Build Cloud

要开始使用 Docker Build Cloud，
[创建一个 Docker 账户](/accounts/individual/create-account)。有两种选择可以访问 Docker Build Cloud：

- 拥有免费个人账户的用户可以选择 7 天免费试用，并可选择订阅访问。要开始免费试用，请登录 [Docker Build Cloud 仪表板](https://app.docker.com/build/) 并按照屏幕上的说明操作。
- 所有拥有付费 Docker 订阅的用户都可以访问 Docker Build Cloud，它包含在他们的 Docker 产品套件中。有关更多信息，请参阅 [Docker 订阅和功能](https://www.docker.com/pricing?ref=Docs&refAction=DocsBuildCloud)。

注册并创建构建器后，继续
[在本地环境中设置构建器](/build-cloud/setup)。

有关与 Docker Build Cloud 相关的角色和权限的信息，请参阅
[角色和权限](/security/roles-and-permissions/core-roles#docker-build-cloud)。
