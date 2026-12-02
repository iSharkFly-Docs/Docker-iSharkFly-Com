---
title: 安全概念
description: 了解 Docker Hardened Images 背后的核心概念，包括安全元数据、漏洞管理、镜像结构和验证。
---

# 安全概念

Docker Hardened Images (DHIs) 建立在安全软件供应链实践的基础之上。本节解释了该基础背后的核心概念，从签名认证和不可变摘要到 SLSA 和 VEX 等标准。

如果你想了解 Docker Hardened Images 如何支持合规性、透明性和安全性，请从这里开始。


## 安全元数据和认证

- [认证](/dhi/explore/security-concepts/attestations): 查看每个 Docker Hardened Image 包含的完整签名认证集，例如 SBOM、VEX、构建溯源和扫描结果。
- [软件物料清单 (SBOMs)](/dhi/explore/security-concepts/sbom): 了解什么是 SBOM、为什么它们很重要，以及 Docker Hardened Images 如何包含签名的 SBOM 以支持透明性和合规性。
- [软件构件供应链级别 (SLSA)](/dhi/explore/security-concepts/slsa): 了解 Docker Hardened Images 如何符合 SLSA 构建级别 3，以及如何验证溯源以实现安全、防篡改的构建。
- [镜像溯源](/dhi/explore/security-concepts/provenance): 了解构建溯源元数据如何帮助追踪 Docker Hardened Images 的来源并支持符合 SLSA。

## 合规标准

- [FIPS](/dhi/explore/security-concepts/fips): 了解 Docker Hardened Images 如何通过使用经过验证的加密模块并为合规审计提供签名认证来支持 FIPS 140。
- [STIG](/dhi/explore/security-concepts/stig): 了解 Docker Hardened Images 如何提供符合 STIG 要求的容器镜像，并为政府和企业合规要求提供可验证的安全扫描认证。
- [CIS 基准](/dhi/explore/security-concepts/cis): 了解 Docker Hardened Images 如何帮助你满足互联网安全中心 (CIS) Docker 基准对安全容器配置和部署的要求。

## 漏洞和风险管理

- [常见漏洞和暴露 (CVEs)](/dhi/explore/security-concepts/cves): 了解什么是 CVE、Docker Hardened Images 如何减少暴露，以及如何使用流行工具扫描镜像中的漏洞。
- [漏洞可利用性交换 (VEX)](/dhi/explore/security-concepts/vex): 了解 VEX 如何通过识别 Docker Hardened Images 中哪些漏洞实际上是可利用的，来帮助你优先处理真正的风险。
- [软件供应链安全](/dhi/explore/security-concepts/sscs): 了解 Docker Hardened Images 如何通过签名元数据、溯源和最小攻击面来保护你的软件供应链的每个阶段。
- [安全软件开发生命周期 (SSDLC)](/dhi/explore/security-concepts/ssdlc): 了解 Docker Hardened Images 如何通过与扫描、签名和调试工具集成来支持安全的 SDLC。

## 镜像结构和行为

- [Distroless 镜像](/dhi/explore/security-concepts/distroless): 了解 Docker Hardened Images 如何使用 distroless 变体来最小化攻击面并删除不必要的组件。
- [Docker Hardened Images 中的 glibc 和 musl 支持](/dhi/explore/security-concepts/glibc-musl): 比较 DHI 的 glibc 和 musl 变体，为你的应用程序的兼容性、大小和性能需求选择正确的基础镜像。
- [镜像不可变性](/dhi/explore/security-concepts/immutability): 了解镜像摘要、只读容器和签名元数据如何确保 Docker Hardened Images 防篡改且不可变。
- [镜像加固](/dhi/explore/security-concepts/hardening): 了解 Docker Hardened Images 如何为安全而设计，具有最少的组件、非 root 执行和默认安全的配置。

## 验证和可追溯性

- [摘要](/dhi/explore/security-concepts/digests): 了解如何使用不可变镜像摘要来保证一致性并验证你正在运行的确切 Docker Hardened Image。
- [代码签名](/dhi/explore/security-concepts/signatures): 了解 Docker Hardened Images 如何使用 Cosign 进行加密签名，以验证真实性、完整性和安全溯源。
