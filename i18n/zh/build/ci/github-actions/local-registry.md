---
title: 使用 GitHub Actions 的本地镜像仓库
description: 使用 GitHub Actions 创建和使用本地 OCI 镜像仓库
---

# 使用 GitHub Actions 的本地镜像仓库

出于测试目的，您可能需要创建一个[本地镜像仓库](https://hub.docker.com/_/registry)来推送镜像：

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
          driver-opts: network=host
      
      - name: Build and push to local registry
        uses: docker/build-push-action@v7
        with:
          push: true
          tags: localhost:5000/name/app:latest
      
      - name: Inspect
        run: |
          docker buildx imagetools inspect localhost:5000/name/app:latest
```
