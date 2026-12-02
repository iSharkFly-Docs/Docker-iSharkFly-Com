---
title: 镜像证明存储
---

# 镜像证明存储

Buildkit 支持创建证明并将其附加到构建工件。这些证明可以提供来自构建过程的有价值信息，包括但不限于：[SBOM](https://en.wikipedia.org/wiki/Software_supply_chain)、[SLSA 来源证明](https://slsa.dev/provenance)、构建日志等。

本文档描述了用于存储证明的格式。当启用 OCI 媒体类型时，BuildKit 将证明存储为 OCI 工件。设置镜像导出器选项 `oci-artifact=false` 以使用旧的证明镜像清单格式。

证明作为清单对象存储在镜像索引中。

## 属性

### 证明清单

证明清单附加到根镜像索引对象，位于单独的 [OCI 镜像清单](https://github.com/opencontainers/image-spec/blob/main/manifest.md)下。每个证明清单可以包含多个[证明 blob](#attestation-blob)，清单中的所有证明都应用于单个平台清单。标准 OCI 和 Docker 清单的所有属性继续适用。

当启用 OCI 工件存储时，清单 `artifactType` 设置为 `application/vnd.docker.attestation.manifest.v1+json`，`subject` 描述符指向目标镜像清单，`config` 描述符使用 OCI 空 JSON 描述符。

当设置 `oci-artifact=false` 时，镜像 `config` 描述符将指向有效的[镜像配置](https://github.com/opencontainers/image-spec/blob/main/config.md)。镜像配置将不包含证明特定的详细信息，应忽略它，因为它仅出于兼容性目的而包含。

`layers` 中的每个镜像层将包含单个[证明 blob](#attestation-blob) 的描述符。每个层的 `mediaType` 将根据其内容设置为以下之一：

- `application/vnd.in-toto+json`（目前唯一支持的选项）

  表示 in-toto 证明 blob

应忽略任何未知的 `mediaType`。

为了辅助证明遍历，可以在每个层描述符上设置以下注释：

- `in-toto.io/predicate-type`

  如果封装的证明是 in-toto 证明（目前唯一支持的选项），则将设置此注释。该注释将被设置为包含与证明内部的 `predicateType` 属性相同的值。

  当存在此注释时，可以使用它来查找他们正在寻找的特定证明，以避免拉取其他证明的内容。

### 证明 Blob

每个层的内容将是依赖于其 `mediaType` 的 blob。

- `application/vnd.in-toto+json`

  blob 内容将包含完整的 [in-toto 证明声明](https://github.com/in-toto/attestation/blob/main/spec/README.md#statement)：

  ```json
  {
    "_type": "https://in-toto.io/Statement/v1",
    "subject": [
      {
        "name": "<NAME>",
        "digest": {"<ALGORITHM>": "<HEX_VALUE>"}
      },
      ...
    ],
    "predicateType": "<URI>",
    "predicate": { ... }
  }
  ```

  证明的主题应设置为与[证明清单描述符](#attestation-manifest-descriptor)中描述的目标清单相同的摘要，或其中的某个对象。

BuildKit 将从构建结果读取的每个证明文件限制为 80 MiB，然后将其包装为 in-toto 声明。这保护导出器免受前端提供的证明文件的无界读取。

### 证明清单描述符

证明清单附加到根[镜像索引](https://github.com/opencontainers/image-spec/blob/main/image-index.md)，在 `manifests` 键中，位于所有原始可运行清单之后。标准 OCI 和 Docker 清单描述符的所有属性继续适用。

为了防止容器运行时意外拉取或运行清单中描述的镜像，证明清单的 `platform` 属性将设置为 `unknown/unknown`，如下所示：

```json
"platform": {
  "architecture": "unknown",
  "os": "unknown"
}
```

为了辅助索引遍历，将在清单描述符上设置以下注释：

- `vnd.docker.reference.type`

  此注释描述工件的类型，将被设置为 `attestation-manifest`。如果指定了任何其他值，则应忽略整个清单。

- `vnd.docker.reference.digest`

  此注释将包含证明清单所引用的镜像索引中对象的摘要。

  当存在此注释时，可以使用它来查找选定镜像清单的匹配证明清单。

## 示例

*显示附加到 `linux/amd64` 镜像的 SBOM 证明的示例*

#### 镜像索引（`sha256:94acc2ca70c40f3f6291681f37ce9c767e3d251ce01c7e4e9b98ccf148c26260`）：

此镜像索引定义了两个描述符：一个 AMD64 镜像 `sha256:23678f31..` 和该镜像的证明清单 `sha256:02cb9aa7..`。

```json
{
  "mediaType": "application/vnd.oci.image.index.v1+json",
  "schemaVersion": 2,
  "manifests": [
    {
      "mediaType": "application/vnd.oci.image.manifest.v1+json",
      "digest": "sha256:23678f31b3b3586c4fb318aecfe64a96a1f0916ba8faf9b2be2abee63fa9e827",
      "size": 1234,
      "platform": {
        "architecture": "amd64",
        "os": "linux"
      }
    },
    {
      "mediaType": "application/vnd.oci.image.manifest.v1+json",
      "digest": "sha256:02cb9aa7600e73fcf41ee9f0f19cc03122b2d8be43d41ce4b21335118f5dd943",
      "size": 1234,
      "annotations": {
        "vnd.docker.reference.digest": "sha256:23678f31b3b3586c4fb318aecfe64a96a1f0916ba8faf9b2be2abee63fa9e827",
        "vnd.docker.reference.type": "attestation-manifest"
      },
      "platform": {
         "architecture": "unknown",
         "os": "unknown"
      }
    }
  ]
}
```

#### 证明清单（`sha256:02cb9aa7600e73fcf41ee9f0f19cc03122b2d8be43d41ce4b21335118f5dd943`）：

此证明清单包含一个证明，该证明是包含"https://spdx.dev/Document"谓词的 in-toto 证明，表示它正在为镜像定义 SBOM。

```json
{
  "mediaType": "application/vnd.oci.image.manifest.v1+json",
  "schemaVersion": 2,
  "artifactType": "application/vnd.docker.attestation.manifest.v1+json",
  "config": {
    "mediaType": "application/vnd.oci.empty.v1+json",
    "digest": "sha256:44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a",
    "size": 2,
    "data": "e30="
  },
  "layers": [
    {
      "mediaType": "application/vnd.in-toto+json",
      "digest": "sha256:133ae3f9bcc385295b66c2d83b28c25a9f294ce20954d5cf922dda860429734a",
      "size": 1234,
      "annotations": {
        "in-toto.io/predicate-type": "https://spdx.dev/Document"
      }
    }
  ],
  "subject": {
    "mediaType": "application/vnd.oci.image.manifest.v1+json",
    "digest": "sha256:23678f31b3b3586c4fb318aecfe64a96a1f0916ba8faf9b2be2abee63fa9e827",
    "size": 1234
  }
}
```

#### 层内容（`sha256:1ea07d5e55eb47ad0e6bbfa2ec180fb580974411e623814e519064c88f022f5c`）：

包含 SBOM 数据的证明主体，列出以 SPDX 格式构建期间使用的包。

```json
{
  "_type": "https://in-toto.io/Statement/v1",
  "predicateType": "https://spdx.dev/Document",
  "subject": [
    {
      "name": "_",
      "digest": {
        "sha256": "23678f31b3b3586c4fb318aecfe64a96a1f0916ba8faf9b2be2abee63fa9e827"
      }
    }
  ],
  "predicate": {
    "SPDXID": "SPDXRef-DOCUMENT",
    "spdxVersion": "SPDX-2.2",
    ...
```
