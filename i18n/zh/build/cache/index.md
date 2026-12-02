---
title: Docker 构建缓存
description: 通过有效使用构建缓存来提高构建速度
---

# Docker 构建缓存

当您多次构建相同的 Docker 镜像时,了解如何优化构建缓存是确保构建快速运行的重要工具。

## 构建缓存的工作原理

了解 Docker 的构建缓存可以帮助您编写更好的 Dockerfile,从而实现更快的构建。

以下示例展示了一个用 C 语言编写的程序的小型 Dockerfile。

```dockerfile
# syntax=docker/dockerfile:1
FROM ubuntu:latest

RUN apt-get update && apt-get install -y build-essentials
COPY main.c Makefile /src/
WORKDIR /src/
RUN make build
```

此 Dockerfile 中的每条指令都会转换为最终镜像中的一层。您可以将镜像层想象成一个堆栈,每一层都在之前的层之上添加更多内容:

![镜像层图示](/assets/build/images/cache-stack.png)

每当一层发生变化时,该层就需要重新构建。例如,假设您在 `main.c` 文件中对程序进行了更改。在此更改之后,`COPY` 命令将必须再次运行,以便这些更改出现在镜像中。换句话说,Docker 将使该层的缓存失效。

如果一层发生变化,则它之后的所有其他层也会受到影响。当带有 `COPY` 命令的层失效时,后续的所有层也需要再次运行:

![镜像层图示,显示缓存失效](/assets/build/images/cache-stack-invalidated.png)

这就是 Docker 构建缓存的核心概念。一旦某一层发生变化,则所有下游层也需要重新构建。即使它们不会构建任何不同的内容,它们仍然需要重新运行。

## 其他资源

有关使用缓存进行高效构建的更多信息,请参阅:

- [缓存失效](/build/cache/invalidation)
- [优化构建缓存](/build-cloud/optimization)
- [垃圾回收](/build/cache/garbage-collection)
- [缓存存储后端](/build/cache/backends/)
