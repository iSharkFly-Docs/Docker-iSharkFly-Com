---
title: 使用多个 Compose 文件
description: 在 Docker Compose 中使用多个 compose 文件的不同方式的总体概述
---

# 使用多个 Compose 文件

本节包含有关使用多个 Compose 文件的各种方法的信息。

使用多个 Compose 文件可以让你为不同的环境或工作流自定义 Compose 应用程序。这对于可能使用数十个容器的大型应用程序非常有用,其所有权分布在多个团队中。例如,如果你的组织或团队使用单一代码仓库(monorepo),每个团队可能有自己的"本地" Compose 文件来运行应用程序的一个子集。然后他们需要依赖其他团队提供参考 Compose 文件,该文件定义了运行其自己子集的预期方式。复杂性从代码转移到基础设施和配置文件中。

使用多个 Compose 文件最简单的方法是使用 `-f` 标志[合并](/compose/how-tos/multiple-compose-files/merge)它们。这对于简单的覆盖很有效,但随着配置的增长,[合并规则](/compose/how-tos/multiple-compose-files/merge#merging-rules)可能会使管理变得复杂。

Docker Compose 提供了另外两个选项来管理使用多个 Compose 文件时的复杂性。根据你的项目需求,你可以:

- 通过引用另一个 Compose 文件并选择要在自己应用程序中使用的部分来[扩展 Compose 文件](/compose/how-tos/multiple-compose-files/extends),并且可以覆盖某些属性。
- 直接在 Compose 文件中[包含其他 Compose 文件](/compose/how-tos/multiple-compose-files/include)。
