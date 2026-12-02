---
title: 使用 Docker GitHub Builder 进行 Bake
description: 使用 Docker GitHub Builder bake.yml 可重用工作流从 Bake 定义构建镜像和本地工件。
---

# 使用 Docker GitHub Builder 进行 Bake

[`bake.yml` 可重用工作流](https://github.com/docker/github-builder?tab=readme-ov-file#bake-reusable-workflow)从 [Bake 定义](/build/bake/)而不是 Dockerfile 输入集进行构建。本页介绍如何为目标调用工作流、如何传递 Bake 覆盖和变量，以及当 Bake 文件已经是构建的真实来源时如何导出本地输出。

## 构建并推送 Bake 目标

以下工作流从 `docker-bake.hcl` 构建 `image` 目标，并使用从[元数据输入](/build/ci/github-actions/manage-tags-labels)生成的标签发布结果：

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
  bake:
    uses: docker/github-builder/.github/workflows/bake.yml@v1
    permissions:
      contents: read # 获取仓库内容
      id-token: write # 使用 GitHub OIDC 令牌签署证明
    with:
      output: image
      push: ${{ github.event_name != 'pull_request' }}
      target: image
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

Bake 工作流每次工作流调用构建一个目标。不支持组和多目标构建，因为 [SLSA 来源](/build/ci/github-actions/attestations)、摘要处理和清单创建的范围仅限于单个目标。

工作流在构建开始前验证定义，并从您在 `files` 中传递的文件解析目标。运行器选择使用与构建工作流相同的 `runner` 输入。当默认映射不够时，设置单个 GitHub 托管的 Linux 运行器标签或平台映射。有关详细信息，请参阅[运行器选择](/build/ci/github-actions/github-builder-architecture/#runner-selection)。

## 覆盖目标值和变量

因为工作流将构建委托给 Bake，您可以继续使用 `set` 和 `vars` 进行特定于目标的覆盖：

```yaml
name: ci

on:
  push:
    branches:
      - "main"

permissions:
  contents: read

jobs:
  bake:
    uses: docker/github-builder/.github/workflows/bake.yml@v1
    permissions:
      contents: read # 获取仓库内容
      id-token: write # 使用 GitHub OIDC 令牌签署证明
    with:
      output: image
      push: true
      target: image
      vars: |
        IMAGE_TAG=${{ github.sha }}
      set: |
        *.args.BUILD_RUN_ID=${{ github.run_id }}
        *.platform=linux/amd64,linux/arm64
      cache: true
      cache-scope: image
      meta-images: name/app
      meta-tags: |
        type=sha
      set-meta-annotations: true
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
```

这种形式适合已经使用 Bake 组、目标继承和变量扩展的仓库。可重用工作流负责 Buildx 设置、[GitHub Actions 缓存导出](/build/cache/backends/gha)、[来源默认值](/build/metadata/attestations/slsa-provenance)、签名行为和最终的多平台清单。元数据标签和注释可以合并到 Bake 定义中，而无需向工作流添加单独的元数据步骤。

## 从 Bake 导出本地输出

如果目标应该导出文件而不是发布镜像，请将工作流输出切换到 `local` 并上传工件：

```yaml
name: ci

on:
  pull_request:

permissions:
  contents: read

jobs:
  bake:
    uses: docker/github-builder/.github/workflows/bake.yml@v1
    permissions:
      contents: read # 获取仓库内容
      id-token: write # 使用 GitHub OIDC 令牌签署证明
    with:
      output: local
      target: binaries
      artifact-upload: true
      artifact-name: bake-output
```

使用 `output: local`，工作流将匹配的本地输出覆盖注入到 Bake 运行中，并在每平台构建完成后合并上传的工件。对于保持在正常作业中的 Bake 模式，请参阅[使用单独操作的注释](/build/ci/github-actions/annotations#add-annotations-with-individual-actions)。如果您的构建不需要 Bake 定义，请改用 [build.yml](/build/ci/github-actions/build-workflow)。
