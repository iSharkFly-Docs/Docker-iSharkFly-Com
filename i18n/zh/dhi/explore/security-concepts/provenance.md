---
title: 镜像溯源
description: 了解构建溯源元数据如何帮助追踪 Docker Hardened Images 的来源并支持符合 SLSA。
---

# 镜像溯源

## 什么是镜像溯源？

镜像溯源是指追踪容器镜像的来源、作者身份和完整性的元数据。它回答了关键问题，例如：

- 这个镜像来自哪里？
- 谁构建了它？
- 它是否被篡改过？

溯源建立了一个保管链，帮助你验证你使用的镜像是受信任且可验证的构建过程的结果。

## 为什么镜像溯源很重要

溯源是保护软件供应链的基础。没有它，你会面临风险：

- 运行未经验证或恶意的镜像
- 未能满足内部或监管合规要求
- 失去对生成容器的组件和工作流程的可见性

有了可靠的溯源，你可以获得：

- 信任：知道你的镜像是真实且未更改的。
- 可追溯性：了解完整的构建过程和源输入。
- 可审计性：提供合规性和构建完整性的可验证证据。

溯源还支持自动化策略执行，是 SLSA（软件构件供应链级别）等框架的关键要求。

## Docker Hardened Images 如何支持溯源

Docker Hardened Images (DHIs) 在设计时内置了溯源，帮助你采用默认安全的实践并满足供应链安全标准。

### 认证

DHI 包含[认证](/dhi/explore/security-concepts/attestations)——机器可读的元数据，描述镜像是如何、何时以及在哪里构建的。这些使用 [in-toto](https://in-toto.io/) 等行业标准生成，并与 [SLSA 溯源](https://slsa.dev/spec/v1.0/provenance/)保持一致。

认证允许你：

- 验证构建遵循了预期的步骤
- 确认输入和环境满足策略
- 跨系统和阶段追踪构建过程

### 代码签名

每个 Docker Hardened Image 都经过加密[签名](/dhi/explore/security-concepts/signatures)并与其摘要一起存储在注册表中。这些签名是真实性的可验证证明，并与 `cosign`、Docker Scout 和 Kubernetes 准入控制器等工具兼容。

通过镜像签名，你可以：

- 确认镜像是由 Docker 发布的
- 检测镜像是否已被修改或重新发布
- 在 CI/CD 或生产部署中执行签名验证

## 其他资源

- [溯源认证](/build/metadata/attestations/slsa-provenance)
- [镜像签名](/dhi/explore/security-concepts/signatures)
- [认证概述](/dhi/explore/security-concepts/attestations)
