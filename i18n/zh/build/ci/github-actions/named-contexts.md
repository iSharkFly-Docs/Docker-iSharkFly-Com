---
title: 使用 GitHub Actions 的命名上下文
description: 在 GitHub Actions 的多阶段构建中使用额外的上下文
---

# 使用 GitHub Actions 的命名上下文

您可以定义[额外的构建上下文](/reference/cli/docker/buildx/build#build-context)，并在 Dockerfile 中使用 `FROM name` 或 `--from=name` 访问它们。当 Dockerfile 定义具有相同名称的阶段时，它会被覆盖。

这对于 GitHub Actions 很有用，可以重用其他构建的结果或在工作流中将镜像固定到特定标签。

## 将镜像固定到标签

将 `alpine:latest` 替换为固定版本：

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine
RUN echo "Hello World"
```

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build
        uses: docker/build-push-action@v7
        with:
          build-contexts: |
            alpine=docker-image://alpine:3.23
          tags: myimage:latest
```

## 在后续步骤中使用镜像

默认情况下，[Docker Setup Buildx](https://github.com/marketplace/actions/docker-setup-buildx) 操作使用 `docker-container` 作为构建驱动程序，因此构建的 Docker 镜像不会自动加载。

使用命名上下文，您可以重用构建的镜像：

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine
RUN echo "Hello World"
```

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4
        with:
          driver: docker

      - name: Build base image
        uses: docker/build-push-action@v7
        with:
          context: "{{defaultContext}}:base"
          load: true
          tags: my-base-image:latest

      - name: Build
        uses: docker/build-push-action@v7
        with:
          build-contexts: |
            alpine=docker-image://my-base-image:latest
          tags: myimage:latest
```

## 与容器构建器一起使用

如前一节所示，我们没有使用默认的 [`docker-container` 驱动程序](/build/builders/drivers/docker-container)与命名上下文一起构建。这是因为此驱动程序无法从 Docker 存储加载镜像，因为它是隔离的。要解决此问题，您可以使用[本地镜像仓库](/build/ci/github-actions/local-registry)在工作流中推送基础镜像：

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine
RUN echo "Hello World"
```

```yaml
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    services:
      registry:
        image: registry:3
        ports:
          - 5000:5000
    steps:
      - name: Set up QEMU
        uses: docker/setup-qemu-action@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4
        with:
          # 需要 network=host driver-opt 来推送到本地镜像仓库
          driver-opts: network=host

      - name: Build base image
        uses: docker/build-push-action@v7
        with:
          context: "{{defaultContext}}:base"
          tags: localhost:5000/my-base-image:latest
          push: true

      - name: Build
        uses: docker/build-push-action@v7
        with:
          build-contexts: |
            alpine=docker-image://localhost:5000/my-base-image:latest
          tags: myimage:latest
```
