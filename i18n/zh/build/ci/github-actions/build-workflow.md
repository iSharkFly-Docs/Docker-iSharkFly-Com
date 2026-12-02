---
title: 使用 Docker GitHub Builder 构建
description: 使用 Docker GitHub Builder build.yml 可重用工作流从 Dockerfile 构建镜像和本地工件。
---

# 使用 Docker GitHub Builder 构建

[`build.yml` 可重用工作流](https://github.com/docker/github-builder?tab=readme-ov-file#build-reusable-workflow)从 Dockerfile 构建，并打包许多仓库手动组装的相同核心任务。本页介绍如何调用工作流、发布[多平台镜像](/build/building/multi-platform)以及导出本地构建工件，而无需在每个仓库中重建作业结构。

## 构建并推送镜像

以下工作流从仓库 Dockerfile 构建，在分支和标签事件时推送，并使用元数据输入生成标签：

```yaml
name: ci

on:
  push:
    branches:
      - "main"
    tags:
      - "v*"
  pull_request:

permissions:
  contents: read

jobs:
  build:
    uses: docker/github-builder/.github/workflows/build.yml@v1
    permissions:
      contents: read # 获取仓库内容
      id-token: write # 使用 GitHub OIDC 令牌签署证明
    with:
      output: image
      push: ${{ github.event_name != 'pull_request' }}
      platforms: linux/amd64,linux/arm64
      meta-images: name/app
      meta-tags: |
        type=ref,event=branch
        type=ref,event=pr
        type=semver,pattern={{version}}
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
```

当您设置 `output: image` 时，`meta-images` 是必需的，因为工作流从该输入创建镜像名称和[清单标签](/build/ci/github-actions/manage-tags-labels)。`distribute: true` 是默认值，因此多平台构建可以分散到原生 GitHub 托管的运行器上，而不是强制整个构建在一台机器上进行。有关默认的 `runner` 映射，请参阅[运行器映射](https://github.com/docker/github-builder#runner-mapping)。要更改该映射，请参阅[运行器选择](/build/ci/github-actions/github-builder-architecture/#runner-selection)。`sign: auto` 也是默认值，这意味着工作流在推送镜像时会对[证明清单](/build/ci/github-actions/attestations)进行签名。

## 将本地输出导出为工件

相同的工作流可以导出文件而不是发布镜像。当您希望在 CI 中获得编译后的资产、解压的根文件系统或其他本地导出器结果时，这很有用：

```yaml
name: ci

on:
  pull_request:

permissions:
  contents: read

jobs:
  build:
    uses: docker/github-builder/.github/workflows/build.yml@v1
    permissions:
      contents: read # 获取仓库内容
      id-token: write # 使用 GitHub OIDC 令牌签署证明
    with:
      output: local
      artifact-upload: true
      artifact-name: build-output
      platforms: linux/amd64,linux/arm64
```

使用 `output: local`，工作流将文件导出到运行器文件系统，并在最终化阶段合并每平台工件。当设置 `artifact-upload: true` 时，合并的结果会作为 GitHub 工件上传，`sign: auto` 会对上传的工件进行签名。对于本地输出，`push` 会被忽略，因此在这种形式下没有镜像仓库要求。

## 添加缓存、Dockerfile 输入和元数据标签

您可以在同一作业调用中调整 Dockerfile 构建。此示例设置自定义 Dockerfile 路径、目标阶段、GitHub Actions 缓存和元数据标签：

```yaml
name: ci

on:
  push:
    branches:
      - "main"

permissions:
  contents: read

jobs:
  build:
    uses: docker/github-builder/.github/workflows/build.yml@v1
    permissions:
      contents: read # 获取仓库内容
      id-token: write # 使用 GitHub OIDC 令牌签署证明
    with:
      output: image
      push: true
      context: .
      file: ./docker/Dockerfile
      target: runtime
      build-args: |
        NODE_ENV=production
        VERSION=${{ github.sha }}
      cache: true
      cache-scope: myapp
      meta-images: name/app
      meta-tags: |
        type=sha
      set-meta-labels: true
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
```

这是 Dockerfile 构建，因此输入与 `docker/build-push-action` 密切映射。不同之处在于，可重用工作流拥有 Buildx 设置、[BuildKit](/build/buildkit/) 配置、[SLSA 来源](/build/metadata/attestations/slsa-provenance)模式、[GitHub Actions 缓存后端](/build/cache/backends/gha)接线、签名和清单创建。如果您需要更多关于元数据或平台分发的背景信息，请参阅[管理标签和标记](/build/ci/github-actions/manage-tags-labels)和[多平台镜像](/build/ci/github-actions/multi-platform)。
