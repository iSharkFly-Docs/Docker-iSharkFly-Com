---
title: Docker MCP 工具包入门
description: 了解如何快速安装和使用 MCP 工具包来设置服务器和客户端。
---

# Docker MCP 工具包入门

> **可用性：** Beta 版

> [!NOTE]
> 本页描述 Docker Desktop 4.62 及更高版本中的 MCP 工具包界面。早期版本有不同的 UI。请升级以完全按照这些说明操作。

Docker MCP 工具包使设置、管理和运行配置文件中的容器化模型上下文协议（MCP）服务器以及将它们连接到 AI 代理变得容易。它提供安全的默认设置以及对不断增长的基于 LLM 的客户端生态系统的支持。本页向您展示如何快速开始使用 Docker MCP 工具包。

## 设置

在开始之前，请确保您满足以下要求以开始使用 Docker MCP 工具包。

1. 下载并安装最新版本的 [Docker Desktop](/get-docker/)。
2. 打开 Docker Desktop 设置并选择 **Beta features**。
3. 选择 **Enable Docker MCP Toolkit**。
4. 选择 **Apply**。

Docker Desktop 中的 **Learning center** 提供演练和资源来帮助您开始使用 Docker 产品和功能。在 **MCP Toolkit** 页面上，**Get started** 演练将指导您安装 MCP 服务器、连接客户端并测试您的设置。

或者，按照本页上的分步说明：

- [创建配置文件](#create-a-profile) - 用于组织服务器的工作空间
- [将 MCP 服务器添加到您的配置文件](#add-mcp-servers) - 从目录中选择工具
- [连接客户端](#connect-clients) - 将 AI 应用程序链接到您的配置文件
- [验证连接](#verify-connections) - 测试一切是否正常工作

配置完成后，您的 AI 应用程序可以使用配置文件中的所有服务器。

> [!TIP]
> 更喜欢从终端工作？请参阅[从 CLI 使用 MCP 工具包](/ai/mcp-catalog-and-toolkit/cli)了解如何使用 `docker mcp` 命令。

## 创建配置文件

配置文件将您的 MCP 服务器组织成集合。为您的工作创建一个配置文件：

> [!NOTE]
> 如果您从 MCP 工具包的先前版本升级，您现有的服务器配置已经在 `default` 配置文件中。您可以继续使用默认配置文件或为不同项目创建新的配置文件。

1. 在 Docker Desktop 中，选择 **MCP Toolkit** 并选择 **Profiles** 选项卡。
2. 选择 **Create profile**。
3. 输入配置文件的名称（例如"Frontend development"）。
4. 可选地，现在添加服务器和客户端，或稍后添加。
5. 选择 **Create**。

您的新配置文件出现在配置文件列表中。

## 添加 MCP 服务器

1. 在 Docker Desktop 中，选择 **MCP Toolkit** 并选择 **Catalog** 选项卡。
2. 浏览目录并选择要添加的服务器。
3. 选择 **Add to** 按钮并选择是要将服务器添加到现有配置文件还是创建新配置文件。

如果服务器需要配置，服务器名称旁边会出现 **Configuration Required** 徽章。您必须在使用服务器之前完成必需的配置。

您现在已成功将 MCP 服务器添加到您的配置文件。接下来，连接 MCP 客户端以使用配置文件中的服务器。

## 连接客户端

要将客户端连接到 MCP 工具包：

1. 在 Docker Desktop 中，选择 **MCP Toolkit** 并选择 **Clients** 选项卡。
2. 在列表中找到您的应用程序。
3. 选择 **Connect** 以配置客户端。

如果您的客户端未列出，您可以通过配置客户端运行带有您的配置文件的网关来手动通过 `stdio` 连接 MCP 工具包：

```plaintext
docker mcp gateway run --profile my_profile
```

例如，如果您的客户端使用 JSON 文件来配置 MCP 服务器，您可以添加如下条目：

```json {title="示例配置"
{
  "servers": {
    "MCP_DOCKER": {
      "command": "docker",
      "args": ["mcp", "gateway", "run", "--profile", "my_profile"],
      "type": "stdio"
    }
  }
}
```

有关如何手动设置 MCP 服务器的说明，请查阅您正在使用的应用程序的文档。

## 验证连接

请参阅相关部分以获取有关如何验证设置是否正常工作的说明：

- [Claude Code](#claude-code)
- [Claude Desktop](#claude-desktop)
- [OpenAI Codex](#codex)
- [Continue](#continue)
- [Cursor](#cursor)
- [Gemini](#gemini)
- [Goose](#goose)
- [LM Studio](#lm-studio)
- [OpenCode](#opencode)
- [Sema4.ai](#sema4)
- [Visual Studio Code](#vscode)
- [Zed](#zed)
- [Mistral Vibe](#mistral-vibe)

### Claude Code

如果您为特定项目配置了 MCP 工具包，请导航到相关的项目目录。然后运行 `claude mcp list`。输出应该显示 `MCP_DOCKER` 处于"connected"状态：

```console
$ claude mcp list
Checking MCP server health...

MCP_DOCKER: docker mcp gateway run - ✓ Connected
```

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```console
$ claude "Use the GitHub MCP server to show me my open pull requests"
```

### Claude Desktop

重新启动 Claude Desktop 并检查聊天输入中的 **Search and tools** 菜单。您应该看到 `MCP_DOCKER` 服务器已列出并启用：

![Claude Desktop](/assets/desktop/features/mcp-catalog-and-toolkit/images/claude-desktop.avif)

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```plaintext
Use the GitHub MCP server to show me my open pull requests
```

### Codex

运行 `codex mcp list` 以查看活动的 MCP 服务器及其状态。`MCP_DOCKER` 服务器应该出现在列表中，状态为"enabled"：

```console
$ codex mcp list
Name        Command  Args             Env  Cwd  Status   Auth
MCP_DOCKER  docker   mcp gateway run  -    -    enabled  Unsupported
```

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```console
$ codex "Use the GitHub MCP server to show me my open pull requests"
```

### Continue

通过运行 `cn` 启动 Continue 终端 UI。使用 `/mcp` 命令查看活动的 MCP 服务器及其状态。`MCP_DOCKER` 服务器应该出现在列表中，状态为"connected"：

```plaintext
   MCP Servers

   ➤ 🟢 MCP_DOCKER (🔧75 📝3)
     🔄 Restart all servers
     ⏹️ Stop all servers
     🔍 Explore MCP Servers
     Back

   ↑/↓ to navigate, Enter to select, Esc to go back
```

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```console
$ cn "Use the GitHub MCP server to show me my open pull requests"
```

### Cursor

打开 Cursor。如果您为特定项目配置了 MCP 工具包，请打开相关的项目目录。然后导航到 **Cursor Settings > Tools & MCP**。您应该在 **Installed MCP Servers** 下看到 `MCP_DOCKER`：

![Cursor](/assets/desktop/features/mcp-catalog-and-toolkit/images/cursor.avif)

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```plaintext
Use the GitHub MCP server to show me my open pull requests
```

### Gemini

运行 `gemini mcp list` 以查看活动的 MCP 服务器及其状态。`MCP_DOCKER` 应该出现在列表中，状态为"connected"。

```console
$ gemini mcp list
Configured MCP servers:

✓ MCP_DOCKER: docker mcp gateway run (stdio) - Connected
```

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```console
$ gemini "Use the GitHub MCP server to show me my open pull requests"
```

### Goose

<Tabs :tabs="[{label:'桌面应用',value:'Desktop app'},{label:'CLI',value:'CLI'}]">

<TabItem value="Desktop app">

打开 Goose 桌面应用程序并在侧边栏中选择 **Extensions**。在 **Enabled Extensions** 下，您应该看到一个名为 `Mcpdocker` 的扩展：

![Goose 桌面应用](/assets/desktop/features/mcp-catalog-and-toolkit/images/goose.avif)

</TabItem>

<TabItem value="CLI">

运行 `goose info -v` 并在扩展下查找名为 `mcpdocker` 的条目。状态应显示 `enabled: true`：

```console
$ goose info -v
…
    mcpdocker:
      args:
      - mcp
      - gateway
      - run
      available_tools: []
      bundled: null
      cmd: docker
      description: The Docker MCP Toolkit allows for easy configuration and consumption of MCP servers from the Docker MCP Catalog
      enabled: true
      env_keys: []
      envs: {}
      name: mcpdocker
      timeout: 300
      type: stdio
```

</TabItem>

</Tabs>

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```plaintext
Use the GitHub MCP server to show me my open pull requests
```

### LM Studio

重新启动 LM Studio 并开始新的聊天。打开集成菜单并查找名为 `mcp/mcp-docker` 的条目。使用切换开关启用服务器：

![LM Studio](/assets/desktop/features/mcp-catalog-and-toolkit/images/lm-studio.avif)

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```plaintext
Use the GitHub MCP server to show me my open pull requests
```

### OpenCode

OpenCode 配置文件（默认位于 `~/.config/opencode/opencode.json`）包含 MCP 工具包的设置：

```json
{
  "mcp": {
    "MCP_DOCKER": {
      "type": "local",
      "command": ["docker", "mcp", "gateway", "run"],
      "enabled": true
    }
  },
  "$schema": "https://opencode.ai/config.json"
}
```

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```console
$ opencode "Use the GitHub MCP server to show me my open pull requests"
```

### Sema4.ai Studio {#sema4}

在 Sema4.ai Studio 中，在侧边栏中选择 **Actions**，然后选择 **MCP Servers** 选项卡。您应该在列表中看到 Docker MCP Toolkit：

![Sema4.ai Studio 中的 Docker MCP Toolkit](/assets/desktop/features/mcp-catalog-and-toolkit/images/sema4-mcp-list.avif)

要将 MCP Toolkit 与 Sema4.ai 一起使用，请将其添加为代理操作。找到要连接到 MCP Toolkit 的代理并打开代理编辑器。选择 **Add Action**，在列表中启用 Docker MCP Toolkit，然后保存您的代理：

![在 Sema4.ai Studio 中编辑代理](/assets/desktop/features/mcp-catalog-and-toolkit/images/sema4-edit-agent.avif)

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```plaintext
Use the GitHub MCP server to show me my open pull requests
```

### Visual Studio Code {#vscode}

打开 Visual Studio Code。如果您为特定项目配置了 MCP 工具包，请打开相关的项目目录。然后打开 **Extensions** 面板。您应该在已安装的 MCP 服务器下看到 `MCP_DOCKER` 服务器：

![Visual Studio Code 中安装的 MCP_DOCKER](/assets/desktop/features/mcp-catalog-and-toolkit/images/vscode-extensions.avif)

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```plaintext
Use the GitHub MCP server to show me my open pull requests
```

### Zed

启动 Zed 并打开代理设置：

![从命令面板打开 Zed 代理设置](/assets/desktop/features/mcp-catalog-and-toolkit/images/zed-cmd-palette.avif)

确保 `MCP_DOCKER` 在 MCP Servers 部分中列出并启用：

![Zed 代理设置中的 MCP_DOCKER](/assets/desktop/features/mcp-catalog-and-toolkit/images/zed-agent-settings.avif)

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```plaintext
Use the GitHub MCP server to show me my open pull requests
```

### Mistral Vibe

Mistral Vibe 使用位于 `~/.vibe/config.toml` 的 TOML 配置文件。在 `[[mcp_servers]]` 部分中将 MCP Toolkit 添加为 stdio MCP 服务器：

<Tabs :tabs="[{label:'Linux',value:'Linux'},{label:'macOS',value:'macOS'},{label:'Windows',value:'Windows'}]">

<TabItem value="Linux">

```toml
[[mcp_servers]]
name = "MCP_DOCKER"
transport = "stdio"
command = ["docker"]
args = ["mcp", "gateway", "run", "--profile", "my_profile"]
startup_timeout_sec = 60
disabled = false
```

</TabItem>

<TabItem value="macOS">

```toml
[[mcp_servers]]
name = "MCP_DOCKER"
transport = "stdio"
command = ["docker"]
args = ["mcp", "gateway", "run", "--profile", "my_profile"]
startup_timeout_sec = 60
disabled = false
```

</TabItem>

<TabItem value="Windows">

在 Windows 上，Docker 安装路径（`C:\Program Files\Docker\...`）包含空格。使用带有完整 `docker.exe` 路径的列表作为 `command`，并添加 MCP Python SDK 默认不继承的 `PROGRAMFILES` 和 `PROGRAMDATA` 环境变量：

```toml
[[mcp_servers]]
name = "MCP_DOCKER"
transport = "stdio"
command = ["C:/Program Files/Docker/Docker/resources/bin/docker.exe"]
args = ["mcp", "gateway", "run", "--profile", "my_profile"]
env = { PROGRAMFILES = "C:\\Program Files", PROGRAMDATA = "C:\\ProgramData" }
startup_timeout_sec = 60
disabled = false
```

</TabItem>

</Tabs>

建议使用 `startup_timeout_sec = 60`，因为 Docker MCP Gateway 大约需要 15-25 秒才能启动。默认超时为 10 秒，这不足以让网关初始化。

重新启动 Vibe。在 Vibe CLI 会话中，运行 `/mcp` 以查看活动的 MCP 服务器。`MCP_DOCKER` 服务器应该出现在列表中：

```console
$ vibe
> /mcp
```

通过提交调用您已安装的 MCP 服务器之一的提示来测试连接：

```console
$ vibe "Use the GitHub MCP server to show me my open pull requests"
```

## 延伸阅读

- [MCP 配置文件](/ai/mcp-catalog-and-toolkit/profiles)
- [MCP 工具包](/ai/mcp-catalog-and-toolkit/toolkit)
- [MCP 目录](/ai/mcp-catalog-and-toolkit/catalog)
- [MCP 网关](/ai/mcp-catalog-and-toolkit/mcp-gateway)
