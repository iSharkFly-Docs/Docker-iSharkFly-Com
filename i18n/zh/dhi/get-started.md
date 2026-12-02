---
title: Docker 加固镜像快速入门
description: 按照快速入门指南探索和运行 Docker 加固镜像。
---

# Docker 加固镜像快速入门

本指南向您展示如何使用真实示例从零开始运行 Docker 加固镜像（DHI）。最后，您将把 DHI 与标准 Docker 镜像进行比较，以更好地理解差异。虽然这些步骤使用特定镜像作为示例，但它们可以应用于任何 DHI。

本快速入门使用来自 `dhi.io` 的 DHI 社区版镜像。您使用 Docker 账户登录，拉取并运行镜像，并将其与 Docker 官方镜像进行比较。

> [!NOTE]
>
> 如果您拥有 DHI 精选版或企业版订阅，请改为参阅[开始使用 DHI 精选版和企业版](/dhi/how-to/select-enterprise)。精选版和企业版使用 Docker Hub 上您组织命名空间中的镜像存储库，以启用自定义、SLA 支持的安全更新以及访问合规性变体。

## 步骤 1：查找要使用的镜像

1. 转到 [Docker Hub](https://hub.docker.com/hardened-images/catalog) 中的加固镜像目录。
2. 使用搜索栏或过滤器查找镜像（例如 `python`、`node` 或 `golang`）。在本示例中，搜索 `python`。
3. 选择 Python 存储库以查看其详细信息。

继续下一步以拉取并运行镜像。要深入了解搜索和评估镜像，请参阅[搜索和评估 Docker 加固镜像](/dhi/how-to/search-evaluate)。

## 步骤 2：拉取并运行镜像

您可以像拉取和运行任何其他 Docker 镜像一样拉取和运行 DHI。请注意，Docker 加固镜像旨在最小化和安全，因此它们可能不包括您在典型镜像中期望的所有工具或库。您可以在[采用 DHI 时的注意事项](/dhi/how-to/use#considerations-when-adopting-dhis)中查看典型差异。

以下示例演示了您可以运行 Python 镜像并执行简单的 Python 命令，就像使用任何其他 Docker 镜像一样：

1. 打开终端并使用 Docker 账户凭据登录到 Docker 加固镜像注册表。

   ```console
   $ docker login dhi.io
   ```

   > [!TIP]
   >
   > 如果您没有 Docker 账户，[创建一个免费账户](https://hub.docker.com/signup)即可开始使用。

2. 拉取镜像：

   ```console
   $ docker pull dhi.io/python:3.13
   ```

3. 运行镜像以确认一切正常：

    ```console
    $ docker run --rm dhi.io/python:3.13 python -c "print('Hello from DHI')"
    ```

    这将从 `python:3.13` 镜像启动一个容器，并运行一个简单的 Python 脚本，打印 `Hello from DHI`。

要深入了解如何使用镜像，请参阅：

- [使用 Docker 加固镜像](/dhi/how-to/use)以了解一般用法
- [使用 Helm chart](/dhi/how-to/helm)以使用 Helm 进行部署

## 步骤 3：与其他镜像进行比较

您可以快速将 DHI 与其他镜像进行比较，以查看安全改进和差异。这种比较可以帮助您理解使用加固镜像的价值。

运行以下命令，将 Docker 加固 Python 镜像与 Docker Hub 中的非加固 Docker 官方 Python 镜像进行比较。在输出中查找 `## Overview` 部分以获取摘要比较。

```console
$ docker scout compare dhi.io/python:3.13 \
    --to python:3.13 \
    --platform linux/amd64 \
    --ignore-unchanged
```

输出的 `## Overview` 部分类似于以下内容：

```plaintext
  ## Overview

                      │                    Analyzed Image                     │               Comparison Image
  ────────────────────┼───────────────────────────────────────────────────────┼───────────────────────────────────────────────
    Target            │  dhi.io/python:3.13                                   │  python:3.13
      digest          │  c215e9da9f84                                         │  7f48e892134c
      tag             │  3.13                                                 │  3.13
      platform        │ linux/amd64                                           │ linux/amd64
      provenance      │ https://github.com/docker-hardened-images/definitions │ https://github.com/docker-library/python.git
                      │  77a629b3d0db035700206c2a4e7ed904e5902ea8             │  3f2d7e4c339ab883455b81a873519f1d0f2cd80a
      vulnerabilities │    0C     0H     0M     0L                            │    0C     1H     5M   141L     2?
                      │           -1     -5   -141     -2                     │
      size            │ 35 MB (-377 MB)                                       │ 412 MB
      packages        │ 80 (-530)                                             │ 610
                      │                                                       │
```

> [!NOTE]
>
> 这是示例输出。根据新发现的 CVE 和镜像更新，您的结果可能会有所不同。

Docker 在 Docker 加固镜像中维护近零 CVE。对于 DHI 精选版和企业版订阅，当发现新的 CVE 时，会在行业领先的 SLA 时间范围内对 CVE 进行修复。详细了解 [SLA 支持的安全功能](/dhi/#sla-backed-security)。

此比较显示 Docker 加固镜像：

- 移除漏洞：移除了 1 个高危、5 个中危、141 个低危和 2 个未指定严重性的 CVE
- 减小尺寸：从 412 MB 减小到 35 MB（减少 91%）
- 最小化软件包：从 610 个软件包减少到 80 个（减少 87%）

要深入了解如何比较镜像，请参阅[搜索和评估 Docker 加固镜像](/dhi/how-to/search-evaluate#compare-and-evaluate-images)。

## 下一步

您已经拉取并运行了第一个 Docker 加固镜像。以下是继续的几种方法：

- [将现有应用程序迁移到 DHI](/dhi/migration/migrate-with-ai)：使用 Gordon 更新您的 Dockerfile 以使用 Docker 加固镜像作为基础。

- [开始试用](https://hub.docker.com/hardened-images/start-free-trial)以探索 DHI 订阅的好处，例如访问 FIPS 和 STIG 变体、自定义镜像和 SLA 支持的更新。

- [开始使用 DHI 精选版和企业版](/dhi/how-to/select-enterprise)：订阅 DHI 订阅或开始试用后，了解如何镜像存储库、自定义镜像和访问合规性变体。

- [验证 DHI](/dhi/how-to/verify)：使用 [Docker Scout](/scout/) 或 Cosign 等工具检查和验证签名的证明，如 SBOM 和证明。

- [扫描 DHI](/dhi/how-to/scan)：使用 Docker Scout 或其他扫描器分析镜像以识别已知的 CVE。
