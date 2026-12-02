---
title: 在 CI 中使用 Docker Build Cloud
description: 使用 Docker Build Cloud 加速您的持续集成流水线
---

# 在 CI 中使用 Docker Build Cloud

在 CI 中使用 Docker Build Cloud 可以加速您的构建流水线，这意味着减少等待和上下文切换的时间。您可以像往常一样控制 CI 工作流程，并将构建执行委托给 Docker Build Cloud。

在 CI 中使用 Docker Build Cloud 构建涉及以下步骤：

1. 登录到 Docker 账户。
2. 设置 Buildx 并连接到构建器。
3. 运行构建。

在 CI 中使用 Docker Build Cloud 时，建议您直接将结果推送到仓库，而不是加载镜像然后再推送。直接推送可以加快构建速度并避免不必要的文件传输。

如果您只想构建并丢弃输出，请将结果导出到构建缓存或在不标记镜像的情况下构建。如果没有明确的输出，Buildx 会在云构建缓存中留下未标记的结果，并自动加载符合条件的已标记镜像。有关详细信息，请参阅 [加载构建结果](/build-cloud/usage#loading-build-results)。

> [!NOTE]
>
> Docker Build Cloud 上的构建具有超时限制，具体取决于您的订阅计划。运行时间超过限制的构建将自动取消。

## 为 CI/CD 设置凭据

要使您的 CI/CD 系统能够使用 Docker Build Cloud 构建和推送镜像，请同时提供访问令牌和用户名。您使用的令牌类型和用户名取决于您的账户类型和权限。

- 如果您是组织管理员或有权创建 [组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens)，请使用 OAT 并将 `DOCKER_ACCOUNT` 设置为您的 Docker Hub 组织名称。
- 如果您没有创建 OAT 的权限或使用的是个人账户，请使用 [个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens) 并将 `DOCKER_ACCOUNT` 设置为您的 Docker Hub 用户名。

### 创建访问令牌

#### 对于组织账户

如果您是组织管理员：

- 创建一个 [组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens)。该令牌必须具有以下权限：
    1. **cloud-connect** 范围
    2. **读取公共仓库** 权限
    3. 对目标仓库具有 **镜像推送** 权限的 **仓库访问** 权限：
        - 展开 **仓库** 下拉菜单。
        - 选择 **添加仓库** 并选择您的目标仓库。
        - 为仓库设置 **镜像推送** 权限。

如果您不是组织管理员：

- 向您的组织管理员请求具有上述权限的访问令牌，或使用个人访问令牌。

#### 对于个人账户

- 创建具有以下权限的 [个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens)：
   1. **读写** 访问权限。
        - 注意：使用 Docker Build Cloud 构建仅需要读取权限，但您需要写入权限才能将镜像推送到 Docker Hub 仓库。


## CI 平台示例

> [!IMPORTANT]
>
> 这些示例需要 Buildx 版本 0.37.0 或更高版本，其中包括 `cloud` 驱动程序。Docker CLI 版本不决定已安装的 Buildx 插件版本，CI 运行器镜像可能包含较早的 Buildx 版本。
>
> 检查已安装的版本：
>
> ```console
> $ docker buildx version
> ```
>
> 如果版本早于 0.37.0，请将 Buildx 安装为 [Docker CLI 插件](https://github.com/docker/buildx#manual-download)。

> [!NOTE]
>
> 在您的 CI/CD 配置中，设置以下变量/密钥：
> - `DOCKER_ACCESS_TOKEN` — 您的访问令牌（PAT 或 OAT）。使用密钥存储令牌。
> - `DOCKER_ACCOUNT` — 您的 Docker Hub 组织名称（用于 OAT）或用户名（用于 PAT）
> - `CLOUD_BUILDER_NAME` — 您在 [Docker Build Cloud 仪表板](https://app.docker.com/build/) 中创建的云构建器的名称
>
> 这确保您的构建正确地通过 Docker Build Cloud 进行身份验证。

### GitHub Actions

<!-- TODO: Confirm whether standard Buildx requires a minimum setup-buildx-action version. -->

```yaml
name: ci

on:
  push:
    branches:
      - "main"

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKER_ACCOUNT }}
          password: ${{ secrets.DOCKER_ACCESS_TOKEN }}
      
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4
        with:
          driver: cloud
          endpoint: "${{ vars.DOCKER_ACCOUNT }}/${{ vars.CLOUD_BUILDER_NAME }}" # for example, "acme/default"
      
      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          tags: "<IMAGE>" # for example, "acme/my-image:latest"
          # For pull requests, export results to the build cache.
          # Otherwise, push to a registry.
          outputs: ${{ github.event_name == 'pull_request' && 'type=cacheonly' || 'type=registry' }}
```

上面的示例使用 `docker/build-push-action`，它会自动使用 `setup-buildx-action` 设置的构建器。如果您需要直接使用 `docker build` 命令，您有两个选择：

- 使用 `docker buildx build` 而不是 `docker build`
- 设置 `BUILDX_BUILDER` 环境变量以使用云构建器：

  ```yaml
  - name: Set up Docker Buildx
    id: builder
    uses: docker/setup-buildx-action@v4
    with:
      driver: cloud
      endpoint: "${{ vars.DOCKER_ACCOUNT }}/${{ vars.CLOUD_BUILDER_NAME }}"

  - name: Build
    run: |
      docker build .
    env:
      BUILDX_BUILDER: ${{ steps.builder.outputs.name }}
  ```

有关 `BUILDX_BUILDER` 环境变量的更多信息，请参阅 [构建变量](/build/building/variables#buildx_builder)。

### GitLab

```yaml
default:
  image: docker:cli
  services:
    - docker:dind
  before_script:
    - docker info
    - echo "$DOCKER_ACCESS_TOKEN" | docker login --username "$DOCKER_ACCOUNT" --password-stdin
    - docker buildx create --use --driver cloud ${DOCKER_ACCOUNT}/${CLOUD_BUILDER_NAME}

variables:
  IMAGE_NAME: <IMAGE>
  DOCKER_ACCOUNT: <DOCKER_ACCOUNT> # your Docker Hub organization name (or username when using a personal account)
  CLOUD_BUILDER_NAME: <CLOUD_BUILDER_NAME> # the name of the cloud builder you created in the [Docker Build Cloud Dashboard](https://app.docker.com/build/)

# Build multi-platform image and push to a registry
build_push:
  stage: build
  script:
    - |
      docker buildx build \
        --platform linux/amd64,linux/arm64 \
        --tag "${IMAGE_NAME}:${CI_COMMIT_SHORT_SHA}" \
        --push .

# Build an image and discard the result
build_cache:
  stage: build
  script:
    - |
      docker buildx build \
        --platform linux/amd64,linux/arm64 \
        --tag "${IMAGE_NAME}:${CI_COMMIT_SHORT_SHA}" \
        --output type=cacheonly \
        .
```

### Circle CI

```yaml
version: 2.1

jobs:
  # Build multi-platform image and push to a registry
  build_push:
    machine:
      image: ubuntu-2204:current
    steps:
      - checkout

      - run: echo "$DOCKER_ACCESS_TOKEN" | docker login --username $DOCKER_ACCOUNT --password-stdin
      - run: docker buildx create --use --driver cloud "${DOCKER_ACCOUNT}/${CLOUD_BUILDER_NAME}"

      - run: |
          docker buildx build \
          --platform linux/amd64,linux/arm64 \
          --push \
          --tag "<IMAGE>" .

  # Build an image and discard the result
  build_cache:
    machine:
      image: ubuntu-2204:current
    steps:
      - checkout

      - run: echo "$DOCKER_ACCESS_TOKEN" | docker login --username $DOCKER_ACCOUNT --password-stdin
      - run: docker buildx create --use --driver cloud "${DOCKER_ACCOUNT}/${CLOUD_BUILDER_NAME}"

      - run: |
          docker buildx build \
          --tag temp \
          --output type=cacheonly \
          .

workflows:
  pull_request:
    jobs:
      - build_cache
  release:
    jobs:
      - build_push
```

### Buildkite

以下示例使用 Docker Build Cloud 设置 Buildkite 流水线。该示例假设流水线名称为 `build-push-docker`，并且您使用环境钩子管理 Docker 访问令牌，但请随意根据您的需要进行调整。

在代理的钩子目录中添加以下 `environment` 钩子：

```bash
#!/bin/bash
set -euo pipefail

if [[ "$BUILDKITE_PIPELINE_NAME" == "build-push-docker" ]]; then
 export DOCKER_ACCESS_TOKEN="<DOCKER_ACCESS_TOKEN>"
fi
```

创建使用 `docker-login` 插件的 `pipeline.yml`：

```yaml
env:
  DOCKER_ACCOUNT: <DOCKER_ACCOUNT> # your Docker Hub organization name (or username when using a personal account)
  CLOUD_BUILDER_NAME: <CLOUD_BUILDER_NAME> # the name of the cloud builder you created in the [Docker Build Cloud Dashboard](https://app.docker.com/build/)
  IMAGE_NAME: <IMAGE>

steps:
  - command: ./build.sh
    key: build-push
    plugins:
      - docker-login#v2.1.0:
          username: DOCKER_ACCOUNT
          password-env: DOCKER_ACCESS_TOKEN # the variable name in the environment hook
```

创建 `build.sh` 脚本：

```bash
# Connect to your builder and set it as the default builder
docker buildx create --use --driver cloud "${DOCKER_ACCOUNT}/${CLOUD_BUILDER_NAME}"

# Cache-only image build
docker buildx build \
    --platform linux/amd64,linux/arm64 \
    --tag "$IMAGE_NAME:$BUILDKITE_COMMIT" \
    --output type=cacheonly \
    .

# Build, tag, and push a multi-arch docker image
docker buildx build \
    --platform linux/amd64,linux/arm64 \
    --push \
    --tag "$IMAGE_NAME:$BUILDKITE_COMMIT" \
    .
```

### Jenkins

```groovy
pipeline {
  agent any

  environment {
    DOCKER_ACCESS_TOKEN = credentials('docker-access-token')
    DOCKER_ACCOUNT = credentials('docker-account')
    CLOUD_BUILDER_NAME = '<CLOUD_BUILDER_NAME>'
    IMAGE_NAME = '<IMAGE>'
  }

  stages {
    stage('Build') {
      steps {
        sh 'echo "$DOCKER_ACCESS_TOKEN" | docker login --username $DOCKER_ACCOUNT --password-stdin'
        sh 'docker buildx create --use --driver cloud "${DOCKER_ACCOUNT}/${CLOUD_BUILDER_NAME}"'
        // Cache-only build
        sh 'docker buildx build --platform linux/amd64,linux/arm64 --tag "$IMAGE_NAME" --output type=cacheonly .'
        // Build and push a multi-platform image
        sh 'docker buildx build --platform linux/amd64,linux/arm64 --push --tag "$IMAGE_NAME" .'
      }
    }
  }
}
```

### Travis CI

```yaml
language: minimal 
dist: jammy 

services:
  - docker

env:
  global:
    - IMAGE_NAME=<IMAGE> # for example, "acme/my-image:latest"

before_install: |
  echo "$DOCKER_ACCESS_TOKEN" | docker login --username "$DOCKER_ACCOUNT" --password-stdin

before_script: |
  docker buildx create --use --driver cloud "${DOCKER_ACCOUNT}/${CLOUD_BUILDER_NAME}"

script: |
  docker buildx build \
  --platform linux/amd64,linux/arm64 \
  --push \
  --tag "$IMAGE_NAME" .
```

### BitBucket Pipelines 

```yaml
# Prerequisites: $DOCKER_ACCOUNT, $CLOUD_BUILDER_NAME, $DOCKER_ACCESS_TOKEN setup as deployment variables
# This pipeline assumes $BITBUCKET_REPO_SLUG as the image name

image: docker:cli

pipelines:
  default:
    - step:
        name: Build multi-platform image
        script:
          - echo "$DOCKER_ACCESS_TOKEN" | docker login --username $DOCKER_ACCOUNT --password-stdin
          - docker buildx create --use --driver cloud "${DOCKER_ACCOUNT}/${CLOUD_BUILDER_NAME}"
          - IMAGE_NAME=$BITBUCKET_REPO_SLUG
          - docker buildx build
            --platform linux/amd64,linux/arm64
            --push
            --tag "$IMAGE_NAME" .
        services:
          - docker
```

### Shell 脚本

```bash
#!/bin/bash

# Login to Docker Hub with an access token. See https://docs.docker.com/build-cloud/ci/#creating-access-tokens
echo "$DOCKER_ACCESS_TOKEN" | docker login --username $DOCKER_ACCOUNT --password-stdin

# Connect to your builder and set it as the default builder
docker buildx create --use --driver cloud "${DOCKER_ACCOUNT}/${CLOUD_BUILDER_NAME}"

# Cache-only image build
docker buildx build \
    --tag temp \
    --output type=cacheonly \
    .

# Build, tag, and push a multi-arch docker image
docker buildx build \
    --platform linux/amd64,linux/arm64 \
    --push \
    --tag "<IMAGE>" \
    .
```

### Docker Compose

此示例需要 Buildx 版本 0.37.0 或更高版本。在 CI 中运行 `docker compose build` 之前，将云构建器设置为默认构建器：

```bash
#!/bin/bash

# Login to Docker Hub with an access token. See https://docs.docker.com/build-cloud/ci/#creating-access-tokens
echo "$DOCKER_ACCESS_TOKEN" | docker login --username $DOCKER_ACCOUNT --password-stdin

# Connect to your builder and set it as the default builder
docker buildx create --use --driver cloud "${DOCKER_ACCOUNT}/${CLOUD_BUILDER_NAME}"

# Build the images
docker compose build
```
