---
title: 本地缓存
description: 使用本地目录管理构建缓存
---

# 本地缓存

`local` 缓存存储是一个简单的缓存选项,它将缓存作为文件存储在文件系统上的目录中,使用 [OCI 镜像布局](https://github.com/opencontainers/image-spec/blob/main/image-layout.md)作为底层目录结构。如果您只是在测试,或者想要自行管理共享存储解决方案的灵活性,本地缓存是一个不错的选择。

此缓存存储后端仅在启用 [containerd 镜像存储](/desktop/features/containerd)时才能与默认的 `docker` 驱动一起使用。如果未启用 containerd 镜像存储,请使用不同的驱动。有关更多信息,请参阅[构建驱动](/build/builders/drivers/)。

## 概要

```console
$ docker buildx build --push -t <registry>/<image> \
  --cache-to type=local,dest=path/to/local/dir[,parameters...] \
  --cache-from type=local,src=path/to/local/dir .
```

下表描述了可以传递给 `--cache-to` 和 `--cache-from` 的可用 CSV 参数。

| 名称                | 选项         | 类型                    | 默认值   | 描述                                                                                                                            |
|---------------------|--------------|-------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------|
| `src`               | `cache-from` | String                  |          | 导入缓存的本地目录路径。                                                                                                        |
| `digest`            | `cache-from` | String                  |          | 要导入的清单摘要,请参阅[缓存版本控制][4]。                                                                                      |
| `tag`               | `cache-to`,`cache-from` | String                  | `latest` | 缓存清单的标签,请参阅[缓存版本控制][4]。                                                                                        |
| `dest`              | `cache-to`   | String                  |          | 导出缓存的本地目录路径。                                                                                                        |
| `mode`              | `cache-to`   | `min`,`max`             | `min`    | 要导出的缓存层,请参阅[缓存模式][1]。                                                                                            |
| `oci-mediatypes`    | `cache-to`   | `true`,`false`          | `true`   | 在导出的清单中使用 OCI 媒体类型,请参阅 [OCI 媒体类型][2]。                                                                      |
| `image-manifest`    | `cache-to`   | `true`,`false`          | `true`   | 使用 OCI 媒体类型时,为缓存镜像生成镜像清单而不是镜像索引,请参阅 [OCI 媒体类型][2]。                                              |
| `compression`       | `cache-to`   | `gzip`,`estargz`,`zstd` | `gzip`   | 压缩类型,请参阅[缓存压缩][3]。                                                                                                  |
| `compression-level` | `cache-to`   | `0..22`                 |          | 压缩级别,请参阅[缓存压缩][3]。                                                                                                  |
| `force-compression` | `cache-to`   | `true`,`false`          | `false`  | 强制应用压缩,请参阅[缓存压缩][3]。                                                                                              |
| `ignore-error`      | `cache-to`   | Boolean                 | `false`  | 忽略因缓存导出失败而导致的错误。                                                                                                |
| `reset`             | `cache-to`   | `true`,`false`          | `false`  | 删除没有标签引用的 blob,请参阅[缓存版本控制][4]。                                                                              |

[1]: /build/cache/backends/#cache-mode
[2]: /build/cache/backends/#oci-media-types
[3]: /build/cache/backends/#cache-compression
[4]: #cache-versioning

如果 `src` 缓存不存在,则缓存导入步骤将失败,但构建会继续。

## 缓存版本控制

本地缓存目录使用 OCI 镜像布局。其 `index.json` 文件将标签与缓存清单关联,而 `blobs` 目录存储清单和缓存数据。

默认情况下,BuildKit 导出和导入标记为 `latest` 的缓存。使用不同的标签在同一目录中保留多个缓存:

```console
$ docker buildx build --cache-to type=local,dest=path/to/local/dir,tag=v1 .
$ docker buildx build --cache-to type=local,dest=path/to/local/dir,tag=v2 .
```

使用相同标签导出另一个缓存会更新该标签以引用新清单。由其他标签引用的清单保持不变。

通过指定其标签导入缓存:

```console
$ docker buildx build --cache-from type=local,src=path/to/local/dir,tag=v1 .
```

摘要标识确切的缓存清单。BuildKit 在构建输出中报告每个导出清单的摘要。当您需要特定清单时,请使用 `digest` 而不是 `tag`:

```console
$ docker buildx build \
  --cache-from type=local,src=path/to/local/dir,digest=sha256:<DIGEST> .
```

如果您同时指定 `digest` 和 `tag`,BuildKit 使用 `digest`。

默认情况下,更新标签不会删除其先前清单使用的 blob。先前的清单仍可通过摘要获得,因此本地缓存目录会随着时间的推移而增长。

Buildx 版本 0.35.0 及更高版本在导出时支持 `reset=true`,它会删除没有标签引用的 blob:

```console
$ docker buildx build --cache-to type=local,dest=path/to/local/dir,reset=true .
```

保留其他标签引用的 blob。删除没有标签引用的清单,因此您不能再通过摘要导入它们。

## 延伸阅读

有关缓存的介绍,请参阅 [Docker 构建缓存](/build/cache/)。

有关 `local` 缓存后端的更多信息,请参阅 [BuildKit README](https://github.com/moby/buildkit#local-directory-1)。
