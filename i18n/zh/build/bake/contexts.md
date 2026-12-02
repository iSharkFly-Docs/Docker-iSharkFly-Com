---
title: 使用 Bake 的附加上下文
description: |-
  当你想要固定镜像版本或引用其他目标的输出时，附加上下文非常有用
---

# 使用 Bake 的附加上下文

除了定义构建上下文的主要 `context` 键之外，每个目标还可以使用以 `contexts` 键定义的映射来定义附加的命名上下文。这些值映射到[构建命令](/reference/cli/docker/buildx/build#build-context)中的 `--build-context` 标志。

在 Dockerfile 中，这些上下文可以与 `FROM` 指令或 `--from` 标志一起使用。

支持的上下文值包括：

- 本地文件系统目录
- 容器镜像
- Git URL
- HTTP URL
- Bake 文件中另一个目标的名称

## 固定 alpine 镜像

```dockerfile [Dockerfile]
# syntax=docker/dockerfile:1
FROM alpine
RUN echo "Hello world"
```

```hcl [docker-bake.hcl]
target "app" {
  contexts = {
    alpine = "docker-image://alpine:3.13"
  }
}
```

## 使用辅助源目录

```dockerfile [Dockerfile]
FROM golang
COPY --from=src . .
```

```hcl [docker-bake.hcl]
# 运行 `docker buildx bake app` 将导致 `src` 不指向
# 某个先前的构建阶段，而是指向客户端文件系统，不是上下文的一部分。
target "app" {
  contexts = {
    src = "../path/to/source"
  }
}
```

## 使用目标作为构建上下文

要将一个目标的结果用作另一个目标的构建上下文，请使用 `target:` 前缀指定目标名称。

```dockerfile [baseapp.Dockerfile]
FROM scratch
```

```dockerfile [Dockerfile]
# syntax=docker/dockerfile:1
FROM baseapp
RUN echo "Hello world"
```

```hcl [docker-bake.hcl]
target "base" {
  dockerfile = "baseapp.Dockerfile"
}

target "app" {
  contexts = {
    baseapp = "target:base"
  }
}
```

在大多数情况下，你应该只使用具有多个目标的单个多阶段 Dockerfile 来实现类似的行为。只有当你有多个无法合并为一个的 Dockerfile 时，才建议使用这种情况。
