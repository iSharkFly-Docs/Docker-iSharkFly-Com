---
title: SBOM 证明
description: SBOM 证明描述镜像包含的软件工件以及用于创建镜像的工件。
---

# SBOM 证明

SBOM 证明通过验证镜像包含的软件工件以及用于创建镜像的工件，帮助确保[软件供应链透明度](/build/metadata/attestations/)。用于描述软件工件的 [SBOM](/scout/how-tos/view-create-sboms) 中包含的元数据可能包括:

- 工件名称
- 版本
- 许可证类型
- 作者
- 唯一包标识符

在构建过程中索引镜像的内容比扫描最终镜像更有优势。当扫描作为构建的一部分发生时,您可以检测到用于构建镜像的软件,这些软件可能不会出现在最终镜像中。

Docker 通过使用 BuildKit 和证明的 SLSA 兼容构建过程支持 SBOM 生成和证明。[BuildKit](/build/buildkit/) 生成的 SBOM 遵循 SPDX 标准,并使用 [in-toto SPDX 谓词](https://github.com/in-toto/attestation/blob/main/spec/predicates/spdx.md)定义的格式作为 JSON 编码的 SPDX 文档附加到最终镜像。在此页面上,您将学习如何使用 Docker 工具创建、管理和验证 SBOM 证明。

## 创建 SBOM 证明

要创建 SBOM 证明,请将 `--attest type=sbom` 选项传递给 `docker buildx build` 命令:

```console
$ docker buildx build --tag <namespace>/<image>:<version> \
    --attest type=sbom --push .
```

或者,您可以使用简写的 `--sbom=true` 选项代替 `--attest type=sbom`。

有关如何使用 GitHub Actions 添加 SBOM 证明的示例,请参阅[使用 GitHub Actions 添加证明](/build/ci/github-actions/attestations)。

## 验证 SBOM 证明

在将镜像推送到镜像仓库之前,请始终验证为镜像生成的 SBOM。

要进行验证,您可以使用 `local` 导出器构建镜像。使用 `local` 导出器构建会将构建结果保存到本地文件系统,而不是创建镜像。证明被写入导出根目录中的 JSON 文件。

```console
$ docker buildx build \
  --sbom=true \
  --output type=local,dest=out .
```

SBOM 文件出现在输出的根目录中,名为 `sbom.spdx.json`:

```console
$ ls -1 ./out | grep sbom
sbom.spdx.json
```

## 参数

默认情况下,BuildKit 只扫描镜像的最终阶段。生成的 SBOM 不包括在早期阶段安装的构建时依赖项,或者存在于构建上下文中的依赖项。这可能导致您忽略这些依赖项中的漏洞,这些漏洞可能会影响最终构建工件的安全性。

例如,您可能使用[多阶段构建](/build/building/multi-stage),在最终阶段使用 `FROM scratch` 语句来实现更小的镜像大小。

```dockerfile
FROM alpine AS build
# build the software ...

FROM scratch
COPY --from=build /path/to/bin /bin
ENTRYPOINT [ "/bin" ]
```

扫描使用此 Dockerfile 示例构建的结果镜像不会显示 `build` 阶段中使用的构建时依赖项。

要包含 Dockerfile 中的构建时依赖项,您可以设置构建参数 `BUILDKIT_SBOM_SCAN_CONTEXT` 和 `BUILDKIT_SBOM_SCAN_STAGE`。这会扩展扫描范围以包括构建上下文和其他阶段。

您可以将参数设置为全局参数（在声明 Dockerfile 语法指令之后,在第一个 `FROM` 命令之前）或在每个阶段中单独设置。如果全局设置,该值会传播到 Dockerfile 中的每个阶段。

`BUILDKIT_SBOM_SCAN_CONTEXT` 和 `BUILDKIT_SBOM_SCAN_STAGE` 构建参数是特殊值。您不能使用这些参数执行变量替换,也不能在 Dockerfile 内使用环境变量设置它们。设置这些值的唯一方法是在 Dockerfile 中使用显式的 `ARG` 命令。

### 扫描构建上下文

要扫描构建上下文,请将 `BUILDKIT_SBOM_SCAN_CONTEXT` 设置为 `true`。

```dockerfile
# syntax=docker/dockerfile:1
ARG BUILDKIT_SBOM_SCAN_CONTEXT=true
FROM alpine AS build
# ...
```

您可以使用 `--build-arg` CLI 选项覆盖 Dockerfile 中指定的值。

```console
$ docker buildx build --tag <image>:<version> \
    --attest type=sbom \
    --build-arg BUILDKIT_SBOM_SCAN_CONTEXT=false .
```

请注意,仅将选项作为 CLI 参数传递,而没有在 Dockerfile 中使用 `ARG` 声明它,将不会产生任何效果。您必须在 Dockerfile 中指定 `ARG`,从而可以使用 `--build-arg` 覆盖上下文扫描行为。

### 扫描阶段

要扫描不仅仅是最终阶段,请将 `BUILDKIT_SBOM_SCAN_STAGE` 参数设置为 true,可以全局设置或在您想要扫描的特定阶段中设置。下表演示了此参数的不同可能设置。

| 值                                  | 描述                                       |
| ----------------------------------- | ------------------------------------------ |
| `BUILDKIT_SBOM_SCAN_STAGE=true`     | 为当前阶段启用扫描                         |
| `BUILDKIT_SBOM_SCAN_STAGE=false`    | 为当前阶段禁用扫描                         |
| `BUILDKIT_SBOM_SCAN_STAGE=base,bin` | 为名为 `base` 和 `bin` 的阶段启用扫描     |

只会扫描已构建的阶段。不是目标阶段的依赖项的阶段不会被构建或扫描。

以下 Dockerfile 示例使用多阶段构建来使用 [Hugo](https://gohugo.io/) 构建静态网站。

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine as hugo
ARG BUILDKIT_SBOM_SCAN_STAGE=true
WORKDIR /src
COPY <<config.yml ./
title: My Hugo website
config.yml
RUN apk add --upgrade hugo && hugo

FROM scratch
COPY --from=hugo /src/public /
```

在 `hugo` 阶段设置 `ARG BUILDKIT_SBOM_SCAN_STAGE=true` 可确保最终 SBOM 包含使用 Alpine Linux 和 Hugo 创建网站的信息。

使用 `local` 导出器构建此镜像会创建两个 JSON 文件:

```console
$ docker buildx build \
  --sbom=true \
  --output type=local,dest=out .
$ ls -1 out | grep sbom
sbom-hugo.spdx.json
sbom.spdx.json
```

## 检查 SBOM

要浏览通过 `image` 导出器导出的已创建 SBOM,您可以使用 [`imagetools inspect`](/reference/cli/docker/buildx/imagetools/inspect)。

使用 `--format` 选项,您可以指定输出的模板。所有与 SBOM 相关的数据都可在 `.SBOM` 属性下获得。例如,要获取 SPDX 格式的 SBOM 的原始内容:

```console
$ docker buildx imagetools inspect <namespace>/<image>:<version> \
    --format "{{ json .SBOM.SPDX }}"
{
  "SPDXID": "SPDXRef-DOCUMENT",
  ...
}
```

> [!TIP]
>
> 如果镜像是多平台的,您可以使用 `--format '{{ json (index .SBOM "linux/amd64").SPDX }}'` 检查特定平台索引的 SBOM。

您还可以使用 Go 模板的完整功能构建更复杂的表达式。例如,您可以列出所有已安装的包及其版本标识符:

```console
$ docker buildx imagetools inspect <namespace>/<image>:<version> \
    --format "{{ range .SBOM.SPDX.packages }}{{ .name }}@{{ .versionInfo }}{{ println }}{{ end }}"
adduser@3.118ubuntu2
apt@2.0.9
base-files@11ubuntu5.6
base-passwd@3.5.47
...
```

## SBOM 生成器

BuildKit 使用扫描器插件生成 SBOM。默认情况下,它使用 [BuildKit Syft 扫描器](https://github.com/docker/buildkit-syft-scanner)插件。此插件基于 [Anchore 的 Syft](https://github.com/anchore/syft) 构建,这是一个用于生成 SBOM 的开源工具。

您可以使用 `generator` 选项选择要使用的不同插件,指定实现 [BuildKit SBOM 扫描器协议](https://github.com/moby/buildkit/blob/master/docs/attestations/sbom-protocol.md)的镜像。

```console
$ docker buildx build --attest type=sbom,generator=<image> .
```

> [!TIP]
>
> Docker Scout SBOM 生成器可用。请参阅 [Docker Scout SBOM](/scout/how-tos/view-create-sboms)。

## SBOM 证明示例

以下 JSON 示例显示了 SBOM 证明可能是什么样子。

```json
{
  "_type": "https://in-toto.io/Statement/v0.1",
  "predicateType": "https://spdx.dev/Document",
  "subject": [
    {
      "name": "pkg:docker/<registry>/<image>@<tag/digest>?platform=<platform>",
      "digest": {
        "sha256": "e8275b2b76280af67e26f068e5d585eb905f8dfd2f1918b3229db98133cb4862"
      }
    }
  ],
  "predicate": {
    "SPDXID": "SPDXRef-DOCUMENT",
    "creationInfo": {
      "created": "2022-12-16T15:27:25.517047753Z",
      "creators": ["Organization: Anchore, Inc", "Tool: syft-v0.60.3"],
      "licenseListVersion": "3.18"
    },
    "dataLicense": "CC0-1.0",
    "documentNamespace": "https://anchore.com/syft/dir/run/src/core/sbom-cba61a72-fa95-4b60-b63f-03169eac25ca",
    "name": "/run/src/core/sbom",
    "packages": [
      {
        "SPDXID": "SPDXRef-b074348b8f56ea64",
        "downloadLocation": "NOASSERTION",
        "externalRefs": [
          {
            "referenceCategory": "SECURITY",
            "referenceLocator": "cpe:2.3:a:org:repo:\\(devel\\):*:*:*:*:*:*:*",
            "referenceType": "cpe23Type"
          },
          {
            "referenceCategory": "PACKAGE_MANAGER",
            "referenceLocator": "pkg:golang/github.com/org/repo@(devel)",
            "referenceType": "purl"
          }
        ],
        "filesAnalyzed": false,
        "licenseConcluded": "NONE",
        "licenseDeclared": "NONE",
        "name": "github.com/org/repo",
        "sourceInfo": "acquired package info from go module information: bin/server",
        "versionInfo": "(devel)"
      },
      {
        "SPDXID": "SPDXRef-1b96f57f8fed62d8",
        "checksums": [
          {
            "algorithm": "SHA256",
            "checksumValue": "0c13f1f3c1636491f716c2027c301f21f9dbed7c4a2185461ba94e3e58443408"
          }
        ],
        "downloadLocation": "NOASSERTION",
        "externalRefs": [
          {
            "referenceCategory": "SECURITY",
            "referenceLocator": "cpe:2.3:a:go-chi:chi\\/v5:v5.0.0:*:*:*:*:*:*:*",
            "referenceType": "cpe23Type"
          },
          {
            "referenceCategory": "SECURITY",
            "referenceLocator": "cpe:2.3:a:go_chi:chi\\/v5:v5.0.0:*:*:*:*:*:*:*",
            "referenceType": "cpe23Type"
          },
          {
            "referenceCategory": "SECURITY",
            "referenceLocator": "cpe:2.3:a:go:chi\\/v5:v5.0.0:*:*:*:*:*:*:*",
            "referenceType": "cpe23Type"
          },
          {
            "referenceCategory": "PACKAGE_MANAGER",
            "referenceLocator": "pkg:golang/github.com/go-chi/chi/v5@v5.0.0",
            "referenceType": "purl"
          }
        ],
        "filesAnalyzed": false,
        "licenseConcluded": "NONE",
        "licenseDeclared": "NONE",
        "name": "github.com/go-chi/chi/v5",
        "sourceInfo": "acquired package info from go module information: bin/server",
        "versionInfo": "v5.0.0"
      }
    ],
    "relationships": [
      {
        "relatedSpdxElement": "SPDXRef-1b96f57f8fed62d8",
        "relationshipType": "CONTAINS",
        "spdxElementId": "SPDXRef-043f7360d3c66bc31ba45388f16423aa58693289126421b71d884145f8837fe1"
      },
      {
        "relatedSpdxElement": "SPDXRef-b074348b8f56ea64",
        "relationshipType": "CONTAINS",
        "spdxElementId": "SPDXRef-043f7360d3c66bc31ba45388f16423aa58693289126421b71d884145f8837fe1"
      }
    ],
    "spdxVersion": "SPDX-2.2"
  }
}
```
