---
title: 使用 GitHub Actions 推送到多个镜像仓库
description: 使用 GitHub Actions 推送到多个镜像仓库
---

# 使用 GitHub Actions 推送到多个镜像仓库

使用 [Docker GitHub Builder](/build/ci/github-actions/build-workflow) 发布到多个镜像仓库。在 `meta-images` 中列出镜像名称，在 `registry-auths` 密钥中列出凭据。此示例将 `latest` 和 `1.0.0` 标签发布到 Docker Hub 和 GitHub Container Registry：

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
      packages: write
    with:
      output: image
      push: true
      platforms: linux/amd64,linux/arm64
      meta-tags: |
        type=raw,value=latest
        type=raw,value=1.0.0
      meta-images: |
        user/app
        ghcr.io/user/app
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
        - registry: ghcr.io
          username: ${{ github.repository_owner }}
          password: ${{ secrets.GITHUB_TOKEN }}
```

将镜像名称替换为您可以推送到的仓库。`packages: write` 权限授权发布到 GitHub Container Registry。

## 使用单独的操作推送

以下工作流将连接到 Docker Hub 和 GitHub Container Registry，并将镜像推送到两个镜像仓库：

```yaml
name: ci

on:
  push:

jobs:
  docker:
    permissions:
      contents: read
      packages: write
    runs-on: ubuntu-latest
    steps:
      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Login to GitHub Container Registry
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
          platforms: linux/amd64,linux/arm64
          push: true
          tags: |
            user/app:latest
            user/app:1.0.0
            ghcr.io/user/app:latest
            ghcr.io/user/app:1.0.0
```
