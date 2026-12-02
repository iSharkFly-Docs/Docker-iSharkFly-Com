---
title: 将 Docker Scout 与 GitHub Actions 集成
description: 如何将 Docker Scout 与 GitHub Actions 集成
---

# 将 Docker Scout 与 GitHub Actions 集成

以下示例展示了如何使用 GitHub Actions 设置 Docker Scout 工作流。由拉取请求触发，该操作构建镜像并使用 Docker Scout 将新版本与生产环境中运行的该镜像版本进行比较。

此工作流使用 [docker/scout-action](https://github.com/docker/scout-action) GitHub Action 来运行 `docker scout compare` 命令，以可视化拉取请求的镜像与生产环境中运行的镜像的对比情况。

## 前提条件

- 此示例假设您在 Docker Hub 或其他注册表中拥有现有的镜像仓库，并且已启用 Docker Scout。
- 此示例使用[环境](/scout/integrations/environment/)，将拉取请求中构建的镜像与名为 `production` 的环境中同一镜像的不同版本进行比较。

## 步骤

首先，设置 GitHub Action 工作流以构建镜像。这部分不是特定于 Docker Scout 的，但您需要构建一个镜像才有可比较的对象。

将以下内容添加到 GitHub Actions YAML 文件中:

```yaml
name: Docker

on:
  push:
    tags: ["*"]
    branches:
      - "main"
  pull_request:
    branches: ["**"]

env:
  # Hostname of your registry
  REGISTRY: docker.io
  # Image repository, without hostname and tag
  IMAGE_NAME: ${{ github.repository }}
  SHA: ${{ github.event.pull_request.head.sha || github.event.after }}

jobs:
  build:
    runs-on: ubuntu-latest
    permissions:
      pull-requests: write

    steps:
      # Authenticate to the container registry
      - name: Authenticate to registry ${{ env.REGISTRY }}
        uses: docker/login-action@v4
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ secrets.REGISTRY_USER }}
          password: ${{ secrets.REGISTRY_TOKEN }}
      
      - name: Setup Docker buildx
        uses: docker/setup-buildx-action@v4

      # Extract metadata (tags, labels) for Docker
      - name: Extract Docker metadata
        id: meta
        uses: docker/metadata-action@v6
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
          labels: |
            org.opencontainers.image.revision=${{ env.SHA }}
          tags: |
            type=edge,branch=$repo.default_branch
            type=semver,pattern=v{{version}}
            type=sha,prefix=,suffix=,format=short

      # Build and push Docker image with Buildx
      # (don't push on PR, load instead)
      - name: Build and push Docker image
        id: build-and-push
        uses: docker/build-push-action@v7
        with:
          sbom: ${{ github.event_name != 'pull_request' }}
          provenance: ${{ github.event_name != 'pull_request' }}
          push: ${{ github.event_name != 'pull_request' }}
          load: ${{ github.event_name == 'pull_request' }}
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

这将创建工作流步骤来:

1. 设置 Docker Buildx。
2. 向注册表进行身份验证。
3. 从 Git 引用和 GitHub 事件中提取元数据。
4. 构建 Docker 镜像并推送到注册表。

> [!NOTE]
>
> Scout 比较步骤仅在拉取请求上运行
> (`if: github.event_name == 'pull_request'`)。这些构建设置 `load: true`
> 并关闭 `sbom` / `provenance`，以便镜像可以保存在运行器的本地存储中。
>
> 在推送事件上，同一作业会打开 SBOM 和来源证明并推送到注册表。
> 不要在 PR 路径上启用这些证明（或多平台构建）— 这些镜像无法本地加载，
> 比较将没有任何内容可检查。

完成此设置后，您可以添加以下步骤来运行镜像比较:

```yaml
      # You can skip this step if Docker Hub is your registry
      # and you already authenticated before
      - name: Authenticate to Docker
        uses: docker/login-action@v4
        with:
          username: ${{ secrets.DOCKER_USER }}
          password: ${{ secrets.DOCKER_PAT }}

      # Compare the image built in the pull request with the one in production
      - name: Docker Scout
        id: docker-scout
        if: ${{ github.event_name == 'pull_request' }}
        uses: docker/scout-action@v1
        with:
          command: compare
          image: ${{ steps.meta.outputs.tags }}
          to-env: production
          ignore-unchanged: true
          only-severities: critical,high
          github-token: ${{ secrets.GITHUB_TOKEN }}
```

compare 命令分析镜像并评估策略合规性，并将结果与 `production` 环境中的相应镜像进行交叉引用。此示例仅包括严重和高严重性漏洞，并排除两个镜像中都存在的漏洞，仅显示发生变化的内容。

默认情况下，GitHub Action 会在拉取请求评论中输出比较结果。

展开 **Policies** 部分以查看两个镜像之间策略合规性的差异。请注意，虽然此示例中的新镜像尚未完全合规，但输出显示与基线相比，新镜像的状况有所改善。
