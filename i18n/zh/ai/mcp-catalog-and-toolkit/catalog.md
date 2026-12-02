---
title: Docker MCP 目录
description: 浏览 Docker 策划的经过验证的 MCP 服务器集合，并为您的团队或组织创建自定义目录。
---

# Docker MCP 目录

> **可用性：** Beta 版

[Docker MCP 目录](https://hub.docker.com/mcp)是经过验证的 MCP 服务器的策划集合，打包为 Docker 镜像并通过 Docker Hub 分发。它解决了在本地运行 MCP 服务器的常见挑战：环境冲突、设置复杂性和安全问题。

目录作为可用 MCP 服务器的来源。当您将服务器添加到[配置文件](/ai/mcp-catalog-and-toolkit/profiles)时，您从目录中选择它们。每个服务器作为隔离的容器运行，使其在不同环境中具有可移植性和一致性。

## 目录中有什么

Docker MCP 目录包括：

- 经过验证的服务器：所有服务器都具有完整的来源和 SBOM 元数据版本控制
- 合作伙伴工具：来自 New Relic、Stripe、Grafana 和其他可信合作伙伴的服务器
- Docker 构建的服务器：由 Docker 构建并进行数字签名以增强安全性的本地运行服务器
- 远程服务：连接到 GitHub、Notion 和 Linear 等外部服务的云托管服务器

### 本地与远程服务器

目录根据服务器运行位置包含两种类型的服务器：

本地服务器作为容器在您的机器上运行。下载后可以离线工作，提供可预测的性能和完整的数据隐私。Docker 构建并签署目录中的所有本地服务器。

远程服务器在提供商的基础设施上运行并连接到外部服务。许多远程服务器使用 OAuth 身份验证，MCP 工具包通过浏览器自动处理。

## 浏览目录

在 [hub.docker.com/mcp](https://hub.docker.com/mcp) 或直接在 Docker Desktop 中浏览可用的 MCP 服务器：

1. 在 Docker Desktop 中，选择 **MCP Toolkit**。
2. 选择 **Catalog** 选项卡浏览可用的服务器。
3. 选择一个服务器以查看其描述、工具和配置选项。

## 将服务器添加到配置文件

要将目录中的服务器添加到配置文件：

1. 在 **Catalog** 选项卡中，选择服务器旁边的复选框。
2. 从下拉菜单中选择要添加到的配置文件。

有关分步说明和客户端连接，请参阅 [MCP 工具包入门](/ai/mcp-catalog-and-toolkit/get-started)或 [MCP 配置文件](/ai/mcp-catalog-and-toolkit/profiles)。

## 自定义目录

自定义目录让您可以为团队或组织策划专注的服务器集合。您不必公开 Docker 目录中的所有 300 多个服务器，而是精确定义哪些服务器可用。

常见用例：

- 限制您的组织批准使用的服务器
- 将您组织的私有 MCP 服务器与公共服务器一起添加
- 控制团队使用的服务器版本
- 定义使用[动态 MCP](/ai/mcp-catalog-and-toolkit/dynamic-mcp) 的 AI 代理可用的服务器集

### 自定义目录与动态 MCP

自定义目录与[动态 MCP](/ai/mcp-catalog-and-toolkit/dynamic-mcp) 配合得特别好，代理在对话期间按需发现和添加 MCP 服务器。当您使用自定义目录运行网关时，`mcp-find` 工具仅在该目录中搜索。如果您的目录包含 20 个服务器而不是 300 多个，代理在该专注集合中工作，根据需要发现和启用工具，无需每次手动配置。

### 导入自定义目录

如果团队中的某人创建并发布了目录，您可以使用其 OCI 注册表引用导入它。

在 Docker Desktop 中：

1. 选择 **MCP Toolkit** 并选择 **Catalog** 选项卡。
2. 选择 **Import catalog**。
3. 输入目录的 OCI 引用（例如 `registry.example.com/mcp/team-catalog:latest`）。
4. 选择 **Import**。

使用 CLI：

```console
$ docker mcp catalog pull <oci-reference>
```

导入后，目录与 Docker 目录一起显示，您可以将其服务器添加到您的配置文件。

### 创建和管理自定义目录

创建和管理自定义目录需要 CLI。有关分步说明，请参阅 CLI 操作指南中的[自定义目录](/ai/mcp-catalog-and-toolkit/cli#custom-catalogs)，包括：

- 策划 Docker 目录的子集
- 将私有服务器添加到目录
- 从头开始构建专注的目录
- 将目录推送到注册表供团队导入

## 向目录贡献 MCP 服务器

MCP 服务器注册表位于 https://github.com/docker/mcp-registry。要提交 MCP 服务器，请遵循[贡献指南](https://github.com/docker/mcp-registry/blob/main/CONTRIBUTING.md)。

当您的拉取请求被审核和批准后，您的 MCP 服务器将在 24 小时内在以下位置可用：

- Docker Desktop 的 [MCP 工具包功能](/ai/mcp-catalog-and-toolkit/toolkit)。
- [Docker MCP 目录](https://hub.docker.com/mcp)。
- [Docker Hub](https://hub.docker.com/u/mcp) 的 `mcp` 命名空间（用于 Docker 构建的 MCP 服务器）。
