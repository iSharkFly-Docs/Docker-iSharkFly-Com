---
title: 认证
description: 查看每个 Docker Hardened Image 包含的完整签名认证集，例如 SBOM、VEX、构建溯源和扫描结果。
---

# 认证

Docker Hardened Images (DHIs) 和 chart 包含全面的、签名的安全认证，用于验证镜像的构建过程、内容和安全态势。这些认证是安全软件供应链实践的核心部分，帮助用户验证镜像是否可信且符合策略。

## 什么是认证？

认证是一个签名声明，提供关于镜像或 chart 的可验证信息，例如它是如何构建的、里面包含什么，以及它通过了哪些安全检查。认证通常使用 Sigstore 工具（如 Cosign）进行签名，使其具有防篡改性和加密可验证性。

认证遵循标准化格式（如 [in-toto](https://in-toto.io/)、[CycloneDX](https://cyclonedx.org/) 和 [SLSA](https://slsa.dev/)），并作为符合 OCI 的元数据附加到镜像或 chart。它们可以在镜像构建期间自动生成，或手动添加以记录额外的测试、扫描结果或自定义溯源。

## 为什么认证很重要？

认证通过以下方式为软件供应链提供关键的可见性：

- 记录镜像*包含什么*（例如，SBOM）
- 验证它*如何构建*（例如，构建溯源）
- 捕获它*通过或未通过的安全扫描*（例如，CVE 报告、秘密扫描、测试结果）
- 帮助组织执行合规性和安全策略
- 支持运行时信任决策和 CI/CD 策略门禁

它们对于满足 SLSA 等行业标准至关重要，并通过使构建和安全数据透明且可验证，帮助团队降低供应链攻击的风险。

## Docker Hardened Images 和 chart 如何使用认证

所有 DHI 和 chart 都使用 [SLSA 构建级别 3](https://slsa.dev/spec/latest/levels) 实践构建，每个镜像变体都会发布一整套签名认证。这些认证允许用户：

- 验证镜像或 chart 是在安全环境中从受信任的源构建的
- 以多种格式查看 SBOM 以了解组件级别的详细信息
- 查看扫描结果以检查漏洞或嵌入的秘密
- 确认每个镜像的构建和部署历史

认证会自动发布并与每个 DHI 和 chart 关联。它们可以使用 [Docker Scout](/dhi/how-to/verify) 或 [Cosign](https://docs.sigstore.dev/cosign/overview) 等工具进行检查，并可供 CI/CD 工具或安全平台使用。

## 镜像认证

虽然每个 DHI 变体都包含一组认证，但认证可能因镜像变体而异。例如，某些镜像可能包含 STIG 扫描认证。下表列出了可能包含在 DHI 中的认证；实际集合因镜像变体而异。要查看特定镜像变体可用的认证（包括特定的谓词类型 URI），请使用 Docker Scout：

```console
$ docker scout attest list dhi.io/<image>:<tag>
```

有关更多详细信息，请参阅[验证镜像认证](/dhi/how-to/verify#verify-image-attestations)。

**在 EU 区域可用**列仅适用于你的组织的 DHI 订阅在 EU 区域的情况。它显示了该区域中镜像仓库可用的认证。有关详细信息，请参阅 [EU 数据驻留](/dhi/explore/eu-region#attestations-in-the-eu-region)。

| 认证类型                   | 描述                                                                                                                                                                                                                             | 在 EU 区域可用              |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| CycloneDX SBOM            | [CycloneDX](https://cyclonedx.org/) 格式的软件物料清单，列出组件、库和版本。                                                                                                                                                      | 否                         |
| STIG 扫描                 | STIG 扫描的结果，输出为 HTML 和 XCCDF 格式。                                                                                                                                                                                      | 是                         |
| CVE（In-Toto 格式）       | 基于软件包和发行版扫描影响镜像组件的已知漏洞 (CVE) 列表。                                                                                                                                                                         | 否                         |
| VEX                       | [漏洞可利用性交换 (VEX)](https://openvex.dev/) 文档，用于识别不适用于该镜像的漏洞并解释原因（例如，不可访问或不存在）。                                                                                                            | 否                         |
| Scout 溯源                | 由 Docker Scout 生成的溯源元数据，包括源 Git 提交、构建参数和环境详细信息。                                                                                                                                                       | 否                         |
| Scout SBOM                | 由 Docker Scout 生成并签名的 SBOM，包括额外的 Docker 特定元数据。                                                                                                                                                                 | 否                         |
| 秘密扫描                  | 扫描意外包含的秘密的结果，例如凭证、令牌或私钥。                                                                                                                                                                                   | 是                         |
| 测试                      | 针对镜像运行的自动化测试记录，例如功能检查或验证脚本。                                                                                                                                                                             | 是                         |
| 病毒扫描                  | 对镜像层执行的防病毒扫描结果。有关详细信息，请参阅[恶意软件扫描](/dhi/explore/malware-scanning)。                                                                                                                                  | 是                         |
| CVE（Scout 格式）         | 由 Docker Scout 生成的漏洞报告，列出已知的 CVE 和严重性数据。                                                                                                                                                                     | 否                         |
| SLSA 溯源                 | 描述镜像如何构建的标准 [SLSA](https://slsa.dev/) 溯源声明，包括构建工具、参数和源。                                                                                                                                               | 是                         |
| SLSA 验证摘要             | 指示镜像符合 SLSA 要求的摘要认证。                                                                                                                                                                                                | 是                         |
| SPDX SBOM                 | [SPDX](https://spdx.dev/) 格式的 SBOM，在开源生态系统中广泛采用。                                                                                                                                                                 | 是                         |
| FIPS 合规性               | 验证镜像使用 FIPS 140 验证的加密模块的认证。                                                                                                                                                                                       | 是                         |
| DHI 更新日志              | 记录镜像在不同版本间所做的更改。                                                                                                                                                                                                   | 是                         |
| DHI 镜像源                | 链接到包含用于构建镜像的所有材料的相应源镜像，包括软件包源代码、Git 仓库和本地文件，确保符合开源许可证要求。                                                                                                                       | 是                         |

## 软件包认证

除了镜像级别的认证外，Docker 加固软件包还包含自己的认证。这些软件包级别的认证为镜像中的各个软件包提供溯源和构建信息，允许你在粒度级别追踪供应链。

软件包认证包含与镜像认证类似的信息，例如 SLSA 溯源，显示每个软件包是如何构建的以及使用了哪些材料。你可以从镜像的认证中提取软件包信息，然后递归地检索软件包自己的认证。

有关如何访问和验证软件包认证的详细说明，请参阅[软件包认证](/dhi/how-to/hardened-packages#package-attestations)。

## Helm chart 认证

Docker Hardened Image (DHI) chart 还包括全面的签名认证，为你的 Kubernetes 部署提供透明性和验证。与 DHI 容器镜像一样，这些 chart 遵循 SLSA 构建级别 3 实践构建，并包含广泛的安全元数据。

DHI Helm chart 包含以下认证。要查看这些认证的特定谓词类型 URI，请使用 Docker Scout：

```console
$ docker scout attest list dhi.io/<chart>:<version>
```

有关更多详细信息，请参阅[使用 Docker Scout 验证 Helm chart 认证](/dhi/how-to/verify#verify-helm-chart-attestations-with-docker-scout)。

**在 EU 区域可用**列仅适用于你的组织的 DHI 订阅在 EU 区域的情况。它显示了该区域中镜像 Helm chart 可用的认证。有关详细信息，请参阅 [EU 数据驻留](/dhi/explore/eu-region#attestations-in-the-eu-region)。

| 认证类型                   | 描述                                                                                                                                                                                                                             | 在 EU 区域可用              |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| CycloneDX SBOM            | [CycloneDX](https://cyclonedx.org/) 格式的软件物料清单，列出 chart 本身以及 chart 引用的所有容器镜像和工具。                                                                                                                      | 否                         |
| CVE（In-Toto 格式）       | 影响 chart 引用的容器镜像和组件的已知漏洞 (CVE) 列表。                                                                                                                                                                            | 否                         |
| Scout 溯源                | 由 Docker Scout 生成的溯源元数据，包括 chart 源仓库、使用的构建镜像和构建参数。                                                                                                                                                   | 否                         |
| Scout SBOM                | 由 Docker Scout 生成并签名的 SBOM，包括 chart 及其引用的容器镜像，以及额外的 Docker 特定元数据。                                                                                                                                  | 否                         |
| 秘密扫描                  | 扫描 chart 包中意外包含的秘密的结果，例如凭证、令牌或私钥。                                                                                                                                                                       | 是                         |
| 测试                      | 针对 chart 运行的自动化测试记录，以验证功能和与引用镜像的兼容性。                                                                                                                                                                 | 是                         |
| 病毒扫描                  | 对 chart 包执行的防病毒扫描结果。有关详细信息，请参阅[恶意软件扫描](/dhi/explore/malware-scanning)。                                                                                                                              | 是                         |
| CVE（Scout 格式）         | 由 Docker Scout 生成的漏洞报告，列出 chart 引用镜像的已知 CVE 和严重性数据。                                                                                                                                                      | 否                         |
| SLSA 溯源                 | 描述 chart 如何构建的标准 [SLSA](https://slsa.dev/) 溯源声明，包括构建工具、源仓库、引用的镜像和构建材料。                                                                                                                        | 是                         |
| SPDX SBOM                 | [SPDX](https://spdx.dev/) 格式的 SBOM，列出 chart 及其引用的所有容器镜像和工具。                                                                                                                                                  | 是                         |

## 查看和验证认证

要查看和验证认证，请参阅[验证 Docker Hardened Image](/dhi/how-to/verify)。

## 添加你自己的认证

除了 Docker Hardened Images 提供的全面认证外，你还可以在构建派生镜像时添加自己的签名认证。如果你在 DHI 之上构建新应用程序并希望在软件供应链中保持透明性、可追溯性和信任，这将特别有用。

通过附加 SBOM、构建溯源或自定义元数据等认证，你可以满足合规要求、通过安全审计，并支持像 Docker Scout 这样的策略评估工具。

然后可以使用 Cosign 或 Docker Scout 等工具在下游验证这些认证。

要了解如何在构建过程中附加自定义认证，请参阅[构建认证](/build/metadata/attestations/)。
