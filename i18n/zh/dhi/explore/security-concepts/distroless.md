---
title: 最小化或 distroless 镜像
description: 了解 Docker Hardened Images 如何使用 distroless 变体来最小化攻击面并删除不必要的组件。
---

# 最小化或 distroless 镜像

最小化镜像（有时称为 distroless 镜像）是去除了不必要组件（如包管理器、shell 甚至底层操作系统发行版）的容器镜像。Docker Hardened Images (DHI) 采用这种最小化方法来减少漏洞并强制执行安全的软件交付。[Docker Official Images](/docker-hub/image-library/trusted-content#docker-official-images) 和 [Docker Verified Publisher Images](/docker-hub/image-library/trusted-content#verified-publisher-images) 遵循类似的最小化和安全最佳实践，但可能不会如此精简，以确保与更广泛的用例兼容。

## 什么是最小化或 distroless 镜像？

传统的容器镜像包含完整的操作系统，通常超过运行应用程序所需的内容。相比之下，最小化或 distroless 镜像仅包含：

- 应用程序二进制文件
- 其运行时依赖项（例如，libc、Java、Python）
- 任何明确需要的配置或元数据

它们通常排除：

- 操作系统工具（例如，`ls`、`ps`、`cat`）
- Shell（例如，`sh`、`bash`）
- 包管理器（例如，`apt`、`apk`）
- 调试实用程序（例如，`curl`、`wget`、`strace`）

Docker Hardened Images 基于这种模型，确保更小、更安全的运行时表面。

## 你获得什么

| 优势           | 描述                                                                           |
|----------------|--------------------------------------------------------------------------------|
| 更小的攻击面   | 更少的组件意味着更少的漏洞和更少的 CVE 暴露                                     |
| 更快的启动     | 更小的镜像大小导致更快的拉取和启动时间                                           |
| 改进的安全性   | 缺少 shell 和包管理器限制了攻击者在被入侵时可以做的事情                        |
| 更好的合规性   | 更容易审计和验证，特别是使用 SBOM 和认证                                        |

## 解决常见的权衡

最小化和 distroless 镜像提供了强大的安全优势，但它们可以改变你使用容器的方式。Docker Hardened Images 旨在在增强安全性的同时保持生产力。

| 关注点         | Docker Hardened Images 如何帮助                                                                                                                                                                                              |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 可调试性       | 加固镜像默认排除 shell 和 CLI 工具。使用 [Docker Debug](/reference/cli/docker/debug) 临时附加调试 sidecar 进行故障排除，而无需修改原始容器。                                                                                |
| 熟悉度         | DHI 支持多个基础镜像，包括 Alpine 和 Debian 变体，因此你可以选择熟悉的环境，同时仍然受益于加固实践。                                                                                                                        |
| 灵活性         | 运行时不可变性有助于保护你的容器。使用多阶段构建和 CI/CD 来控制更改，并在开发期间选择性地使用以开发为重点的基础镜像。                                                                                                        |

通过平衡最小化与实用工具，Docker Hardened Images 支持现代开发工作流程，而不会在安全性或可靠性上妥协。

## 使用最小化镜像的最佳实践

- 使用多阶段构建来分离构建时和运行时环境
- 使用 CI 管道验证镜像行为，而不是交互式检查
- 在 Dockerfile 中明确包含运行时特定的依赖项
- 使用 Docker Scout 持续监控 CVE，即使在最小化镜像中

通过采用 Docker Hardened Images 的最小化或 distroless 镜像，你可以获得更安全、可预测和生产就绪的容器环境，该环境旨在实现自动化、清晰和降低风险。
