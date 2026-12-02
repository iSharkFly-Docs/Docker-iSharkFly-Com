---
title: 矩阵目标
description: 了解如何在 Bake 中定义和使用矩阵目标，将单个目标分叉为多个不同的变体
---

# 矩阵目标

矩阵策略允许你根据指定的参数将单个目标分叉为多个不同的变体。这与 [GitHub Actions 的矩阵策略](https://docs.github.com/en/actions/using-jobs/using-a-matrix-for-your-jobs)的工作方式类似。你可以使用它来减少 Bake 定义中的重复。

matrix 属性是参数名称到值列表的映射。Bake 将每个可能的值组合作为单独的目标构建。

每个生成的目标必须有一个唯一的名称。要指定目标名称应如何解析，请使用 name 属性。

以下示例将 app 目标解析为 `app-foo` 和 `app-bar`。它还使用矩阵值来定义[目标构建阶段](/build/bake/reference#targettarget)。

```hcl [docker-bake.hcl]
target "app" {
  name = "app-${tgt}"
  matrix = {
    tgt = ["foo", "bar"]
  }
  target = tgt
}
```

```console
$ docker buildx bake --print app
[+] Building 0.0s (0/0)
{
  "group": {
    "app": {
      "targets": [
        "app-foo",
        "app-bar"
      ]
    },
    "default": {
      "targets": [
        "app"
      ]
    }
  },
  "target": {
    "app-bar": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "target": "bar"
    },
    "app-foo": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "target": "foo"
    }
  }
}
```

## 发布和调试变体

在构建参数和标签中使用矩阵值来生成不同的镜像变体。对于接受 `BUILD_MODE` 参数的 Dockerfile：

```hcl [docker-bake.hcl]
target "app" {
  name = "app-${mode}"
  matrix = {
    mode = ["release", "debug"]
  }
  args = {
    BUILD_MODE = mode
  }
  tags = ["docker.io/username/app:${mode}"]
}
```

对于文件导出，还需要为每个变体提供单独的输出目录，以避免覆盖其他变体的文件。使用[导出构建工件](/build/bake/targets#export-build-artifacts)中的 `bin` 目标和 Dockerfile，添加：

```hcl [docker-bake.hcl]
target "bin-all" {
  inherits = ["bin"]
  name = "bin-${mode}"
  matrix = {
    mode = ["release", "debug"]
  }
  args = {
    BUILD_MODE = mode
  }
  output = ["type=local,dest=build/bin/${mode}"]
}
```

```console
$ docker buildx bake --print app
$ docker buildx bake bin-all
```

`app-release` 和 `app-debug` 目标分别使用标签 `docker.io/username/app:release` 和 `docker.io/username/app:debug`。工件目标写入 `build/bin/release/app` 和 `build/bin/debug/app`。

## 多轴

你可以在矩阵中指定多个键以在多个轴上分叉目标。使用多个矩阵键时，Bake 会构建每个可能的变体。

以下示例构建四个目标：

- `app-foo-1-0`
- `app-foo-2-0`
- `app-bar-1-0`
- `app-bar-2-0`

```hcl [docker-bake.hcl]
target "app" {
  name = "app-${tgt}-${replace(version, ".", "-")}"
  matrix = {
    tgt = ["foo", "bar"]
    version = ["1.0", "2.0"]
  }
  target = tgt
  args = {
    VERSION = version
  }
}
```

## 每个矩阵目标的多个值

如果你想在不仅仅是单个值上区分矩阵，可以使用映射作为矩阵值。Bake 为每个映射创建一个目标，你可以使用点表示法访问嵌套值。

以下示例构建两个目标：

- `app-foo-1-0`
- `app-bar-2-0`

```hcl [docker-bake.hcl]
target "app" {
  name = "app-${item.tgt}-${replace(item.version, ".", "-")}"
  matrix = {
    item = [
      {
        tgt = "foo"
        version = "1.0"
      },
      {
        tgt = "bar"
        version = "2.0"
      }
    ]
  }
  target = item.tgt
  args = {
    VERSION = item.version
  }
}
```
