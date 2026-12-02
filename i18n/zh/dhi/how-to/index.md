---
title: 操作指南
description: 使用 Docker 强化镜像的分步指导，从发现到治理。
---

# 操作指南

本节提供了使用 Docker 强化镜像（DHI）的实用的、基于任务的指导。无论您是第一次评估 DHI，还是将它们集成到生产 CI/CD 流水线中，这些主题都涵盖了采用过程中的关键任务：发现、采用、验证和治理。

这些主题围绕使用 DHI 的典型生命周期组织，但您可以根据具体的工作流程按需使用它们。

浏览下面与您当前需求匹配的主题。

## 发现

探索 DHI 目录中可用的镜像和元数据。

- [搜索和评估 Docker 强化镜像](/dhi/how-to/search-evaluate)：了解如何在 DHI 目录中查找和比较镜像仓库、变体和元数据。

## 采用

镜像受信任的镜像，根据需要进行自定义，并集成到您的工作流程中。

- [开始使用 DHI Select 和 Enterprise](/dhi/how-to/select-enterprise)：了解如何镜像仓库、自定义镜像以及通过 DHI Select 和 Enterprise 订阅访问合规性变体。
- [镜像 Docker 强化镜像仓库](/dhi/how-to/mirror)：了解如何将镜像镜像到您组织的命名空间，并可选择将其推送到另一个私有注册表。
- [自定义 Docker 强化镜像或 chart](/dhi/how-to/customize)：了解如何自定义 Docker 强化镜像和 chart。
- [使用强化的系统软件包](/dhi/how-to/hardened-packages)：了解如何在您的镜像中使用 Docker 的强化系统软件包。
- [使用 Docker 强化镜像](/dhi/how-to/use)：了解如何在 Dockerfile、CI 流水线和标准开发工作流程中拉取、运行和引用 Docker 强化镜像。
- [使用 Docker 强化镜像 chart](/dhi/how-to/helm)：了解如何使用 Docker 强化镜像 chart。

## 验证

检查签名、SBOM 和来源，并扫描漏洞。

- [验证 Docker 强化镜像或 chart](/dhi/how-to/verify)：使用 Docker Scout 或 cosign 验证 Docker 强化镜像和 chart 的已签名证明，如 SBOM、来源和漏洞数据。
- [扫描 Docker 强化镜像](/dhi/how-to/scan)：了解如何使用 Docker Scout、Grype 或 Trivy 扫描 Docker 强化镜像以查找已知漏洞。
- [查询 Docker 强化镜像的 VEX](/dhi/how-to/vex-api)：使用 DHI GraphQL API 按摘要大规模获取 Docker 强化镜像的 VEX 声明和已抑制的 CVE。

## 治理

实施策略以维护安全性和合规性。

- [将 Docker 强化镜像策略应用于您的镜像](/dhi/how-to/policies)：了解如何使用 Docker Scout CLI 使您自己的镜像符合 Docker 强化镜像的安全性和合规性标准。

## 故障排除

- [故障排除](/dhi/how-to/troubleshoot)：解决构建、运行或调试 Docker 强化镜像时的常见问题，例如非 root 行为、缺少 shell 和端口访问。
