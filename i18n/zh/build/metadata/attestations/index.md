---
title: 构建证明
description: |-
  介绍 Docker Build 中的 SBOM 和来源证明，
  它们是什么，以及它们为什么存在
---

# 构建证明

<iframe src="https://www.youtube-nocookie.com/embed/qOzcycbTs4o" title="YouTube video" style="width:100%;aspect-ratio:16/9;border:0" allowfullscreen></iframe>

构建证明描述了镜像是如何构建的，以及它包含什么内容。证明在构建时由 BuildKit 创建，并作为元数据附加到最终镜像。

证明的目的是使检查镜像并了解它来自哪里、谁创建了它以及如何创建它，以及它包含什么内容成为可能。这使您能够做出明智的决定，了解镜像如何影响应用程序的供应链安全。它还使策略引擎能够根据您定义的策略规则来验证镜像。

有两种类型的构建证明可用：

- 软件物料清单（SBOM）：镜像包含的软件工件列表，或用于构建镜像的软件工件列表。
- 来源（Provenance）：镜像是如何构建的。

## 证明的目的

开源和第三方包的使用比以往任何时候都更加广泛。开发人员共享和重用代码，因为这有助于提高生产力，使团队能够更快地创建更好的产品。

导入和使用在其他地方创建的代码而不进行审查会带来严重的安全风险。即使您确实审查了所使用的软件，也会频繁发现新的零日漏洞，需要开发团队采取行动进行修复。

构建证明使查看镜像的内容以及它来自哪里变得更容易。使用证明来分析和决定是否使用某个镜像，或查看您已经使用的镜像是否暴露于漏洞。

## 创建证明

BuildKit 在构建镜像时生成证明。默认情况下，会将 `mode=min` 级别的来源证明添加到镜像。证明记录以 in-toto JSON 格式包装，并附加到最终镜像的镜像索引中的清单。

您可以使用 `--provenance` 和 `--sbom` 标志自定义证明行为：

```bash
# 选择加入 SBOM 证明：
docker buildx build --sbom=true .
# 选择加入最大级别的来源证明：
docker buildx build --provenance=mode=max .
# 选择退出来源证明：
docker buildx build --provenance=false .
```

您还可以通过设置 [`BUILDX_NO_DEFAULT_ATTESTATIONS`](/build/building/variables#buildx_no_default_attestations) 环境变量来禁用默认来源证明。有关来源模式和选项的更多详细信息，请参阅[来源证明](/build/metadata/attestations/slsa-provenance)。

### 驱动程序和镜像存储支持

证明附加到镜像索引。经典镜像存储不支持镜像索引，因此无法保存带有证明的镜像。

默认的 `docker` 驱动程序使用捆绑在 Docker 守护进程中的 BuildKit 库进行构建，并将结果写入守护进程的镜像存储。如果守护进程仍在使用经典镜像存储，则构建将失败：

```text
ERROR: failed to build: Attestation is not supported for the docker driver.
Switch to a different driver, or turn on the containerd image store, and try again.
```

要使用 `docker` 驱动程序构建证明，请打开 containerd 镜像存储。请参阅 [Docker Desktop 的 containerd 镜像存储](/desktop/features/containerd)或 [Docker Engine 的 containerd 镜像存储](/engine/storage/containerd)。

| 驱动程序                  | 证明支持                           |
| :------------------------ | :--------------------------------- |
| `docker`                  | 需要 containerd 镜像存储           |
| `docker-container`        | 支持                               |
| `kubernetes` 和 `remote`  | 支持                               |

`docker-container`、`kubernetes` 和 `remote` 驱动程序在 Docker 守护进程外运行 BuildKit，因此无论守护进程使用哪个镜像存储，它们都会构建证明。使用 `--push` 将结果推送到镜像仓库会保留证明。如果您使用 `--load` 将结果加载到守护进程中，则适用相同的镜像存储要求。

如果您不想切换镜像存储或驱动程序，请使用 `--provenance=false --sbom=false` 选择退出证明。

## 存储

BuildKit 生成 [in-toto 格式](https://github.com/in-toto/attestation)的证明，如 [in-toto 框架](https://in-toto.io/)所定义，这是 Linux 基金会支持的标准。

证明作为清单附加到镜像。证明的数据记录存储为 JSON blob。

由于证明作为清单附加到镜像，这意味着您可以在不必拉取整个镜像的情况下，检查镜像仓库中任何镜像的证明。

所有 BuildKit 导出器都支持证明。`local` 和 `tar` 无法将证明保存到镜像清单，因为它输出的是文件目录或 tarball，而不是镜像。相反，这些导出器将证明写入导出根目录中的一个或多个 JSON 文件。

## 示例

以下示例显示了 SBOM 证明的截断 in-toto JSON 表示。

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
      "created": "2022-12-15T11:47:54.546747383Z",
      "creators": ["Organization: Anchore, Inc", "Tool: syft-v0.60.3"],
      "licenseListVersion": "3.18"
    },
    "dataLicense": "CC0-1.0",
    "documentNamespace": "https://anchore.com/syft/dir/run/src/core-da0f600b-7f0a-4de0-8432-f83703e6bc4f",
    "name": "/run/src/core",
    // 镜像包含的文件列表，例如：
    "files": [
      {
        "SPDXID": "SPDXRef-1ac501c94e2f9f81",
        "comment": "layerID: sha256:9b18e9b68314027565b90ff6189d65942c0f7986da80df008b8431276885218e",
        "fileName": "/bin/busybox",
        "licenseConcluded": "NOASSERTION"
      }
    ],
    // 为此镜像识别的包列表：
    "packages": [
      {
        "name": "busybox",
        "originator": "Person: Sören Tempel <soeren+alpine@soeren-tempel.net>",
        "sourceInfo": "acquired package info from APK DB: lib/apk/db/installed",
        "versionInfo": "1.35.0-r17",
        "SPDXID": "SPDXRef-980737451f148c56",
        "description": "Size optimized toolbox of many common UNIX utilities",
        "downloadLocation": "https://busybox.net/",
        "licenseConcluded": "GPL-2.0-only",
        "licenseDeclared": "GPL-2.0-only"
        // ...
      }
    ],
    // 文件-包关系
    "relationships": [
      {
        "relatedSpdxElement": "SPDXRef-1ac501c94e2f9f81",
        "relationshipType": "CONTAINS",
        "spdxElementId": "SPDXRef-980737451f148c56"
      },
      ...
    ],
    "spdxVersion": "SPDX-2.2"
  }
}
```

要深入了解证明存储方式的具体细节，请参阅[镜像证明存储（BuildKit）](/build/metadata/attestations/attestation-storage)。

## 证明清单格式

证明作为清单存储，由镜像索引引用。每个_证明清单_引用单个_镜像清单_（镜像的一个平台变体）。证明清单包含单个层，即证明的"值"。

以下示例显示了证明清单的结构：

```json
{
  "schemaVersion": 2,
  "mediaType": "application/vnd.oci.image.manifest.v1+json",
  "config": {
    "mediaType": "application/vnd.oci.image.config.v1+json",
    "size": 167,
    "digest": "sha256:916d7437a36dd0e258e64d9c5a373ca5c9618eeb1555e79bd82066e593f9afae"
  },
  "layers": [
    {
      "mediaType": "application/vnd.in-toto+json",
      "size": 1833349,
      "digest": "sha256:3138024b98ed5aa8e3008285a458cd25a987202f2500ce1a9d07d8e1420f5491",
      "annotations": {
        "in-toto.io/predicate-type": "https://spdx.dev/Document"
      }
    }
  ]
}
```

### 证明作为 OCI 工件

您可以使用 `image` 和 `registry` 导出器的 [`oci-artifact` 选项](/build/exporters/image-registry#synopsis)配置证明清单的格式。如果设置为 `true`，证明清单的结构将发生如下变化：

- 在证明清单中添加 `artifactType` 字段，其值为 `application/vnd.docker.attestation.manifest.v1+json`。
- `config` 字段是一个[空描述符]，而不是"虚拟"配置。
- 还添加了 `subject` 字段，指向证明所引用的镜像清单。

[空描述符]: https://github.com/opencontainers/image-spec/blob/main/manifest.md#guidance-for-an-empty-descriptor

以下示例显示了使用 OCI 工件格式的证明：

```json
{
  "schemaVersion": 2,
  "mediaType": "application/vnd.oci.image.manifest.v1+json",
  "artifactType": "application/vnd.docker.attestation.manifest.v1+json",
  "config": {
    "mediaType": "application/vnd.oci.empty.v1+json",
    "size": 2,
    "digest": "sha256:44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a",
    "data": "e30="
  },
  "layers": [
    {
      "mediaType": "application/vnd.in-toto+json",
      "size": 2208,
      "digest": "sha256:6d2f2c714a6bee3cf9e4d3cb9a966b629efea2dd8556ed81f19bd597b3325286",
      "annotations": {
        "in-toto.io/predicate-type": "https://slsa.dev/provenance/v0.2"
      }
    }
  ],
  "subject": {
    "mediaType": "application/vnd.oci.image.manifest.v1+json",
    "size": 1054,
    "digest": "sha256:bc2046336420a2852ecf915786c20f73c4c1b50d7803aae1fd30c971a7d1cead",
    "platform": {
      "architecture": "amd64",
      "os": "linux"
    }
  }
}
```

## 下一步

了解有关可用证明类型及其使用方法的更多信息：

- [来源证明](/build/metadata/attestations/slsa-provenance)
- [SBOM 证明](/build/metadata/attestations/sbom)
