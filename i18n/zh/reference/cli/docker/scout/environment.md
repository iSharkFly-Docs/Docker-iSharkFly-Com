---
title: docker scout environment
description: 管理环境（实验性）
---

# docker scout environment

**描述：** 管理环境（实验性）

**用法：** `docker scout environment [ENVIRONMENT] [IMAGE]`

**别名：** `docker scout env`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能用于测试和反馈，其功能或设计可能在版本之间发生变化而不发出警告，或在未来版本中完全删除。

## 描述

`docker scout environment` 命令列出环境。
如果传递镜像引用，则将镜像记录到指定的环境中。

记录后，可以通过名称引用环境。例如，
您可以使用 `docker scout compare` 命令引用 `production` 环境，如下所示：

```console
$ docker scout compare --to-env production
```

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--org` |  | Docker 组织的命名空间 |
| `-o`, `--output` |  | 将报告写入文件 |
| `--platform` |  | 要记录的镜像平台 |

## 示例

### 列出现有环境

```console
$ docker scout environment
prod
staging
```

### 列出环境的镜像

```console
$ docker scout environment staging
namespace/repo:tag@sha256:9a4df4fadc9bbd44c345e473e0688c2066a6583d4741679494ba9228cfd93e1b
namespace/other-repo:tag@sha256:0001d6ce124855b0a158569c584162097fe0ca8d72519067c2c8e3ce407c580f
```

### 将镜像记录到环境，针对特定平台

```console
$ docker scout environment staging namespace/repo:stage-latest --platform linux/amd64
✓ Pulled
✓ Successfully recorded namespace/repo:stage-latest in environment staging
```
