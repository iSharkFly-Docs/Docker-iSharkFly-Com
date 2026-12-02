---
title: 使用 GitHub Actions 验证构建配置
description: 了解如何使用 GitHub Actions 中的构建检查验证您的构建配置并识别最佳实践违规。
---

# 使用 GitHub Actions 验证构建配置

[构建检查](/build/checks)允许您在实际运行构建之前验证您的 `docker build` 配置。

## 使用 `docker/build-push-action` 运行检查

要在使用 `build-push-action` 的 GitHub Actions 工作流中运行构建检查，请将 `call` 输入参数设置为 `check`。设置后，如果检测到构建配置的任何检查警告，工作流将失败。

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
          username: ${{ secrets.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
      
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Validate build configuration
        uses: docker/build-push-action@v7
        with:
          call: check

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          push: true
          tags: user/app:latest
```

## 使用 `docker/bake-action` 运行检查

如果您使用 Bake 和 `docker/bake-action` 运行构建，则无需在 GitHub Actions 工作流配置中指定任何特殊输入。相反，定义一个调用 `check` 方法的 Bake 目标，并在 CI 中调用该目标。

```hcl
target "build" {
  dockerfile = "Dockerfile"
  args = {
    FOO = "bar"
  }
}
target "validate-build" {
  inherits = ["build"]
  call = "check"
}
```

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

      - name: Validate build configuration
        uses: docker/bake-action@v7
        with:
          targets: validate-build

      - name: Build
        uses: docker/bake-action@v7
        with:
          targets: build
          push: true
```

### 直接使用 `call` 输入

您还可以使用 `call` 输入设置构建方法，这等效于在 `docker buildx bake` 中使用 `--call` 标志。

例如，要在不在 Bake 文件中定义 `call` 的情况下运行检查：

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

      - name: Validate build configuration
        uses: docker/bake-action@v7
        with:
          targets: build
          call: check
```
