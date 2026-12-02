---
title: 注释
description: 注释为 OCI 镜像指定额外的元数据
---

# 注释

<!-- vale Docker.Spacing = NO -->

注释为镜像提供描述性元数据。使用注释来记录任意信息并将其附加到您的镜像，这有助于消费者和工具了解镜像的来源、内容以及如何使用该镜像。

注释与[标签]类似，在某种意义上与其重叠。两者服务于相同的目的：为资源附加元数据。作为一般原则，您可以这样理解注释和标签之间的区别：

- 注释描述 OCI 镜像组件，例如[清单]、[索引]和[描述符]。
- 标签描述 Docker 资源，例如镜像、容器、网络和卷。

OCI 镜像[规范]定义了注释的格式，以及一组预定义的注释键。遵循指定的标准可确保关于镜像的元数据能够被工具（如 Docker Scout）自动且一致地展示。

注释不应与[证明]混淆：

- 证明包含关于镜像如何构建以及包含什么内容的信息。证明作为单独的清单附加到镜像索引上。证明没有被开放容器倡议标准化。
- 注释包含关于镜像的任意元数据。注释作为标签附加到镜像[配置]上，或作为属性附加到镜像索引或清单上。

## 添加注释

您可以在构建时，或在创建镜像清单或索引时添加注释到镜像。

> [!NOTE]
>
> Docker Engine 镜像存储不支持加载带有注释的镜像。要使用注释进行构建，请确保使用 `--push` CLI 标志或[镜像仓库导出器](/build/exporters/image-registry)直接将镜像推送到镜像仓库。

要在命令行上指定注释，对 `docker build` 命令使用 `--annotation` 标志：

```console
$ docker build --push --annotation "foo=bar" .
```

如果您使用 [Bake](/build/bake/)，可以使用 `annotations` 属性为给定目标指定注释：

```hcl
target "default" {
  output = ["type=registry"]
  annotations = ["foo=bar"]
}
```

有关如何向使用 GitHub Actions 构建的镜像添加注释的示例，请参阅[使用 GitHub Actions 添加镜像注释](/build/ci/github-actions/annotations)

您还可以向使用 `docker buildx imagetools create` 创建的镜像添加注释。此命令仅支持向索引或清单描述符添加注释，请参阅 [CLI 参考](/reference/cli/docker/buildx/imagetools/create#annotation)。

## 检查注释

要查看**镜像索引**上的注释，请使用 `docker buildx imagetools inspect` 命令。这将显示索引和索引包含的描述符（对清单的引用）的所有注释。以下示例显示描述符上的 `org.opencontainers.image.documentation` 注释，以及索引上的 `org.opencontainers.image.authors` 注释。

```console{10-12,19-21}
$ docker buildx imagetools inspect <IMAGE> --raw
{
  "schemaVersion": 2,
  "mediaType": "application/vnd.oci.image.index.v1+json",
  "manifests": [
    {
      "mediaType": "application/vnd.oci.image.manifest.v1+json",
      "digest": "sha256:d20246ef744b1d05a1dd69d0b3fa907db007c07f79fe3e68c17223439be9fefb",
      "size": 911,
      "annotations": {
        "org.opencontainers.image.documentation": "https://foo.example/docs",
      },
      "platform": {
        "architecture": "amd64",
        "os": "linux"
      }
    },
  ],
  "annotations": {
    "org.opencontainers.image.authors": "dvdksn"
  }
}
```

要检查清单上的注释，请使用 `docker buildx imagetools inspect` 命令并指定 `<IMAGE>@<DIGEST>`，其中 `<DIGEST>` 是清单的摘要：

```console{22-25}
$ docker buildx imagetools inspect <IMAGE>@sha256:d20246ef744b1d05a1dd69d0b3fa907db007c07f79fe3e68c17223439be9fefb --raw
{
  "schemaVersion": 2,
  "mediaType": "application/vnd.oci.image.manifest.v1+json",
  "config": {
    "mediaType": "application/vnd.oci.image.config.v1+json",
    "digest": "sha256:4368b6959a78b412efa083c5506c4887e251f1484ccc9f0af5c406d8f76ece1d",
    "size": 850
  },
  "layers": [
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "digest": "sha256:2c03dbb20264f09924f9eab176da44e5421e74a78b09531d3c63448a7baa7c59",
      "size": 3333033
    },
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "digest": "sha256:4923ad480d60a548e9b334ca492fa547a3ce8879676685b6718b085de5aaf142",
      "size": 61887305
    }
  ],
  "annotations": {
    "index,manifest:org.opencontainers.image.vendor": "foocorp",
    "org.opencontainers.image.source": "https://git.example/foo.git",
  }
}
```

## 指定注释级别

默认情况下，注释被添加到镜像清单。您可以通过在注释字符串前添加特殊类型声明来指定将注释附加到哪个级别（OCI 镜像组件）：

```console
$ docker build --annotation "<TYPE>:<KEY>=<VALUE>" .
```

支持以下类型：

- `manifest`：注释清单。
- `index`：注释根索引。
- `manifest-descriptor`：注释索引中的清单描述符。
- `index-descriptor`：注释镜像布局中的索引描述符。

例如，要构建一个镜像并将注释 `foo=bar` 附加到镜像索引：

```console
$ docker build --tag <IMAGE> --push --annotation "index:foo=bar" .
```

请注意，构建必须生成您指定的组件，否则构建将失败。例如，以下操作不起作用，因为 `docker` 导出器不生成索引：

```console
$ docker build --output type=docker --annotation "index:foo=bar" .
```

同样，以下示例也不起作用，因为在某些情况下（例如显式禁用来源证明时），Buildx 默认创建 `docker` 输出：

```console
$ docker build --provenance=false --annotation "index:foo=bar" .
```

可以指定用逗号分隔的类型，将注释添加到多个级别。以下示例创建一个镜像，在镜像索引和镜像清单上都带有注释 `foo=bar`：

```console
$ docker build --tag <IMAGE> --push --annotation "index,manifest:foo=bar" .
```

您还可以在类型前缀的方括号内指定平台限定符，仅注释与特定操作系统和架构匹配的组件。以下示例仅向 `linux/amd64` 清单添加 `foo=bar` 注释：

```console
$ docker build --tag <IMAGE> --push --annotation "manifest[linux/amd64]:foo=bar" .
```

## 相关信息

相关文章：

- [使用 GitHub Actions 添加镜像注释](/build/ci/github-actions/annotations)
- [注释 OCI 规范][specification]

参考信息：

- [`docker buildx build --annotation`](/reference/cli/docker/buildx/build#annotation)
- [Bake 文件参考：`annotations`](/build/bake/reference#targetannotations)
- [`docker buildx imagetools create --annotation`](/reference/cli/docker/buildx/imagetools/create#annotation)

<!-- links -->

[specification]: https://github.com/opencontainers/image-spec/blob/main/annotations.md
[证明]: /build/metadata/attestations/
[配置]: https://github.com/opencontainers/image-spec/blob/main/config.md
[描述符]: https://github.com/opencontainers/image-spec/blob/main/descriptor.md
[索引]: https://github.com/opencontainers/image-spec/blob/main/image-index.md
[标签]: /engine/manage-resources/labels
[清单]: https://github.com/opencontainers/image-spec/blob/main/manifest.md
