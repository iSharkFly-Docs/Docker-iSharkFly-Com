---
title: 镜像和注册表导出器
description: |-
  镜像和注册表导出器创建一个镜像,可以加载到您的本地镜像存储或推送到注册表
---

# 镜像和注册表导出器

`image` 导出器将构建结果输出为容器镜像格式。`registry` 导出器相同,但它通过设置 `push=true` 自动推送结果。

## 概要

使用 `image` 和 `registry` 导出器构建容器镜像:

```console
$ docker buildx build --output type=image[,parameters] .
$ docker buildx build --output type=registry[,parameters] .
```

下表描述了您可以传递给 `type=image` 的 `--output` 的可用参数:

| 参数 | 类型 | 默认值 | 描述 |
| ---------------------- | -------------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`                 | String                                 |         | 镜像名称。要指定多个名称,请使用逗号分隔的列表。 |
| `push`                 | `true`,`false`                         | `false` | 创建镜像后推送。 |
| `push-by-digest`       | `true`,`false`                         | `false` | 推送没有名称的镜像。 |
| `registry.insecure`    | `true`,`false`                         | `false` | 允许推送到不安全的注册表。 |
| `dangling-name-prefix` | `<value>`                              |         | 使用 `prefix@<digest>` 命名镜像,用于匿名镜像 |
| `name-canonical`       | `true`,`false`                         |         | 添加额外的规范名称 `name@<digest>` |
| `compression`          | `uncompressed`,`gzip`,`estargz`,`zstd` | `gzip`  | 压缩类型,参见 [compression][1] |
| `compression-level`    | `0..22`                                |         | 压缩级别,参见 [compression][1] |
| `force-compression`    | `true`,`false`                         | `false` | 强制应用压缩,参见 [compression][1] |
| `rewrite-timestamp`    | `true`,`false`                         | `false` | 将文件时间戳重写为 `SOURCE_DATE_EPOCH` 值。有关如何指定 `SOURCE_DATE_EPOCH` 值的信息,参见 [build reproducibility][4]。 |
| `oci-mediatypes`       | `true`,`false`                         | `true`  | 在导出器清单中使用 OCI 媒体类型,参见 [OCI Media types][2] |
| `oci-artifact`         | `true`,`false`                         | `false` | 证明被格式化为 OCI 工件,参见 [OCI Media types][2] |
| `unpack`               | `true`,`false`                         | `false` | 创建后解包镜像(用于 containerd) |
| `store`                | `true`,`false`                         | `true`  | 将结果镜像存储到工作器的(例如 containerd)镜像存储,并确保镜像在内容存储中有所有 blob。如果工作器没有镜像存储(例如使用 OCI 工作器时),则忽略。 |
| `annotation.<key>`     | String                                 |         | 将具有相应 `key` 和 `value` 的注释附加到构建的镜像,参见 [annotations][3] |

[1]: /build/exporters/#compression
[2]: /build/exporters/#oci-media-types
[3]: #annotations
[4]: https://github.com/moby/buildkit/blob/master/docs/build-repro.md
[5]: /build/metadata/attestations/#attestations-as-oci-artifacts

`name` 参数是 `--output` 值内的 CSV 值。要指定多个镜像名称,请引用完整的 `name` 字段:

```console
$ docker buildx build \
    --output 'type=image,"name=registry.example.com/myapp:1.0,registry.example.com/myapp:latest",push=true' .
```

要使用 CLI 标志分配多个名称,请重复 [`--tag` 标志](/reference/cli/docker/buildx/build#tag)。

## 注释

这些导出器支持使用 `annotation` 参数添加 OCI 注释,后跟使用点表示法的注释名称。以下示例设置 `org.opencontainers.image.title` 注释:

```console
$ docker buildx build \
    --output "type=<type>,name=<registry>/<image>,annotation.org.opencontainers.image.title=<title>" .
```

有关注释的更多信息,请参阅 [BuildKit 文档](https://github.com/moby/buildkit/blob/master/docs/annotations.md)。

## 进一步阅读

有关 `image` 或 `registry` 导出器的更多信息,请参阅 [BuildKit README](https://github.com/moby/buildkit/blob/master/README.md#imageregistry)。
