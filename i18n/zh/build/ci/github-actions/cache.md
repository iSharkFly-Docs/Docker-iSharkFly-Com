---
title: 使用 GitHub Actions 进行缓存管理
description: 为 GitHub Actions 配置构建缓存后端并处理缓存写入限制。
---

# 使用 GitHub Actions 进行缓存管理

将 Docker GitHub Builder 与 GitHub Actions 缓存后端一起用于可重用构建工作流。单独操作示例涵盖其他缓存后端和缓存挂载。

> [!NOTE]
>
> 有关缓存存储后端的更多详细信息，请参阅[缓存存储后端](/build/cache/backends/)。

## GitHub 缓存

### 使用 GitHub Builder 启用缓存 {#enable-cache-with-builder}

[Docker GitHub Builder](/build/ci/github-actions/build-workflow) 默认禁用缓存。设置 `cache: true` 以导入和导出 GitHub Actions 缓存。设置 `cache-mode: max` 以导出中间层，并使用 `cache-scope` 为不同的镜像分隔构建。GitHub Builder 为分布式构建在范围中添加平台，并使缓存导出失败非致命。

```yaml
name: ci

on:
  push:

jobs:
  build:
    uses: docker/github-builder/.github/workflows/build.yml@v1
    permissions:
      contents: read
      id-token: write
    with:
      output: image
      push: true
      cache: true
      cache-mode: max
      cache-scope: app
      meta-images: user/app
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
```

相同的缓存输入在 [Bake 工作流](/build/ci/github-actions/bake-workflow)中可用。请参阅[缓存写入限制](#cache-write-restrictions)以了解事件限制。GitHub Builder 的 `cache-mode` 输入选择要导出的层（`min` 或 `max`）；它不授予缓存写入访问权限。

### 缓存后端 API

以下示例使用单独的操作配置后端。

> **可用性：** 实验性

[GitHub Actions 缓存导出器](/build/cache/backends/gha)后端使用 [GitHub Cache service API](https://github.com/tonistiigi/go-actions-cache) 获取和上传缓存块。这就是为什么您应该只在 GitHub Action 工作流中使用此缓存后端，因为 `url` (`$ACTIONS_RESULTS_URL`) 和 `token` (`$ACTIONS_RUNTIME_TOKEN`) 属性仅在工作流上下文中填充。

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          push: true
          tags: user/app:latest
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

> [!IMPORTANT]
>
> 自 2025 年 4 月 15 日起，[仅支持 GitHub Cache service API v2。](https://gh.io/gha-cache-sunset) 旧的 v1 API 已关闭。
>
> 如果您在构建期间遇到以下错误：
>
> ```console
> ERROR: failed to solve: This legacy service is shutting down, effective April 15, 2025. Migrate to the new service ASAP. For more information: https://gh.io/gha-cache-sunset
> ```
>
> 您可能正在使用仅支持旧版 GitHub Cache service API v1 的过时工具。根据您的使用情况，以下是您需要升级到的最低版本：
> * Docker Buildx >= v0.21.0
> * BuildKit >= v0.20.0
> * Docker Compose >= v2.33.1
> * Docker Engine >= v28.0.0（如果您在启用 containerd 镜像存储的情况下使用 Docker 驱动程序构建）
>
> 如果您在 GitHub 托管的运行器上使用 `docker/build-push-action` 或 `docker/bake-action` 操作进行构建，Docker Buildx 和 BuildKit 已经是最新的，但在自托管运行器上，您可能需要自己更新它们。或者，您可以使用 `docker/setup-buildx-action` 操作安装最新版本的 Docker Buildx：
>
> ```yaml
> - name: Set up Docker Buildx
>   uses: docker/setup-buildx-action@v4
>   with:
>    version: latest
> ```
>
> 如果您使用 Docker Compose 构建，可以使用 `docker/setup-compose-action` 操作：
>
> ```yaml
> - name: Set up Docker Compose
>   uses: docker/setup-compose-action@v2
>   with:
>    version: latest
> ```
>
> 如果您在启用 containerd 镜像存储的情况下使用 Docker Engine 构建，可以使用 `docker/setup-docker-action` 操作：
>
> ```yaml
> -
>   name: Set up Docker
>   uses: docker/setup-docker-action@v5
>   with:
>     version: latest
>     daemon-config: |
>       {
>         "features": {
>           "containerd-snapshotter": true
>         }
>       }
> ```

### 缓存写入限制

缓存导出需要对 GitHub Actions 缓存的写入访问权限。当 `issue_comment` 和 `pull_request_target` 等事件在默认分支上下文中运行时，GitHub 默认给予它们只读缓存访问权限。这些工作流可以恢复现有缓存条目，但使用 `cache-to: type=gha` 导出可能会失败，并显示 `error writing layer blob: failed to reserve cache`，即使镜像已经构建和推送。

这也影响带有 `types: [closed]` 的 `pull_request` 工作流，当拉取请求合并到默认分支时：运行使用目标分支引用而不是拉取请求合并引用。使用合并引用的常规 `pull_request` 运行默认保留读写缓存访问权限。请参阅 GitHub 的[缓存访问策略](https://github.blog/changelog/2026-06-26-read-only-actions-cache-for-untrusted-triggers/)。

对于具有只读缓存访问权限的工作流，保留 `cache-from: type=gha` 并省略 `cache-to`。从具有写入访问权限的工作流（例如默认分支上的 `push` 工作流）填充缓存。对于合并后的构建，在目标分支上使用 `push`，而不是带有 `types: [closed]` 的 `pull_request`。

GitHub 的工作流或作业级 [`cache-mode` 设置](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#cache-mode)可以覆盖默认缓存访问权限。向不受信任的工作流授予写入访问权限会增加缓存中毒的风险。

如果缓存导出是可选的，您可以使导出失败非致命：

```yaml
cache-from: type=gha
cache-to: type=gha,mode=max,ignore-error=true
```

`ignore-error=true` 抑制所有缓存导出错误，不仅仅是访问错误。当写入被拒绝时，它不授予写入访问权限或保存缓存。

### 缓存挂载

BuildKit 默认不会在 GitHub Actions 缓存中保留缓存挂载。要将缓存挂载放入 GitHub Actions 缓存并在构建之间重用它，您可以使用 [`reproducible-containers/buildkit-cache-dance`](https://github.com/reproducible-containers/buildkit-cache-dance) 提供的解决方法。

此 GitHub Action 创建临时容器，以使用您的 Docker 构建步骤提取和注入缓存挂载数据。

以下示例显示如何在 Go 项目中使用此解决方法。

在 `build/package/Dockerfile` 中的示例 Dockerfile

```Dockerfile
FROM golang:1.21.1-alpine as base-build

WORKDIR /build

RUN --mount=type=cache,target=/go/pkg/mod \
    --mount=type=bind,source=go.mod,target=go.mod \
    --mount=type=bind,source=go.sum,target=go.sum \
    go mod download

RUN --mount=type=cache,target=/go/pkg/mod \
    --mount=type=cache,target=/root/.cache/go-build \
    --mount=type=bind,target=. \
    go build -o /bin/app ./src
...
```

示例 CI 操作

```yaml
name: ci

on:
  push:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Set up QEMU
        uses: docker/setup-qemu-action@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Docker meta
        id: meta
        uses: docker/metadata-action@v6
        with:
          images: user/app
          tags: |
            type=ref,event=branch
            type=ref,event=pr
            type=semver,pattern={{version}}
            type=semver,pattern={{major}}.{{minor}}

      - name: Go Build Cache for Docker
        uses: actions/cache@v5
        with:
          path: go-build-cache
          key: ${{ runner.os }}-go-build-cache-${{ hashFiles('**/go.sum') }}

      - name: Inject go-build-cache
        uses: reproducible-containers/buildkit-cache-dance@4b2444fec0c0fb9dbf175a96c094720a692ef810 # v2.1.4
        with:
          cache-source: go-build-cache

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          cache-from: type=gha
          cache-to: type=gha,mode=max
          file: build/package/Dockerfile
          push: ${{ github.event_name != 'pull_request' }}
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          platforms: linux/amd64,linux/arm64
```

有关此解决方法的更多信息，请参阅 [GitHub 仓库](https://github.com/reproducible-containers/buildkit-cache-dance)。

### 本地缓存

> [!NOTE]
>
> 导出到已经包含缓存的目录会留下之前导出的块，因此目录会随着每次运行而增长。以下示例传递 `reset=true` 以删除它们。此参数需要 Buildx 版本 0.35.0 或更高版本。

您还可以使用 [actions/cache](https://github.com/actions/cache) 和[本地缓存导出器](/build/cache/backends/local)利用 [GitHub 缓存](https://docs.github.com/en/actions/using-workflows/caching-dependencies-to-speed-up-workflows)与此操作：

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Cache Docker layers
        uses: actions/cache@v5
        with:
          path: ${{ runner.temp }}/.buildx-cache
          key: ${{ runner.os }}-buildx-${{ github.sha }}
          restore-keys: |
            ${{ runner.os }}-buildx-

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          push: true
          tags: user/app:latest
          cache-from: type=local,src=${{ runner.temp }}/.buildx-cache
          cache-to: type=local,dest=${{ runner.temp }}/.buildx-cache,mode=max,reset=true
```

## 内联缓存

对于[内联缓存导出器](/build/cache/backends/inline)，使用单独的操作。但是，请注意，`inline` 缓存导出器仅支持 `min` 缓存模式。要使用 `max` 缓存模式，请使用 `cache-to` 选项使用镜像仓库缓存导出器单独推送镜像和缓存，如[镜像仓库缓存示例](#registry-cache)所示。

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          push: true
          tags: user/app:latest
          cache-from: type=registry,ref=user/app:latest
          cache-to: type=inline
```

## 镜像仓库缓存

您可以使用[镜像仓库缓存导出器](/build/cache/backends/registry)从镜像仓库上的缓存清单或（特殊）镜像配置导入/导出缓存。

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          push: true
          tags: user/app:latest
          cache-from: type=registry,ref=user/app:buildcache
          cache-to: type=registry,ref=user/app:buildcache,mode=max
```
