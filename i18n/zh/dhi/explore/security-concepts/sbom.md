---
title: 软件物料清单 (SBOMs)
description: 了解什么是 SBOM、为什么它们很重要，以及 Docker Hardened Images 如何包含签名的 SBOM 以支持透明性和合规性。
---

# 软件物料清单 (SBOMs)

## 什么是 SBOM？

SBOM 是一个详细的清单，列出了构建软件应用程序时使用的所有组件、库和依赖项。它通过记录每个组件的版本、来源以及与其他组件的关系，为软件供应链提供透明性。可以将其视为软件的"配方"，详细说明每种成分及其组合方式。

SBOM 中包含用于描述软件构件的元数据可能包括：

- 构件名称
- 版本
- 许可证类型
- 作者
- 唯一的包标识符

## 为什么 SBOM 很重要？

在当今的软件环境中，应用程序通常由来自各种来源的众多组件组成，包括开源库、第三方服务和专有代码。这种复杂性可能会遮蔽对潜在漏洞的可见性，并使合规工作变得复杂。SBOM 通过提供应用程序内所有组件的详细清单来解决这些挑战。

SBOM 的重要性体现在几个关键因素：

- 增强透明性：SBOM 提供了构成应用程序的所有组件的全面视图，使组织能够识别和评估与第三方库和依赖项相关的风险。

- 主动的漏洞管理：通过维护最新的 SBOM，组织可以快速识别和解决软件组件中的漏洞，减少暴露于潜在利用的时间窗口。

- 监管合规性：许多法规和行业标准现在要求组织保持对其使用的软件组件的控制。SBOM 通过提供清晰且可访问的记录来促进合规性。

- 改进的事件响应：在发生安全漏洞时，SBOM 使组织能够快速识别受影响的组件并采取适当的行动，最大限度地减少潜在损害。

## Docker Hardened Image SBOM

Docker Hardened Images 包含 SBOM，确保镜像中的每个组件都被记录和可验证。这些 SBOM 经过加密签名，提供镜像内容的防篡改记录。这种集成简化了审计并增强了对软件供应链的信任。

## 查看 Docker Hardened Images 中的 SBOM

要查看 Docker Hardened Image 的 SBOM，你可以使用 `docker scout sbom` 命令。将 `<image-name>:<tag>` 替换为镜像名称和标签。

```console
$ docker scout sbom dhi.io/<image-name>:<tag>
```

## 验证 Docker Hardened Image 的 SBOM

由于 Docker Hardened Images 附带签名的 SBOM，你可以使用 Docker Scout 验证附加到镜像的 SBOM 的真实性和完整性。这确保了 SBOM 未被篡改，并且镜像的内容是可信的。

要使用 Docker Scout 验证 Docker Hardened Image 的 SBOM，请使用以下命令：

```console
$ docker scout attest get dhi.io/<image-name>:<tag> \
   --predicate-type https://scout.docker.com/sbom/v0.1 --verify --platform <platform>
```

例如，要验证 `node:20.19-debian12` 镜像的 SBOM 认证：

```console
$ docker scout attest get dhi.io/node:20.19-debian12 \
   --predicate-type https://scout.docker.com/sbom/v0.1 --verify --platform linux/amd64
```

## 资源

有关 SBOM 认证和 Docker Build 的更多详细信息，请参阅 [SBOM 认证](/build/metadata/attestations/sbom)。

要了解有关 Docker Scout 和使用 SBOM 的更多信息，请参阅 [Docker Scout SBOM](/scout/how-tos/view-create-sboms)。
