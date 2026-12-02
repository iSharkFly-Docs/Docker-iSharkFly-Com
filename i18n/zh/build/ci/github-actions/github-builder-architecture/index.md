---
title: Docker GitHub Builder 架构
description: 了解 Docker GitHub Builder 的架构，这是一组可重用的工作流，用于在 GitHub Actions 中使用 BuildKit 构建镜像和工件。
---

# Docker GitHub Builder 架构

Docker GitHub Builder 将仓库编排与构建实现分离。消费仓库决定构建何时运行、授予哪些权限和密钥以及传递哪些输入。[`docker/github-builder` 仓库](https://github.com/docker/github-builder)中的可重用工作流拥有构建实现本身。这种分离使仓库工作流保持简短，同时将 BuildKit、缓存、来源、SBOM 生成、签名和多平台组装集中在一个 Docker 维护的路径中。

![调用者控制、构建器职责和输出](/assets/build/ci/github-actions/github-builder-architecture/images/architecture-overview.png)

## 核心架构

调用者工作流调用 [`build.yml`](/build/ci/github-actions/build-workflow) 或 [`bake.yml`](/build/ci/github-actions/bake-workflow)。[`build.yml`](/build/ci/github-actions/build-workflow) 是面向 Dockerfile 的构建的入口点。[`bake.yml`](/build/ci/github-actions/bake-workflow) 是面向 Bake 的构建的入口点，其中 Bake 定义仍然是目标和覆盖的真实来源。在这两种情况下，调用者仍然拥有仓库策略，包括触发器、分支条件、权限、密钥、目标选择、元数据输入以及镜像输出和本地输出之间的选择。

`registry-identities` 输入为无密钥镜像仓库身份验证提供非密钥配置。单独的作业验证此配置。需要镜像仓库访问的作业使用配置的提供程序进行身份验证。您可以将身份与通过 `registry-auths` 密钥传递的凭据结合使用。有关支持的提供程序和配置，请参阅[镜像仓库身份](https://github.com/docker/github-builder#registry-identities)。

在可重用工作流内部，第一阶段准备构建。它验证传入的输入，解析运行器配置，并将多平台请求扩展为每个平台一个作业。执行模型最容易想象为一个矩阵，其中 `linux/amd64` 在 `ubuntu-24.04` 上运行，`linux/arm64` 在 `ubuntu-24.04-arm` 上运行。每个平台作业独立构建，然后工作流将结果最终确定为一个面向调用者的输出契约。

```yaml
请求的平台:
  linux/amd64,linux/arm64

概念性平台作业:
  linux/amd64 -> ubuntu-24.04
  linux/arm64 -> ubuntu-24.04-arm
```

### 运行器选择

`runner` 输入接受单个 GitHub 托管的 Linux 运行器标签或换行符分隔的平台映射。

有关默认映射，请参阅[运行器映射](https://github.com/docker/github-builder#runner-mapping)。

在平台作业中，运行器标签解析为单个值：

```yaml
runner: ubuntu-24.04
```

映射必须定义 `default` 运行器。其他键是平台前缀，最具体的匹配前缀获胜。例如，`linux/arm` 匹配 `linux/arm/v7` 等变体，而 `linux/arm64` 是单独的前缀：

在以下示例中，`linux` 匹配不匹配更长前缀的 Linux 平台。`default` 键仍然是必需的，因为它是没有平台前缀匹配时的回退。

```yaml
runner: |
  default=ubuntu-24.04
  linux=ubuntu-24.04
  linux/arm=ubuntu-24.04-arm
  linux/arm64=ubuntu-24.04-arm
```

可重用工作流需要 GitHub 托管的 Linux 运行器。为了兼容性，仍然接受旧版 `auto`、`amd64` 和 `arm64` 值，但会发出弃用警告。请改用显式运行器标签或平台映射。

## 执行路径

![准备、并行平台构建和最终化](/assets/build/ci/github-actions/github-builder-architecture/images/execution-flow.png)

执行路径有意保持简短。消费仓库调用可重用工作流。可重用工作流准备构建、运行每平台作业并最终确定结果。对于镜像输出，最终化生成镜像仓库镜像和多平台清单。对于本地输出，最终化合并每平台文件，并可以将合并的结果作为 GitHub 工件上传。调用者不需要重建 Buildx、BuildKit、缓存或清单组装是如何连接在一起的。

## 两个可重用入口点

[`build.yml`](/build/ci/github-actions/build-workflow) 更适合已经表达为面向 Dockerfile 的工作流的构建。它自然地与 `context`、`file`、`target`、`build-args`、`labels`、`annotations` 和 `platforms` 等概念对齐。这是最接近 `docker/build-push-action` 的入口点，只是工作流实现是集中的。

[`bake.yml`](/build/ci/github-actions/bake-workflow) 更适合仓库已经使用 Bake 作为构建定义的情况。它保留了 Bake 模型，包括目标解析、`files`、`set` 和 `vars`，同时仍然通过相同的 Docker 维护的构建路径路由执行。一个重要的架构细节是，Bake 工作流以每次工作流调用一个目标为中心，这使来源、摘要处理和最终清单组装的范围限定为一次一个构建单元。

## 输出模型

可重用工作流公开一组稳定的面向调用者的输出，以便下游作业可以在不了解内部作业图的情况下消费结果。实际上，主要值是 `digest`、`meta-json`、`artifact-name`、`output-type` 和 `signed`。该契约很重要，因为它使推广、发布或后续自动化与运行器选择和每平台组装的机制解耦。

## 示例

### 面向 Dockerfile 的镜像构建

以下示例显示了由 [`build.yml`](/build/ci/github-actions/build-workflow) 驱动的多平台镜像构建的形状。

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
      contents: read
      id-token: write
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

此调用很小，因为可重用工作流承担了繁重的工作。仓库决定构建应该何时运行以及它想要哪些输入，而共享实现处理 Buildx 设置、BuildKit 配置、平台扇出、元数据生成、来源、SBOM 生成、签名和最终清单创建。

### 面向 Bake 的本地输出

以下示例显示了导出本地输出并上传合并工件的 Bake 调用的形状。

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
      contents: read
      id-token: write
    with:
      output: local
      target: binaries
      artifact-upload: true
      artifact-name: bake-output
```

当仓库已经在 Bake 中保留其构建定义并希望保留该真实来源时，这种形式很有用。工作流将本地输出行为注入到 Bake 运行中，在需要时按平台执行目标，并将结果合并为一个面向调用者的工件。

## 为什么这个架构有效

### 性能

性能故事来自原生平台扇出、共享 BuildKit 配置和集中式缓存处理。多平台工作可以分散到匹配的 GitHub 托管运行器上，而不是强制每个架构都通过一台构建机器。这减少了仿真压力，缩短了跨平台构建的关键路径，并为每个消费仓库提供了相同的优化构建基线。

### 安全性

安全模型来自将构建实现放在 Docker 维护的可重用工作流中，而不是每个消费者仓库中的临时作业步骤。调用者仍然控制权限和密钥，但构建逻辑本身是集中审查和版本化的。该项目还将来源、SBOM 生成和签名视为一流关注点，这加强了仓库编排和工件生产之间的信任边界。

当启用缓存并且 GitHub OIDC 通过 `id-token: write` 可用时，BuildKit 使用 Cosign 对导出的缓存条目进行签名。在导入缓存之前，它根据预期的工作流身份和源仓库策略检查签名。缓存签名与控制输出签名的 `sign` 输入是分开的。请参阅[签名的 GitHub Actions 缓存](https://github.com/docker/github-builder#signed-github-actions-cache)。

可选的 `buildkit-proxy-network` 输入将来自 Dockerfile `RUN` 指令的网络访问通过 BuildKit 的 HTTP(S) 代理路由。成功的 GET 响应可以成为来源中的构建材料。此模式限制网络协议并更改代理配置；在启用之前，请参阅 [BuildKit 代理网络](https://github.com/docker/github-builder#buildkit-proxy-network)。

### 隔离和可靠性

可靠性故事来自关注点分离。消费仓库编排构建。可重用工作流执行构建。这减少了 CI 漂移，从仓库中删除了重复的粘合代码，并使结果更容易推理，因为调用者看到的是稳定的契约，而不是大型自定义作业定义。
