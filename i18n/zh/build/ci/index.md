---
title: 使用 Docker 进行持续集成
description: 在持续集成中使用 Docker
---

# 使用 Docker 进行持续集成

持续集成（CI）是开发过程中的一部分，在此阶段您希望将代码更改合并到项目的主分支。在此时，开发团队会运行测试和构建，以验证代码更改不会导致任何不希望或意外的行为。

![即将合并的 Git 分支](/assets/build/ci/images/continuous-integration.svg)

在开发的这个阶段，Docker 有多种用途，即使您最终不会将应用程序打包为容器镜像。

## Docker 作为构建环境

容器是可重现的、隔离的环境，能产生可预测的结果。在 Docker 容器中构建和测试应用程序可以更容易地防止意外行为的发生。使用 Dockerfile，您可以定义构建环境的确切要求，包括编程运行时、操作系统、二进制文件等。

使用 Docker 管理构建环境还可以简化维护工作。例如，更新到新版本的编程运行时可以简单到只需更改 Dockerfile 中的标签或摘要。无需 SSH 到宠物虚拟机手动重新安装新版本并更新相关配置文件。

此外，正如您期望第三方开源包是安全的一样，您的构建环境也应如此。您可以像扫描和索引任何其他容器化应用程序一样，扫描和索引构建器镜像。

以下链接提供了有关如何开始在 CI 中使用 Docker 构建应用程序的说明：

- [GitHub Actions](https://docs.github.com/en/actions/creating-actions/creating-a-docker-container-action)
- [GitLab](https://docs.gitlab.com/runner/executors/docker.html)
- [Circle CI](https://circleci.com/docs/using-docker/)
- [Render](https://render.com/docs/docker)

### Docker in Docker

您还可以使用 Docker 化的构建环境来使用 Docker 构建容器镜像。也就是说，您的构建环境在容器内运行，该容器本身具备运行 Docker 构建的能力。这种方法称为 "Docker in Docker"。

Docker 提供了一个官方的 [Docker 镜像](https://hub.docker.com/_/docker)，您可以将其用于此目的。

## 下一步

Docker 维护一组官方 GitHub Actions，您可以使用它们在 GitHub Actions 平台上构建、注释和推送容器镜像。请参阅[GitHub Actions 介绍](/build/ci/github-actions/)以了解更多信息并开始使用。
