---
title: Docker Build GitHub Actions
description: 使用 Docker GitHub Builder 或单独的 Docker GitHub Actions 构建和发布镜像。
---

# Docker Build GitHub Actions

GitHub Actions 可以自动化您的构建、测试和部署流水线。使用 Docker GitHub Builder 通过 Docker 维护的可重用工作流构建和发布镜像。GitHub Builder 管理 Buildx 设置、平台分发、元数据和签名。对于支持的构建任务，从 GitHub Builder 开始，当您需要自定义作业步骤或可重用工作流接口之外的控制时，组合单独的操作。

## 开始使用

使用以下工作流从 GitHub 仓库构建镜像并将其推送到 Docker Hub。

### 先决条件

- 一个包含您的应用程序和根目录下 `Dockerfile` 的 GitHub 仓库。
- 一个 Docker Hub 账户和一个具有推送镜像权限的[个人访问令牌](/security/access-tokens/personal-access-tokens)。

### 配置您的 GitHub 仓库

将您的 Docker Hub 凭据添加到您的 GitHub 仓库：

1. 打开仓库的 **Settings**（设置）。
2. 在 **Security**（安全）下，转到 **Secrets and variables > Actions**（密钥和变量 > 操作）。
3. 在 **Secrets**（密钥）下，创建一个名为 `DOCKERHUB_TOKEN` 的仓库密钥，包含您的 Docker 访问令牌。
4. 在 **Variables**（变量）下，创建一个名为 `DOCKERHUB_USERNAME` 的仓库变量，包含您的 Docker Hub 用户名。

### 设置您的 GitHub Actions 工作流 {#call-a-reusable-workflow}

在您的仓库中创建 `.github/workflows/docker-ci.yml`，内容如下。将 `my-image` 替换为您的 Docker Hub 仓库名称，如果您的默认分支有不同的名称，请更改 `main`。

```yaml
name: ci

on:
  push:
    branches:
      - main
  pull_request:

jobs:
  build:
    uses: docker/github-builder/.github/workflows/build.yml@v1
    permissions:
      contents: read
      id-token: write
    with:
      output: image
      push: ${{ github.event_name != 'pull_request' }}
      set-meta-labels: true
      set-meta-annotations: true
      meta-images: ${{ vars.DOCKERHUB_USERNAME }}/my-image
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
```

在作业级别使用 `uses` 调用可重用工作流，而不是在 `steps` 内部。授予 `contents: read` 以获取仓库，授予 `id-token: write` 以使用 GitHub 的 OpenID Connect 令牌进行签名。使用默认的 `sign: auto`，GitHub Builder 在推送镜像时会对证明清单进行签名。请参阅[构建工作流](/build/ci/github-actions/build-workflow)以了解输入和输出。

提交工作流文件并将其推送到默认分支以运行它。该工作流也会在拉取请求时运行。使用 `push: false`，默认的 `registry-login: auto` 会跳过镜像仓库登录，`sign: auto` 会跳过签名。来自 fork 的拉取请求可以在没有 Docker Hub 密钥或可写 OpenID Connect 令牌的情况下构建。需要私有依赖项的构建仍然需要访问这些依赖项。

GitHub Builder 从触发 Git 引用处的仓库构建。调用者作业中更改的文件不包含在构建中。

GitHub Builder 使用元数据操作从 GitHub 事件生成标签。例如，推送到 `main` 会发布 `DOCKERHUB_USERNAME/my-image:main`。`set-meta-labels` 和 `set-meta-annotations` 开关还会应用生成的标签和注释；两者默认都是禁用的。请参阅[管理标签和标记](/build/ci/github-actions/manage-tags-labels)和[注释](/build/ci/github-actions/annotations)以自定义此元数据。

此工作流构建镜像但不运行应用程序测试。要添加测试，请参阅[推送前测试](/build/ci/github-actions/test-before-push)。有关其他构建选项，请参阅[多平台镜像](/build/ci/github-actions/multi-platform)和 [SBOM 和来源证明](/build/ci/github-actions/attestations)。

对于 Dockerfile 输入，使用[构建工作流](/build/ci/github-actions/build-workflow)，或对于在 Bake 中定义的构建，使用 [Bake 工作流](/build/ci/github-actions/bake-workflow)。两者都支持镜像和本地文件输出。有关平台分发和输出的详细信息，请参阅 [GitHub Builder 架构](/build/ci/github-actions/github-builder-architecture/)。

## 使用单独的操作构建 {#compose-individual-actions}

使用单独的操作将镜像加载到作业的 Docker 镜像存储中，在同一运行器上的构建之前或之后运行步骤，或直接配置构建器。GitHub Builder 的 `image` 输出发布到镜像仓库；其 `local` 输出导出文件。两者都不会将镜像加载到调用者的 Docker 镜像存储中或导出 Docker 镜像存档。以下替代方案使用与 GitHub Builder 示例相同的凭据、触发器和元数据：

```yaml
name: Build and push Docker image

on:
  push:
    branches:
      - main
  pull_request:

permissions:
  contents: read

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Extract Docker image metadata
        id: meta
        uses: docker/metadata-action@v6
        with:
          images: ${{ vars.DOCKERHUB_USERNAME }}/my-image

      - name: Sign in to Docker Hub
        if: github.event_name != 'pull_request'
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build and push Docker image
        uses: docker/build-push-action@v7
        with:
          push: ${{ github.event_name != 'pull_request' }}
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          annotations: ${{ steps.meta.outputs.annotations }}
```

构建操作默认使用 Git 上下文：BuildKit 在触发 Git 引用处获取仓库。不需要检出步骤，早期步骤所做的更改不包含在内。当构建需要早期步骤更改的文件时，使用检出和路径上下文。

### 可用操作

以下 GitHub Actions 可用：

- [Build and push Docker images](https://github.com/marketplace/actions/build-and-push-docker-images)：使用 BuildKit 构建和推送 Docker 镜像。
- [Docker Buildx Bake](https://github.com/marketplace/actions/docker-buildx-bake)：支持使用 [Bake](/build/bake/) 进行高级构建。
- [Docker Login](https://github.com/marketplace/actions/docker-login)：登录到 Docker 镜像仓库。
- [Docker Setup Buildx](https://github.com/marketplace/actions/docker-setup-buildx)：创建并启动 BuildKit 构建器。
- [Docker Metadata action](https://github.com/marketplace/actions/docker-metadata-action)：从 Git 引用和 GitHub 事件中提取元数据，以生成标签、标记和注释。
- [Docker Setup Compose](https://github.com/marketplace/actions/docker-setup-compose)：安装和设置 [Compose](/compose/)。
- [Docker Setup Docker](https://github.com/marketplace/actions/docker-setup-docker)：安装 Docker Engine。
- [Docker Setup QEMU](https://github.com/marketplace/actions/docker-setup-qemu)：为多平台构建安装 [QEMU](https://github.com/qemu/qemu) 静态二进制文件。
- [Docker Scout](https://github.com/docker/scout-action)：分析 Docker 镜像的安全漏洞。
