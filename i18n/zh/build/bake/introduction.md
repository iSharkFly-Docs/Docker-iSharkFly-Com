---
title: Bake 介绍
description: 开始使用 Bake 构建你的项目
---

# Bake 介绍

Bake 是 `docker build` 命令的抽象层，它允许你以一致的方式为团队中的每个人管理构建配置（CLI 标志、环境变量等）。

Bake 是内置在 Buildx CLI 中的命令，所以只要安装了 Buildx，你就可以通过 `docker buildx bake` 命令访问 bake。

## 使用 Bake 构建项目

以下是一个简单的 `docker build` 命令示例：

```console
$ docker build -f Dockerfile -t myapp:latest .
```

此命令构建当前目录中的 Dockerfile，并将生成的镜像标记为 `myapp:latest`。

使用 Bake 表达相同的构建配置：

```hcl [docker-bake.hcl]
target "myapp" {
  context = "."
  dockerfile = "Dockerfile"
  tags = ["myapp:latest"]
}
```

Bake 提供了一种结构化的方式来管理你的构建配置，并且它可以让你不必每次都记住 `docker build` 的所有 CLI 标志。有了这个文件，构建镜像就像运行以下命令一样简单：

```console
$ docker buildx bake myapp
```

对于简单的构建，`docker build` 和 `docker buildx bake` 之间的区别很小。然而，随着你的构建配置变得越来越复杂，Bake 提供了一种更结构化的方式来管理这种复杂性，使用 `docker build` 的 CLI 标志很难管理这些复杂性。它还提供了一种在团队之间共享构建配置的方式，以便每个人都以一致的方式使用相同的配置构建镜像。

## Bake 文件格式

你可以使用 HCL 或 JSON 编写 Bake 文件。Bake 还可以读取 [Docker Compose 文件](/build/bake/compose-file)并将每个服务转换为构建目标。HCL 是最具表现力和灵活性的格式，这就是为什么你会在本文档的大多数示例中以及使用 Bake 的项目中看到它。

可以为目标设置的属性与 `docker build` 的 CLI 标志非常相似。例如，考虑以下 `docker build` 命令：

```console
$ docker build \
  -f Dockerfile \
  -t myapp:latest \
  --build-arg foo=bar \
  --no-cache \
  --platform linux/amd64,linux/arm64 \
  .
```

等效的 Bake 配置为：

```hcl [docker-bake.hcl]
target "myapp" {
  context = "."
  dockerfile = "Dockerfile"
  tags = ["myapp:latest"]
  args = {
    foo = "bar"
  }
  no-cache = true
  platforms = ["linux/amd64", "linux/arm64"]
}
```

> [!TIP]
>
> 想要在 VS Code 中获得更好的 Bake 文件编辑体验？
> 查看 [Docker DX](https://marketplace.visualstudio.com/items?itemName=docker.docker) 扩展，提供 linting、代码导航和漏洞扫描功能。

## 下一步

要了解有关使用 Bake 的更多信息，请参阅以下主题：

- 了解如何在 Bake 中定义和使用[目标](/build/bake/targets)
- 要查看可为目标设置的所有属性，请参阅 [Bake 文件参考](/build/bake/reference)。
