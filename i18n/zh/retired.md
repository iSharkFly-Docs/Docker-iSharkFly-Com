---
title: 已弃用和已停用的 Docker 产品和功能
description: |-
  探索已弃用和已停用的 Docker 功能、产品和开源项目，
  包括已转移工具和已归档项目的详细信息。
---

# 已弃用和已停用的 Docker 产品和功能

本文档概述了已弃用、已停用或已转移的 Docker 功能、产品和开源项目。

> [!NOTE]
>
> 本页不涵盖已弃用和已移除的 Docker Engine 功能。
> 有关已弃用的 Docker Engine 功能的详细列表，请参阅
> [Docker Engine 已弃用功能文档](/engine/deprecated)。

## 产品和功能

Docker, Inc. 不再为这些已弃用或已停用的功能提供支持。已转移给第三方的项目继续从其新维护者处获得更新。

### Docker Machine

Docker Machine 是一个用于在各种平台（包括虚拟机和云提供商）上配置和管理 Docker 主机的工具。它不再维护，建议用户在支持的平台上直接使用 [Docker Desktop](/desktop/) 或 [Docker Engine](/engine/)。Machine 创建和配置主机的方法已被与 Docker Desktop 更紧密集成的更现代工作流所取代。

### Docker Toolbox

Docker Toolbox 用于无法运行 Docker Desktop 的旧系统。它将 Docker Machine、Docker Engine 和 Docker Compose 捆绑到单个安装程序中。Toolbox 不再维护，在当前系统上已被 [Docker Desktop](/desktop/) 有效取代。Docker Toolbox 的引用偶尔会出现在旧文档或社区教程中，但不建议用于新安装。

### Docker Cloud 集成

Docker 以前为 Amazon 的弹性容器服务 (ECS) 和 Azure 容器实例 (ACI) 提供集成，以简化容器工作流。这些集成已被弃用，用户现在应依赖原生云工具或第三方解决方案来管理其工作负载。向平台特定或通用编排工具的转移减少了对专用 Docker Cloud 集成的需求。

您仍然可以在 [Compose CLI 仓库](https://github.com/docker-archive/compose-cli/tree/main/docs)中查看这些集成的相关文档。

### Docker Enterprise Edition

Docker Enterprise Edition (EE) 是 Docker 用于部署和管理大规模容器环境的商业平台。它于 2019 年被 Mirantis 收购，寻求企业级功能的用户现在可以探索 Mirantis Kubernetes Engine 或 Mirantis 提供的其他产品。Docker EE 中的大部分技术和功能已被吸收到 Mirantis 产品线中。

> [!TIP]  
> 有关 Docker 现在提供的企业级功能的信息，
> 请参阅 [Docker Business 订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsRetired)。

### Docker Data Center 和 Docker Trusted Registry

Docker Data Center (DDC) 是一个涵盖 Docker Universal Control Plane (UCP) 和 Docker Trusted Registry (DTR) 的统称。这些组件为企业环境中管理容器、安全性和注册表服务提供了全栈解决方案。在 Docker Enterprise 收购后，它们现在属于 Mirantis 产品组合。仍然遇到 DDC、UCP 或 DTR 引用的用户应参考 Mirantis 文档以获取现代等效方案的指导。

### 开发环境

开发环境是 Docker Desktop 中引入的一项功能，允许开发人员快速启动开发环境。它已被弃用并从 Docker Desktop 4.42 及更高版本中移除。可以通过 Docker Compose 或创建针对特定项目需求定制的自定义配置来实现类似的工作流。

### Docker Desktop 沙箱

Docker Desktop 沙箱允许用户通过 `docker sandbox` 命令在隔离的 microVM 中运行 AI 编程代理。`docker sandbox` 插件已在 Docker Desktop 4.80.0 中移除。请改用独立的 [`sbx` CLI](/ai/sandboxes/)。

### Docker Scout 功能

以下 Docker Scout 功能已停用或已弃用。详情请参阅 [Scout 平台发布说明](/scout/release-notes/platform)。

- 健康评分和 Scout Everywhere：根据策略合规性为 Docker Hub 镜像评分从 A 到 F，并在整个 Docker Hub 上显示。于 2026 年 7 月 1 日停用。
- Sysdig 集成：通过 Sysdig API 检测集群中运行的镜像。于 2026 年 7 月 1 日停用。
- GitHub 源代码管理集成：将镜像链接到其源代码仓库并通过 PR 自动更新基础镜像。于 2026 年 7 月 1 日停用。对于基础镜像更新，请使用 [GitHub Dependabot](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuring-dependabot-version-updates) 并设置 `package-ecosystem: "docker"`。对于镜像到源的链接，使用 `--provenance=mode=max` 构建。此停用不影响用于 CI 管道的 [`docker/scout-action`](https://github.com/docker/scout-action) GitHub Action。
- Slack 集成：向 Slack 频道发送漏洞和策略合规通知。于 2026 年 7 月 30 日停用。
- 通知：在产品内和通过电子邮件提醒用户新披露的 CVE。于 2026 年 9 月 1 日停用。要在没有推送通知的情况下显示 CVE 和策略结果，请将 `docker scout cves` 或 `docker scout policy` 集成到您的 CI 管道中。
- 原生 Amazon ECR 集成：使用 CloudFormation 堆栈自动分析推送到 ECR 注册表的镜像。于 2026 年 9 月 1 日停用。Docker Scout 仍通过 [`docker scout watch`](/scout/integrations/registry) 支持 ECR。
- 原生 Azure 容器注册表集成：使用 ARM 模板自动分析推送到 ACR 注册表的镜像。于 2026 年 9 月 1 日停用。Docker Scout 仍通过 [`docker scout watch`](/scout/integrations/registry) 支持 ACR。
- 仪表板中的策略页面：`docker scout policy` CLI 继续工作。于 2026 年 9 月 1 日停用。请参阅[评估策略](/scout/policy/local)。
- SonarQube 集成：将 SonarQube 质量门结果显示为 Docker Scout 策略。于 2026 年 9 月 1 日停用。

### GitHub Copilot 扩展

Docker for GitHub Copilot 扩展将 Docker 功能与 GitHub Copilot Chat 集成，通过对话提示帮助开发人员容器化应用程序、生成 Docker 资产和分析漏洞。该扩展在 GitHub Marketplace 上以早期访问形式提供。GitHub [弃用了 Copilot 扩展](https://github.blog/changelog/2025-09-24-deprecate-github-copilot-extensions-github-apps/)，导致 Docker for GitHub Copilot 扩展停用。如果您正在寻找 AI 辅助的 Docker 工作流，请探索 Docker MCP 工具包和 MCP 目录，或在 Docker Desktop 和 Docker CLI 中使用 Gordon。

### 增强型服务账户附加组件

增强型服务账户附加组件为访问 Docker Hub 的自动化工作流和服务账户提供了分层的拉取速率限制。

Docker 建议过渡到[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens)，它提供对 Docker Hub 的安全、编程访问，具有细粒度的仓库权限、令牌过期和更好的安全审计。OAT 包含在 Docker Team 和 Business 订阅中，提供类似功能，无需单独购买附加组件。

### Docker Hub 自动构建

Docker Hub 自动构建是 Docker Hub 的一项功能，允许从外部仓库的源代码构建 Docker 镜像，并自动将构建的镜像推送到您的 Docker 仓库。此功能已被弃用，将于 2027 年 4 月 1 日移除。

### Docker Content Trust (DCT)

Docker Content Trust (DCT) 和 `notary.docker.io` 的 Notary v1 服务正在完全停用。如果您从未设置过 `DOCKER_CONTENT_TRUST=1` 或使用过 `docker trust` 命令，此更改不会影响您。该服务将在 2026 年 12 月 8 日完全关闭，此前在 7 月和 8 月有停用窗口期。有关时间表、迁移指导和现代替代方案（如 Sigstore/Cosign 和 Notation），请参阅 [Docker Content Trust 停用和迁移博客文章](https://www.docker.com/blog/docker-content-trust-retirement-and-migration-guidance/)。


## 开源项目

最初由 Docker 维护的几个开源项目已被归档、停止或转移给其他维护者或组织。

### Registry (现为 CNCF Distribution)

Docker Registry 作为容器镜像注册表的开源实现。它于 2019 年捐赠给云原生计算基金会 (CNCF)，并以"Distribution"名称维护。它仍然是管理和分发容器镜像的基石。

[CNCF Distribution](https://github.com/distribution/distribution)

### Docker Compose v1（由 Compose v2 取代）

Docker Compose v1 (`docker-compose`)，一个用于定义多容器应用程序的基于 Python 的工具，已被用 Go 编写并与 Docker CLI 集成的 Compose v2 (`docker compose`) 取代。Compose v1 不再维护，用户应迁移到 Compose v2。

[Compose v2 文档](/compose/)

### Docker SBOM CLI 插件

Docker SBOM CLI 插件提供了 `docker sbom` 命令，用于生成和查看容器镜像的软件物料清单 (SBOM)。该插件已停用。请使用 [`docker scout sbom`](/reference/cli/docker/scout/sbom) 进行 SBOM 生成和检查。

[请参阅 Docker SBOM CLI 插件发布说明以获取迁移指导](https://github.com/docker/sbom-cli-plugin/releases/tag/v0.7.0)

### InfraKit

InfraKit 是一个开源工具包，用于管理声明式基础设施和自动化容器部署。它已被归档，建议用户探索如 Terraform 等工具进行基础设施配置和编排。

[InfraKit GitHub 仓库](https://github.com/docker/infrakit)

### Docker Notary（现为 CNCF Notary）

Docker Notary 是一个用于签名和验证容器内容真实性的系统。它于 2017 年捐赠给 CNCF，并继续作为"Notary"开发。寻求安全内容验证的用户应查阅 CNCF Notary 项目。

[CNCF Notary](https://github.com/notaryproject/notary)

### SwarmKit

SwarmKit 通过为容器部署提供编排来支持 Docker Swarm 模式。虽然 Swarm 模式仍然有效，但开发速度已经放缓，转而支持基于 Kubernetes 的解决方案。评估容器编排选项的个人应调查 SwarmKit 是否满足现代工作负载要求。

[SwarmKit GitHub 仓库](https://github.com/docker/swarmkit)
