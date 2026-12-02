---
title: 将 Docker Scout 与其他系统集成
description: 如何设置 Docker Scout 与其他系统的集成。
---

# 将 Docker Scout 与其他系统集成

默认情况下，Docker Scout 与您的 Docker 组织以及 Docker Hub 上启用了 Docker Scout 的存储库集成。您可以将 Docker Scout 与其他第三方系统集成，以获得更多洞察，包括有关正在运行的工作负载的实时信息。

## 集成类别

根据您选择在何处以及如何集成 Docker Scout，您将获得不同的洞察。

### 容器注册表

将 Docker Scout 与第三方容器注册表集成可使 Docker Scout 对这些存储库运行镜像分析，从而使您能够深入了解这些镜像的组成，即使它们不托管在 Docker Hub 上。

Docker Scout 使用 [`docker scout watch`](/scout/integrations/registry) 与任何 Docker/OCI 兼容的注册表集成，包括 Amazon ECR、Azure Container Registry、JFrog Artifactory、Harbor 和 Sonatype Nexus。

### 持续集成

将 Docker Scout 与持续集成 (CI) 系统集成是在内部循环中获得有关安全态势的即时、自动反馈的好方法。在 CI 中运行的分析还可以利用额外的上下文，这有助于获得更多洞察。

以下 CI 集成可用：

- [GitHub Actions](/scout/integrations/ci/gha)
- [GitLab](/scout/integrations/ci/gitlab)
- [Microsoft Azure DevOps Pipelines](/scout/integrations/ci/azure)
- [Circle CI](/scout/integrations/ci/circle-ci)
- [Jenkins](/scout/integrations/ci/jenkins)

### 环境监控

环境监控是指将 Docker Scout 与您的部署集成。这可以为您提供有关正在运行的容器工作负载的实时信息。

与环境集成可让您将生产工作负载与镜像存储库或其他环境中的其他版本进行比较。

以下环境监控集成可用：
- [Docker Scout GitHub Action](/scout/integrations/environment/)
- [通用 CLI 集成](/scout/integrations/environment/cli)
有关环境集成的更多信息，请参阅[环境](/scout/integrations/environment/)。
