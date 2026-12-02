---
title: 自动化构建
description: 自动化构建的工作原理
---

# 自动化构建

> **订阅：** Pro、Team、Business  
> **可用性：** 已弃用

> [!WARNING]
> Docker Hub 自动化构建是一个已弃用的功能。
> 它将在 2027 年 4 月 1 日完全退役。
> 请参阅[迁移指南](/docker-hub/repos/manage/builds/migrate)以迁移到受支持的 CI/CD 工作流。

Docker Hub 可以从外部仓库中的源代码自动构建镜像，并自动将构建的镜像推送到您的 Docker 仓库。

当您设置自动化构建（也称为自动构建）时，您会创建一个要构建到 Docker 镜像中的分支和标签列表。当您将代码推送到源代码分支（例如在 GitHub 中）以获取这些列出的镜像标签之一时，推送会使用 webhook 触发新构建，从而生成 Docker 镜像。然后将构建的镜像推送到 Docker Hub。

> [!NOTE]
>
> 您仍然可以使用 `docker push` 将预构建的镜像推送到配置了自动化构建的仓库。

如果您配置了自动化测试，这些测试会在构建后但在推送到注册表之前运行。您可以使用这些测试创建持续集成工作流，其中未通过测试的构建不会推送构建的镜像。自动化测试本身不会将镜像推送到注册表。[了解自动化镜像测试](/docker-hub/repos/manage/builds/automated-testing)。

根据您的[订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsHubRepoBuilds)，您可能会获得并发构建，这意味着可以同时运行 `N` 个自动构建。`N` 根据您的订阅配置。一旦运行 `N+1` 个构建，任何其他构建都会进入队列以便稍后运行。

队列中待处理构建的最大数量为 30，Docker Hub 会丢弃进一步的请求。Pro 的并发构建数量为 5，Team 和 Business 为 15。
自动化构建可以处理最大 10 GB 的镜像。
