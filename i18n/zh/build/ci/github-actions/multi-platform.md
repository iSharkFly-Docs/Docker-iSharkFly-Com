---
title: 使用 GitHub Actions 的多平台镜像
description: 使用 Docker GitHub Builder 或使用 QEMU 的单独操作构建多平台镜像。
---

# 使用 GitHub Actions 的多平台镜像

使用 [Docker GitHub Builder](/build/ci/github-actions/) 在原生运行器上构建多平台镜像并发布组合镜像清单。

## 在多个运行器上分发构建

在同一运行器上构建多个平台可能会显著延长构建时间，特别是在处理复杂的 Dockerfile 或大量目标平台时。如果您想在多个运行器上拆分平台构建而不维护自定义矩阵和合并作业，请使用 [Docker GitHub Builder](/build/ci/github-actions/)。可重用工作流计算每平台矩阵，在其自己的运行器上运行每个平台，并为您创建最终清单。

以下工作流使用 [`build.yml` 可重用工作流](/build/ci/github-actions/build-workflow)分发多平台 Dockerfile 构建：

```yaml
name: ci

on:
  push:

permissions:
  contents: read

jobs:
  build:
    uses: docker/github-builder/.github/workflows/build.yml@v1
    permissions:
      contents: read
      id-token: write
    with:
      output: image
      push: true
      platforms: linux/amd64,linux/arm64
      meta-images: user/app
      meta-tags: |
        type=ref,event=branch
        type=ref,event=pr
        type=semver,pattern={{version}}
        type=semver,pattern={{major}}.{{minor}}
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
```

使用 `distribute: true`（默认值），工作流将构建拆分为每个运行器一个平台，并在其最终化阶段组装最终的多平台镜像。默认的 `runner` 映射为 Arm 和其他平台选择原生 GitHub 托管的 Linux 运行器。要自定义映射，请参阅[运行器选择](/build/ci/github-actions/github-builder-architecture/#runner-selection)。如果您需要直接控制 Docker 构建输入，请参阅[使用 Docker GitHub Builder build.yml 构建](/build/ci/github-actions/build-workflow)。

### 使用 Bake

对于在 Bake 文件中定义的构建，使用 [Bake 可重用工作流](/build/ci/github-actions/bake-workflow#build-and-push-a-bake-target)。它分发目标的平台并发布组合清单。

## 使用单独的操作和 QEMU 构建

当您需要配置作业的 Docker Engine 或在构建旁边运行其他步骤时，使用单独的操作。以下示例使用 QEMU 在一个运行器上构建两个平台。

您可以使用 `platforms` 选项构建[多平台镜像](/build/building/multi-platform)，如以下示例所示：

> [!NOTE]
>
> - 有关可用平台的列表，请参阅 [Docker Setup Buildx](https://github.com/marketplace/actions/docker-setup-buildx) 操作。
> - 如果您需要更多平台的支持，可以使用 QEMU 和 [Docker Setup QEMU](https://github.com/docker/setup-qemu-action) 操作。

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

      - name: Set up QEMU
        uses: docker/setup-qemu-action@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          platforms: linux/amd64,linux/arm64
          push: true
          tags: user/app:latest
```

## 构建并加载多平台镜像

GitHub Actions 运行器的默认 Docker 设置支持构建多平台镜像并将其推送到镜像仓库。但是，它不支持在构建后将多平台镜像加载到运行器的本地镜像存储中。要在本地加载多平台镜像，您需要为 Docker Engine 启用 containerd 镜像存储选项。

无法直接配置 GitHub Actions 运行器中的默认 Docker 设置，但您可以使用 `docker/setup-docker-action` 自定义作业的 Docker Engine 和 CLI 设置。

以下示例工作流启用 containerd 镜像存储，构建多平台镜像，并将结果加载到 GitHub 运行器的本地镜像存储中。

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Set up Docker
        uses: docker/setup-docker-action@v5
        with:
          daemon-config: |
            {
              "debug": true,
              "features": {
                "containerd-snapshotter": true
              }
            }

      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Set up QEMU
        uses: docker/setup-qemu-action@v4

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          platforms: linux/amd64,linux/arm64
          load: true
          tags: user/app:latest
```
