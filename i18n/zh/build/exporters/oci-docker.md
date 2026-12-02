---
title: OCI 和 Docker 导出器
description: OCI 和 Docker 导出器在本地文件系统上创建镜像布局 tarball
---

# OCI 和 Docker 导出器

`oci` 导出器将构建结果输出为 [OCI 镜像布局](https://github.com/opencontainers/image-spec/blob/main/image-layout.md) tarball。`docker` 导出器的行为相同,只是它导出的是 Docker 镜像布局。

[`docker` 驱动程序](/build/builders/drivers/docker)不支持这些导出器。如果您想生成这些输出,必须使用 `docker-container` 或其他驱动程序。

## 概要

使用 `oci` 和 `docker` 导出器构建容器镜像:

```console
$ docker buildx build --output type=oci[,parameters] .
```

```console
$ docker buildx build --output type=docker[,parameters] .
```

下表描述了可用的参数:

| 参数 | 类型 | 默认值 | 描述 |
| ------------------- | -------------------------------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`              | String                                 |         | 指定镜像名称 |
| `dest`              | String                                 |         | 路径 |
| `tar`               | `true`,`false`                         | `true`  | 将输出打包成 tarball 布局 |
| `compression`       | `uncompressed`,`gzip`,`estargz`,`zstd` | `gzip`  | 压缩类型,参见 [compression][1] |
| `compression-level` | `0..22`                                |         | 压缩级别,参见 [compression][1] |
| `force-compression` | `true`,`false`                         | `false` | 强制应用压缩,参见 [compression][1] |
| `oci-mediatypes`    | `true`,`false`                         |         | 在导出器清单中使用 OCI 媒体类型。对于 `type=oci` 默认为 `true`,对于 `type=docker` 默认为 `false`。参见 [OCI Media types][2] |
| `annotation.<key>`  | String                                 |         | 将具有相应 `key` 和 `value` 的注释附加到构建的镜像,参见 [annotations][3] |
| `rewrite-timestamp` | `true`,`false`                         | `false` | 将文件时间戳重写为 `SOURCE_DATE_EPOCH` 值。有关如何指定 `SOURCE_DATE_EPOCH` 值的信息,参见 [build reproducibility][4]。 |

[1]: /build/exporters/#compression
[2]: /build/exporters/#oci-media-types
[3]: #annotations
[4]: https://github.com/moby/buildkit/blob/master/docs/build-repro.md

## 注释

这些导出器支持使用 `annotation` 参数添加 OCI 注释,后跟使用点表示法的注释名称。以下示例设置 `org.opencontainers.image.title` 注释:

```console
$ docker buildx build \
    --output "type=<type>,name=<registry>/<image>,annotation.org.opencontainers.image.title=<title>" .
```

有关注释的更多信息,请参阅 [BuildKit 文档](https://github.com/moby/buildkit/blob/master/docs/annotations.md)。

## 进一步阅读

有关 `oci` 或 `docker` 导出器的更多信息,请参阅 [BuildKit README](https://github.com/moby/buildkit/blob/master/README.md#docker-tarball)。
