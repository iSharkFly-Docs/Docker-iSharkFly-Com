---
title: Docker 加固镜像
description: 安全、最小化且生产就绪的基础镜像
---

# Docker 加固镜像

Docker 加固镜像（DHI）提供由 Docker 维护的最小化、安全且生产就绪的容器镜像、Helm charts 和系统软件包。
旨在减少漏洞并简化合规性，DHI 可以轻松集成到您现有的基于 Docker 的工作流程中，几乎不需要任何重新配置。

DHI 提供以下三种订阅方案。

| 功能 | 社区版 | 精选版 | 企业版 |
|---|---|---|---|
| 加固、最小化镜像 | ✅ | ✅ | ✅ |
| 近零 CVE | ✅ | ✅ | ✅ |
| 可验证的 SBOM 和 SLSA Build L3 证明 | ✅ | ✅ | ✅ |
| 完整、未抑制的 CVE 可见性 | ✅ | ✅ | ✅ |
| 直接采用，无需工作流更改 | ✅ | ✅ | ✅ |
| Apache 2.0 授权的完整开源镜像目录 | ✅ | ✅ | ✅ |
| 使用 Docker 加固系统软件包构建 | ✅ | ✅ | ✅ |
| Docker 发布补丁的上游节奏 | ✅ | ✅ | ✅ |
| FIPS/STIG 变体 | ❌ | ✅ | ✅ |
| 关键 CVE 修复 < 7 天，提供 SLA 支持的持续修补 | ❌ | ✅ | ✅ |
| 自定义 | ❌ | ✅ 最多 5 个 | ✅ 无限制 |
| 访问加固系统软件包存储库 | ❌ | ❌ | ✅ |
| 完整目录访问权限 | ❌ | ❌ | ✅ |
| 扩展生命周期支持附加组件 | ❌ | ❌ | ✅ +5 年加固更新 |

有关定价和更多详细信息，请参阅 [Docker 加固镜像订阅对比](https://www.docker.com/products/hardened-images/#compare)。

## 社区版功能

DHI 的核心功能在 Apache 2.0 授权下免费使用、共享和构建。

- [近零 CVE](/dhi/explore/security-concepts/cves)：持续扫描和修补以保持最少的已知漏洞
- [Distroless 变体](/dhi/explore/security-concepts/distroless)：删除不必要的组件，将攻击面减少高达 95%
- 非 root 执行：容器默认以非 root 用户身份运行
- [加固系统软件包](/dhi/how-to/hardened-packages)：从源代码构建的系统软件包，经过加密签名并由 Docker 验证
- [SLSA Build Level 3 证明](/dhi/explore/security-concepts/slsa)、[签名的 SBOM](/dhi/explore/security-concepts/sbom)、[VEX 声明](/dhi/explore/security-concepts/vex)以及每个镜像的[加密签名](/dhi/explore/security-concepts/signatures)
- 基于 Alpine 和 Debian 构建，提供 [glibc 和 musl 变体](/dhi/explore/security-concepts/glibc-musl)；提供开发和运行时镜像变体
- 适用于现有的 Docker 工作流程、CI/CD 管道和工具，无需重新配置
- [Helm charts](/dhi/how-to/helm)：Docker 提供的 chart，从上游源构建，经过 DHI 兼容性测试，并作为 OCI 工件在 DHI 目录中提供；包括 SLSA Level 3 证明、SBOM 和加密签名

## 精选版和企业版功能

适用于具有严格安全或合规性要求的组织：

- 关键和高严重性 CVE 修复的 [7 天 SLA](https://docs.docker.com/go/dhi-sla/)
- [支持 FIPS](/dhi/explore/security-concepts/fips) 和[支持 STIG](/dhi/explore/security-concepts/stig) 的合规性变体
- [自定义](/dhi/how-to/customize)：添加软件包、工具、证书和配置（精选版最多 5 个，企业版无限制）
- [企业软件包存储库](/dhi/how-to/hardened-packages)访问权限和完整目录访问权限（企业版）
- 扩展生命周期支持：EOL 后的安全补丁、更新的 SBOM、证明和签名（企业版附加组件）

## 浏览文档

浏览以下部分以开始使用 Docker 加固镜像，将其集成到您的工作流程中，并了解是什么使它们安全且企业就绪。

- [快速入门](/dhi/get-started)：按照分步指南探索和运行 Docker 加固镜像。
- [探索](/dhi/explore/)：了解什么是 Docker 加固镜像、它们是如何构建的，以及它们与典型基础镜像的区别。
- [操作指南](/dhi/how-to/)：使用、验证、扫描和迁移到 Docker 加固镜像的分步指南。
- [安全概念](/dhi/explore/security-concepts/)：了解使 Docker 加固镜像生产就绪的安全供应链原则。
- [工具](/dhi/tools/)：使用 Docker Hub、CLI、MCP 服务器或 Terraform 浏览和管理 Docker 加固镜像。
- [资源和反馈](/dhi/resources)：指南、GitHub 存储库、社区频道以及如何提供反馈。
- [发行说明](/dhi/release-notes/platform)：Docker 加固镜像的新功能、改进和变更。
- [CLI 参考](/reference/cli/docker/dhi/)：查找用于浏览、镜像和自定义 Docker 加固镜像的命令和选项。
