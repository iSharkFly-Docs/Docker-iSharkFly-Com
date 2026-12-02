---
title: Docker Scout 发布说明
description: 了解 Docker Scout 的最新功能
---

# Docker Scout 发布说明

<!-- vale Docker.We = NO -->

本页面包含有关 Docker Scout 版本中的新功能、改进、已知问题和错误修复的信息。这些发布说明涵盖 Docker Scout 平台，包括仪表板。有关 CLI 发布说明，请参阅
[Docker Scout CLI 发布说明](/scout/release-notes/cli)。

## Q2 2026

### 2026-09-01

以下 Docker Scout 功能已停用：

- 通知：关于新披露的 CVE 的产品内通知和电子邮件通知。
  将 `docker scout cves` 或 `docker scout policy` 集成到您的 CI 管道中，
  以在没有推送通知的情况下显示漏洞和策略结果。
- 原生 Amazon ECR 集成：ECR 仍然支持使用
  [`docker scout watch`](/scout/integrations/registry) 进行持续轮询，
  或通过将 Scout 集成到您的 CI 管道中来实现。
- 原生 Azure Container Registry 集成：ACR 仍然支持使用
  与 ECR 相同的选项。
- 仪表板中的策略页面：`docker scout policy`
  命令替代了此功能，并提供更多评估策略的选项。您可以在本地、CI 中、
  针对自定义 Rego 策略或使用 OCI 包运行评估。请参阅[评估策略](/scout/policy/local)。
- SonarQube 集成。

### 2026-07-30

以下 Docker Scout 功能已停用：

- Slack 集成：将 `docker scout cves` 或 `docker scout policy`
  集成到您的 CI 管道中，以在没有推送通知的情况下显示漏洞和策略结果。

### 2026-07-01

以下 Docker Scout 功能已停用：

- 健康评分和 Scout Everywhere：Docker Hub 和 Docker Desktop 不再显示
  健康评分或始终在线的 Scout 体验。使用 `docker scout quickview` 
  获取快速的漏洞和策略摘要。这与 `docker scout policy`、
  `docker scout quickview` 和 `docker scout compare` 在本地报告的健康评分无关。请参阅
  [健康评分](/scout/policy/local#health-score)。
- Sysdig 集成：Sysdig 运行时环境集成已被移除。
- GitHub 源代码管理集成：迁移到 GitHub Dependabot 以进行基础镜像更新，
  并使用 `--provenance=mode=max` 构建以实现镜像到源代码的链接。

以下功能已弃用，将于 2026 年 7 月 30 日停用：

- Slack 集成：向 Slack 频道发送漏洞和策略合规性通知。

以下功能已弃用，将于 2026 年 9 月 1 日停用：

- 通知：关于新披露的 CVE 的产品内通知和电子邮件通知。
- Amazon ECR 集成：自动分析推送到 ECR 注册表的镜像。
- Azure Container Registry 集成：自动分析推送到 ACR 注册表的镜像。
- 仪表板中的策略页面：在 Docker Scout 仪表板中提供可视化界面以跟踪策略合规性。
- SonarQube 集成。

## Q4 2024

2024 年第四季度发布的新功能和增强功能。

### 2024-10-09

策略评估已从早期访问升级到正式可用。

Docker Scout 仪表板 UI 更改：

- 在 Docker Scout 仪表板上，选择策略卡现在会打开策略详细信息页面，
  而不是策略结果页面。
- 策略结果页面和策略详细信息侧面板现在是只读的。
  策略操作（编辑、禁用、删除）现在可从策略详细信息页面访问。

## Q3 2024

2024 年第三季度发布的新功能和增强功能。

### 2024-09-30

在此版本中，我们更改了自定义策略的工作方式。以前，自定义策略是通过复制
开箱即用的策略创建的。现在，您可以通过编辑**策略类型**（作为模板）中的
默认策略来自定义策略。Docker Scout 中的默认策略也基于这些类型实现。

有关更多信息，请参阅[策略类型](/scout/policy/#policy-types)。

### 2024-09-09

此版本更改了 Docker Scout 中健康评分的计算方式。健康评分计算现在会考虑
您为组织配置的可选策略和自定义策略。

这意味着，如果您已启用、禁用或自定义任何默认策略，Docker Scout 现在将
在计算组织镜像的健康评分时考虑这些策略。

如果您尚未为组织启用 Docker Scout，健康评分计算将基于开箱即用的策略。

### 2024-08-13

此版本更改了开箱即用的策略，以与用于评估 Docker Scout 健康评分的策略配置保持一致。

现在的默认开箱即用策略是：

- **无高知名度漏洞**
- **无可修复的严重或高危漏洞**
- **已批准的基础镜像**
- **默认非 root 用户**
- **供应链认证**
- **最新的基础镜像**
- **无 AGPL v3 许可证**

这些策略的配置现在与用于计算健康评分的配置相同。以前，开箱即用的策略
与健康评分策略具有不同的配置。

## Q2 2024

2024 年第二季度发布的新功能和增强功能。

### 2024-06-27

此版本在 Docker Scout 仪表板中引入了对**例外**的初步支持。例外允许您使用
VEX 文档抑制在镜像中发现的漏洞（误报）。将 VEX 文档作为认证附加到镜像，
或将其嵌入到镜像文件系统中，Docker Scout 将自动检测 VEX 声明并将其纳入
镜像分析结果中。

新的[例外页面](https://scout.docker.com/reports/vex/)列出了影响组织中
镜像的所有例外。您还可以转到 Docker Scout 仪表板中的镜像视图，查看适用于
给定镜像的所有例外。

有关更多信息，请参阅[管理漏洞例外](/scout/explore/exceptions)。

### 2024-05-06

新的 HTTP 端点，允许您使用 Prometheus 从 Docker Scout 抓取数据，
以使用 Grafana 创建自己的漏洞和策略仪表板。
有关更多信息，请参阅 [Docker Scout 指标导出器](/scout/explore/metrics-exporter)。

## Q1 2024

2024 年第一季度发布的新功能和增强功能。

### 2024-03-29

**无高知名度漏洞**策略现在报告 `xz` 后门漏洞 
[CVE-2024-3094](https://scout.docker.com/v/CVE-2024-3094)。Docker 组织中
包含带有后门的 `xz/liblzma` 版本的任何镜像都将不符合**无高知名度漏洞**策略。

### 2024-03-20

**无可修复的严重或高危漏洞**策略现在支持**仅可修复漏洞**配置选项，
允许您决定是否仅标记具有可用修复版本的漏洞。

### 2024-03-14

**所有严重漏洞**策略已被移除。**无可修复的严重或高危漏洞**策略提供类似的功能，
并将在未来进行更新以允许更广泛的自定义，使现已移除的**所有严重漏洞**策略变得多余。

### 2024-01-26

**Azure Container Registry** 集成已从
[早期访问](/release-lifecycle#early-access-ea) 升级到
[正式可用](/release-lifecycle#general-availability-ga)。

有关更多信息和设置说明，请参阅集成 Azure Container Registry。

### 2024-01-23

新的**已批准的基础镜像**策略，允许您限制构建中允许使用的基础镜像。
您可以使用模式定义允许的基础镜像。镜像引用不匹配指定模式的基础镜像
会导致策略失败。

### 2024-01-12

新的**默认非 root 用户**策略，标记默认情况下会以具有完全系统管理权限的
 `root` 超级用户身份运行的镜像。为镜像指定非 root 默认用户可以帮助
增强运行时安全性。

### 2024-01-11

[Beta](/release-lifecycle#beta) 版发布了新的 GitHub 应用程序，用于将 
Docker Scout 与您的源代码管理集成，以及帮助您改进策略合规性的修复功能。

修复是 Docker Scout 的新功能，根据策略评估结果提供上下文相关的建议操作，
说明如何改进合规性。

GitHub 集成增强了修复功能。启用集成后，Docker Scout 能够将分析结果连接
到源代码。这种关于镜像如何构建的额外上下文用于生成更好、更精确的建议。

有关 Docker Scout 可以提供哪些类型的建议以帮助您改进策略合规性的更多信息，
请参阅使用仪表板。

有关如何在源代码仓库上授权 Docker Scout GitHub 应用程序的更多信息，
请参阅将 Docker Scout 与 GitHub 集成。

## Q4 2023

2023 年第四季度发布的新功能和增强功能。

### 2023-12-20

**Azure Container Registry** 集成已从
[Beta](/release-lifecycle#beta) 升级到
[早期访问](/release-lifecycle#early-access-ea)。

有关更多信息和设置说明，请参阅集成 Azure Container Registry。

### 2023-12-06

新的 [SonarQube](https://www.sonarsource.com/products/sonarqube/) 集成
及相关策略。SonarQube 是一个用于持续检查代码质量的开源平台。
此集成允许您将 SonarQube 的质量门作为 Docker Scout 中的策略评估添加。
启用集成，推送您的镜像，并在新的 **SonarQube 质量门通过**策略中查看
 SonarQube 质量门条件。

### 2023-12-01

[Beta](/release-lifecycle#beta) 版发布了新的 **Azure Container 
Registry** (ACR) 集成，允许 Docker Scout 自动拉取和分析 ACR 仓库中的镜像。

要了解有关集成及如何开始的更多信息，请参阅集成 Azure Container Registry。

### 2023-11-21

新的**可配置策略**功能，使您能够根据自己的偏好调整开箱即用的策略，
或者如果它们不完全符合您的需求，则完全禁用它们。您可以为组织调整策略的
一些示例包括：

- 更改与漏洞相关的策略使用的严重性阈值
- 自定义"高知名度漏洞"列表
- 添加或删除要标记为"copyleft"的软件许可证

有关更多信息，请参阅可配置策略。

### 2023-11-10

新的**供应链认证**策略，帮助您跟踪镜像是否使用 SBOM 和来源认证构建。
向镜像添加认证是改进供应链行为的良好第一步，通常也是做更多工作的先决条件。

### 2023-11-01

新的**无高知名度漏洞**策略，确保您的制品免受公认为具有高风险的精选漏洞列表的影响。

### 2023-10-04

这标志着 Docker Scout 的正式可用 (GA) 版本发布。

此版本包含以下新功能：

- [策略评估](#policy-evaluation)（早期访问）
- [Amazon ECR 集成](#amazon-ecr-integration)
- [Sysdig 集成](#sysdig-integration)
- [JFrog Artifactory 集成](#jfrog-artifactory-integration)

#### 策略评估

策略评估是一项早期访问功能，可帮助您确保软件完整性并跟踪制品随时间的表现。
此版本附带四个开箱即用的策略，默认情况下为所有组织启用。

- **基础镜像未更新**评估基础镜像是否过时并需要更新。最新的基础镜像
  可帮助您确保环境的可靠性和安全性。
- **有修复的严重和高危漏洞**报告镜像中是否存在严重或高危严重性的漏洞，
  以及是否有可升级到的修复版本。
- **所有严重漏洞**查找镜像中发现的任何严重级别的漏洞。
- **使用 AGPLv3、GPLv3 许可证的包**帮助您捕获镜像中使用的可能不需要的
   copyleft 许可证。

您可以使用 Docker Scout 仪表板和 `docker scout policy` CLI 命令查看和评估
镜像的策略状态。有关更多信息，请参阅[策略评估文档](/scout/policy/)。

#### Amazon ECR 集成

新的 Amazon Elastic Container Registry (ECR) 集成为托管在 ECR 仓库中的
镜像启用镜像分析。

您使用预配置的 CloudFormation 堆栈模板设置集成，该模板在您的账户中引导
必要的 AWS 资源。Docker Scout 会自动分析您推送到注册表的镜像，
仅存储有关镜像内容的元数据，而不存储容器镜像本身。

集成提供了一个简单的流程，用于添加其他仓库、为特定仓库激活 Docker Scout
以及在需要时删除集成。要了解更多信息，请参阅 Amazon ECR 集成文档。

#### Sysdig 集成

新的 Sysdig 集成为您的 Kubernetes 运行时环境提供实时安全洞察。

启用此集成可帮助您解决和优先处理用于运行生产工作负载的镜像的风险。
它还通过使用 VEX 文档自动排除从未加载到内存中的程序中的漏洞，
帮助减少监控噪音。

有关更多信息，请参阅 [Scout 平台发布说明](#2026-07-01)。

#### JFrog Artifactory 集成

新的 JFrog Artifactory 集成可在 Artifactory 注册表上启用自动镜像分析。

集成涉及部署一个 Docker Scout Artifactory 代理，该代理轮询新镜像、
执行分析并将结果上传到 Docker Scout，同时保持镜像数据的完整性。

#### 已知限制

- 镜像分析仅适用于 Linux 镜像
- Docker Scout 无法处理压缩大小超过 12GB 的镜像
- 创建镜像 SBOM（镜像分析的一部分）的超时限制为 4 分钟
