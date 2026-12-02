---
title: 从 CLI 使用 MCP 工具包
description: 使用 Docker MCP CLI 管理 MCP 配置文件、服务器和目录。
---

# 从 CLI 使用 MCP 工具包

> **可用性：** Beta 版

> [!NOTE]
> 此处记录的 `docker mcp` 命令在 Docker Desktop 4.62 及更高版本中可用。早期版本可能不支持所有显示的命令。

`docker mcp` 命令允许您从终端管理 MCP 配置文件、服务器、OAuth 凭据和目录。使用 CLI 进行脚本编写、自动化和无头环境。

## 配置文件

### 创建配置文件

```console
$ docker mcp profile create --name <profile-id>
```

配置文件 ID 用于在后续命令中引用配置文件：

```console
$ docker mcp profile create --name web-dev
```

### 列出配置文件

```console
$ docker mcp profile list
```

### 查看配置文件

```console
$ docker mcp profile show <profile-id>
```

### 删除配置文件

```console
$ docker mcp profile remove <profile-id>
```

> [!CAUTION]
> 删除配置文件会删除其所有服务器配置和设置。此操作无法撤消。

## 服务器

### 浏览目录

列出可用的服务器及其 ID：

```console
$ docker mcp catalog server ls mcp/docker-mcp-catalog
```

输出按名称列出每个服务器。名称（例如 `playwright` 或 `github-official`）是在 `catalog://` URI 中使用的服务器 ID。

要在 Docker Desktop 中查找服务器 ID，请打开 **MCP Toolkit** > **Catalog**，选择一个服务器，然后查看 **Server ID** 字段。

### 将服务器添加到配置文件

服务器通过 URI 引用。URI 格式取决于服务器的来源：

| 格式                                  | 来源                       |
| ------------------------------------- | -------------------------- |
| `catalog://<catalog-ref>/<server-id>` | OCI 目录                   |
| `docker://<image>:<tag>`              | Docker 镜像                |
| `https://<url>/v0/servers/<uuid>`     | MCP 社区注册表             |
| `file://<path>`                       | 本地 YAML 或 JSON 文件     |

最常见的格式是 `catalog://`，其中 `<catalog-ref>` 匹配 **Catalog** 字段，`<server-id>` 匹配 Docker Desktop 或 `catalog server ls` 输出中显示的 **Server ID** 字段：

```console
$ docker mcp profile server add <profile-id> \
  --server catalog://<catalog-ref>/<server-id>
```

在一个命令中添加多个服务器：

```console
$ docker mcp profile server add web-dev \
  --server catalog://mcp/docker-mcp-catalog/github-official \
  --server catalog://mcp/docker-mcp-catalog/playwright
```

要添加在本地 YAML 文件中定义的服务器：

```console
$ docker mcp profile server add my-profile \
  --server file://./my-server.yaml
```

YAML 文件定义服务器镜像和配置：

```yaml
name: my-server
title: My Server
type: server
image: myimage:latest
description: Description of the server
```

如果服务器需要 OAuth 身份验证，请在添加后在 Docker Desktop 中授权。请参阅 [OAuth 身份验证](/ai/mcp-catalog-and-toolkit/toolkit#oauth-authentication)。

### 列出服务器

列出所有配置文件中的所有服务器：

```console
$ docker mcp profile server ls
```

按配置文件筛选：

```console
$ docker mcp profile server ls --filter profile=web-dev
```

### 删除服务器

```console
$ docker mcp profile server remove <profile-id> --name <server-name>
```

一次删除多个服务器：

```console
$ docker mcp profile server remove web-dev \
  --name github-official \
  --name playwright
```

### 配置服务器设置

设置和检索配置文件中服务器的配置值：

```console
$ docker mcp profile config <profile-id> --set <server-id>.<key>=<value>
$ docker mcp profile config <profile-id> --get-all
$ docker mcp profile config <profile-id> --del <server-id>.<key>
```

服务器配置键及其预期值由每个服务器定义。请查看服务器的文档或其在 Docker Desktop 中 **MCP Toolkit** > **Catalog** > **Configuration** 下的条目。

## 网关

使用特定配置文件运行 MCP 网关：

```console
$ docker mcp gateway run --profile <profile-id>
```

省略 `--profile` 以使用默认配置文件。

### 手动连接客户端

要连接 Docker Desktop 中未列出的任何客户端，请将其配置为通过 `stdio` 运行网关。例如，在基于 JSON 的客户端配置中：

```json
{
  "servers": {
    "MCP_DOCKER": {
      "command": "docker",
      "args": ["mcp", "gateway", "run", "--profile", "web-dev"],
      "type": "stdio"
    }
  }
}
```

对于 Claude Desktop，格式为：

```json
{
  "mcpServers": {
    "MCP_DOCKER": {
      "command": "docker",
      "args": ["mcp", "gateway", "run", "--profile", "web-dev"]
    }
  }
}
```

### 连接命名客户端

将支持的客户端连接到配置文件：

```console
$ docker mcp client connect <client> --profile <profile-id>
```

例如，将 VS Code 连接到特定项目的配置文件：

```console
$ docker mcp client connect vscode --profile my-project
```

这会在当前目录中创建一个 `.vscode/mcp.json` 文件。由于这是用户特定的文件，请将其添加到 `.gitignore`：

```console
$ echo ".vscode/mcp.json" >> .gitignore
```

## 共享配置文件

使用 OCI 注册表或版本控制与团队共享配置文件。

### 通过 OCI 注册表共享

配置文件作为 OCI 工件通过任何兼容 OCI 的注册表共享。出于安全原因，不包括凭据。团队成员在拉取后需要单独配置身份验证凭据。

要将名为 `web-dev` 的现有配置文件推送到 OCI 注册表：

```console
$ docker mcp profile push web-dev registry.example.com/profiles/web-dev:v1
```

要拉取相同的配置文件：

```console
$ docker mcp profile pull registry.example.com/profiles/team-standard:latest
```

### 通过版本控制共享

对于特定项目的配置文件，您可以使用 `export` 和 `import` 命令，并将配置文件与代码一起存储在版本控制中。团队成员可以导入文件以获得相同的配置。

要将配置文件导出到项目目录：

```console
$ mkdir -p .docker
$ docker mcp profile export web-dev .docker/mcp-profile.json
```

克隆存储库的团队成员可以导入配置文件：

```console
$ docker mcp profile import .docker/mcp-profile.json
```

这会创建一个配置文件，其中包含文件中定义的服务器和配置。如果需要，必须单独配置任何身份验证凭据。

## 自定义目录

自定义目录允许您为团队或组织策划一个专注的服务器集合。有关自定义目录是什么以及何时使用它们的概述，请参阅[自定义目录](/ai/mcp-catalog-and-toolkit/catalog#custom-catalogs)。

目录通过 OCI 引用来引用，例如 `registry.example.com/mcp/my-catalog:latest`。目录中的服务器使用与[将服务器添加到配置文件](#add-servers-to-a-profile)时相同的 URI 方案。

### 自定义 Docker 目录

使用 Docker 目录作为基础，然后添加或删除服务器以适应您组织的需求。首先复制它：

```console
$ docker mcp catalog tag mcp/docker-mcp-catalog \
  registry.example.com/mcp/company-tools:latest
```

列出它包含的服务器：

```console
$ docker mcp catalog server ls registry.example.com/mcp/company-tools:latest
```

删除您的组织不批准的服务器：

```console
$ docker mcp catalog server remove \
  registry.example.com/mcp/company-tools:latest \
  --name <server-name>
```

添加您自己的私有服务器，打包为 Docker 镜像：

```console
$ docker mcp catalog server add registry.example.com/mcp/company-tools:latest \
  --server docker://registry.example.com/mcp/internal-api:latest \
  --server docker://registry.example.com/mcp/data-pipeline:latest
```

准备就绪后推送：

```console
$ docker mcp catalog push registry.example.com/mcp/company-tools:latest
```

### 从头开始构建目录

要精确包含您选择的内容而不包含其他任何内容，请从头开始创建目录。您可以包含来自 Docker 目录的服务器、您自己的私有镜像或两者兼有。

创建目录并指定要包含的服务器：

```console
$ docker mcp catalog create registry.example.com/mcp/data-tools:latest \
  --title "Data Analysis Tools" \
  --server catalog://mcp/docker-mcp-catalog/sequentialthinking \
  --server catalog://mcp/docker-mcp-catalog/brave \
  --server docker://registry.example.com/mcp/analytics:latest
```

查看结果：

```console
$ docker mcp catalog show registry.example.com/mcp/data-tools:latest
```

推送以分发：

```console
$ docker mcp catalog push registry.example.com/mcp/data-tools:latest
```

### 分发目录

推送您的目录以便团队成员可以导入它：

```console
$ docker mcp catalog push <oci-reference>
```

团队成员可以使用 CLI 拉取它：

```console
$ docker mcp catalog pull <oci-reference>
```

或者使用 Docker Desktop 导入：选择 **MCP Toolkit** > **Catalog** > **Import catalog** 并输入 OCI 引用。

### 将自定义目录与网关一起使用

使用您的目录而不是默认的 Docker 目录运行网关：

```console
$ docker mcp gateway run --catalog <oci-reference>
```

对于[动态 MCP](/ai/mcp-catalog-and-toolkit/dynamic-mcp)，其中代理在对话期间发现并添加服务器，这将代理可以找到的内容限制为您策划的集合。

要在不使用配置文件的情况下从目录中启用特定服务器：

```console
$ docker mcp gateway run --catalog <oci-reference> \
  --servers <name1> --servers <name2>
```

## 延伸阅读

- [MCP 工具包入门](/ai/mcp-catalog-and-toolkit/get-started)
- [MCP 配置文件](/ai/mcp-catalog-and-toolkit/profiles)
- [MCP 目录](/ai/mcp-catalog-and-toolkit/catalog)
- [MCP 网关](/ai/mcp-catalog-and-toolkit/mcp-gateway)
