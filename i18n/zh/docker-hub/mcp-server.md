---
title: Docker Hub MCP 服务器
description: Docker Hub MCP 服务器使 Docker Hub 镜像元数据可供 LLM 访问以进行内容发现。
---

# Docker Hub MCP 服务器

Docker Hub MCP 服务器是一个模型上下文协议（MCP）服务器，它与 Docker Hub API 进行接口，使丰富的镜像元数据可供 LLM 访问，从而实现智能内容发现和仓库管理。

有关 MCP 概念以及 MCP 服务器如何工作的更多信息，请参阅 [Docker MCP 目录和工具包](/ai/mcp-catalog-and-toolkit/)概述页面。

## 主要功能

- 高级 LLM 上下文：Docker 的 MCP 服务器为 LLM 提供了详细的、结构化的 Docker Hub 镜像上下文，使开发人员能够获得更智能、更相关的推荐，无论他们是选择基础镜像还是自动化 CI/CD 工作流程。
- 自然语言镜像发现：开发人员可以使用自然语言找到正确的容器镜像，无需记住标签或仓库名称。只需描述您需要什么，Docker Hub 就会返回与您的意图匹配的镜像。
- 简化的仓库管理：Hub MCP 服务器使代理能够通过自然语言管理仓库，获取镜像详细信息、查看统计信息、搜索内容并快速轻松地执行关键操作。

## 安装 Docker Hub MCP 服务器

1. 在 Docker Desktop 中，选择 **MCP Toolkit** 并选择 **Profiles** 选项卡，然后选择 **Create profile** 创建新配置文件，或选择现有配置文件使用。
2. 选择 **Catalog** 选项卡，搜索 **Docker Hub**，然后选择 **Add to** 将其添加到您的配置文件。
3. 选择 **Profiles** 选项卡，选择您添加了 Docker Hub 的配置文件，然后选择 Docker Hub MCP 服务器上的配置图标。输入您的 Docker Hub 用户名和个人访问令牌（PAT）。
4. 在同一配置文件的 **Clients** 部分下，如果您已经连接了客户端，它会自动连接。否则，选择加号图标添加客户端。

有关设置配置文件和连接客户端的更多详细信息，请参阅[开始使用 Docker MCP 工具包](/ai/mcp-catalog-and-toolkit/get-started)。

## 使用 Claude Desktop 作为客户端

1. 将 Docker Hub MCP 服务器配置添加到您的 `claude_desktop_config.json`：

   <Tabs :tabs="[{label:'For public repositories only',value:'For public repositories only'},{label:'For authenticated access',value:'For authenticated access'}]">

   <TabItem value="For public repositories only">

   ```json
   {
     "mcpServers": {
       "docker-hub": {
         "command": "node",
         "args": ["/FULL/PATH/TO/YOUR/docker-hub-mcp-server/dist/index.js", "--transport=stdio"]
       }
     }
   }
   ```

   其中：
   - `/FULL/PATH/TO/YOUR/docker-hub-mcp-server` 是您克隆仓库的完整路径

   </TabItem>

   <TabItem value="For authenticated access">

   ```json
   {
     "mcpServers": {
       "docker-hub": {
         "command": "node",
         "args": ["/FULL/PATH/TO/YOUR/docker-hub-mcp-server/dist/index.js", "--transport=stdio", "--username=YOUR_DOCKER_HUB_USERNAME"],
         "env": {
           "HUB_PAT_TOKEN": "YOUR_DOCKER_HUB_PERSONAL_ACCESS_TOKEN"
         }
       }
     }
   }
   ```

   其中：
   - `YOUR_DOCKER_HUB_USERNAME` 是您的 Docker Hub 用户名。
   - `YOUR_DOCKER_HUB_PERSONAL_ACCESS_TOKEN` 是 Docker Hub 个人访问令牌
   - `/FULL/PATH/TO/YOUR/docker-hub-mcp-server` 是您克隆仓库的完整路径

   </TabItem>

   </Tabs>

1. 保存配置文件并完全重启 Claude Desktop 以使更改生效。

## 在 Visual Studio Code 中使用

1. 将 Docker Hub MCP 服务器配置添加到 Visual Studio Code 中的用户设置（JSON）文件。您可以通过打开`命令面板`并输入 `Preferences: Open User Settings (JSON)` 来执行此操作。


   <Tabs :tabs="[{label:'For public repositories only',value:'For public repositories only'},{label:'For authenticated access',value:'For authenticated access'}]">

   <TabItem value="For public repositories only">

   ```json
   {
     "mcpServers": {
       "docker-hub": {
         "command": "node",
         "args": ["/FULL/PATH/TO/YOUR/docker-hub-mcp-server/dist/index.js", "--transport=stdio"]
       }
     }
   }
   ```

   其中：
   - `/FULL/PATH/TO/YOUR/docker-hub-mcp-server` 是您克隆仓库的完整路径

   </TabItem>

   <TabItem value="For authenticated access">

   ```json
   {
     "mcpServers": {
       "docker-hub": {
         "command": "node",
         "args": ["/FULL/PATH/TO/YOUR/docker-hub-mcp-server/dist/index.js", "--transport=stdio"],
         "env": {
           "HUB_USERNAME": "YOUR_DOCKER_HUB_USERNAME",
           "HUB_PAT_TOKEN": "YOUR_DOCKER_HUB_PERSONAL_ACCESS_TOKEN"
         }
       }
     }
   }
   ```

   其中：
   - `YOUR_DOCKER_HUB_USERNAME` 是您的 Docker Hub 用户名。
   - `YOUR_DOCKER_HUB_PERSONAL_ACCESS_TOKEN` 是 Docker Hub 个人访问令牌
   - `/FULL/PATH/TO/YOUR/docker-hub-mcp-server` 是您克隆仓库的完整路径

   </TabItem>

   </Tabs>

1. 打开`命令面板`并输入 `MCP: List Servers`。
1. 选择 `docker-hub` 并选择 `Start Server`。

## 使用其他客户端

要将 Docker Hub MCP 服务器集成到您自己的开发环境中，请参阅 [`hub-mcp` GitHub 仓库](https://github.com/docker/hub-mcp)上的源代码和安装说明。


## 使用示例

本节提供了使用 Docker Hub 工具进行常见操作的面向任务的示例。

### 查找镜像


```console
# 搜索官方镜像
$ docker ai "Search for official nginx images on Docker Hub"

# 搜索轻量级镜像以减少部署大小并提高性能
$ docker ai "Search for minimal Node.js images with small footprint"

# 获取基础镜像的最新标签
$ docker ai "Show me the latest tag details for go"

# 查找具有企业功能和可靠性的生产就绪数据库
$ docker ai "Search for production ready database images"

# 比较 Ubuntu 版本以为我的项目选择正确的版本
$ docker ai "Help me find the right Ubuntu version for my project"
```

### 仓库管理

```console
# 创建仓库
$ docker ai "Create a repository in my namespace"

# 列出我的命名空间中的所有仓库
$ docker ai "List all repositories in my namespace"

# 找出我的命名空间中占用空间最大的仓库
$ docker ai "Which of my repositories takes up the most space?"

# 查找最近未更新的仓库
$ docker ai "Which of my repositories haven't had any pushes in the last 60 days?"

# 找出当前处于活动状态并正在使用的仓库
$ docker ai "Show me my most recently updated repositories"

# 获取有关仓库的详细信息
$ docker ai "Show me information about my '<repository-name>' repository"
```

### 拉取/推送镜像


```console
# 拉取最新的 PostgreSQL 版本
$ docker ai "Pull the latest postgres image"

# 将镜像推送到您的 Docker Hub 仓库
$ docker ai "Push my <image-name> to my <repository-name> repository"
```

### 标签管理

```console
# 列出仓库的所有标签
$ $ docker ai "Show me all tags for my '<repository-name>' repository"

# 查找最近推送的标签
$ docker ai "What's the most recent tag pushed to my '<repository-name>' repository?"

# 使用架构过滤列出标签
$ docker ai "List tags for in the '<repository-name>' repository that support amd64 architecture"

# 获取有关特定标签的详细信息
$ docker ai "Show me details about the '<tag-name>' tag in the '<repository-name>' repository"

# 检查特定标签是否存在
$ docker ai "Check if version 'v1.2.0' exists for my 'my-web-app' repository"
```

### Docker 加固镜像

```console
# 列出可用的加固镜像
$ docker ai "What is the most secure image I can use to run a node.js application?"

# 转换 Dockerfile 以使用加固镜像
$ docker ai "Can you help me update my Dockerfile to use a docker hardened image instead of the current one"
```
> [!NOTE]
> 要访问 Docker 加固镜像，需要订阅。如果您有兴趣使用 Docker 加固镜像，请访问 [Docker 加固镜像](https://www.docker.com/products/hardened-images/)。


## 参考

本节提供了您可以在 Docker Hub MCP 服务器中找到的工具的全面列表。

### Docker Hub MCP 服务器工具

用于与您的 Docker 仓库交互并在 Docker Hub 上发现内容的工具。

| 名称 | 描述 |
|------|-------------|
| `check-repository` | 检查仓库 |
| `check-repository-tag` | 检查仓库标签 |
| `check-repository-tags` | 检查仓库标签 |
| `create-repository` | 创建新仓库 |
| `docker-hardened-images` | 列出指定命名空间中可用的 [Docker 加固镜像](https://www.docker.com/products/hardened-images/) |
| `get-namespaces` | 获取用户的组织/命名空间 |
| `get-repository-dockerfile` | 获取仓库的 Dockerfile |
| `get-repository-info` | 获取仓库信息 |
| `list-repositories-by-namespace` | 列出命名空间下的仓库 |
| `list-repository-tags` | 列出仓库标签 |
| `read-repository-tag` | 读取仓库标签 |
| `search` | 在 Docker Hub 上搜索内容 |
| `set-repository-dockerfile` | 为仓库设置 Dockerfile |
| `update-repository-info` | 更新仓库信息 |
