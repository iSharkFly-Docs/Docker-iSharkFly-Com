---
title: 可重现构建
description: 固定构建输入和时间戳以使 Docker 构建可重现
---

# 可重现构建

重现镜像需要一致的输入和构建输出。[将基础镜像固定到摘要](/build/building/best-practices#pin-base-image-versions)，使用固定的依赖版本，并确保构建命令产生确定性输出。BuildKit 还可以固定远程下载并规范化时间戳。

## 将 HTTP 下载固定到注册中心 blob

源策略可以用存储在容器注册中心中的单个 blob 替换 HTTP 下载。使用带有 blob 摘要的 `docker-image+blob://` 标识符。BuildKit 将该 blob 下载为文件，而不将其提取为镜像层。

例如，将存档上传到注册中心后，使用此规则保留现有 Dockerfile 的 HTTP `ADD` 指令，同时获取存档副本。将策略保存为 `policy.json`：

```json
{
  "rules": [
    {
      "action": "CONVERT",
      "selector": {
        "identifier": "https://example.com/source.tar.gz"
      },
      "updates": {
        "identifier": "docker-image+blob://registry.example.com/archive/source@sha256:<BLOB_DIGEST>",
        "attrs": {
          "http.filename": "source.tar.gz"
        }
      }
    }
  ]
}
```

用上传文件的 blob 摘要替换 `<BLOB_DIGEST>`，而不是镜像清单摘要。blob 必须已存在于注册中心仓库中。

将策略应用于您的构建：

```console
$ EXPERIMENTAL_BUILDKIT_SOURCE_POLICY=./policy.json docker buildx build .
```

## 设置构建时间戳

`SOURCE_DATE_EPOCH` 构建参数设置镜像元数据中的时间戳以及使用 `local` 和 `tar` 导出器导出的文件中的时间戳。传递以秒为单位的 Unix 时间戳：

```console
$ docker buildx build --build-arg SOURCE_DATE_EPOCH=1704067200 .
```

要同时规范化镜像层内的文件时间戳，请设置 [`rewrite-timestamp` 导出器选项](/build/exporters/image-registry)：

```console
$ docker buildx build --build-arg SOURCE_DATE_EPOCH=1704067200 \
    --output type=image,name=<registry>/<image>,push=true,rewrite-timestamp=true .
```

### 在 Dockerfile 中定义默认值

您可以将 `SOURCE_DATE_EPOCH` 定义为全局参数，在第一个 `FROM` 指令之前：

```dockerfile
# syntax=docker/dockerfile:1
ARG SOURCE_DATE_EPOCH=1704067200
FROM alpine
```

显式提供的调用者值优先于 Dockerfile 默认值。

### 从构建上下文派生时间戳

设置 `SOURCE_DATE_EPOCH=context` 以从主构建上下文派生时间戳：

- Git 上下文使用提交时间戳。
- HTTP 上下文使用 `Last-Modified` 标头。对于没有该标头的存档，BuildKit 使用最新存档条目的修改时间。
- 本地上下文使 `SOURCE_DATE_EPOCH` 保持未设置状态，包括作为本地目录传递的已检出 Git 仓库。

传递 `--build-arg SOURCE_DATE_EPOCH=context` 或在第一个 `FROM` 指令之前定义 `ARG SOURCE_DATE_EPOCH=context`。对于本地上下文，请传递数字时间戳。

有关 CI 示例，请参阅[使用 GitHub Actions 的可重现构建](/build/ci/github-actions/reproducible-builds)。
