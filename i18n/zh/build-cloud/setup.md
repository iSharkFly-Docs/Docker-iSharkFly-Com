---
title: Docker Build Cloud 设置
description: 如何开始使用 Docker Build Cloud
---

# Docker Build Cloud 设置

在开始使用 Docker Build Cloud 之前，您必须将构建器添加到本地环境中。

## 前提条件

要开始使用 Docker Build Cloud，您需要：

- 安装 Docker Desktop 版本 4.26.0 或更高版本，或 Buildx 版本 0.37.0 或更高版本。
- 在 [Docker Build Cloud 仪表板](https://app.docker.com/build/) 上创建一个云构建器。
  - 创建构建器时，为其选择一个名称（例如，`default`）。您将在下面的 CLI 步骤中使用此名称作为 `BUILDER_NAME`。

### 在没有 Docker Desktop 的情况下使用 Docker Build Cloud

Buildx 版本 0.37.0 或更高版本包括
[`cloud` 驱动程序](/build/builders/drivers/cloud)。要在没有 Docker Desktop 的情况下使用 Docker Build Cloud，请检查已安装的版本：

```console
$ docker buildx version
```

如果您的 Docker CLI 安装不包含兼容的 Buildx 版本，
请将 [Buildx 作为 Docker CLI 插件安装](https://github.com/docker/buildx#manual-download)。

## 步骤

您可以使用 CLI 通过 `docker buildx create` 命令添加云构建器，也可以使用 Docker Desktop 设置 GUI。

<Tabs :tabs="[{label:'CLI',value:'CLI'},{label:'Docker Desktop',value:'Docker Desktop'}]">

<TabItem value="CLI">

1. 登录到您的 Docker 账户。

   ```console
   $ docker login
   ```

2. 将 Buildx 连接到您的云构建器。

   ```console
   $ docker buildx create --driver cloud <ORG>/<BUILDER_NAME>
   ```

   将 `<ORG>` 替换为您的 Docker 组织的 Docker Hub 命名空间（如果您使用的是个人账户，则替换为您的用户名），将 `<BUILDER_NAME>` 替换为您在仪表板中创建构建器时选择的名称。

   这将为名为 `cloud-ORG-BUILDER_NAME` 的云构建器注册一个本地端点。

   > [!NOTE]
   >
   > 此命令将 Buildx 连接到现有的 Docker Build Cloud 构建器。它不会创建新的云构建器。要添加新构建器，请使用
   > [Docker Build Cloud 仪表板](https://app.docker.com/build/)。

   > [!NOTE]
   >
   > 如果您的组织是 `acme` 并且您将构建器命名为 `default`，请使用：
   >
   > ```console
   > $ docker buildx create --driver cloud acme/default
   > ```

</TabItem>

<TabItem value="Docker Desktop">

1. 使用 Docker Desktop 中的 **登录** 按钮登录到您的 Docker 账户。

2. 打开 Docker Desktop 设置并导航到 **构建器** 选项卡。

3. 在 **可用构建器** 下，选择 **连接到构建器**。

</TabItem>

</Tabs>

该构建器原生支持 `linux/amd64` 和 `linux/arm64` 架构。这为您提供了一个高性能构建集群，用于原生构建多平台镜像。

## 防火墙配置

要在防火墙后使用 Docker Build Cloud，请确保您的防火墙允许流量到以下地址：

- 3.211.38.21
- https://auth.docker.io
- https://build-cloud.docker.com
- https://hub.docker.com

## 下一步

- 请参阅 [使用 Docker Build Cloud 构建](/build-cloud/usage)，了解如何使用 Docker Build Cloud 的示例。
- 请参阅 [在 CI 中使用 Docker Build Cloud](/build-cloud/ci)，了解如何在 CI 系统中使用 Docker Build Cloud 的示例。
