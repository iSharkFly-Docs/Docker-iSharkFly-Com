---
title: SLSA 定义
---

# SLSA 定义

BuildKit 支持为其运行的构建[创建 SLSA 来源证明](/build/metadata/attestations/slsa-provenance)。

BuildKit 生成的来源证明格式由 SLSA 来源证明格式定义（同时支持 [v0.2](https://slsa.dev/spec/v0.2/provenance) 和 [v1](https://slsa.dev/spec/v1.1/provenance)）。

本页描述了 BuildKit 如何填充每个字段，以及在使用 `mode=min` 和 `mode=max` 生成证明时是否包含该字段。

## SLSA v1

### `buildDefinition.buildType`

* 参考: https://slsa.dev/spec/v1.1/provenance#buildType
* 在 `mode=min` 和 `mode=max` 中均包含。

`buildDefinition.buildType` 字段设置为 `https://github.com/moby/buildkit/blob/master/docs/attestations/slsa-definitions.md`，可用于确定来源证明内容的结构。

```json
    "buildDefinition": {
      "buildType": "https://github.com/moby/buildkit/blob/master/docs/attestations/slsa-definitions.md",
      ...
    }
```

### `buildDefinition.externalParameters.configSource`

* 参考: https://slsa.dev/spec/v1.1/provenance#externalParameters
* 在 `mode=min` 和 `mode=max` 中均包含。

描述初始化构建的配置。

```json
    "buildDefinition": {
      "externalParameters": {
        "configSource": {
          "uri": "https://github.com/moby/buildkit.git#refs/tags/v0.11.0",
          "digest": {
            "sha1": "4b220de5058abfd01ff619c9d2ff6b09a049bea0"
          },
          "path": "Dockerfile"
        },
        ...
      },
    }
```

对于从远程上下文（如 Git 或 HTTP URL）初始化的构建，此对象在 `uri` 和 `digest` 字段中定义上下文 URL 及其不可变摘要。对于使用本地前端（如 Dockerfile）的构建，`path` 字段定义初始化构建的前端文件的路径（`filename` 前端选项）。

### `buildDefinition.externalParameters.request`

* 参考: https://slsa.dev/spec/v1.1/provenance#externalParameters
* 在 `mode=min` 中部分包含。

描述传递给构建的构建输入。

```json
    "buildDefinition": {
      "externalParameters": {
        "request": {
          "frontend": "gateway.v0",
          "args": {
            "build-arg:BUILDKIT_CONTEXT_KEEP_GIT_DIR": "1",
            "label:FOO": "bar",
            "source": "docker/dockerfile-upstream:master",
            "target": "release"
          },
          "secrets": [
            {
              "id": "GIT_AUTH_HEADER",
              "optional": true
            },
            ...
          ],
          "ssh": [],
          "locals": []
        },
        ...
      },
    }
```

以下字段在 `mode=min` 和 `mode=max` 中均包含：

- `locals` 列出构建中使用的任何本地源，包括构建上下文和前端文件。
- `frontend` 定义用于构建的 BuildKit 前端类型。目前可以是 `dockerfile.v0` 或 `gateway.v0`。
- `args` 定义传递给 BuildKit 前端的构建参数。

  `args` 对象内的键反映了 BuildKit 接收到的选项。例如，`build-arg` 和 `label` 前缀用于构建参数和标签，`target` 键定义构建的目标阶段。`source` 键定义网关前端的源镜像（如果使用）。

以下字段仅在 `mode=max` 中包含：

- `secrets` 定义构建期间使用的密钥。请注意，不包含实际的密钥值。
- `ssh` 定义构建期间使用的 ssh 转发。

### `buildDefinition.internalParameters.buildConfig`

* 参考: https://slsa.dev/spec/v1.1/provenance#internalParameters
* 仅在 `mode=max` 中包含。

定义构建期间执行的构建步骤。

BuildKit 内部使用 LLB 定义来执行构建步骤。构建步骤的 LLB 定义在 `buildDefinition.internalParameters.buildConfig.llbDefinition` 字段中定义。

每个 LLB 步骤都是 [LLB ProtoBuf API](https://github.com/moby/buildkit/blob/v0.10.0/solver/pb/ops.proto) 的 JSON 定义。LLB 图中顶点的依赖关系可以在每个步骤的 `inputs` 字段中找到。

```json
    "buildDefinition": {
      "internalParameters": {
        "buildConfig": {
          "llbDefinition": [
            {
              "id": "step0",
              "op": {
                "Op": {
                  "exec": {
                    "meta": {
                      "args": [
                        "/bin/sh",
                        "-c",
                        "go build ."
                      ],
                      "env": [
                        "PATH=/go/bin:/usr/local/go/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
                        "GOPATH=/go",
                        "GOFLAGS=-mod=vendor",
                      ],
                      "cwd": "/src",
                    },
                    "mounts": [...]
                  }
                },
                "platform": {...},
              },
              "inputs": [
                "step8:0",
                "step2:0",
              ]
            },
            ...
          ]
        },
      }
    }
```

### `buildDefinition.internalParameters.builderPlatform`

* 参考: https://slsa.dev/spec/v1.1/provenance#internalParameters
* 在 `mode=min` 和 `mode=max` 中均包含。

```json
    "buildDefinition": {
      "internalParameters": {
        "builderPlatform": "linux/amd64"
        ...
      },
    }
```

BuildKit 设置构建机器的 `builderPlatform`。这不一定是构建结果的平台，构建结果的平台在 `targetPlatform` 中单独记录。

### `buildDefinition.internalParameters.targetPlatform`

* 参考: https://slsa.dev/spec/v1.1/provenance#internalParameters
* 在 `mode=min` 和 `mode=max` 中均包含。

`targetPlatform` 是与此构建结果关联的平台，例如 `linux/arm64`。即使请求未指定平台，也会设置此值。对于多平台构建，每个结果的来源证明包含其自己的目标平台。对于二进制构件，此值描述声明的结果平台；BuildKit 不会检查输出二进制文件以确定其架构。

### `buildDefinition.resolvedDependencies`

* 参考: https://slsa.dev/spec/v1.1/provenance#resolvedDependencies
* 在 `mode=min` 和 `mode=max` 中均包含。

定义构建中使用的所有外部构件。值取决于构件类型：

- 包含镜像源代码的 Git 仓库的 URL
- 如果从远程 tarball 构建，或使用 Dockerfile 中的 `ADD` 命令包含的 HTTP URL
- 构建期间使用的任何 Docker 镜像

Docker 镜像的 URL 将采用 [Package URL](https://github.com/package-url/purl-spec) 格式。

所有构建材料将包含构件的不可变校验和。从可变标签构建时，可以使用摘要信息确定构件与构建运行时相比是否已更新。

```json
    "buildDefinition": {
      "resolvedDependencies": [
        {
          "uri": "pkg:docker/alpine@3.17?platform=linux%2Famd64",
          "digest": {
            "sha256": "8914eb54f968791faf6a8638949e480fef81e697984fba772b3976835194c6d4"
          }
        },
        {
          "uri": "https://github.com/moby/buildkit.git#refs/tags/v0.11.0",
          "digest": {
            "sha1": "4b220de5058abfd01ff619c9d2ff6b09a049bea0"
          }
        },
        ...
      ],
      ...
    }
```

### `runDetails.builder.id`

* 参考: https://slsa.dev/spec/v1.1/provenance#builder.id
* 在 `mode=min` 和 `mode=max` 中均包含。

此字段设置为构建的 URL（如果可用）。

```json
    "runDetails": {
      "builder": {
        "id": "https://github.com/docker/buildx/actions/runs/3709599520"
        ...
      },
      ...
    }
```

> [!NOTE]
> 此值可以使用 `builder-id` 证明参数设置。

### `runDetails.metadata.invocationID`

* 参考: https://slsa.dev/spec/v1.1/provenance#invocationId
* 在 `mode=min` 和 `mode=max` 中均包含。

构建调用的唯一标识符。使用单个构建请求构建多平台镜像时，镜像的所有平台版本将共享此值。

```json
    "runDetails": {
      "metadata": {
        "invocationID": "rpv7a389uzil5lqmrgwhijwjz",
        ...
      },
      ...
    }
```

### `runDetails.metadata.startedOn`

* 参考: https://slsa.dev/spec/v1.1/provenance#startedOn
* 在 `mode=min` 和 `mode=max` 中均包含。

构建开始时的时间戳。

```json
    "runDetails": {
      "metadata": {
        "startedOn": "2021-11-17T15:00:00Z",
        ...
      },
      ...
    }
```

### `runDetails.metadata.finishedOn`

* 参考: https://slsa.dev/spec/v1.1/provenance#finishedOn
* 在 `mode=min` 和 `mode=max` 中均包含。

构建完成时的时间戳。

```json
    "runDetails": {
      "metadata": {
        "finishedOn": "2021-11-17T15:01:00Z",
        ...
      },
    }
```

### `runDetails.metadata.buildkit_metadata`

* 参考: https://slsa.dev/spec/v1.1/provenance#extension-fields
* 在 `mode=min` 中部分包含。

此扩展字段定义了不属于 SLSA 来源证明规范的 BuildKit 特定的附加元数据。

```json
    "runDetails": {
      "metadata": {
        "buildkit_metadata": {
          "source": {...},
          "layers": {...},
          "vcs": {...},
        },
        ...
      },
    }
```

#### `source`

仅在 `mode=max` 中包含。

定义在 `buildDefinition.internalParameters.buildConfig.llbDefinition` 字段中定义的 LLB 构建步骤到其原始源代码（例如 Dockerfile 命令）的源映射。`source.locations` 字段包含 LLB 步骤中运行的所有 Dockerfile 命令的范围。`source.infos` 数组包含源代码本身。如果 BuildKit 前端在创建 LLB 定义时提供了此映射，则会出现此映射。

#### `layers`

仅在 `mode=max` 中包含。

定义在 `buildDefinition.internalParameters.buildConfig.llbDefinition` 中定义的 LLB 构建步骤挂载到等效层的 OCI 描述符的层映射。如果层数据可用（通常在证明用于镜像时，或构建步骤作为构建的一部分拉取了镜像数据时），则会出现此映射。

#### `vcs`

在 `mode=min` 和 `mode=max` 中均包含。

定义用于构建的版本控制系统的可选元数据。如果构建使用来自 Git 仓库的远程上下文，BuildKit 会自动提取版本控制系统的详细信息并将其显示在 `buildDefinition.externalParameters.configSource` 字段中。但如果构建使用来自本地目录的源，即使该目录包含 Git 仓库，VCS 信息也会丢失。在这种情况下，构建客户端可以发送额外的 `vcs:source` 和 `vcs:revision` 构建选项，BuildKit 会将它们作为额外的元数据添加到来源证明中。请注意，与 `buildDefinition.externalParameters.configSource` 字段相反，BuildKit 不会验证 `vcs` 值，因此它们不能被信任，只能用作元数据提示。

### `runDetails.metadata.buildkit_hermetic`

* 参考: https://slsa.dev/spec/v1.1/provenance#extension-fields
* 在 `mode=min` 和 `mode=max` 中均包含。

如果构建是密封的且未访问网络，则此扩展字段设置为 true。在 Dockerfile 中，如果不使用 `RUN` 命令或使用 `--network=none` 标志禁用网络，则构建是密封的。

```json
    "runDetails": {
      "metadata": {
        "buildkit_hermetic": true,
        ...
      },
    }
```

### `runDetails.metadata.buildkit_completeness`

* 参考: https://slsa.dev/spec/v1.1/provenance#extension-fields
* 在 `mode=min` 和 `mode=max` 中均包含。

此扩展字段定义来源证明信息是否完整。它类似于 SLSA v0.2 中的 `metadata.completeness` 字段。

如果所有构建参数都包含在 `buildDefinition.externalParameters.request` 字段中，则 `buildkit_completeness.request` 为 true。使用 `min` 模式构建时，构建参数不包含在来源证明信息中，请求不完整。对于未使用前端的直接 LLB 构建，请求也不完整。

如果 `buildDefinition.resolvedDependencies` 字段包含构建的所有依赖项，则 `buildkit_completeness.resolvedDependencies` 为 true。从本地目录中的未跟踪源构建时，依赖项不完整，而从远程 Git 仓库构建时，BuildKit 可以跟踪所有依赖项，`buildkit_completeness.resolvedDependencies` 为 true。

```json
    "runDetails": {
      "metadata": {
        "buildkit_completeness": {
          "request": true,
          "resolvedDependencies": true
        },
        ...
      },
    }
```

### `runDetails.metadata.buildkit_reproducible`

* 参考: https://slsa.dev/spec/v1.1/provenance#extension-fields
* 在 `mode=min` 和 `mode=max` 中均包含。

此扩展字段定义构建结果是否应该是逐字节可复现的。它类似于 SLSA v0.2 中的 `metadata.reproducible` 字段。用户可以使用 `reproducible=true` 证明参数设置此值。

```json
    "runDetails": {
      "metadata": {
        "buildkit_reproducible": false,
        ...
      },
    }
```

## SLSA v0.2

### `builder.id`

* 参考: https://slsa.dev/spec/v0.2/provenance#builder.id
* 在 `mode=min` 和 `mode=max` 中均包含。

此字段设置为构建的 URL（如果可用）。

```json
    "builder": {
      "id": "https://github.com/docker/buildx/actions/runs/3709599520"
    },
```

> [!NOTE]
> 此值可以使用 `builder-id` 证明参数设置。

### `buildType`

* 参考: https://slsa.dev/spec/v0.2/provenance#buildType
* 在 `mode=min` 和 `mode=max` 中均包含。

`buildType` 字段设置为 `https://mobyproject.org/buildkit@v1`，可用于确定来源证明内容的结构。

```json
    "buildType": "https://mobyproject.org/buildkit@v1",
```

### `invocation.configSource`

* 参考: https://slsa.dev/spec/v0.2/provenance#invocation.configSource
* 在 `mode=min` 和 `mode=max` 中均包含。

描述初始化构建的配置。

```json
    "invocation": {
      "configSource": {
        "uri": "https://github.com/moby/buildkit.git#refs/tags/v0.11.0",
        "digest": {
          "sha1": "4b220de5058abfd01ff619c9d2ff6b09a049bea0"
        },
        "entryPoint": "Dockerfile"
      },
      ...
    },
```

对于从远程上下文（如 Git 或 HTTP URL）初始化的构建，此对象在 `uri` 和 `digest` 字段中定义上下文 URL 及其不可变摘要。对于使用本地前端（如 Dockerfile）的构建，`entryPoint` 字段定义初始化构建的前端文件的路径（`filename` 前端选项）。

### `invocation.parameters`

* 参考: https://slsa.dev/spec/v0.2/provenance#invocation.parameters
* 在 `mode=min` 中部分包含。

描述传递给构建的构建输入。

```json
    "invocation": {
      "parameters": {
        "frontend": "gateway.v0",
        "args": {
          "build-arg:BUILDKIT_CONTEXT_KEEP_GIT_DIR": "1",
          "label:FOO": "bar",
          "source": "docker/dockerfile-upstream:master",
          "target": "release"
        },
        "secrets": [
          {
            "id": "GIT_AUTH_HEADER",
            "optional": true
          },
          ...
        ],
        "ssh": [],
        "locals": []
      },
      ...
    },
```

以下字段在 `mode=min` 和 `mode=max` 中均包含：

- `locals` 列出构建中使用的任何本地源，包括构建上下文和前端文件。
- `frontend` 定义用于构建的 BuildKit 前端类型。目前可以是 `dockerfile.v0` 或 `gateway.v0`。
- `args` 定义传递给 BuildKit 前端的构建参数。

  `args` 对象内的键反映了 BuildKit 接收到的选项。例如，`build-arg` 和 `label` 前缀用于构建参数和标签，`target` 键定义构建的目标阶段。`source` 键定义网关前端的源镜像（如果使用）。

以下字段仅在 `mode=max` 中包含：

- `secrets` 定义构建期间使用的密钥。请注意，不包含实际的密钥值。
- `ssh` 定义构建期间使用的 ssh 转发。

### `invocation.environment`

* 参考: https://slsa.dev/spec/v0.2/provenance#invocation.environment
* 在 `mode=min` 和 `mode=max` 中均包含。

```json
    "invocation": {
      "environment": {
        "platform": "linux/amd64"
      },
      ...
    },
```

BuildKit 目前设置的唯一值是当前构建机器的 `platform`。请注意，这不一定是构建结果的平台，构建结果的平台可以从 `in-toto` subject 字段确定。

### `materials`

* 参考: https://slsa.dev/spec/v0.2/provenance#materials
* 在 `mode=min` 和 `mode=max` 中均包含。

定义构建中使用的所有外部构件。值取决于构件类型：

- 包含镜像源代码的 Git 仓库的 URL
- 如果从远程 tarball 构建，或使用 Dockerfile 中的 `ADD` 命令包含的 HTTP URL
- 构建期间使用的任何 Docker 镜像

Docker 镜像的 URL 将采用 [Package URL](https://github.com/package-url/purl-spec) 格式。

所有构建材料将包含构件的不可变校验和。从可变标签构建时，可以使用摘要信息确定构件与构建运行时相比是否已更新。

```json
    "materials": [
      {
        "uri": "pkg:docker/alpine@3.17?platform=linux%2Famd64",
        "digest": {
          "sha256": "8914eb54f968791faf6a8638949e480fef81e697984fba772b3976835194c6d4"
        }
      },
      {
        "uri": "https://github.com/moby/buildkit.git#refs/tags/v0.11.0",
        "digest": {
          "sha1": "4b220de5058abfd01ff619c9d2ff6b09a049bea0"
        }
      },
      ...
    ],
```

### `buildConfig`

* 参考: https://slsa.dev/spec/v0.2/provenance#buildConfig
* 仅在 `mode=max` 中包含。

定义构建期间执行的构建步骤。

BuildKit 内部使用 LLB 定义来执行构建步骤。构建步骤的 LLB 定义在 `buildConfig.llbDefinition` 字段中定义。

每个 LLB 步骤都是 [LLB ProtoBuf API](https://github.com/moby/buildkit/blob/v0.10.0/solver/pb/ops.proto) 的 JSON 定义。LLB 图中顶点的依赖关系可以在每个步骤的 `inputs` 字段中找到。

```json
  "buildConfig": {
    "llbDefinition": [
      {
        "id": "step0",
        "op": {
          "Op": {
            "exec": {
              "meta": {
                "args": [
                  "/bin/sh",
                  "-c",
                  "go build ."
                ],
                "env": [
                  "PATH=/go/bin:/usr/local/go/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
                  "GOPATH=/go",
                  "GOFLAGS=-mod=vendor",
                ],
                "cwd": "/src",
              },
              "mounts": [...]
            }
          },
          "platform": {...},
        },
        "inputs": [
          "step8:0",
          "step2:0",
        ]
      },
      ...
    ]
  },
```

### `metadata.buildInvocationId`

* 参考: https://slsa.dev/spec/v0.2/provenance#buildInvocationId
* 在 `mode=min` 和 `mode=max` 中均包含。

构建调用的唯一标识符。使用单个构建请求构建多平台镜像时，镜像的所有平台版本将共享此值。

```json
    "metadata": {
      "buildInvocationID": "rpv7a389uzil5lqmrgwhijwjz",
      ...
    },
```

### `metadata.buildStartedOn`

* 参考: https://slsa.dev/spec/v0.2/provenance#buildStartedOn
* 在 `mode=min` 和 `mode=max` 中均包含。

构建开始时的时间戳。

```json
    "metadata": {
      "buildStartedOn": "2021-11-17T15:00:00Z",
      ...
    },
```

### `metadata.buildFinishedOn`

* 参考: https://slsa.dev/spec/v0.2/provenance#buildFinishedOn
* 在 `mode=min` 和 `mode=max` 中均包含。

构建完成时的时间戳。

```json
    "metadata": {
      "buildFinishedOn": "2021-11-17T15:01:00Z",
      ...
    },
```

### `metadata.completeness`

* 参考: https://slsa.dev/spec/v0.2/provenance#metadata.completeness
* 在 `mode=min` 和 `mode=max` 中均包含。

定义来源证明信息是否完整。

如果所有构建参数都包含在 `parameters` 字段中，则 `completeness.parameters` 为 true。使用 `min` 模式构建时，构建参数不包含在来源证明信息中，参数不完整。对于未使用前端的直接 LLB 构建，参数也不完整。

对于 BuildKit 构建，`completeness.environment` 始终为 true。

如果 `materials` 字段包含构建的所有依赖项，则 `completeness.materials` 为 true。从本地目录中的未跟踪源构建时，材料不完整，而从远程 Git 仓库构建时，BuildKit 可以跟踪所有材料，`completeness.materials` 为 true。

```json
    "metadata": {
      "completeness": {
        "parameters": true,
        "environment": true,
        "materials": true
      },
      ...
    },
```

### `metadata.reproducible`

* 参考: https://slsa.dev/spec/v0.2/provenance#metadata.reproducible
* 在 `mode=min` 和 `mode=max` 中均包含。

定义构建结果是否应该是逐字节可复现的。用户可以使用 `reproducible=true` 证明参数设置此值。

```json
    "metadata": {
      "reproducible": false,
      ...
    },
```

### `metadata.https://mobyproject.org/buildkit@v1#hermetic`

在 `mode=min` 和 `mode=max` 中均包含。

如果构建是密封的且未访问网络，则此扩展字段设置为 true。在 Dockerfile 中，如果不使用 `RUN` 命令或使用 `--network=none` 标志禁用网络，则构建是密封的。

```json
    "metadata": {
      "https://mobyproject.org/buildkit@v1#hermetic": true,
      ...
    },
```

### `metadata.https://mobyproject.org/buildkit@v1#metadata`

在 `mode=min` 中部分包含。

此扩展字段定义了不属于 SLSA 来源证明规范的 BuildKit 特定的附加元数据。

```json
    "metadata": {
      "https://mobyproject.org/buildkit@v1#metadata": {
        "source": {...},
        "layers": {...},
        "vcs": {...},
      },
      ...
    },
```

#### `source`

仅在 `mode=max` 中包含。

定义在 `buildConfig.llbDefinition` 字段中定义的 LLB 构建步骤到其原始源代码（例如 Dockerfile 命令）的源映射。`source.locations` 字段包含 LLB 步骤中运行的所有 Dockerfile 命令的范围。`source.infos` 数组包含源代码本身。如果 BuildKit 前端在创建 LLB 定义时提供了此映射，则会出现此映射。

#### `layers`

仅在 `mode=max` 中包含。

定义在 `buildConfig.llbDefinition` 中定义的 LLB 构建步骤挂载到等效层的 OCI 描述符的层映射。如果层数据可用（通常在证明用于镜像时，或构建步骤作为构建的一部分拉取了镜像数据时），则会出现此映射。

#### `vcs`

在 `mode=min` 和 `mode=max` 中均包含。

定义用于构建的版本控制系统的可选元数据。如果构建使用来自 Git 仓库的远程上下文，BuildKit 会自动提取版本控制系统的详细信息并将其显示在 `invocation.configSource` 字段中。但如果构建使用来自本地目录的源，即使该目录包含 Git 仓库，VCS 信息也会丢失。在这种情况下，构建客户端可以发送额外的 `vcs:source` 和 `vcs:revision` 构建选项，BuildKit 会将它们作为额外的元数据添加到来源证明中。请注意，与 `invocation.configSource` 字段相反，BuildKit 不会验证 `vcs` 值，因此它们不能被信任，只能用作元数据提示。
