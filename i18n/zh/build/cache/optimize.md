---
title: 优化构建中的缓存使用
description: 概述如何优化 Docker 构建中的缓存利用率。
---

# 优化构建中的缓存使用

在使用 Docker 构建时,如果指令及其依赖的文件自上次构建以来没有更改,则会从构建缓存中重用该层。从缓存中重用层可以加快构建过程,因为 Docker 不必再次重建该层。

以下是一些可用于优化构建缓存和加快构建过程的技术:

- [排序您的层](#order-your-layers):将 Dockerfile 中的命令按照逻辑顺序排列可以帮助您避免不必要的缓存失效。
- [保持上下文小](#keep-the-context-small):上下文是发送到构建器以处理构建指令的文件和目录集。保持上下文尽可能小可以减少需要发送到构建器的数据量,并减少缓存失效的可能性。
- [使用绑定挂载](#use-bind-mounts):绑定挂载允许您将主机机器上的文件或目录挂载到构建容器中。使用绑定挂载可以帮助您避免镜像中的不必要层,这可能会减慢构建过程。
- [使用缓存挂载](#use-cache-mounts):缓存挂载允许您指定在构建期间使用的持久包缓存。持久缓存有助于加快构建步骤,特别是涉及使用包管理器安装包的步骤。为包提供持久缓存意味着即使您重建一个层,也只会下载新的或更改的包。
- [使用外部缓存](#use-an-external-cache):外部缓存允许您在远程位置存储构建缓存。外部缓存镜像可以在多个构建之间共享,并跨不同环境使用。

## 排序您的层

将 Dockerfile 中的命令按照逻辑顺序排列是一个很好的起点。因为更改会导致后续步骤的重建,所以尝试让昂贵的步骤出现在 Dockerfile 的开头附近。经常更改的步骤应该出现在 Dockerfile 的末尾附近,以避免触发未更改层的重建。

考虑以下示例。一个从当前目录中的源文件运行 JavaScript 构建的 Dockerfile 片段:

```dockerfile
# syntax=docker/dockerfile:1
FROM node
WORKDIR /app
COPY . .          # 复制当前目录中的所有文件
RUN npm install   # 安装依赖项
RUN npm build     # 运行构建
```

这个 Dockerfile 效率相当低。更新任何文件都会导致每次构建 Docker 镜像时重新安装所有依赖项,即使依赖项自上次以来没有更改。

相反,可以将 `COPY` 命令分成两部分。首先,复制包管理文件(在本例中为 `package.json` 和 `yarn.lock`)。然后,安装依赖项。最后,复制项目源代码,这些代码经常更改。

```dockerfile
# syntax=docker/dockerfile:1
FROM node
WORKDIR /app
COPY package.json yarn.lock .    # 复制包管理文件
RUN npm install                  # 安装依赖项
COPY . .                         # 复制项目文件
RUN npm build                    # 运行构建
```

通过在 Dockerfile 的早期层中安装依赖项,当项目文件发生更改时,无需重建这些层。

## 保持上下文小

确保上下文不包含不必要文件的最简单方法是在构建上下文的根目录中创建 `.dockerignore` 文件。`.dockerignore` 文件的工作方式类似于 `.gitignore` 文件,允许您从构建上下文中排除文件和目录。

以下是一个 `.dockerignore` 文件示例,它排除了 `node_modules` 目录以及所有以 `tmp` 开头的文件和目录:

```plaintext [.dockerignore]
node_modules
tmp*
```

`.dockerignore` 文件中指定的忽略规则适用于整个构建上下文,包括子目录。这意味着它是一种相当粗粒度的机制,但这是排除您知道在构建上下文中不需要的文件和目录(如临时文件、日志文件和构建工件)的好方法。

## 使用绑定挂载

您可能熟悉在使用 `docker run` 或 Docker Compose 运行容器时使用的绑定挂载。绑定挂载允许您将主机机器上的文件或目录挂载到容器中。

```bash
# 使用 -v 标志的绑定挂载
docker run -v $(pwd):/path/in/container image-name
# 使用 --mount 标志的绑定挂载
docker run --mount=type=bind,src=.,dst=/path/in/container image-name
```

要在构建中使用绑定挂载,可以在 Dockerfile 中的 `RUN` 指令中使用 `--mount` 标志:

```dockerfile
FROM golang:latest
WORKDIR /build
RUN --mount=type=bind,target=. go build -o /app/hello
```

在此示例中,当前目录在执行 `go build` 命令之前被挂载到构建容器的 `/build` 中。构建输出写入 `/app/hello`,这在挂载点之外。这种区别很重要:构建输出必须写入绑定挂载目标之外,因为默认情况下挂载是只读的。源代码在该 `RUN` 指令的持续时间内在构建容器中可用。当指令执行完毕时,挂载的文件不会保留在最终镜像或构建缓存中。只有 `go build` 命令的输出保留。

Dockerfile 中的 `COPY` 和 `ADD` 指令允许您将文件从构建上下文复制到构建容器中。使用绑定挂载对于构建缓存优化是有益的,因为您不会向缓存添加不必要的层。如果您的构建上下文较大,并且仅用于生成工件,那么最好使用绑定挂载将生成工件所需的源代码临时挂载到构建中。如果您使用 `COPY` 将文件添加到构建容器中,BuildKit 将在缓存中包含所有这些文件,即使这些文件不在最终镜像中使用。

在构建中使用绑定挂载时需要注意以下几点:

- 默认情况下,绑定挂载是只读的。如果您需要写入挂载的目录,则需要指定 `rw` 选项。但是,即使使用 `rw` 选项,更改也不会保留在最终镜像或构建缓存中。文件写入在 `RUN` 指令的持续时间内保持,并在指令完成后被丢弃。
- 挂载的文件不会保留在最终镜像中。只有 `RUN` 指令的输出保留在最终镜像中。如果您需要在最终镜像中包含构建上下文中的文件,则需要使用 `COPY` 或 `ADD` 指令。
- 如果目标目录不为空,则目标目录的内容会被挂载的文件隐藏。原始内容在 `RUN` 指令完成后恢复。

  <details class="details custom-block">
  <summary>示例</summary>

  例如,给定一个仅包含 `Dockerfile` 的构建上下文:

  ```plaintext
  .
  └── Dockerfile
  ```

  以及一个将当前目录挂载到构建容器中的 Dockerfile:

  ```dockerfile
  FROM alpine:latest
  WORKDIR /work
  RUN touch foo.txt
  RUN --mount=type=bind,target=. ls
  RUN ls
  ```

  带有绑定挂载的第一个 `ls` 命令显示挂载目录的内容。第二个 `ls` 列出原始构建上下文的内容。

  ```plaintext [构建日志]
  #8 [stage-0 3/5] RUN touch foo.txt
  #8 DONE 0.1s

  #9 [stage-0 4/5] RUN --mount=target=. ls -1
  #9 0.040 Dockerfile
  #9 DONE 0.0s

  #10 [stage-0 5/5] RUN ls -1
  #10 0.046 foo.txt
  #10 DONE 0.1s
  ```

  </details>

## 使用缓存挂载

Docker 中的常规缓存层对应于指令及其依赖文件的精确匹配。如果指令及其依赖的文件自层构建以来发生了更改,则该层失效,构建过程必须重建该层。

缓存挂载是一种在构建期间指定持久缓存位置的方法。缓存在构建之间是累积的,因此您可以多次读取和写入缓存。这种持久缓存意味着即使您需要重建一个层,也只会下载新的或更改的包。任何未更改的包都会从缓存挂载中重用。

要在构建中使用缓存挂载,可以在 Dockerfile 中的 `RUN` 指令中使用 `--mount` 标志:

```dockerfile
FROM node:latest
WORKDIR /app
RUN --mount=type=cache,target=/root/.npm npm install
```

在此示例中,`npm install` 命令为 `/root/.npm` 目录(npm 缓存的默认位置)使用缓存挂载。缓存挂载在构建之间持久化,因此即使您最终重建该层,也只会下载新的或更改的包。对缓存的任何更改都会在构建之间持久化,并且缓存在多个构建之间共享。

如何指定缓存挂载取决于您使用的构建工具。如果您不确定如何指定缓存挂载,请参阅您使用的构建工具的文档。以下是一些示例:

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'Apt',value:'Apt'},{label:'Python',value:'Python'},{label:'Ruby',value:'Ruby'},{label:'Rust',value:'Rust'},{label:'.NET',value:'.NET'},{label:'PHP',value:'PHP'}]">

<TabItem value="Go">

```dockerfile
RUN --mount=type=cache,target=/go/pkg/mod \
    --mount=type=cache,target=/root/.cache/go-build \
    go build -o /app/hello
```

</TabItem>

<TabItem value="Apt">

```dockerfile
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
  --mount=type=cache,target=/var/lib/apt,sharing=locked \
  apt update && apt-get --no-install-recommends install -y gcc
```

</TabItem>

<TabItem value="Python">

```dockerfile
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install -r requirements.txt
```

</TabItem>

<TabItem value="Ruby">

```dockerfile
RUN --mount=type=cache,target=/root/.gem \
    bundle install
```

</TabItem>

<TabItem value="Rust">

```dockerfile
RUN --mount=type=cache,target=/app/target/ \
    --mount=type=cache,target=/var/cache/cargo \
    CARGO_HOME=/var/cache/cargo cargo build
```

缓存挂载使用单个 `CARGO_HOME`,因此并发构建通过 Cargo 的缓存锁协调访问。设置 `CARGO_HOME` 还会更改 Cargo 查找全局配置和凭据的位置。项目级别的 `.cargo/config.toml` 文件不受影响。

</TabItem>

<TabItem value=".NET">

```dockerfile
RUN --mount=type=cache,target=/root/.nuget/packages \
    dotnet restore
```

</TabItem>

<TabItem value="PHP">

  

```dockerfile
RUN --mount=type=cache,target=/tmp/cache \
    composer install
```

</TabItem>

</Tabs>

重要的是阅读您使用的构建工具的文档,以确保您使用正确的缓存挂载选项。包管理器对如何使用缓存有不同的要求,使用错误的选项可能导致意外行为。例如,Apt 需要对其数据进行独占访问,因此缓存使用 `sharing=locked` 选项来确保使用相同缓存挂载的并行构建相互等待,而不是同时访问相同的缓存文件。

## 使用外部缓存

构建的默认缓存存储是您正在使用的构建器(BuildKit 实例)内部的。每个构建器使用自己的缓存存储。当您在不同的构建器之间切换时,缓存不会在它们之间共享。使用外部缓存允许您定义用于推送和拉取缓存数据的远程位置。

外部缓存对于 CI/CD 管道特别有用,因为构建器通常是临时的,而构建时间非常宝贵。在构建之间重用缓存可以大大加快构建过程并降低成本。您甚至可以在本地开发环境中使用相同的缓存。

要使用外部缓存,请使用 `docker buildx build` 命令指定 `--cache-to` 和 `--cache-from` 选项。

- `--cache-to` 将构建缓存导出到指定位置。
- `--cache-from` 指定构建使用的远程缓存。

以下示例显示了如何使用 `docker/build-push-action` 设置 GitHub Actions 工作流,并将构建缓存层推送到 OCI 镜像仓库镜像:

```yaml [.github/workflows/ci.yml]
name: ci

on:
  push:

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - name: Login to Docker Hub
        uses: docker/login-action@v4
        with:
          username: ${{ vars.DOCKERHUB_USERNAME }}
          password: ${{ secrets.DOCKERHUB_TOKEN }}

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v4

      - name: Build and push
        uses: docker/build-push-action@v7
        with:
          push: true
          tags: user/app:latest
          cache-from: type=registry,ref=user/app:buildcache
          cache-to: type=registry,ref=user/app:buildcache,mode=max
```

此设置告诉 BuildKit 在 `user/app:buildcache` 镜像中查找缓存。当构建完成时,新的构建缓存被推送到同一镜像,覆盖旧缓存。

此缓存也可以在本地使用。要在本地构建中拉取缓存,可以在 `docker buildx build` 命令中使用 `--cache-from` 选项:

```console
$ docker buildx build --cache-from type=registry,ref=user/app:buildcache .
```

## 总结

优化构建中的缓存使用可以显著加快构建过程。保持构建上下文小、使用绑定挂载、缓存挂载和外部缓存都是您可以用来充分利用构建缓存并加快构建过程的技术。

有关本指南中讨论的概念的更多信息,请参阅:

- [.dockerignore 文件](/build/concepts/context#dockerignore-files)
- [缓存失效](/build/cache/invalidation)
- [缓存挂载](/reference/dockerfile#run---mounttypecache)
- [缓存后端类型](/build/cache/backends/)
- [构建最佳实践](/build/building/best-practices)
