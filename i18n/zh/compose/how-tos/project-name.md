---
title: 指定项目名称
description: 了解如何在 Compose 中设置自定义项目名称，并了解每种方法的优先级。
---

# 指定项目名称

默认情况下，Compose 根据包含 Compose 文件的目录名称分配项目名称。您可以使用多种方法覆盖此行为。

此页面提供了自定义项目名称有帮助的场景示例，概述了设置项目名称的各种方法，并提供了每种方法的优先级顺序。

> [!NOTE]
>
> 默认项目目录是 Compose 文件的基础目录。还可以使用 [`--project-directory` 命令行选项](/reference/cli/docker/compose/#options)为其设置自定义值。

## 示例用例

Compose 使用项目名称将环境彼此隔离。项目名称在多个上下文中很有用：

- 在开发主机上：创建单个环境的多个副本，对于为项目的每个功能分支运行稳定副本很有用。
- 在 CI 服务器上：通过将项目名称设置为唯一的构建编号来防止构建之间的干扰。
- 在共享或开发主机上：避免可能共享相同服务名称的不同项目之间的干扰。

## 设置项目名称

项目名称只能包含小写字母、十进制数字、破折号和下划线，并且必须以小写字母或十进制数字开头。如果项目目录或当前目录的基本名称违反此约束，则可以使用替代机制。

每种方法的优先级顺序从高到低如下：

1. `-p` 命令行标志。
2. [COMPOSE_PROJECT_NAME 环境变量](/compose/how-tos/environment-variables/envvars)。
3. Compose 文件中的[顶级 `name:` 属性](/reference/compose-file/version-and-name)。或者，如果您在命令行中使用 `-f` 标志[指定多个 Compose 文件](/compose/how-tos/multiple-compose-files/merge)，则为最后一个 `name:`。
4. 包含您的 Compose 文件的项目目录的基本名称。或者，如果您在命令行中使用 `-f` 标志[指定多个 Compose 文件](/compose/how-tos/multiple-compose-files/merge)，则为第一个 Compose 文件的基本名称。
5. 如果未指定 Compose 文件，则为当前目录的基本名称。

## 下一步

- 阅读[使用多个 Compose 文件](/compose/how-tos/multiple-compose-files/)。
- 探索一些[示例应用](https://github.com/docker/awesome-compose)。
