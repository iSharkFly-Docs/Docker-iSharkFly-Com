---
title: Go
description: 将 Go 应用程序迁移到 Docker Hardened Images
---

# Go

本示例展示如何将 Go 应用程序迁移到 Docker Hardened Images。

以下示例展示了迁移到 Docker Hardened Images 前后的 Dockerfile。每个示例包含五个变体：

- Before (Ubuntu)：使用基于 Ubuntu 的镜像的示例 Dockerfile，迁移到 DHI 之前
- Before (Wolfi)：使用 Wolfi 发行版镜像的示例 Dockerfile，迁移到 DHI 之前
- Before (DOI)：使用 Docker Official Images 的示例 Dockerfile，迁移到 DHI 之前
- After (multi-stage)：使用多阶段构建迁移到 DHI 后的示例 Dockerfile（推荐用于精简、安全的镜像）
- After (single-stage)：使用单阶段构建迁移到 DHI 后的示例 Dockerfile（更简单但会导致镜像更大且攻击面更广）

> [!NOTE]
>
> 建议在大多数用例中使用多阶段构建。支持单阶段构建以简化操作，但在大小和安全性方面存在权衡。
>
> 在拉取 Docker Hardened Images 之前，您必须向 `dhi.io` 进行身份验证。
> 使用您的 Docker ID 凭据（与用于 Docker Hub 的用户名和密码相同）。如果您没有 Docker 账户，可以免费[创建一个](/accounts/individual/create-account)。
>
> 运行 `docker login dhi.io` 进行身份验证。

<Tabs :tabs="[{label:'Before (Ubuntu)',value:'Before (Ubuntu)'},{label:'Before (Wolfi)',value:'Before (Wolfi)'},{label:'Before (DOI)',value:'Before (DOI)'},{label:'After (multi-stage)',value:'After (multi-stage)'},{label:'After (single-stage)',value:'After (single-stage)'}]">

<TabItem value="Before (Ubuntu)">

```dockerfile
#syntax=docker/dockerfile:1

FROM ubuntu/go:1.22-24.04

WORKDIR /app
ADD . ./

# 如果需要，使用 apt 安装任何额外的软件包
# RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*

RUN CGO_ENABLED=0 GOOS=linux go build -a -ldflags="-s -w" --installsuffix cgo -o main .

ENTRYPOINT ["/app/main"]
```

</TabItem>

<TabItem value="Before (Wolfi)">

```dockerfile
#syntax=docker/dockerfile:1

FROM cgr.dev/chainguard/go:latest-dev

WORKDIR /app
ADD . ./

# 如果需要，使用 apk 安装任何额外的软件包
# RUN apk add --no-cache git

RUN CGO_ENABLED=0 GOOS=linux go build -a -ldflags="-s -w" --installsuffix cgo -o main .

ENTRYPOINT ["/app/main"]
```

</TabItem>

<TabItem value="Before (DOI)">

```dockerfile
#syntax=docker/dockerfile:1

FROM golang:latest

WORKDIR /app
ADD . ./

# 如果需要，使用 apt 安装任何额外的软件包
# RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*

RUN CGO_ENABLED=0 GOOS=linux go build -a -ldflags="-s -w" --installsuffix cgo -o main .

ENTRYPOINT ["/app/main"]
```

</TabItem>

<TabItem value="After (multi-stage)">

```dockerfile
#syntax=docker/dockerfile:1

# === 构建阶段：编译 Go 应用程序 ===
FROM dhi.io/golang:1.25-alpine3.23-dev AS builder

WORKDIR /app
ADD . ./

# 如果需要，使用 apk 安装任何额外的软件包
# RUN apk add --no-cache git

RUN CGO_ENABLED=0 GOOS=linux go build -a -ldflags="-s -w" --installsuffix cgo -o main .

# === 最终阶段：创建精简运行时镜像 ===
FROM dhi.io/golang:1.25-alpine3.23

WORKDIR /app
COPY --from=builder /app/main  /app/main

ENTRYPOINT ["/app/main"]
```

</TabItem>

<TabItem value="After (single-stage)">

```dockerfile
#syntax=docker/dockerfile:1

FROM dhi.io/golang:1.25-alpine3.23-dev

WORKDIR /app
ADD . ./

# 如果需要，使用 apk 安装任何额外的软件包
# RUN apk add --no-cache git

RUN CGO_ENABLED=0 GOOS=linux go build -a -ldflags="-s -w" --installsuffix cgo -o main .

ENTRYPOINT ["/app/main"]
```

</TabItem>

</Tabs>
