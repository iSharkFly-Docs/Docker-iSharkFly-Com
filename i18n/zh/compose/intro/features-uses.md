---
title: 为什么使用 Compose？
description: 了解 Docker Compose 在容器化应用程序开发和部署方面的优势和典型用例
---

# 为什么使用 Compose？

## Docker Compose 的主要优势

使用 Docker Compose 提供了多项优势，可以简化容器化应用程序的开发、部署和管理：

- 简化控制：在一个 YAML 文件中定义和管理多容器应用，简化编排和复制。

- 高效协作：可共享的 YAML 文件支持开发人员和运维之间的顺畅协作，改善工作流程和问题解决，从而提高整体效率。

- 快速应用开发：Compose 会缓存用于创建容器的配置。当你重启一个未更改的服务时，Compose 会重用现有容器。重用容器意味着你可以快速对环境进行更改。

- 跨环境可移植性：Compose 支持在 Compose 文件中使用变量。你可以使用这些变量为不同的环境或不同的用户自定义组合。

## Docker Compose 的常见用例

Compose 可以以多种不同的方式使用。下面列出了一些常见的用例。

### 开发环境

在开发软件时，在隔离环境中运行应用程序并与之交互的能力至关重要。Compose 命令行工具可用于创建环境并与之交互。

[Compose 文件](/reference/compose-file/)提供了一种方法来记录和配置所有应用程序的服务依赖项（数据库、队列、缓存、Web 服务 API 等）。使用 Compose 命令行工具，你可以通过单个命令（`docker compose up`）为每个依赖项创建和启动一个或多个容器。

这些功能共同为你提供了一种方便的方式来开始项目。Compose 可以将多页的"开发者入门指南"简化为一个机器可读的 Compose 文件和几个命令。

### 自动化测试环境

任何持续部署或持续集成流程的重要组成部分是自动化测试套件。自动化端到端测试需要一个运行测试的环境。Compose 提供了一种便捷的方式来为测试套件创建和销毁隔离的测试环境。通过在 [Compose 文件](/reference/compose-file/)中定义完整的环境，你可以通过几个命令创建和销毁这些环境：

```console
$ docker compose up -d
$ ./run_tests
$ docker compose down
```

### 单主机部署

Compose 支持在单个主机上进行生产部署。你可以使用 Compose 将应用程序部署到远程 Docker 主机并管理生产特定的配置。

有关使用面向生产的功能的详细信息，请参阅[生产环境中的 Compose](/compose/how-tos/production)。

## 下一步？

- [了解 Compose 的历史](/compose/intro/history)
- [理解 Compose 的工作原理](/compose/intro/compose-application-model)
- [尝试快速入门指南](/compose/gettingstarted)
