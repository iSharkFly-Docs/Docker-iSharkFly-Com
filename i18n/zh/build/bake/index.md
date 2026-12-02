---
title: Bake
description: 使用 Docker Buildx Bake 定义和运行并发构建、检查和工件导出。
---

# Bake

Bake 是 Docker Buildx 的一个特性，它允许你使用声明式文件来定义构建配置，而不是指定复杂的 CLI 表达式。它还允许你通过单次调用并发运行多个构建。

Bake 文件可以使用 HCL 或 JSON 格式编写。Bake 还可以直接从 [Docker Compose 文件](/build/bake/compose-file)构建。以下是 HCL 格式的 Bake 文件示例：

```hcl [docker-bake.hcl]
group "default" {
  targets = ["frontend", "backend"]
}

target "frontend" {
  context = "./frontend"
  dockerfile = "frontend.Dockerfile"
  args = {
    NODE_VERSION = "22"
  }
  tags = ["myapp/frontend:latest"]
}

target "backend" {
  context = "./backend"
  dockerfile = "backend.Dockerfile"
  args = {
    GO_VERSION = "1.26"
  }
  tags = ["myapp/backend:latest"]
}
```

`group` 块定义了一组可以并发构建的目标。每个 `target` 块定义了一个构建目标及其自己的配置，例如构建上下文、Dockerfile 和标签。

要使用上述 Bake 文件调用构建，可以运行：

```console
$ docker buildx bake
```

这将执行 `default` 组，并发构建 `frontend` 和 `backend` 目标。

## 入门指南

要了解如何开始使用 Bake，请前往 [Bake 介绍](/build/bake/introduction)。

有关实际工作流程，请参阅[运行测试和 lint 检查](/build/bake/targets#run-tests-and-lint-checks)、[导出构建工件](/build/bake/targets#export-build-artifacts)和[使用 HCL 扩展 Compose 构建](/build/bake/compose-file#extend-compose-builds-with-hcl)。
