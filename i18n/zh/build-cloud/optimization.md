---
title: 针对云中构建进行优化
description: 远程构建与本地构建不同。以下是如何针对远程构建器进行优化的方法。
---

# 针对云中构建进行优化

Docker Build Cloud 在远程运行您的构建，而不是在您调用构建的机器上运行。这意味着客户端和构建器之间的文件传输是通过网络进行的。

通过网络传输文件的延迟更高，带宽低于本地传输。Docker Build Cloud 具有几个功能来缓解这种情况：

- 它为构建缓存使用附加存储卷，这使得读取和写入缓存非常快。
- 将构建结果加载回客户端时，仅拉取与之前构建相比已更改的层。

尽管有这些优化，对于大型项目或网络连接速度较慢的情况，远程构建仍可能导致上下文传输和镜像加载缓慢。以下是一些可以优化构建以使传输更高效的方法：

- [Dockerignore 文件](#dockerignore-files)
- [精简基础镜像](#slim-base-images)
- [多阶段构建](#multi-stage-builds)
- [在构建中获取远程文件](#fetch-remote-files-in-build)
- [多线程工具](#multi-threaded-tools)

有关如何优化构建的更多信息，请参阅 [构建最佳实践](/build/building/best-practices)。

### Dockerignore 文件

使用 [`.dockerignore` 文件](/build/concepts/context#dockerignore-files)，您可以明确指定不想包含在构建上下文中的本地文件。您在忽略文件中指定的 glob 模式捕获的文件不会传输到远程构建器。

您可能希望添加到 `.dockerignore` 文件中的一些示例包括：

- `.git` — 跳过在构建上下文中发送版本控制历史记录。请注意，这意味着您将无法在构建步骤中运行 Git 命令，例如 `git rev-parse`。
- 包含构建工件（例如二进制文件）的目录。在开发过程中本地创建的构建工件。
- 包管理器的供应商目录，例如 `node_modules`。

通常，您的 `.dockerignore` 文件的内容应该与您的 `.gitignore` 中的内容相似。

### 精简基础镜像

在 Dockerfile 中为 `FROM` 指令选择较小的镜像可以帮助减少最终镜像的大小。[Alpine 镜像](https://hub.docker.com/_/alpine) 是一个最小 Docker 镜像的好例子，它提供了您期望从 Linux 容器中获得的所有操作系统实用程序。

还有 [特殊的 `scratch` 镜像](https://hub.docker.com/_/scratch)，它什么都不包含。例如，用于创建静态链接二进制文件的镜像很有用。

### 多阶段构建

[多阶段构建](/build/building/multi-stage) 可以使您的构建运行得更快，因为阶段可以并行运行。它还可以使您的最终结果更小。
编写 Dockerfile 时，使最终运行时阶段使用尽可能小的基础镜像，仅包含程序运行所需的资源。

也可以使用 Dockerfile 的 `COPY --from` 指令 [从其他镜像或阶段复制资源](/build/building/multi-stage#name-your-build-stages)。这种技术可以减少最终阶段中的层数和这些层的大小。

### 在构建中获取远程文件

在可能的情况下，您应该在构建中从远程位置获取文件，而不是将文件捆绑到构建上下文中。直接在 Docker Build Cloud 服务器上下载文件会更好，因为这可能比使用构建上下文传输文件更快。

您可以使用 [Dockerfile `ADD` 指令](/reference/dockerfile#add) 或在 `RUN` 指令中使用 `wget` 和 `rsync` 等工具在构建期间获取远程文件。

### 多线程工具

您在构建指令中使用的某些工具可能默认不使用多个核心。一个这样的例子是 `make`，默认情况下它使用单个线程，除非您指定 `make --jobs=<n>` 选项。对于涉及此类工具的构建步骤，请尝试检查是否可以通过并行化来优化执行。
