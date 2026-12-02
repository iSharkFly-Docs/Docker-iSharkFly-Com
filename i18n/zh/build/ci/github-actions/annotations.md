---
title: 使用 GitHub Actions 添加镜像注释
description: 使用 GitHub Actions 为 OCI 镜像组件添加注释
---

# 使用 GitHub Actions 添加镜像注释

注释允许您为 OCI 镜像组件（如清单、索引和描述符）指定任意元数据。

## 使用 GitHub Builder 添加注释 {#add-annotations-with-builder}

使用 [Docker GitHub Builder](/build/ci/github-actions/build-workflow) 和 `set-meta-annotations: true` 来应用由元数据操作生成的注释。使用 `meta-annotations` 覆盖生成的值，同时保留其他元数据。此示例向最终镜像索引添加自定义描述：

```yaml
name: ci

on:
  push:

jobs:
  build:
    uses: docker/github-builder/.github/workflows/build.yml@v1
    permissions:
      contents: read
      id-token: write
    with:
      output: image
      push: true
      set-meta-annotations: true
      meta-annotations: |
        org.opencontainers.image.description=My application
      meta-images: user/app
    secrets:
      registry-auths: |
        - registry: docker.io
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}
```

## 使用单独的操作添加注释

要在使用 GitHub Actions 构建镜像时添加注释，请使用 [metadata-action] 自动创建符合 OCI 的注释。元数据操作创建一个 `annotations` 输出，您可以在 [build-push-action] 和 [bake-action] 中引用它。

[metadata-action]: https://github.com/docker/metadata-action#overwrite-labels-and-annotations
[build-push-action]: https://github.com/docker/build-push-action/
[bake-action]: https://github.com/docker/bake-action/

<Tabs :tabs="[{label:'build-push-action',value:'build-push-action'},{label:'bake-action',value:'bake-action'}]">

<TabItem value="build-push-action">

```yaml{32}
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

      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v6
        with:
          images: ${{ env.IMAGE_NAME }}

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          tags: ${{ steps.meta.outputs.tags }}
          annotations: ${{ steps.meta.outputs.annotations }}
          push: true
```

</TabItem>

<TabItem value="bake-action">

```yaml{37}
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

      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v6
        with:
          images: ${{ env.IMAGE_NAME }}

      - name: Build
        uses: docker/bake-action@v7
        with:
          files: |
            ./docker-bake.hcl
            cwd://${{ steps.meta.outputs.bake-file-tags }}
            cwd://${{ steps.meta.outputs.bake-file-annotations }}
          push: true
```

</TabItem>

</Tabs>

## 配置注释级别

使用单独的操作时，注释默认放置在镜像清单上。要配置[注释级别](/build/metadata/annotations#specify-annotation-level)，在 `metadata-action` 步骤上将 `DOCKER_METADATA_ANNOTATIONS_LEVELS` 环境变量设置为您要注释的所有级别的逗号分隔列表。例如，将 `DOCKER_METADATA_ANNOTATIONS_LEVELS` 设置为 `index` 会导致注释在镜像索引而不是清单上。

以下示例在镜像索引和清单上都创建注释。

```yaml{28}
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

      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v6
        with:
          images: ${{ env.IMAGE_NAME }}
        env:
          DOCKER_METADATA_ANNOTATIONS_LEVELS: manifest,index

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          tags: ${{ steps.meta.outputs.tags }}
          annotations: ${{ steps.meta.outputs.annotations }}
          push: true
```

> [!NOTE]
>
> 构建必须生成您要注释的组件。例如，要注释镜像索引，构建必须生成索引。如果构建仅生成清单并且您指定 `index` 或 `index-descriptor`，构建将失败。
