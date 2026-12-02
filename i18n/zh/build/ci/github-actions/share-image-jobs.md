---
title: 使用 GitHub Actions 在作业之间共享构建的镜像
description: 在运行器之间共享镜像而不推送到镜像仓库
---

# 使用 GitHub Actions 在作业之间共享构建的镜像

由于每个作业都在其自己的运行器中隔离，因此您无法在作业之间使用构建的镜像，除非您使用[自托管运行器](https://docs.github.com/en/actions/hosting-your-own-runners/about-self-hosted-runners)或 [Docker Build Cloud](/build-cloud/)。但是，您可以使用 [actions/upload-artifact](https://github.com/actions/upload-artifact) 和 [actions/download-artifact](https://github.com/actions/download-artifact) 操作在工作流中[在作业之间传递数据](https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts#passing-data-between-jobs-in-a-workflow)：

> [!NOTE]
>
> 此工作流仅支持单平台镜像，因为 Docker 导出器不支持清单列表。对于多平台镜像，请将镜像推送到镜像仓库。如果后续作业在推送之前重新构建镜像，请配置[共享缓存后端](/build/ci/github-actions/cache)以重用早期的构建结果。另请参阅[使用 GitHub Actions 的多平台镜像](/build/ci/github-actions/multi-platform)。

```yaml
name: ci

on:
  push:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build and export
        uses: docker/build-push-action@v7
        with:
          tags: myimage:latest
          outputs: type=docker,dest=${{ runner.temp }}/myimage.tar

      - name: Upload artifact
        uses: actions/upload-artifact@v4
        with:
          name: myimage
          path: ${{ runner.temp }}/myimage.tar

  use:
    runs-on: ubuntu-latest
    needs: build
    steps:
      - name: Download artifact
        uses: actions/download-artifact@v4
        with:
          name: myimage
          path: ${{ runner.temp }}

      - name: Load image
        run: |
          docker load --input ${{ runner.temp }}/myimage.tar
          docker image ls -a
```
