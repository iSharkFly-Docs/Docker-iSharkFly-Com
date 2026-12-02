---
title: 从 Alpine 或 Debian 迁移
description: 从 Docker Official Images 迁移到 Docker Hardened Images 的分步指南
---

# 从 Alpine 或 Debian 迁移

Docker Hardened Images (DHI) 提供[基于 Alpine 和基于 Debian 的变体](/dhi/explore/available)。在许多情况下，从基于这些发行版的其他镜像迁移，只需简单地更改 Dockerfile 中的基础镜像即可。

本指南帮助您从现有的基于 Alpine 或基于 Debian 的 Docker Official Image (DOI) 迁移到 DHI。

如果您当前使用基于 Debian 的 Docker Official Image，请迁移到基于 Debian 的 DHI 变体。如果您使用基于 Alpine 的镜像，请迁移到基于 Alpine 的 DHI 变体。这样可以最大程度地减少迁移期间包管理和依赖项的变化。

## 主要差异

从非加固镜像迁移到 DHI 时，请注意这些主要差异：

| 项目               | 非加固镜像                                                                                                                                                                                                                                                                                                         | Docker Hardened Images                                                                                                                                                                                                                                                                                                         |
|:-------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 包管理 | 包管理器通常在所有镜像中可用。                                                                                                                                                                                                                                  | 包管理器通常仅在带有 `dev` 标签的镜像中可用。运行时镜像不包含包管理器。使用多阶段构建并将必要的构建产物从构建阶段复制到运行时阶段。                                                                  |
| 非 root 用户      | 通常默认以 root 用户运行                                                                                                                                                                                                                                                                                                | 运行时变体默认以 nonroot 用户运行。确保必要的文件和目录可供 nonroot 用户访问。                                                                                                                                                                                                          |
| 多阶段构建  | 可选                                                                                                                                                                                                                                                                                                                       | 推荐。在构建阶段使用带有 `dev` 或 `sdk` 标签的镜像，在运行时使用非 dev 镜像。                                                                                                                                                                                                                           |
| TLS 证书   | 可能需要安装                                                                                                                                                                                                                                                                                                       | 默认包含标准 TLS 证书。无需安装 TLS 证书。                                                                                                                                                                                                                                   |
| 端口              | 以 root 用户运行时可以绑定到特权端口（1024 以下）                                                                                                                                                                                                                                                                 | 默认以 nonroot 用户运行。在 Kubernetes 或 20.10 之前的 Docker Engine 版本中运行时，应用程序无法绑定到特权端口（1024 以下）。配置应用程序在容器内监听 1025 或更高的端口。                                                                        |
| 入口点        | 因镜像而异                                                                                                                                                                                                                                                                                                                | 可能具有与 Docker Official Images 不同的入口点。检查入口点并在必要时更新 Dockerfile。                                                                                                                                                                                                    |
| Shell           | Shell 通常在所有镜像中可用                                                                                                                                                                                                                                                                                                  | 运行时镜像不包含 shell。在构建阶段使用 `dev` 镜像运行 shell 命令，然后将构建产物复制到运行时阶段。                                                                                                                                                                                      |

## 迁移步骤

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
- FROM golang:1.25

+ ## 更新为使用加固基础镜像
+ FROM dhi.io/golang:1.25-debian13-dev
```

请注意，DHI 没有 `latest` 标签，以促进围绕镜像版本控制的最佳实践。确保为镜像指定适当的版本标签。要找到正确的标签，请在 [DHI Catalog](https://hub.docker.com/hardened-images/catalog/) 中浏览可用标签。此外，发行版基础在标签中指定（例如 `-alpine3.22` 或 `-debian12`），因此请务必为应用程序选择正确的变体。

### 步骤 2：更新 Dockerfile 中的运行时镜像

> [!NOTE]
>
> 建议使用多阶段构建来保持最终镜像的精简和安全。支持单阶段构建，但它们包含完整的 `dev` 镜像，因此会导致镜像更大且攻击面更广。

为确保最终镜像尽可能精简，您应该使用[多阶段构建](/build/building/multi-stage)。Dockerfile 中的所有阶段都应使用加固镜像。虽然中间阶段通常会使用标记为 `dev` 或 `sdk` 的镜像，但最终运行时阶段应使用运行时镜像。

利用构建阶段编译应用程序并将生成的构建产物复制到最终运行时阶段。这可确保最终镜像精简且安全。

以下示例显示了带有构建阶段和运行时阶段的多阶段 Dockerfile：

```dockerfile
# 构建阶段
FROM dhi.io/golang:1.25-debian13-dev AS builder
WORKDIR /app
COPY . .
RUN go build -o myapp

# 运行时阶段
FROM dhi.io/golang:1.25-debian13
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
