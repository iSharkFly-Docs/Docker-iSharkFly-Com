---
title: 内联缓存
description: 将构建缓存嵌入到镜像中
---

# 内联缓存

`inline` 缓存存储后端是获取外部缓存的最简单方法,如果您已经在构建和推送镜像,则很容易上手。

内联缓存的缺点是它不像其他驱动那样能很好地扩展到多阶段构建。它也不提供输出工件和缓存输出之间的分离。这意味着,如果您使用的是特别复杂的构建流程,或者不直接将镜像导出到镜像仓库,那么您可能需要考虑[镜像仓库](/build/cache/backends/registry)缓存。

## 概要

```console
$ docker buildx build --push -t <registry>/<image> \
  --cache-to type=inline \
  --cache-from type=registry,ref=<registry>/<image> .
```

`inline` 缓存不支持其他参数。

要使用 `inline` 存储导出缓存,请将 `type=inline` 传递给 `--cache-to` 选项:

```console
$ docker buildx build --push -t <registry>/<image> \
  --cache-to type=inline .
```

或者,您也可以通过设置构建参数 `BUILDKIT_INLINE_CACHE=1` 来导出内联缓存,而不是使用 `--cache-to` 标志:

```console
$ docker buildx build --push -t <registry>/<image> \
  --build-arg BUILDKIT_INLINE_CACHE=1 .
```

要在将来的构建中导入生成的缓存,请将 `type=registry` 传递给 `--cache-from`,这使您可以从指定镜像仓库中的 Docker 镜像内部提取缓存:

```console
$ docker buildx build --push -t <registry>/<image> \
  --cache-from type=registry,ref=<registry>/<image> .
```

## 延伸阅读

有关缓存的介绍,请参阅 [Docker 构建缓存](/build/cache/)。

有关 `inline` 缓存后端的更多信息,请参阅 [BuildKit README](https://github.com/moby/buildkit#inline-push-image-and-cache-together)。
