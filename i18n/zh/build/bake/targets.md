---
title: Bake 目标
description: 学习如何在 Bake 中定义和使用目标
---

# Bake 目标

Bake 文件中的目标代表一个构建调用。它包含你通常使用标志传递给 `docker build` 命令的所有信息。

```hcl [docker-bake.hcl]
target "webapp" {
  dockerfile = "webapp.Dockerfile"
  tags = ["docker.io/username/webapp:latest"]
  context = "https://github.com/username/webapp"
}
```

要使用 Bake 构建目标，请将目标名称传递给 `bake` 命令。

```console
$ docker buildx bake webapp
```

你可以通过将多个目标名称传递给 `bake` 命令来一次构建多个目标。

```console
$ docker buildx bake webapp api tests
```

## 默认目标

如果在运行 `docker buildx bake` 时不指定目标，Bake 将构建名为 `default` 的目标。

```hcl [docker-bake.hcl]
target "default" {
  dockerfile = "webapp.Dockerfile"
  tags = ["docker.io/username/webapp:latest"]
  context = "https://github.com/username/webapp"
}
```

要构建此目标，请运行不带任何参数的 `docker buildx bake`：

```console
$ docker buildx bake
```

## 目标属性

你可以为目标设置的属性与 `docker build` 的 CLI 标志非常相似，还有一些特定于 Bake 的附加属性。

`dockerfile` 属性指定目标的 Dockerfile 路径。如果你还设置了 `context`，则 `dockerfile` 路径相对于该上下文解析。

```hcl [docker-bake.hcl]
target "default" {
  context = "app"
  # 解析为 app/src/www/Dockerfile
  dockerfile = "src/www/Dockerfile"
}
```

有关可以为目标设置的所有属性，请参阅 [Bake 参考](/build/bake/reference#target)。

## 分组目标

你可以使用 `group` 块将目标分组在一起。当你想一次构建多个目标时，这很有用。

```hcl [docker-bake.hcl]
group "all" {
  targets = ["webapp", "api", "tests"]
}

target "webapp" {
  dockerfile = "webapp.Dockerfile"
  tags = ["docker.io/username/webapp:latest"]
  context = "https://github.com/username/webapp"
}

target "api" {
  dockerfile = "api.Dockerfile"
  tags = ["docker.io/username/api:latest"]
  context = "https://github.com/username/api"
}

target "tests" {
  dockerfile = "tests.Dockerfile"
  contexts = {
    webapp = "target:webapp"
    api = "target:api"
  }
  output = ["type=local,dest=build/tests"]
  context = "."
}
```

要构建组中的所有目标，请将组的名称传递给 `bake` 命令。

```console
$ docker buildx bake all
```

### 运行测试和 lint 检查

Bake 目标可以在不生成镜像的情况下运行检查。对于具有 `go.mod` 文件、源代码和测试的 Go 项目，定义匹配的 Dockerfile 阶段：

```dockerfile [Dockerfile]
FROM --platform=$BUILDPLATFORM golang:1.26 AS base
WORKDIR /src
COPY . .

FROM base AS test
RUN go test ./...

FROM base AS lint
RUN go vet ./...
```

将每个 Bake 目标映射到其 Dockerfile 阶段并对检查进行分组：

```hcl [docker-bake.hcl]
group "validate" {
  targets = ["test", "lint"]
}

target "test" {
  target = "test"
  output = ["type=cacheonly"]
}

target "lint" {
  target = "lint"
  output = ["type=cacheonly"]
}
```

```console
$ docker buildx bake validate
```

两个检查并发运行。失败的检查会导致命令失败。`cacheonly` 输出保留构建缓存而不导出镜像。

## 导出构建工件

目标可以将文件（例如编译的二进制文件）导出到本地文件系统。对于前面示例中的 Go 项目，将这些阶段附加到 Dockerfile：

```dockerfile [Dockerfile]
FROM base AS build
ARG TARGETOS
ARG TARGETARCH
ARG BUILD_MODE=release
RUN if [ "$BUILD_MODE" = "debug" ]; then \
      CGO_ENABLED=0 GOOS=$TARGETOS GOARCH=$TARGETARCH go build -gcflags="all=-N -l" -o /out/app .; \
    else \
      CGO_ENABLED=0 GOOS=$TARGETOS GOARCH=$TARGETARCH go build -o /out/app .; \
    fi

FROM scratch AS export
COPY --from=build /out/ /
```

`scratch` 阶段仅包含要导出的文件。添加这些 Bake 目标以在本地保存二进制文件或为多个平台构建它：

```hcl [docker-bake.hcl]
target "bin" {
  target = "export"
  platforms = ["local"]
  output = ["type=local,dest=build/bin"]
}

target "bin-cross" {
  inherits = ["bin"]
  platforms = ["linux/amd64", "linux/arm64"]
}
```

```console
$ docker buildx bake bin
$ docker buildx bake bin-cross
```

`bin` 目标为客户端的平台构建并写入 `build/bin/app`。`bin-cross` 目标写入单独的 `build/bin/linux_amd64/app` 和 `build/bin/linux_arm64/app` 文件。有关重用和输出选项，请参阅[继承](/build/bake/inheritance)和[本地和 tar 导出器](/build/exporters/local-tar)。

基础阶段使用 `BUILDPLATFORM` 在构建器的原生平台上运行 Go 编译器。`TARGETOS` 和 `TARGETARCH` 选择输出平台，因此此示例在没有仿真的情况下进行交叉编译。对于其他工具链，请参阅[多平台构建策略](/build/building/multi-platform#strategies)。

## 目标和组的模式匹配

Bake 在指定目标或分组目标时支持 shell 风格的通配符模式。这使得构建多个目标更容易，而无需明确列出每个目标。

支持的模式：

- `*` 匹配任何字符序列
- `?` 匹配任何单个字符
- `[abc]` 匹配括号中的任何字符

> [!NOTE]
>
> 始终将通配符模式用引号括起来。如果没有引号，你的 shell 将展开通配符以匹配当前目录中的文件，从而导致错误。

示例：

```console
# 匹配所有以 'foo-' 开头的目标
$ docker buildx bake "foo-*"

# 匹配所有目标
$ docker buildx bake "*"

# 匹配：foo-baz, foo-caz, foo-daz 等
$ docker buildx bake "foo-?az"

# 匹配：foo-bar, boo-bar
$ docker buildx bake "[fb]oo-bar"

# 匹配：mtx-a-b-d, mtx-a-b-e, mtx-a-b-f
$ docker buildx bake "mtx-a-b-*"
```

你还可以组合多个模式：

```console
$ docker buildx bake "foo*" "tests"
```

## 其他资源

请参考以下页面以了解有关 Bake 功能的更多信息：

- 了解如何在 Bake 中使用[变量](/build/bake/variables)使你的构建配置更加灵活。
- 了解如何使用矩阵构建具有不同配置的多个镜像，请参阅[矩阵](/build/bake/matrices)。
- 前往 [Bake 文件参考](/build/bake/reference)以了解可以在 Bake 文件中设置的所有属性及其语法。
