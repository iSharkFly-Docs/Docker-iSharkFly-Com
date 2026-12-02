---
title: 多阶段构建
description: |-
  了解多阶段构建以及如何使用它们来改进构建并获得更小的镜像
---

# 多阶段构建

多阶段构建对任何曾经努力优化 Dockerfile 同时保持其易于阅读和维护的人都很有用。

## 使用多阶段构建

使用多阶段构建，您可以在 Dockerfile 中使用多个 `FROM` 语句。每个 `FROM` 指令可以使用不同的基础镜像，并且每个都开始构建的新阶段。您可以有选择地将工件从一个阶段复制到另一个阶段，将您不想在最终镜像中包含的所有内容留在后面。

以下 Dockerfile 有两个独立的阶段：一个用于构建二进制文件，另一个将二进制文件从第一阶段复制到下一阶段。

```dockerfile
# syntax=docker/dockerfile:1
FROM golang:1.26
WORKDIR /src
COPY <<EOF ./main.go
package main

import "fmt"

func main() {
  fmt.Println("hello, world")
}
EOF
RUN go build -o /bin/hello ./main.go

FROM scratch
COPY --from=0 /bin/hello /bin/hello
CMD ["/bin/hello"]
```

您只需要单个 Dockerfile。不需要单独的构建脚本。只需运行 `docker build`。

```console
$ docker build -t hello .
```

最终结果是一个微小的生产镜像，其中只有二进制文件。构建应用程序所需的构建工具都不包含在最终镜像中。

它是如何工作的？第二个 `FROM` 指令以 `scratch` 镜像作为基础开始一个新的构建阶段。`COPY --from=0` 行将构建的工件从前一阶段复制到这个新阶段。Go SDK 和任何中间工件都被留下，不会保存在最终镜像中。

## 命名构建阶段

默认情况下，阶段没有命名，您通过它们的整数编号引用它们，从第一个 `FROM` 指令的 0 开始。但是，您可以通过向 `FROM` 指令添加 `AS <NAME>` 来命名阶段。此示例通过命名阶段并在 `COPY` 指令中使用名称来改进前一个示例。这意味着即使稍后重新排列 Dockerfile 中的指令，`COPY` 也不会中断。

```dockerfile
# syntax=docker/dockerfile:1
FROM golang:1.26 AS build
WORKDIR /src
COPY <<EOF /src/main.go
package main

import "fmt"

func main() {
  fmt.Println("hello, world")
}
EOF
RUN go build -o /bin/hello ./main.go

FROM scratch
COPY --from=build /bin/hello /bin/hello
CMD ["/bin/hello"]
```

## 在特定构建阶段停止

在构建镜像时，您不一定需要构建整个 Dockerfile，包括每个阶段。您可以指定目标构建阶段。以下命令假设您使用前一个 `Dockerfile`，但在名为 `build` 的阶段停止：

```console
$ docker build --target build -t hello .
```

这可能有用的几种场景是：

- 调试特定的构建阶段
- 使用启用了所有调试符号或工具的 `debug` 阶段，以及精简的 `production` 阶段
- 使用 `testing` 阶段，其中您的应用程序填充了测试数据，但使用不同的阶段构建生产版本，该阶段使用真实数据

### 在共享基础中使用目标阶段

内置的 `TARGETSTAGE` 参数包含请求的目标阶段的名称。在阶段中声明 `ARG TARGETSTAGE` 以在 `RUN` 指令中使用它：

```dockerfile
# syntax=docker/dockerfile:1
FROM alpine AS base
ARG TARGETSTAGE
RUN echo "Building target: $TARGETSTAGE"

FROM base AS development

FROM base AS production
```

使用 `--target development` 构建时，当基础阶段运行时打印 `Building target: development`。该值标识最终目标，即使在共享基础阶段内也是如此。如果没有 `--target`，它使用最后一个阶段的名称，或者如果该阶段未命名，则使用 `default`。

## 使用外部镜像作为阶段

使用多阶段构建时，您不限于从 Dockerfile 中之前创建的阶段复制。您可以使用 `COPY --from` 指令从单独的镜像复制，使用本地镜像名称、在本地或 Docker 注册中心上可用的标签或标签 ID。Docker 客户端在必要时拉取镜像并从那里复制工件。语法是：

```dockerfile
COPY --from=nginx:latest /etc/nginx/nginx.conf /nginx.conf
```

## 使用前一阶段作为新阶段

在使用 `FROM` 指令时，您可以通过引用前一阶段来从它停止的地方继续。例如：

```dockerfile
# syntax=docker/dockerfile:1

FROM alpine:latest AS builder
RUN apk --no-cache add build-base

FROM builder AS build1
COPY source1.cpp source.cpp
RUN g++ -o /binary source.cpp

FROM builder AS build2
COPY source2.cpp source.cpp
RUN g++ -o /binary source.cpp
```

## 传统构建器和 BuildKit 之间的差异

传统的 Docker Engine 构建器会处理 Dockerfile 中所有阶段，直到选定的 `--target`。即使选定的目标不依赖于该阶段，它也会构建该阶段。

[BuildKit](/build/buildkit/) 仅构建目标阶段所依赖的阶段。

例如，给定以下 Dockerfile：

```dockerfile
# syntax=docker/dockerfile:1
FROM ubuntu AS base
RUN echo "base"

FROM base AS stage1
RUN echo "stage1"

FROM base AS stage2
RUN echo "stage2"
```

在[启用 BuildKit](/build/buildkit/#getting-started) 的情况下，在此 Dockerfile 中构建 `stage2` 目标意味着只处理 `base` 和 `stage2`。`stage1` 没有依赖关系，因此被跳过。

```console
$ DOCKER_BUILDKIT=1 docker build --no-cache -f Dockerfile --target stage2 .
[+] Building 0.4s (7/7) FINISHED                                                                    
 => [internal] load build definition from Dockerfile                                            0.0s
 => => transferring dockerfile: 36B                                                             0.0s
 => [internal] load .dockerignore                                                               0.0s
 => => transferring context: 2B                                                                 0.0s
 => [internal] load metadata for docker.io/library/ubuntu:latest                                0.0s
 => CACHED [base 1/2] FROM docker.io/library/ubuntu                                             0.0s
 => [base 2/2] RUN echo "base"                                                                  0.1s
 => [stage2 1/1] RUN echo "stage2"                                                              0.2s
 => exporting to image                                                                          0.0s
 => => exporting layers                                                                         0.0s
 => => writing image sha256:f55003b607cef37614f607f0728e6fd4d113a4bf7ef12210da338c716f2cfd15    0.0s
```

另一方面，在没有 BuildKit 的情况下构建相同的目标会导致处理所有阶段：

```console
$ DOCKER_BUILDKIT=0 docker build --no-cache -f Dockerfile --target stage2 .
Sending build context to Docker daemon  219.1kB
Step 1/6 : FROM ubuntu AS base
 ---> a7870fd478f4
Step 2/6 : RUN echo "base"
 ---> Running in e850d0e42eca
base
Removing intermediate container e850d0e42eca
 ---> d9f69f23cac8
Step 3/6 : FROM base AS stage1
 ---> d9f69f23cac8
Step 4/6 : RUN echo "stage1"
 ---> Running in 758ba6c1a9a3
stage1
Removing intermediate container 758ba6c1a9a3
 ---> 396baa55b8c3
Step 5/6 : FROM base AS stage2
 ---> d9f69f23cac8
Step 6/6 : RUN echo "stage2"
 ---> Running in bbc025b93175
stage2
Removing intermediate container bbc025b93175
 ---> 09fc3770a9c4
Successfully built 09fc3770a9c4
```

传统构建器会处理 `stage1`，即使 `stage2` 不依赖于它。
