---
title: Docker Hub 上的软件工件
description: 您可以使用 Docker Hub 存储打包为 OCI 工件的软件工件。
---

# Docker Hub 上的软件工件

您可以使用 Docker Hub 存储任何类型的软件工件，而不仅仅是容器镜像。软件工件是在软件开发过程中产生的任何项目，有助于软件的创建、维护或理解。Docker Hub 通过利用镜像清单上的 config 属性来支持 OCI 工件。

## 什么是 OCI 工件？

OCI 工件是与软件应用程序相关的任何任意文件。一些示例包括：

- Helm charts
- 软件物料清单 (SBOM)
- 数字签名
- 来源数据
- 证明
- 漏洞报告

Docker Hub 支持 OCI 工件意味着您可以使用一个存储库来存储和分发容器镜像以及其他资产。

OCI 工件的常见用例是 [Helm charts](https://helm.sh/docs/topics/charts/)。Helm charts 是一种定义应用程序的 Kubernetes 部署的打包格式。由于 Kubernetes 是容器的流行运行时，因此将应用程序镜像和部署模板都托管在一个地方是有意义的。

## 在 Docker Hub 中使用 OCI 工件

您在 Docker Hub 上管理 OCI 工件的方式与管理容器镜像类似。

向注册表推送和拉取 OCI 工件是使用注册表客户端完成的。[ORAS CLI](https://oras.land/docs/installation) 是一个命令行工具，提供在注册表中管理 OCI 工件的功能。如果您使用 Helm charts，[Helm CLI](https://helm.sh/docs/intro/install/) 提供了用于向注册表推送和拉取 charts 的内置功能。

注册表客户端调用对 Docker Hub 注册表 API 的 HTTP 请求。注册表 API 符合 [OCI 分发规范](https://github.com/opencontainers/distribution-spec)中定义的标准协议。

## 示例

本节展示了一些在 Docker Hub 中使用 OCI 工件的示例。

### 推送 Helm chart

以下过程展示了如何将 Helm chart 作为 OCI 工件推送到 Docker Hub。

先决条件：

- Helm 版本 3.0.0 或更高版本

步骤：

1. 创建一个新的 Helm chart

   ```console
   $ helm create demo
   ```

   此命令生成一个样板模板 chart。

2. 将 Helm chart 打包为 tarball。

   ```console
   $ helm package demo
   Successfully packaged chart and saved it to: demo-0.1.0.tgz
   ```

3. 使用您的 Docker 凭据通过 Helm 登录到 Docker Hub。

   ```console
   $ helm registry login registry-1.docker.io -u <YOUR_DOCKER_USERNAME>
   ```

4. 将 chart 推送到 Docker Hub 存储库。

   ```console
   $ helm push demo-0.1.0.tgz oci://registry-1.docker.io/<YOUR_DOCKER_USERNAME>
   ```

   这会将 Helm chart tarball 上传到 `<YOUR_DOCKER_USERNAME>` 命名空间中的 `demo` 存储库。如果不存在 `<YOUR_DOCKER_USERNAME>/demo` 存储库，运行此命令会创建一个。

5. 转到 Docker Hub 上的存储库页面。页面的 **Tags** 部分显示了 Helm chart 标签。

6. 选择标签名称以转到该标签的页面。

   该页面列出了一些用于使用 Helm charts 的有用命令。

### 推送卷

以下过程展示了如何将容器卷作为 OCI 工件推送到 Docker Hub。

先决条件：

- ORAS CLI 版本 0.15 或更高版本

步骤：

1. 创建一个虚拟文件用作卷内容。

   ```console
   $ touch myvolume.txt
   ```

2. 使用 ORAS CLI 登录到 Docker Hub。

   ```console
   $ oras login -u <YOUR_DOCKER_USERNAME> registry-1.docker.io
   ```

3. 将文件推送到 Docker Hub。

   ```console
   $ oras push registry-1.docker.io/<YOUR_DOCKER_USERNAME>/demo:0.0.1 \
     --artifact-type=application/vnd.docker.volume.v1+tar.gz \
     myvolume.txt:text/plain
   ```

   这会将卷上传到 `<YOUR_DOCKER_USERNAME>` 命名空间中的 `demo` 存储库。`--artifact-type` 标志指定一个特殊的媒体类型，使 Docker Hub 将工件识别为容器卷。

4. 转到 Docker Hub 上的存储库页面。该页面上的 **Tags** 部分显示了卷标签。

### 推送通用工件文件

以下过程展示了如何将通用 OCI 工件推送到 Docker Hub。

先决条件：

- ORAS CLI 版本 0.15 或更高版本

步骤：

1. 创建您的工件文件。

   ```console
   $ touch myartifact.txt
   ```

2. 使用 ORAS CLI 登录到 Docker Hub。

   ```console
   $ oras login -u <YOUR_DOCKER_USERNAME> registry-1.docker.io
   ```

3. 将文件推送到 Docker Hub。

   ```console
   $ oras push registry-1.docker.io/<YOUR_DOCKER_USERNAME>/demo:0.0.1 myartifact.txt:text/plain
   ```

4. 转到 Docker Hub 上的存储库页面。该页面上的 **Tags** 部分显示了工件标签。
