---
title: 学习如何在 Docker Compose 中使用 profiles
description: 了解 profiles
---

# 学习如何在 Docker Compose 中使用 profiles

使用 profiles,您可以定义一组活动配置文件,以便为各种用途和环境调整 Compose 应用程序模型。

[services](/reference/compose-file/services) 和 [jobs](/reference/compose-file/jobs) 顶级元素支持 `profiles` 属性来定义命名配置文件列表。
没有 `profiles` 属性的服务和作业始终启用。

当列出的 `profiles` 都不匹配活动配置文件时,Compose 会忽略服务或作业,除非它被命令明确定位。在这种情况下,其 profile 会添加到活动配置文件集中。

> [!NOTE]
>
> 除了 [jobs](/reference/compose-file/jobs) 之外的所有其他顶级元素不受 `profiles` 影响,始终处于活动状态。

对其他服务的引用(通过 `links`、`extends` 或共享资源语法 `service:xxx`)不会自动启用否则会被活动配置文件忽略的组件。相反,Compose 会返回错误。

## 说明性示例

```yaml
services:
  web:
    image: web_image

  test_lib:
    image: test_lib_image
    profiles:
      - test

  coverage_lib:
    image: coverage_lib_image
    depends_on:
      - test_lib
    profiles:
      - test

  debug_lib:
    image: debug_lib_image
    depends_on:
      - test_lib
    profiles:
      - debug
```

在上面的示例中:

- 如果在未启用 profile 的情况下解析 Compose 应用程序模型,它只包含 `web` 服务。
- 如果启用了 `test` profile,模型包含 `test_lib` 和 `coverage_lib` 服务,以及始终启用的 `web` 服务。
- 如果启用了 `debug` profile,模型包含 `web` 和 `debug_lib` 服务,但不包含 `test_lib` 和 `coverage_lib`,因此关于 `debug_lib` 的 `depends_on` 约束,模型是无效的。
- 如果启用了 `debug` 和 `test` profiles,模型包含所有服务: `web`、`test_lib`、`coverage_lib` 和 `debug_lib`。
- 如果使用 `test_lib` 作为要运行的显式服务执行 Compose,即使未启用 `test` profile,`test_lib` 和 `test` profile 也是活动的。
- 如果使用 `coverage_lib` 作为要运行的显式服务执行 Compose,服务 `coverage_lib` 和 profile `test` 是活动的,`test_lib` 通过 `depends_on` 约束引入。
- 如果使用 `debug_lib` 作为要运行的显式服务执行 Compose,关于 `debug_lib` 的 `depends_on` 约束,模型再次无效,因为 `debug_lib` 和 `test_lib` 没有列出共同的 `profiles`。
- 如果使用 `debug_lib` 作为要运行的显式服务执行 Compose 并启用了 `test` profile,`debug` profile 会自动启用,服务 `test_lib` 作为依赖项引入,同时启动 `debug_lib` 和 `test_lib` 服务。

了解如何在 [Docker Compose](/compose/how-tos/profiles) 中使用 `profiles`。
