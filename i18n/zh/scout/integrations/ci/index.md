---
title: 在持续集成中使用 Docker Scout
description: 如何在持续集成管道中设置 Docker Scout
---

# 在持续集成中使用 Docker Scout

您可以在持续集成管道中构建 Docker 镜像时使用 GitHub action 或 Docker Scout CLI 插件对其进行分析。

可用的集成:

- [GitHub Actions](/scout/integrations/ci/gha)
- [GitLab](/scout/integrations/ci/gitlab)
- [Microsoft Azure DevOps Pipelines](/scout/integrations/ci/azure)
- [Circle CI](/scout/integrations/ci/circle-ci)
- [Jenkins](/scout/integrations/ci/jenkins)

您还可以将运行时集成作为 CI/CD 管道的一部分添加，这让您可以在部署镜像时将其分配到环境，例如 `production` 或 `staging`。有关更多信息，请参阅[环境监控](/scout/integrations/environment/)。
