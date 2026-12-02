---
title: 使用 GitHub Actions 添加 SBOM 和来源证明
description: 使用 GitHub Actions 为镜像添加 SBOM 和来源证明
---

# 使用 GitHub Actions 添加 SBOM 和来源证明

软件物料清单（SBOM）和来源[证明](/build/metadata/attestations/)为镜像的内容以及构建方式添加元数据。

## 使用 GitHub Builder 添加证明 {#add-attestations-with-builder}

[Docker GitHub Builder](/build/ci/github-actions/build-workflow) 在可重用工作流中管理来源和签名。它对公共仓库使用最高级别的来源，对私有仓库使用最低级别的来源。这些级别不是调用者输入。如果您需要覆盖私有仓库的来源级别，请使用下面的单独操作。

设置 `sbom: true` 以添加 SBOM。使用默认的 `sign: auto`，GitHub Builder 在推送镜像时使用作业的 `id-token: write` 权限对证明清单进行签名：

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
      sbom: true
      meta-images: user/app
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
```

使用[构建密钥](/build/ci/github-actions/secrets)进行凭据管理。构建参数值可能出现在来源中，因此不要将密钥作为构建参数传递。

## 使用单独的操作

`docker/build-push-action` 的版本 4 及更高版本支持证明。

## 默认来源

`docker/build-push-action` GitHub Action 会自动将来源证明添加到您的镜像，条件如下：

- 如果 GitHub 仓库是公共的，则会自动将 `mode=max` 的来源证明添加到镜像。
- 如果 GitHub 仓库是私有的，则会自动将 `mode=min` 的来源证明添加到镜像。
- 如果您使用 [`docker` 导出器](/build/exporters/oci-docker)，或者使用 `load: true` 将构建结果加载到运行器，则不会向镜像添加证明。这些输出格式不支持证明。

> [!WARNING]
>
> 如果您使用 `docker/build-push-action` 为公共 GitHub 仓库中的代码构建镜像，则默认附加到镜像的来源证明包含构建参数的值。如果您滥用构建参数来向构建传递密钥，例如用户凭据或身份验证令牌，这些密钥将在来源证明中暴露。请重构您的构建，改用[密钥挂载](/reference/cli/docker/buildx/build#secret)传递这些密钥。还要记得轮换您可能暴露的任何密钥。

## 最高级别来源

建议您使用最高级别的来源证明构建镜像。私有仓库默认只添加最低级别的来源，但您可以通过将 `docker/build-push-action` GitHub Action 的 `provenance` 输入设置为 `mode=max` 来手动覆盖来源级别。

请注意，向镜像添加证明意味着您必须直接将镜像推送到镜像仓库，而不是将镜像加载到运行器的本地镜像存储。这是因为本地镜像存储不支持加载带有证明的镜像。

```yaml
name: ci

on:
  push:

env:
  IMAGE_NAME: user/app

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

      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v6
        with:
          images: ${{ env.IMAGE_NAME }}

      - name: Build and push image
        uses: docker/build-push-action@v7
        with:
          push: true
          provenance: mode=max
          tags: ${{ steps.meta.outputs.tags }}
```

## SBOM

SBOM 证明不会自动添加到镜像。要添加 SBOM 证明，请将 `docker/build-push-action` 的 `sbom` 输入设置为 true。

请注意，向镜像添加证明意味着您必须直接将镜像推送到镜像仓库，而不是将镜像加载到运行器的本地镜像存储。这是因为本地镜像存储不支持加载带有证明的镜像。

```yaml
name: ci

on:
  push:

env:
  IMAGE_NAME: user/app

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

      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v6
        with:
          images: ${{ env.IMAGE_NAME }}

      - name: Build and push image
        uses: docker/build-push-action@v7
        with:
          sbom: true
          push: true
          tags: ${{ steps.meta.outputs.tags }}
```
