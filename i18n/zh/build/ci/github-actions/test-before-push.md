---
title: 使用 GitHub Actions 推送前测试
description: 以下是在推送到镜像仓库之前验证镜像是否按预期工作的方法
---

# 使用 GitHub Actions 推送前测试

在某些情况下，您可能希望在推送镜像之前验证镜像是否按预期工作。以下工作流实现了几个步骤来实现此目的：

1. 构建并导出镜像到 Docker
2. 测试您的镜像
3. 多平台构建并推送镜像

```yaml
name: ci

on:
  push:

env:
  TEST_TAG: user/app:test
  LATEST_TAG: user/app:latest

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Set up QEMU
        uses: docker/setup-qemu-action@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build and export to Docker
        uses: docker/build-push-action@v7
        with:
          load: true
          tags: ${{ env.TEST_TAG }}

      - name: Test
        run: |
          docker run --rm ${{ env.TEST_TAG }}

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          platforms: linux/amd64,linux/arm64
          push: true
          tags: ${{ env.LATEST_TAG }}
```

> [!NOTE]
>
> 在此工作流中，`linux/amd64` 镜像只构建一次。镜像构建一次，后续步骤使用第一个 `Build and push` 步骤的内部缓存。第二个 `Build and push` 步骤只构建 `linux/arm64`。
