---
title: FIPS
description: 了解 Docker Hardened Images 如何通过经过验证的加密模块支持 FIPS 140，帮助组织满足合规要求。
---

# FIPS

> **订阅：** Docker Hardened Images Select 或 Enterprise

## 什么是 FIPS 140？

[FIPS 140](https://csrc.nist.gov/publications/detail/fips/140/3/final) 是美国政府标准，定义了保护敏感信息的加密模块的安全要求。它广泛用于受监管的环境，例如政府、医疗保健和金融服务。

FIPS 认证由 [NIST 加密模块验证计划 (CMVP)](https://csrc.nist.gov/projects/cryptographic-module-validation-program) 管理，该计划确保加密模块满足严格的安全标准。

## 为什么 FIPS 合规性很重要

在许多必须保护敏感数据的受监管环境中，例如政府、医疗保健、金融和国防，FIPS 140 合规性是必需的或强烈推荐的。这些标准确保使用经过审查的可信算法在安全模块中执行加密操作。

使用依赖于经过验证的加密模块的软件组件可以帮助组织：

- 满足联邦和行业要求，例如 FedRAMP，它需要或强烈推荐经过 FIPS 140 验证的加密。
- 展示审计准备情况，提供基于标准的安全加密实践的可验证证据。
- 降低安全风险，通过阻止未批准或不安全的算法（例如 MD5）并确保跨环境的一致行为。

## Docker Hardened Images 如何支持 FIPS 合规性

虽然 Docker Hardened Images 对所有人可用，但 FIPS 变体需要付费的 Docker Hardened Images 订阅。

Docker Hardened Images (DHIs) 包含使用在 FIPS 140 下验证的加密模块的变体。这些镜像旨在通过包含符合标准的组件来帮助组织满足合规要求。

- FIPS 镜像变体使用已在 FIPS 140 下验证的加密模块。
- 这些变体由 Docker 构建和维护，以支持具有监管或合规需求的环境。
- Docker 提供记录使用经过验证的加密模块的签名测试认证。这些认证可以支持内部审计和合规报告。
- 熵源（用于加密操作的随机数生成）因基础镜像而异。基于 Debian 的镜像使用 OpenSSL 熵源，而基于 Alpine 的镜像从主机内核获取熵。

> [!NOTE]
>
> 使用 FIPS 镜像变体有助于满足合规要求，但不会使应用程序或系统完全合规。合规性取决于如何在更广泛的系统中集成和使用镜像。

## 识别支持 FIPS 的镜像

支持 FIPS 的 Docker Hardened Images 在 Docker Hardened Images 目录中标记为 **FIPS** 合规。

要查找具有 FIPS 镜像变体的 DHI 仓库，请[搜索目录](/dhi/how-to/search-evaluate)并：

- 在目录页面上使用 **Compliance** 过滤器并选择 **FIPS**
- 在各个镜像列表中查找 **FIPS** 合规

这些指示器可帮助你快速找到支持基于 FIPS 的合规需求的仓库。包含 FIPS 支持的镜像变体将具有以 `-fips` 结尾的标签，例如 `3.13-fips`。

## 使用 FIPS 变体

要使用 FIPS 变体，你必须[镜像](/dhi/how-to/mirror)仓库，然后从镜像的仓库中拉取 FIPS 镜像。

## 查看 FIPS 认证

Docker Hardened Images 的 FIPS 变体包含一个 FIPS 认证，其中列出了镜像中包含的实际加密模块。

你可以使用 Docker Scout CLI 检索和检查 FIPS 认证：

```console
$ docker scout attest get \
  --predicate-type https://docker.com/dhi/fips/v0.1 \
  --predicate \
  dhi.io/<image>:<tag>
```

例如：

```console
$ docker scout attest get \
  --predicate-type https://docker.com/dhi/fips/v0.1 \
  --predicate \
  dhi.io/python:3.13-fips
```

认证输出是一个 JSON 数组，描述了镜像中包含的加密模块及其合规状态。例如：

```json
[
  {
    "certification": "CMVP #4985",
    "certificationUrl": "https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4985",
    "name": "OpenSSL FIPS Provider",
    "package": "pkg:dhi/openssl-provider-fips@3.1.2",
    "standard": "FIPS 140-3",
    "status": "active",
    "sunsetDate": "2030-03-10",
    "version": "3.1.2"
  }
]
```
