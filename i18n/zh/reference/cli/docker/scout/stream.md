---
title: docker scout stream
description: 管理流（实验性）
---

# docker scout stream

**描述：** 管理流（实验性）

**用法：** `docker scout stream [STREAM] [IMAGE]`

> [!WARNING]
> **已弃用**
>
> 此命令已弃用。它可能会在未来的 Docker 版本中删除。

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在未来版本中完全删除。

## 描述

`docker scout stream` 命令列出部署流并将镜像记录到其中。

记录后，可以通过名称引用流，例如在 `docker scout compare` 命令中使用 `--to-stream`。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--org` |  | Docker 组织的命名空间 |
| `-o`, `--output` |  | 将报告写入文件 |
| `--platform` |  | 要记录的镜像平台 |

## 示例

### 列出现有流

```console
$ %[1]s %[2]s
prod-cluster-123
stage-cluster-234
```

### 列出流的镜像

```console
$ %[1]s %[2]s prod-cluster-123
namespace/repo:tag@sha256:9a4df4fadc9bbd44c345e473e0688c2066a6583d4741679494ba9228cfd93e1b
namespace/other-repo:tag@sha256:0001d6ce124855b0a158569c584162097fe0ca8d72519067c2c8e3ce407c580f
```

### 将镜像记录到流，针对特定平台

```console
$ %[1]s %[2]s stage-cluster-234 namespace/repo:stage-latest --platform linux/amd64
✓ Pulled
✓ Successfully recorded namespace/repo:stage-latest in stream stage-cluster-234
```
