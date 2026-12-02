---
title: 从 Ubuntu 迁移
description: 从基于 Ubuntu 的镜像迁移到 Docker Hardened Images 的分步指南
---

# 从 Ubuntu 迁移

Docker Hardened Images (DHI) 提供[基于 Alpine 和基于 Debian 的变体](/dhi/explore/available)。从基于 Ubuntu 的镜像迁移时，您应该迁移到基于 Debian 的 DHI 变体，因为 Ubuntu 和 Debian 共享相同的包管理系统 (APT) 和底层架构，使迁移变得简单直接。

本指南帮助您从现有的基于 Ubuntu 的镜像迁移到 DHI。

## 主要差异

从基于 Ubuntu 的镜像迁移到 DHI Debian 时，请注意这些主要差异：

| 项目               | 基于 Ubuntu 的镜像                                                                                                                                                                                                                                                                                                         | Docker Hardened Images                                                                                                                                                                                                                                                                                                         |
|:-------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 包管理 | 因镜像而异。有些包含 APT 包管理器，有些则不包含                                                                                                                                                                                  | 包管理器通常仅在带有 `dev` 标签的镜像中可用。运行时镜像不包含包管理器。使用多阶段构建并将必要的构建产物从构建阶段复制到运行时阶段。                                                                  |
| 非 root 用户      | 因镜像而异。有些以 root 用户运行，有些以非 root 用户运行                                                                                                                                                                                                                                                                                                | 运行时变体默认以 nonroot 用户运行。确保必要的文件和目录可供 nonroot 用户访问。                                                                                                                                                                                                          |
| 多阶段构建  | 推荐                                                                                                                                                                                                                                                                                                                       | 推荐。在构建阶段使用带有 `dev` 或 `sdk` 标签的镜像，在运行时使用非 dev 镜像。                                                                                                                                                                                                                           |
| 端口              | 以 root 用户运行时可以绑定到特权端口（1024 以下）                                                                                                                                                                                                                                                                 | 默认以 nonroot 用户运行。在 Kubernetes 或 20.10 之前的 Docker Engine 版本中运行时，应用程序无法绑定到特权端口（1024 以下）。配置应用程序在容器内监听 1025 或更高的端口。                                                                        |
| 入口点        | 因镜像而异                                                                                                                                                                                                                                                                                                                | 可能具有与基于 Ubuntu 的镜像不同的入口点。检查入口点并在必要时更新 Dockerfile。                                                                                                                                                                                                    |
| Shell              | 因镜像而异。有些包含 shell，有些则不包含                                                                                                                                                                                                                                                                                                  | 运行时镜像不包含 shell。在构建阶段使用 `dev` 镜像运行 shell 命令，然后将构建产物复制到运行时阶段。                                                                                                                                                                                      |
| 软件包仓库 | 使用 Ubuntu 软件包仓库                                                                                                                                                                                                                                                                                                  | 使用 Debian 软件包仓库。大多数软件包的名称相似，但有些可能不同。                                                                                                                                                                                      |

## 迁移步骤

### 步骤 1：更新 Dockerfile 中的基础镜像

将应用程序 Dockerfile 中的基础镜像更新为加固镜像。这通常是标记为 `dev` 或 `sdk` 的镜像，因为它具有安装软件包和依赖项所需的工具。

以下 Dockerfile 示例差异片段显示了用新的 DHI Debian 镜像替换旧的基于 Ubuntu 的镜像。

> [!NOTE]
>
> 在拉取 Docker Hardened Images 之前，您必须向 `dhi.io` 进行身份验证。
> 使用您的 Docker ID 凭据（与用于 Docker Hub 的用户名和密码相同）。如果您没有 Docker 账户，可以免费[创建一个](/accounts/individual/create-account)。
>
> 运行 `docker login dhi.io` 进行身份验证。


```diff
- ## 原始基于 Ubuntu 的镜像
- FROM ubuntu/go:1.22-24.04

+ ## 更新为使用加固的基于 Debian 的镜像
+ FROM dhi.io/golang:1.25-debian13-dev
```

要找到正确的标签，请在 [DHI Catalog](https://hub.docker.com/hardened-images/catalog/) 中浏览可用标签。

### 步骤 2：更新软件包安装命令

由于 Ubuntu 和 Debian 都使用 APT 进行包管理，因此大多数包安装命令保持相似。但是，您需要确保包安装仅在 `dev` 或 `sdk` 镜像中进行，因为运行时镜像不包含包管理器。

```diff
- ## Ubuntu: 安装软件包
- FROM ubuntu/go:1.22-24.04
- RUN apt-get update && apt-get install -y \
-     git \
-     && rm -rf /var/lib/apt/lists/*

+ ## DHI: 使用带有包管理器的特定语言 dev 镜像
+ FROM dhi.io/golang:1.25-debian13-dev
+ RUN apt-get update && apt-get install -y \
+     git \
+     && rm -rf /var/lib/apt/lists/*
```

大多数 Ubuntu 软件包在 Debian 中以相同的名称可用。如果遇到缺少的软件包，可以使用 [Debian 软件包搜索](https://packages.debian.org/)网站搜索等效的软件包。

### 步骤 3：更新 Dockerfile 中的运行时镜像

> [!NOTE]
>
> 建议使用多阶段构建来保持最终镜像的精简和安全。支持单阶段构建，但它们包含完整的 `dev` 镜像，因此会导致镜像更大且攻击面更广。

为确保最终镜像尽可能精简，您应该使用[多阶段构建](/build/building/multi-stage)。Dockerfile 中的所有阶段都应使用加固镜像。虽然中间阶段通常会使用标记为 `dev` 或 `sdk` 的镜像，但最终运行时阶段应使用运行时镜像。

利用构建阶段安装依赖项并准备应用程序，然后将生成的构建产物复制到最终运行时阶段。这可确保最终镜像精简且安全。

以下示例显示了从 Ubuntu 迁移到 DHI Debian 的多阶段 Dockerfile：

```dockerfile
# 构建阶段
FROM dhi.io/golang:1.25-debian13-dev AS builder
WORKDIR /app

# 安装系统依赖项（仅在 dev 镜像中可用）
RUN apt-get update && apt-get install -y \
    git \
    && rm -rf /var/lib/apt/lists/*

# 复制应用程序文件
COPY go.mod go.sum ./
RUN go mod download

COPY . .
RUN CGO_ENABLED=0 GOOS=linux go build -a -ldflags="-s -w" -o main .

# 运行时阶段
FROM dhi.io/golang:1.25-debian13
WORKDIR /app

# 从构建器复制编译的二进制文件
COPY --from=builder /app/main /app/main

# 运行应用程序
ENTRYPOINT ["/app/main"]
```

## 特定语言示例

有关特定语言的迁移示例，请参阅示例部分：

- [Go](/dhi/migration/examples/go)
- [Python](/dhi/migration/examples/python)
- [Node.js](/dhi/migration/examples/node)
