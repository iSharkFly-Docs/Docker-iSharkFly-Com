---
title: 本地和 tar 导出器
description: 本地和 tar 导出器将构建结果保存到本地文件系统
---

# 本地和 tar 导出器

`local` 和 `tar` 导出器将构建结果的根文件系统输出到本地目录。它们对于生成非容器镜像的工件很有用。

- `local` 导出文件和目录。
- `tar` 导出相同内容,但将导出内容打包成 tarball。

## 概要

使用 `local` 导出器构建容器镜像:

```console
$ docker buildx build --output type=local[,parameters] .
$ docker buildx build --output type=tar[,parameters] .
```

下表描述了可用的参数:

| 参数 | 类型 | 默认值 | 描述 |
| ---------------- | --------------- | ------- | --------------------------------------------------------------------------------------------------------------- |
| `dest`           | String          |         | 复制文件的路径 |
| `platform-split` | Boolean         | `true`  | 仅限 `local` 导出器。将多平台输出拆分到平台子目录中。 |
| `mode`           | `copy`,`delete` | `copy`  | 仅限 `local` 导出器。参见 [替换本地输出目录的内容](#replace-the-contents-of-a-local-output-directory)。 |

## 替换本地输出目录的内容

`local` 导出器支持 `mode=copy`(默认)和 `mode=delete`。复制模式保留不在构建结果中的目标文件。删除模式删除这些文件和目录,因此目标与导出的结果匹配。`mode` 选项不适用于 `tar` 导出器。

```console
$ docker buildx build --output type=local,dest=./output,mode=delete .
```

> [!WARNING]
> 删除模式会删除目标目录下的现有文件。使用专用的输出目录,并在构建前检查目标。

当目标解析为工作目录的子目录时,Buildx 允许删除模式而无需额外权限。对于工作目录本身或其外部的路径,请使用 `--allow=buildx.local.delete` 明确允许删除。此权限由 Buildx 检查,因此不需要 BuildKit 守护进程授权。

对于 `platform-split=true` 的多平台构建,删除适用于组合输出,包括所有平台子目录。

## 使用 local 导出器的多平台构建

`platform-split` 参数控制如何组织多平台构建输出。

考虑这个创建特定于平台的文件的 Dockerfile:

```dockerfile
FROM busybox AS build
ARG TARGETOS
ARG TARGETARCH
RUN mkdir /out && echo foo > /out/hello-$TARGETOS-$TARGETARCH

FROM scratch
COPY --from=build /out /
```

### 按平台拆分(默认)

默认情况下,local 导出器为每个平台创建一个单独的子目录:

```console
$ docker buildx build \
  --platform linux/amd64,linux/arm64 \
  --output type=local,dest=./output \
  .
```

这会产生以下目录结构:

```text
output/
├── linux_amd64/
│   └── hello-linux-amd64
└── linux_arm64/
    └── hello-linux-arm64
```

### 合并所有平台

要将所有平台的文件合并到同一目录中,请设置 `platform-split=false`:

```console
$ docker buildx build \
  --platform linux/amd64,linux/arm64 \
  --output type=local,dest=./output,platform-split=false \
  .
```

这会产生一个扁平的目录结构:

```text
output/
├── hello-linux-amd64
└── hello-linux-arm64
```

所有平台的文件合并到单个目录中。如果多个平台生成具有相同名称的文件,导出将失败并显示错误。

### 单平台构建

单平台构建直接导出到目标目录,而不创建平台子目录:

```console
$ docker buildx build \
  --platform linux/amd64 \
  --output type=local,dest=./output \
  .
```

这会产生:

```text
output/
└── hello-linux-amd64
```

要在单平台构建中也包含平台子目录,请明确设置 `platform-split=true`:

```console
$ docker buildx build \
  --platform linux/amd64 \
  --output type=local,dest=./output,platform-split=true \
  .
```

这会产生:

```text
output/
└── linux_amd64/
    └── hello-linux-amd64
```

## 进一步阅读

有关 `local` 或 `tar` 导出器的更多信息,请参阅 [BuildKit README](https://github.com/moby/buildkit/blob/master/README.md#local-directory)。
