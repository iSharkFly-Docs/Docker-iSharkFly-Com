---
title: Docker 加固镜像发布说明
description: 了解 Docker 加固镜像的最新功能和更改
---

# Docker 加固镜像发布说明

此页面包含有关 Docker 加固镜像 (DHI) 平台的新功能、改进和更改的信息。发布说明按
季度汇总，仅包含值得注意的产品更改。

## Q4 2026

2026 年第四季度发布的新功能和增强功能。

- 欧盟数据驻留（早期访问）：Docker 可以在欧盟区域提供您的 DHI
  订阅。当您的订阅在欧盟区域时，
  Docker 将您的镜像和自定义镜像存储在欧盟。有关更多
  信息，请参见[欧盟数据驻留](/dhi/explore/eu-region)。

## Q3 2026

2026 年第三季度发布的新功能和增强功能。

- DHI MCP 服务器：DHI 目录现在可以通过 `https://dhi.io/mcp` 的远程 MCP 服务器访问。连接任何支持 MCP 的 AI 助手以搜索
  仓库、检查镜像元数据、检索 SBOM、检查 CVE 和管理
  镜像，使用自然语言。有关更多信息，请参见[使用 DHI MCP
  服务器](/dhi/tools/mcp)。
- DHI API：Docker 加固镜像的 VEX 声明和被抑制的 CVE 现在可以
  通过 DHI GraphQL API 按摘要查询。有关更多
  信息，请参见[使用 DHI API](/dhi/tools/api)。
- DHI webhook 负载：镜像的 Docker 加固镜像仓库上的 Webhook
  现在包含一个 `dhi_metadata` 对象，描述漏洞修复、
  包更改和构建之间的配置更改。有关更多
  信息，请参见[使用
  webhook 自动同步](/dhi/how-to/mirror#automate-syncing-with-webhooks)。

## Q2 2026

2026 年第二季度发布的新功能和增强功能。

- Debian 加固系统包：增加了对基于 Debian 的 Docker
  加固系统包 (HSP) 的支持，包括用于对
  Debian HSP 仓库进行身份验证的新 CLI 工作流。
- Mend.io 扫描器集成：Mend.io 现在是用于使用
  DHI VEX 数据的受支持扫描器。
- Black Duck 扫描器集成：Black Duck 现在是用于使用
  DHI VEX 数据的受支持扫描器。
- DHI Select 自助购买：DHI Select 现在可通过 Docker 网站直接自助
  购买。
- 批量自定义：通过 Docker Hub UI 和 CLI 在单个
  操作中将自定义应用于多个镜像。
- Terraform 提供程序：使用官方 Terraform 提供程序管理 DHI 资源，包括自定义和
  镜像。

## Q1 2026

2026 年第一季度发布的新功能和增强功能。

- Docker 加固系统包 (HSP)：宣布 Docker 加固系统
  包，这是一个新产品，提供单独加固的包，用于
  您自己的基础镜像。有关更多信息，请参见[公告博客
  文章](https://www.docker.com/blog/announcing-docker-hardened-system-packages/)。
- Wiz 扫描器集成：Wiz 现在是用于使用 DHI VEX
  数据的受支持扫描器。

## Q4 2025

2025 年第四季度发布的新功能和增强功能。

- Docker 加固镜像社区（免费）：Docker 加固镜像现在
  通过社区订阅层面向每个开发人员提供。
  订阅层现在是社区、Select 和 Enterprise。有关更多
  信息，请参见[公告博客
  文章](https://www.docker.com/blog/docker-hardened-images-for-every-developer/)。
- SRLabs 的独立安全验证：SRLabs 发布了 Docker 加固镜像的独立
  安全验证。请参见
  [验证公告](https://www.docker.com/blog/docker-hardened-images-security-independently-validated-by-srlabs/)。
- DHI 的 Docker Scout 评分：Docker Scout 镜像评分现在考虑了
  DHI 提供的安全改进。
- Trivy VEX 仓库：DHI 的 VEX 数据在与 Trivy 兼容的 OCI
  VEX 仓库中发布，使 Trivy 和其他扫描器更容易使用。
- Docker Scout DHI 策略：新的 Docker Scout 策略，评估镜像是否
  使用 Docker 加固镜像。
- 加固 Helm chart（Beta）：Docker 加固 Helm Chart 的 Beta 版本。有关更多
  信息，请参见[公告博客
  文章](https://www.docker.com/blog/docker-hardened-images-helm-charts-beta/)。
- 镜像 UX：在 Docker Hub 中更新了镜像体验，具有刷新的
  UI 和更清晰的流程。

## Q3 2025

2025 年第三季度发布的新功能和增强功能。

- 下一代演进版本：一个主要版本，引入了自定义、
  FedRAMP 就绪镜像、AI 迁移代理和更深入的扫描器集成。
  请参见[公告博客
  文章](https://www.docker.com/blog/the-next-evolution-of-docker-hardened-images/)
  和 [FedRAMP 合规性博客
  文章](https://www.docker.com/blog/fedramp-compliance-with-hardened-images/)。
- DHI 自定义：直接从 Docker Hub UI 自定义 DHI 镜像，
  可选择在基础
  加固镜像之上添加包、文件和配置。
- AI 迁移代理：AI 辅助的 Dockerfile 迁移，帮助将现有
  Dockerfile 转换为使用 Docker 加固镜像。
- CIS 合规性证明：CIS 基准合规性证明现在
  包含在 DHI 镜像中。
- STIG 变体：用于美国国防部
  合规用例的 STIG 加固镜像变体。

## Q2 2025

2025 年第二季度发布的新功能和增强功能。

- Docker 加固镜像启动：Docker 宣布 Docker 加固镜像，这是由
  Docker 维护的一系列新的安全、最小且生产就绪的容器镜像。有关更多信息，请参见[启动博客
  文章](https://www.docker.com/blog/introducing-docker-hardened-images/)。
- FIPS 变体：Docker 加固镜像的 FIPS 验证镜像变体。
