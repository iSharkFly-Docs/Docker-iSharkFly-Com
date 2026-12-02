---
title: 使用 GitHub Actions 的可重现构建
description: 如何在 GitHub Actions 中使用 SOURCE_EPOCH 环境变量创建可重现的构建
---

# 使用 GitHub Actions 的可重现构建

`SOURCE_DATE_EPOCH` 是一个[标准化的环境变量][source_date_epoch]，用于指示构建工具生成可重现的输出。为构建设置环境变量会使镜像索引、配置和文件元数据中的时间戳反映指定的 Unix 时间。

[source_date_epoch]: https://reproducible-builds.org/docs/source-date-epoch/

使用 Docker GitHub Builder 时，将 `SOURCE_DATE_EPOCH` 作为构建参数传递。使用单独的操作时，在构建步骤上使用内置的 `env` 属性。

## Unix 纪元时间戳

以下示例将 `SOURCE_DATE_EPOCH` 变量设置为 0，即 Unix 纪元。

### 使用 GitHub Builder 设置纪元 {#set-the-epoch-with-builder}

通过[构建工作流](/build/ci/github-actions/build-workflow)传递固定纪元：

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
      build-args: |
        SOURCE_DATE_EPOCH=0
      meta-images: user/app
```

对于 [Bake 工作流](/build/ci/github-actions/bake-workflow)，使用 `set` 输入设置 `*.args.SOURCE_DATE_EPOCH=0`。

### 使用单独的操作设置纪元

<Tabs :tabs="[{label:'`docker/build-push-action`',value:'`docker/build-push-action`'},{label:'`docker/bake-action`',value:'`docker/bake-action`'}]" group-id="action">

<TabItem value="`docker/build-push-action`">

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
          tags: user/app:latest
        env:
          SOURCE_DATE_EPOCH: 0
```

</TabItem>

<TabItem value="`docker/bake-action`">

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
        uses: docker/bake-action@v7
        env:
          SOURCE_DATE_EPOCH: 0
```

</TabItem>

</Tabs>

## Git 提交时间戳

以下单独操作示例将 `SOURCE_DATE_EPOCH` 设置为 Git 提交时间戳。当时间戳生成依赖于工作流步骤时，请在调用者中保留时间戳生成。可重用工作流调用无法引用同一作业中的早期步骤。

<Tabs :tabs="[{label:'`docker/build-push-action`',value:'`docker/build-push-action`'},{label:'`docker/bake-action`',value:'`docker/bake-action`'}]" group-id="action">

<TabItem value="`docker/build-push-action`">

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

      - name: Get Git commit timestamps
        run: echo "TIMESTAMP=$(git log -1 --pretty=%ct)" >> $GITHUB_ENV

      - name: Build
        uses: docker/build-push-action@v7
        with:
          tags: user/app:latest
        env:
          SOURCE_DATE_EPOCH: ${{ env.TIMESTAMP }}
```

</TabItem>

<TabItem value="`docker/bake-action`">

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

      - name: Get Git commit timestamps
        run: echo "TIMESTAMP=$(git log -1 --pretty=%ct)" >> $GITHUB_ENV

      - name: Build
        uses: docker/bake-action@v7
        env:
          SOURCE_DATE_EPOCH: ${{ env.TIMESTAMP }}
```

</TabItem>

</Tabs>

## 从 Git 上下文派生时间戳

设置 `SOURCE_DATE_EPOCH=context` 以使用 Git 上下文的提交时间戳，而无需单独的 shell 步骤：

```yaml
- name: Build
  uses: docker/build-push-action@v7
  with:
    tags: user/app:latest
    build-args: |
      SOURCE_DATE_EPOCH=context
```

此示例使用操作的默认 Git 上下文。对于作为 `context: .` 传递的已检出仓库，请改用显式时间戳。有关其他上下文类型，请参阅[从构建上下文派生时间戳](/build/building/reproducible-builds#derive-the-timestamp-from-the-build-context)，或在 [Dockerfile 中定义默认值](/build/building/reproducible-builds#define-a-default-in-the-dockerfile)。

## 其他信息

有关 BuildKit 中 `SOURCE_DATE_EPOCH` 支持的更多信息，请参阅 [BuildKit 文档](https://github.com/moby/buildkit/blob/master/docs/build-repro.md#source_date_epoch)。
