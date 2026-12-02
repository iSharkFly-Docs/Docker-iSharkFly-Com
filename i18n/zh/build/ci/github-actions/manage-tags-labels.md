---
title: 使用 GitHub Actions 管理标签和标记
description: 使用 GitHub Actions 自动为镜像分配标签和标记
---

# 使用 GitHub Actions 管理标签和标记

使用 [Docker GitHub Builder](/build/ci/github-actions/build-workflow) 从 GitHub 事件生成标签和 OCI 标记。设置 `meta-images` 和 `meta-tags` 以配置元数据操作，并设置 `set-meta-labels: true` 以应用生成的标记。此工作流在推送和计划事件时发布到 Docker Hub 和 GitHub Container Registry，并在拉取请求时构建但不发布：

```yaml
name: ci

on:
  schedule:
    - cron: "0 10 * * *"
  push:
    branches:
      - "**"
    tags:
      - "v*.*.*"
  pull_request:

jobs:
  build:
    uses: docker/github-builder/.github/workflows/build.yml@v1
    permissions:
      contents: read
      id-token: write
      packages: write
    with:
      output: image
      push: ${{ github.event_name != 'pull_request' }}
      set-meta-labels: true
      meta-tags: |
        type=schedule
        type=ref,event=branch
        type=ref,event=pr
        type=semver,pattern={{version}}
        type=semver,pattern={{major}}.{{minor}}
        type=semver,pattern={{major}}
        type=sha
      meta-images: |
        name/app
        ghcr.io/username/app
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
        - registry: ghcr.io
          username: ${{ github.repository_owner }}
          password: ${{ secrets.GITHUB_TOKEN }}
```

将镜像名称替换为您可以推送到的仓库。`packages: write` 权限授权发布到 GitHub Container Registry。当 `push` 为 false 时，GitHub Builder 会跳过镜像仓库登录和签名，因此 fork 拉取请求不需要镜像仓库密钥。

## 使用单独的操作生成元数据

如果您想要"自动"标签管理和用于标记的 [OCI 镜像格式规范](https://github.com/opencontainers/image-spec/blob/master/annotations.md)，您可以在专用设置步骤中执行此操作。以下工作流将使用 [Docker Metadata Action](https://github.com/docker/metadata-action) 根据 GitHub Actions 事件和 Git 元数据处理标签和标记：

```yaml
name: ci

on:
  schedule:
    - cron: "0 10 * * *"
  push:
    branches:
      - "**"
    tags:
      - "v*.*.*"
  pull_request:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Docker meta
        id: meta
        uses: docker/metadata-action@v6
        with:
          # 用作标签基本名称的 Docker 镜像列表
          images: |
            name/app
            ghcr.io/username/app
          # 根据以下事件/属性生成 Docker 标签
          tags: |
            type=schedule
            type=ref,event=branch
            type=ref,event=pr
            type=semver,pattern={{version}}
            type=semver,pattern={{major}}.{{minor}}
            type=semver,pattern={{major}}
            type=sha

      - name: Login to Docker Hub
        if: github.event_name != 'pull_request'
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Login to GHCR
        if: github.event_name != 'pull_request'
        uses: docker/login-action@v4
        with:
          registry: ghcr.io
          username: ${{ github.repository_owner }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Set up QEMU
        uses: docker/setup-qemu-action@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          push: ${{ github.event_name != 'pull_request' }}
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
```
