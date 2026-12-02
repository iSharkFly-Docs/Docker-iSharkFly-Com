---
title: 来源证明
description: 来源构建证明描述镜像的构建方式和位置。
---

# 来源证明

来源证明包含有关构建过程的事实，包括以下详细信息：

- 构建时间戳
- 构建参数和环境
- 版本控制元数据
- 源代码详细信息
- 构建期间使用的材料（文件、脚本）

来源证明默认使用 [SLSA 来源证明模式 v1 版](https://slsa.dev/spec/v1.1/provenance#schema)。使用 [`version` 参数](#version)可以请求旧版 v0.2 模式（某些工具可能需要）。

有关 BuildKit 如何填充这些来源证明属性的更多信息，请参阅 [SLSA 定义](/build/metadata/attestations/slsa-definitions)。

## 创建来源证明

要创建来源证明，请在 `docker buildx build` 命令中传递 `--attest type=provenance` 选项：

```console
$ docker buildx build --tag <namespace>/<image>:<version> \
    --attest type=provenance,mode=[min,max],version=[v0.2,v1] .
```

或者，可以使用简写的 `--provenance=true` 选项代替 `--attest type=provenance`。要使用简写选项指定 `mode` 或 `version` 参数，使用：`--provenance=mode=max,version=v1`。

有关如何使用 GitHub Actions 添加来源证明的示例，请参阅 [使用 GitHub Actions 添加证明](/build/ci/github-actions/attestations)。

## 模式

您可以使用 `mode` 参数定义来源证明中要包含的详细程度。支持的值为 `mode=min`（默认）和 `mode=max`。

### Min

在 `min` 模式下，来源证明包含最少的信息集，例如：

- 构建时间戳
- 使用的前端
- 构建材料
- 源代码仓库和修订版本
- 构建平台
- 可复现性

在 `mode=min` 中不包含构建参数的值、密钥的标识以及丰富的层元数据。`min` 级别的来源证明可安全用于所有构建，因为它不会泄露构建环境的任何信息。

以下 JSON 示例显示了使用 `mode=min` 和 SLSA v1 为 `FROM alpine:latest` 创建的来源证明中包含的信息：

```json
{
  "_type": "https://in-toto.io/Statement/v1",
  "predicateType": "https://slsa.dev/provenance/v1",
  "subject": [
    {
      "name": "pkg:docker/<registry>/<image>@<tag/digest>?platform=<platform>",
      "digest": {
        "sha256": "e8275b2b76280af67e26f068e5d585eb905f8dfd2f1918b3229db98133cb4862"
      }
    }
  ],
  "predicate": {
    "buildDefinition": {
      "buildType": "https://github.com/moby/buildkit/blob/master/docs/attestations/slsa-definitions.md",
      "externalParameters": {
        "configSource": {
          "path": "Dockerfile"
        },
        "request": {
          "frontend": "dockerfile.v0",
          "args": {},
          "locals": [
            {
              "name": "context"
            },
            {
              "name": "dockerfile"
            }
          ]
        }
      },
      "internalParameters": {
        "builderPlatform": "linux/amd64"
      },
      "resolvedDependencies": [
        {
          "uri": "pkg:docker/alpine@latest?platform=linux%2Famd64",
          "digest": {
            "sha256": "8914eb54f968791faf6a8638949e480fef81e697984fba772b3976835194c6d4"
          }
        }
      ]
    },
    "runDetails": {
      "builder": {
        "id": ""
      },
      "metadata": {
        "invocationId": "yirbp1aosi1vqjmi3z6bc75nb",
        "startedOn": "2022-12-08T11:48:59.466513707Z",
        "finishedOn": "2022-12-08T11:49:01.256820297Z",
        "buildkit_reproducible": false,
        "buildkit_completeness": {
          "request": false,
          "resolvedDependencies": false
        },
        "buildkit_metadata": {}
      }
    }
  }
}
```

### Max

`max` 模式包含 `min` 模式中包含的所有信息，以及：

- 构建的 LLB 定义。这些显示生成镜像所采取的确切步骤。
- 有关 Dockerfile 的信息，包括该文件的完整 base64 编码版本。
- 描述构建步骤和镜像层之间关系的源映射。

在可能的情况下，您应该优先使用 `mode=max`，因为它包含的详细信息对分析更有用。

> [!WARNING]
>
> 请注意，`mode=max` 会暴露[构建参数](/reference/cli/docker/buildx/build#build-arg)的值。
>
> 如果您滥用构建参数来传递凭据、身份验证令牌或其他密钥，您应该重构构建以使用[密钥挂载](/reference/cli/docker/buildx/build#secret)来传递密钥。密钥挂载不会泄露到构建之外，永远不会包含在来源证明中。

## 版本

`version` 参数允许您指定要使用的 SLSA 来源证明模式版本。支持的值为 `version=v1`（默认）和 `version=v0.2`。

要生成旧版 SLSA v0.2 格式：

```console
$ docker buildx build --tag <namespace>/<image>:<version> \
    --attest type=provenance,mode=max,version=v0.2 .
```

有关 SLSA 来源证明 v1 的更多信息，请参阅 [SLSA 规范](https://slsa.dev/spec/v1.1/provenance)。要查看 SLSA v0.2 和 v1 来源证明之间的差异，请参阅 [SLSA 定义](/build/metadata/attestations/slsa-definitions)。

## 捕获资源使用情况

要在调查构建性能时包含资源使用样本，请在 `mode=max` 时设置 `capture-usage=true`：

```console
$ docker buildx build --tag <namespace>/<image>:<version> \
    --attest type=provenance,mode=max,capture-usage=true --push .
```

BuildKit 记录 CPU、内存、I/O 和支持的网络使用情况的样本。步骤样本需要带有 cgroup v2 的 Linux。压力指标需要启用了 `CONFIG_PSI` 的内核，当内核或 cgroup 控制器不提供时，单个字段可能不存在。

步骤样本显示在构建定义中的 `resourceUsage` 中。对于 SLSA v1，系统样本显示在 `runDetails.metadata.buildkit_metadata.sysUsage` 中。构建历史记录会自动捕获使用情况；该选项控制其是否包含在导出的来源证明中。

## 检查来源证明

要浏览通过 `image` 导出器导出的来源证明，可以使用 [`imagetools inspect`](/reference/cli/docker/buildx/imagetools/inspect)。

使用 `--format` 选项，您可以为输出指定模板。所有与来源证明相关的数据都在 `.Provenance` 属性下可用。例如，要获取 SLSA 格式的来源证明的原始内容：

```console
$ docker buildx imagetools inspect <namespace>/<image>:<version> \
    --format "{{ json .Provenance.SLSA }}"
{
  "buildDefinition": {
    "buildType": "https://github.com/moby/buildkit/blob/master/docs/attestations/slsa-definitions.md",
    ...
  },
  ...
}
```

您还可以使用 Go 模板的全部功能构造更复杂的表达式。例如，对于使用 `mode=max` 生成的 SLSA v1 来源证明，您可以提取用于构建镜像的 Dockerfile 的完整源代码：

```console
$ docker buildx imagetools inspect <namespace>/<image>:<version> \
    --format '{{ range .Provenance.SLSA.runDetails.metadata.buildkit_metadata.source.infos }}{{ if eq .filename "Dockerfile" }}{{ .data }}{{ end }}{{ end }}' | base64 -d
FROM alpine:latest
```

## 来源证明示例

以下示例显示了使用 `mode=max` 和 SLSA v1 为 `FROM alpine:latest` 生成的来源证明的 JSON 表示：

```json
{
  "_type": "https://in-toto.io/Statement/v1",
  "predicateType": "https://slsa.dev/provenance/v1",
  "subject": [
    {
      "name": "pkg:docker/<registry>/<image>@<tag/digest>?platform=<platform>",
      "digest": {
        "sha256": "e8275b2b76280af67e26f068e5d585eb905f8dfd2f1918b3229db98133cb4862"
      }
    }
  ],
  "predicate": {
    "buildDefinition": {
      "buildType": "https://github.com/moby/buildkit/blob/master/docs/attestations/slsa-definitions.md",
      "externalParameters": {
        "configSource": {
          "path": "Dockerfile"
        },
        "request": {
          "frontend": "dockerfile.v0",
          "args": {},
          "locals": [
            {
              "name": "context"
            },
            {
              "name": "dockerfile"
            }
          ]
        }
      },
      "internalParameters": {
        "builderPlatform": "linux/amd64",
        "buildConfig": {
          "llbDefinition": [
            {
              "id": "step0"
            },
            {
              "id": "step1",
              "inputs": [
                "step0:0"
              ]
            }
          ]
        }
      },
      "resolvedDependencies": [
        {
          "uri": "pkg:docker/alpine@latest?platform=linux%2Famd64",
          "digest": {
            "sha256": "8914eb54f968791faf6a8638949e480fef81e697984fba772b3976835194c6d4"
          }
        }
      ]
    },
    "runDetails": {
      "builder": {
        "id": ""
      },
      "metadata": {
        "invocationId": "46ue2x93k3xj5l463dektwldw",
        "startedOn": "2022-12-08T11:50:54.953375437Z",
        "finishedOn": "2022-12-08T11:50:55.447841328Z",
        "buildkit_reproducible": false,
        "buildkit_completeness": {
          "request": true,
          "resolvedDependencies": false
        },
        "buildkit_metadata": {
          "source": {
            "infos": [
              {
                "filename": "Dockerfile",
                "data": "RlJPTSBhbHBpbmU6bGF0ZXN0Cg=="
              }
            ]
          },
          "layers": {
            "step0:0": [
              [
                {
                  "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
                  "digest": "sha256:c158987b05517b6f2c5913f3acef1f2182a32345a304fe357e3ace5fadcad715",
                  "size": 3370706
                }
              ]
            ]
          }
        }
      }
    }
  }
}
```
