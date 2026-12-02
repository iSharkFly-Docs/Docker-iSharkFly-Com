---
title: 软件构件供应链级别 (SLSA)
description: 了解 Docker Hardened Images 如何符合 SLSA 构建级别 3，以及如何验证溯源以实现安全、防篡改的构建。
---

# 软件构件供应链级别 (SLSA)

## 什么是 SLSA？

软件构件供应链级别 (SLSA) 是一个安全框架，旨在增强软件供应链的完整性和安全性。由 Google 开发并由开源安全基金会 (OpenSSF) 维护，SLSA 提供了一套指南和最佳实践，以防止篡改、提高完整性并保护软件项目中的包和基础设施。

SLSA 定义了[四个构建级别 (0-3)](https://slsa.dev/spec/latest/build-track-basics)，安全严格程度递增，重点关注构建溯源、源完整性和构建环境安全等领域。每个级别都建立在前一个级别之上，提供了实现更高级别软件供应链安全的结构化方法。

## 为什么 SLSA 很重要？

SLSA 对于现代软件开发至关重要，因为软件供应链的复杂性和相互关联性不断增加。供应链攻击（如 SolarWinds 漏洞）凸显了软件开发过程中的漏洞。通过实施 SLSA，组织可以：

- 确保构件完整性：验证软件构件在构建和部署过程中未被篡改。

- 增强构建溯源：维护软件构件如何以及何时产生的可验证记录，提供透明性和问责制。

- 保护构建环境：实施控制以保护构建系统免受未经授权的访问和修改。

- 缓解供应链风险：降低在软件供应链中引入漏洞或恶意代码的风险。

## 什么是 SLSA 构建级别 3？

SLSA 构建级别 3（加固构建）是 SLSA 框架中四个渐进级别中的最高级别。它引入了严格的要求，以确保软件构件以安全且可追溯的方式构建。要满足级别 3，构建必须：

- 完全自动化和脚本化以防止手动篡改
- 使用强制执行源和构建器身份验证的可信构建服务
- 生成签名的、防篡改的溯源记录，描述构件是如何构建的
- 捕获有关构建环境、源仓库和构建步骤的元数据

此级别提供了强有力的保证，即软件是在受控的、可审计的环境中从预期的源构建的，这显著降低了供应链攻击的风险。

## Docker Hardened Images 和 SLSA

Docker Hardened Images (DHIs) 是为现代生产环境专门构建的默认安全的容器镜像。每个 DHI 都经过加密签名，并符合 [SLSA 构建级别 3 标准](https://slsa.dev/spec/latest/build-track-basics#build-l3)，确保可验证的构建溯源和完整性。

通过将符合 SLSA 的 DHI 集成到你的开发和部署过程中，你可以：

- 实现更高的安全级别：使用满足严格安全标准的镜像，降低漏洞和攻击的风险。

- 简化合规性：利用内置功能（如签名的软件物料清单 (SBOM) 和漏洞例外 (VEX) 声明）来促进符合 FedRAMP 等法规。

- 增强透明性：访问有关每个镜像的组件和构建过程的详细信息，促进透明性和信任。

- 简化审计：利用可验证的构建记录和签名来简化安全审计和评估。

## 获取并验证 Docker Hardened Images 的 SLSA 溯源

每个 Docker Hardened Image (DHI) 都经过加密签名并包含认证。这些认证提供可验证的构建溯源并展示对 SLSA 构建级别 3 标准的遵守。

要获取并验证 DHI 的 SLSA 溯源，你可以使用 Docker Scout。

```console
$ docker scout attest get dhi.io/<image>:<tag> \
  --predicate-type https://slsa.dev/provenance/v0.2 \
  --verify
```

例如：

```console
$ docker scout attest get dhi.io/node:20.19-debian12 \
  --predicate-type https://slsa.dev/provenance/v0.2 \
  --verify
```

## 资源

有关 SLSA 定义和 Docker Build 的更多详细信息，请参阅 [SLSA 定义](/build/metadata/attestations/slsa-definitions)。
