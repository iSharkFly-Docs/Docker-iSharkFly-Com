---
title: MCP 工具包常见问题
description: 与 MCP 目录和工具包安全相关的常见问题
---

# MCP 工具包常见问题

Docker MCP 目录和工具包是一个用于安全构建、共享和运行 MCP 工具的解决方案。本页回答有关 MCP 目录和工具包安全的常见问题。

### Docker 添加新 MCP 服务器到目录的流程是什么？

开发人员可以向 [Docker MCP 注册表](https://github.com/docker/mcp-registry)提交拉取请求来提议新服务器。Docker 提供详细的[贡献指南](https://github.com/docker/mcp-registry/blob/main/CONTRIBUTING.md)来帮助开发人员满足所需标准。

目前，目录中的大多数服务器都是由 Docker 直接构建的。每个服务器都包含证明，例如：

- 构建证明：服务器在 Docker Build Cloud 上构建。
- 源代码来源：可验证的源代码来源。
- 签名的 SBOM：带有加密签名的软件物料清单。

> [!NOTE]
> 在使用 [Docker MCP 网关](/ai/mcp-catalog-and-toolkit/mcp-gateway)运行镜像时，您可以使用 `docker mcp gateway run --verify-signatures` CLI 命令在运行时验证证明。

除了 Docker 构建的服务器外，目录还包括来自 GitHub 和 HashiCorp 等受信任注册表的精选服务器。每个第三方服务器都要经过验证过程，包括：

- 在临时构建环境中拉取和构建代码。
- 测试初始化和功能。
- 验证工具可以成功列出。

### Docker 在什么条件下会拒绝 MCP 服务器提交？

Docker 会拒绝在拉取请求审查期间未通过自动化测试和验证流程的 MCP 服务器提交。此外，Docker 审查人员会根据特定要求评估提交，并拒绝不符合这些标准的 MCP 服务器。

### Docker 对工具包中的恶意 MCP 服务器承担责任吗？

Docker 目前的安全措施代表的是尽力而为的方法。虽然 Docker 对目录中的每个服务器实施自动化测试、扫描和元数据提取，但这些安全措施尚未详尽无遗。Docker 正在积极努力增强其安全流程并扩大测试覆盖范围。企业客户可以联系其 Docker 客户经理了解特定的安全要求和实施细节。

### MCP 服务器的凭据是如何管理的？

从 Docker Desktop 4.43.0 版本开始，凭据安全地存储在 Docker Desktop VM 中。存储实现取决于平台（例如 macOS、WSL2）。您可以使用以下 CLI 命令管理凭据：

- `docker mcp secret ls` - 列出存储的凭据
- `docker mcp secret rm` - 删除特定凭据
- `docker mcp oauth revoke` - 撤销基于 OAuth 的凭据

在即将发布的 Docker Desktop 版本中，Docker 计划支持这些密钥的可插拔存储和额外的开箱即用存储提供程序，以便用户在管理凭据方面拥有更大的灵活性。

### 卸载 MCP 服务器时会删除凭据吗？

不会。MCP 服务器在技术上不会被卸载，因为它们作为 Docker 容器存在，被拉取到您的本地 Docker Desktop。删除 MCP 服务器会停止容器，但镜像仍保留在您的系统上。即使容器被删除，凭据仍然存储，直到您手动删除它们。

### 为什么我在目录中看不到远程 MCP 服务器？

如果远程 MCP 服务器在 Docker Desktop 目录中不可见，您的本地目录可能已过期。远程服务器由云图标表示，包括 GitHub、Notion 和 Linear 等服务。

通过运行以下命令更新您的目录：

```console
$ docker mcp catalog update
```

更新完成后，刷新 Docker Desktop 中的 **Catalog** 选项卡。

### 配置文件和目录有什么区别？

[目录](/ai/mcp-catalog-and-toolkit/catalog)是可用 MCP 服务器的来源——您可以选择的工具库。[配置文件](/ai/mcp-catalog-and-toolkit/profiles)是您添加的用于组织工作的服务器集合。将目录想象成一个图书馆，配置文件是您的个人书架，包含您为不同目的选择的书籍。

### 我可以与团队共享配置文件吗？

可以。配置文件可以使用 `docker mcp profile push my-profile registry.example.com/profiles/my-profile:v1` 推送到符合 OCI 标准的注册表。团队成员可以使用 `docker mcp profile pull registry.example.com/profiles/my-profile:v1` 拉取您的配置文件。请注意，出于安全原因，共享的配置文件中不包含凭据——团队成员需要单独配置 OAuth 和其他凭据。

### 我需要创建配置文件才能使用 MCP 工具包吗？

是的，MCP 工具包需要配置文件才能运行服务器。如果您从引入配置文件之前的版本升级，系统会自动为您创建一个默认配置文件，其中包含您现有的服务器配置。您可以创建额外的命名配置文件来为不同的项目或环境组织服务器。

### 切换配置文件时服务器会发生什么？

每个配置文件都包含自己的一组服务器和配置。当您使用 `--profile profile-name` 运行网关时，只有该配置文件中的服务器可供客户端使用。未指定配置文件时使用默认配置文件。在配置文件之间切换会更改您的 AI 应用程序可以访问的服务器。

### 我可以在多个配置文件中使用同一个服务器吗？

可以。您可以将同一个 MCP 服务器添加到多个配置文件，如果需要，每个配置文件可以有不同的配置。当您需要为不同的项目或环境使用具有不同设置的同一服务器时，这很有用。

## 相关页面

- [MCP 工具包入门](/ai/mcp-catalog-and-toolkit/get-started)
- [开源 MCP 网关](/ai/mcp-catalog-and-toolkit/mcp-gateway)
