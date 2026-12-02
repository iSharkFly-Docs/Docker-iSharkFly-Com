---
title: 使用 GitHub Actions 导出到 Docker
description: 使用 GitHub Actions 将构建结果加载到镜像存储
---

# 使用 GitHub Actions 导出到 Docker

您可能希望您的构建结果通过 `docker images` 在 Docker 客户端中可用，以便能够在工作流的另一个步骤中使用它：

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
          load: true
          tags: myimage:latest
      
      - name: Inspect
        run: |
          docker image inspect myimage:latest
```
