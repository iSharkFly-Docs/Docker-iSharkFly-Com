---
title: Docker MCP 工具包
description: 使用 MCP 工具包设置 MCP 服务器和 MCP 客户端。
---

# Docker MCP 工具包

> **可用性：** Beta 版

> [!NOTE]
> 本页描述 Docker Desktop 4.62 及更高版本中的 MCP 工具包界面。早期版本有不同的 UI。请升级以完全按照这些说明操作。

Docker MCP 工具包是集成到 Docker Desktop 中的管理界面，让您可以设置、管理和运行配置文件中的容器化 MCP 服务器，并将它们连接到 AI 代理。它通过提供安全的默认设置、简单的设置以及对不断增长的基于 LLM 的客户端生态系统的支持，消除了工具使用的摩擦。它是从 MCP 工具发现到本地执行的最快方式。

## 主要功能

- 跨 LLM 兼容性：与 Claude、Cursor 和其他 MCP 客户端配合使用。
- 集成工具发现：直接在 Docker Desktop 中从 Docker MCP 目录浏览和启动 MCP 服务器。
- 零手动设置：无需依赖管理、运行时配置或设置。
- 基于配置文件的组织：为不同的项目或环境创建单独的服务器集合。
- 将 MCP 服务器组织到配置文件中，作为客户端访问每个配置文件中服务器的网关。

> [!TIP]
> MCP 工具包包括[动态 MCP](/ai/mcp-catalog-and-toolkit/dynamic-mcp)，它使 AI 代理能够在对话期间按需发现、添加和组合 MCP 服务器，无需手动配置。当您连接到网关时，您的代理可以搜索目录并根据需要添加工具。

## MCP 工具包的工作原理

MCP 引入了两个核心概念：MCP 客户端和 MCP 服务器。

- MCP 客户端通常嵌入在基于 LLM 的应用程序中，例如 Claude Desktop 应用程序。它们请求资源或操作。
- MCP 服务器由客户端启动以执行请求的任务，使用任何必要的工具、语言或进程。

Docker 标准化应用程序的开发、打包和分发，包括 MCP 服务器。通过将 MCP 服务器打包为容器，Docker 消除了与隔离和环境差异相关的问题。您可以直接运行容器，无需管理依赖项或配置运行时。

根据 MCP 服务器的不同，它提供的工具可能在与服务器相同的容器中运行，或者在专用容器中运行以获得更好的隔离。

MCP 工具包将服务器组织到配置文件中：带有配置的服务器命名集合。这让您可以为不同的项目或环境维护不同的服务器设置。当您连接客户端时，您指定它应该使用哪个配置文件。

## 安全性

Docker MCP 工具包结合了被动和主动措施来减少攻击面并确保安全的运行时行为。

### 被动安全

被动安全是指在构建时实施的措施，即当 MCP 服务器代码打包到 Docker 镜像中时。

- 镜像签名和证明：[MCP 目录](/ai/mcp-catalog-and-toolkit/catalog)中 `mcp/` 下的所有 MCP 服务器镜像都由 Docker 构建并进行数字签名，以验证其来源和完整性。每个镜像都包含一个软件物料清单（SBOM）以实现完全透明。

### 主动安全

主动安全是指运行时的安全措施，在工具调用之前和之后，通过资源和访问限制来强制执行。

- CPU 分配：MCP 工具在自己的容器中运行。它们被限制为 1 个 CPU，限制了计算资源潜在滥用的影响。

- 内存分配：MCP 工具的容器限制为 2 GB。

- 文件系统访问：默认情况下，MCP 服务器无法访问主机文件系统。用户明确选择将被授予文件挂载的服务器。

- 工具请求拦截：包含密钥等敏感信息的工具请求会被阻止。

### OAuth 身份验证

某些 MCP 服务器需要身份验证才能访问 GitHub、Notion 和 Linear 等外部服务。MCP 工具包自动处理 OAuth 身份验证。您通过浏览器授权访问，工具包安全地管理凭据。您无需为每个服务手动创建 API 令牌或配置身份验证。

#### 使用 OAuth 授权服务器

1. 在 Docker Desktop 中，转到 **MCP Toolkit** 并选择 **Catalog** 选项卡。
2. 找到并添加需要 OAuth 的 MCP 服务器。
3. 在服务器的 **Configuration** 选项卡中，选择 **OAuth** 身份验证方法。按照链接开始 OAuth 授权。
4. 您的浏览器会打开服务的授权页面。按照屏幕上的说明完成身份验证。
5. 身份验证完成后返回 Docker Desktop。

在 **OAuth** 选项卡中查看所有已授权的服务。要撤销访问权限，请选择要断开连接的服务旁边的 **Revoke**。

## 使用示例

### 示例：使用 Claude Desktop 作为客户端

假设您已安装 Claude Desktop，并且想要使用 GitHub MCP 服务器和 Puppeteer MCP 服务器。您不必在 Claude Desktop 中安装这些服务器。您可以将这 2 个 MCP 服务器添加到 MCP 工具包中的配置文件，并将 Claude Desktop 作为客户端连接：

1. 从 **MCP Toolkit** 菜单中，选择 **Catalog** 选项卡，找到 **Puppeteer** 服务器并将其添加到您的配置文件。
1. 对 **GitHub Official** 服务器重复此操作。
1. 从 **Clients** 选项卡中，选择 **Claude Desktop** 旁边的 **Connect**。如果 Claude Desktop 正在运行，请重新启动它，然后它就可以访问 MCP 工具包中的所有服务器。
1. 在 Claude Desktop 中，使用 Sonnet 3.5 模型提交以下提示来运行测试：

   ```text
   Take a screenshot of docs.docker.com and then invert the colors
   ```

### 示例：使用 Visual Studio Code 作为客户端

您可以在 Visual Studio Code 中与所有已安装的 MCP 服务器交互：

1. 要启用 MCP 工具包：

   <Tabs :tabs="[{label:'全局启用',value:'Enable globally'},{label:'为特定项目启用',value:'Enable for a given project'}]">

   <TabItem value="Enable globally">

   1. 在 Visual Studio Code 的用户 `mcp.json` 中插入以下内容：

      ```json
      "mcp": {
       "servers": {
         "MCP_DOCKER": {
           "command": "docker",
           "args": [
             "mcp",
             "gateway",
             "run",
             "--profile",
             "my_profile"
           ],
           "type": "stdio"
         }
       }
      }
      ```

   </TabItem>

   <TabItem value="Enable for a given project">

   1. 在终端中，导航到项目文件夹。
   1. 运行：

      ```bash
      docker mcp client connect vscode --profile my_profile
      ```

      > [!NOTE]
      > 此命令在当前目录中创建一个 `.vscode/mcp.json` 文件，将 VSCode 连接到您的配置文件。由于这是用户特定的文件，请将其添加到 `.gitignore` 文件以防止它被提交到存储库。
      >
      > ```console
      > echo ".vscode/mcp.json" >> .gitignore
      > ```

   </TabItem>

   </Tabs>

1. 在 Visual Studio Code 中，打开新的 Chat 并选择 **Agent** 模式：

   ![Copilot 模式切换](/assets/desktop/features/mcp-catalog-and-toolkit/images/copilot-mode.png)

1. 您还可以查看可用的 MCP 工具：

   ![在 VSCode 中显示工具](/assets/desktop/features/mcp-catalog-and-toolkit/images/tools.png)

有关 Agent 模式的更多信息，请参阅 [Visual Studio Code 文档](https://code.visualstudio.com/docs/copilot/chat/mcp-servers#_use-mcp-tools-in-agent-mode)。

## 延伸阅读

- [从 CLI 使用 MCP 工具包](/ai/mcp-catalog-and-toolkit/cli)
- [MCP 目录](/ai/mcp-catalog-and-toolkit/catalog)
- [MCP 网关](/ai/mcp-catalog-and-toolkit/mcp-gateway)
