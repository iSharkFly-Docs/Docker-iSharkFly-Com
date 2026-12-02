---
title: 从 Wolfi 迁移
description: 从 Wolfi 发行版镜像迁移到 Docker Hardened Images 的分步指南
---

# 从 Wolfi 迁移

本指南帮助您从基于 Wolfi 的镜像迁移到 Docker Hardened Images (DHI)。通常，迁移过程很简单，因为 Wolfi 类似于 Alpine，而 DHI 提供基于 Alpine 的加固镜像。

与其他加固镜像一样，DHI 提供全面的[证明](/dhi/explore/security-concepts/attestations)，包括 SBOM 和来源信息，允许您[验证](/dhi/how-to/verify)镜像签名并[扫描](/dhi/how-to/scan)漏洞，以确保镜像的安全性和完整性。

## 迁移步骤

以下示例演示了如何将 Dockerfile 从基于 Wolfi 的镜像迁移到基于 Alpine 的 Docker Hardened Image。

### 步骤 1：更新 Dockerfile 中的基础镜像

将应用程序 Dockerfile 中的基础镜像更新为加固镜像。这通常是标记为 `dev` 或 `sdk` 的镜像，因为它具有安装软件包和依赖项所需的工具。

以下 Dockerfile 示例差异片段显示了用新的加固镜像替换旧基础镜像。

> [!NOTE]
>
> 在拉取 Docker Hardened Images 之前，您必须向 `dhi.io` 进行身份验证。
> 使用您的 Docker ID 凭据（与用于 Docker Hub 的用户名和密码相同）。如果您没有 Docker 账户，可以免费[创建一个](/accounts/individual/create-account)。
>
> 运行 `docker login dhi.io` 进行身份验证。

```diff
- ## 原始基础镜像
- FROM cgr.dev/chainguard/go:latest-dev

+ ## 更新为使用加固基础镜像
+ FROM dhi.io/golang:1.25-alpine3.24-dev
```

请注意，DHI 没有 `latest` 标签，以促进围绕镜像版本控制的最佳实践。确保为镜像指定适当的版本标签。要找到正确的标签，请在 [DHI Catalog](https://hub.docker.com/hardened-images/catalog/) 中浏览可用标签。

### 步骤 2：更新 Dockerfile 中的运行时镜像

> [!NOTE]
>
> 建议使用多阶段构建来保持最终镜像的精简和安全。支持单阶段构建，但它们包含完整的 `dev` 镜像，因此会导致镜像更大且攻击面更广。

为确保最终镜像尽可能精简，您应该使用[多阶段构建](/build/building/multi-stage)。Dockerfile 中的所有阶段都应使用加固镜像。虽然中间阶段通常会使用标记为 `dev` 或 `sdk` 的镜像，但最终运行时阶段应使用运行时镜像。

利用构建阶段编译应用程序并将生成的构建产物复制到最终运行时阶段。这可确保最终镜像精简且安全。

以下示例显示了带有构建阶段和运行时阶段的多阶段 Dockerfile：

```dockerfile
# 构建阶段
FROM dhi.io/golang:1.25-alpine3.24-dev AS builder
WORKDIR /app
COPY . .
RUN go build -o myapp

# 运行时阶段
FROM dhi.io/golang:1.25-alpine3.24
WORKDIR /app
COPY --from=builder /app/myapp .
ENTRYPOINT ["/app/myapp"]
```

更新 Dockerfile 后，构建并测试您的应用程序。如果遇到问题，请参阅[故障排除](/dhi/how-to/troubleshoot)指南了解常见问题和解决方案。

## 特定语言示例

有关特定语言的迁移示例，请参阅示例部分：

- [Go](/dhi/migration/examples/go)
- [Python](/dhi/migration/examples/python)
- [Node.js](/dhi/migration/examples/node)
