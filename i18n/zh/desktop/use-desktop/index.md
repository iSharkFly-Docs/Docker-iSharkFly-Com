---
title: 探索 Docker Desktop
description: 了解如何使用 Docker Desktop 中的 Docker Desktop 仪表板，包括快速搜索、Docker 菜单等功能
---

# 探索 Docker Desktop

当您打开 Docker Desktop 时，Docker Desktop 仪表板是您看到的第一个界面。

它提供了一个集中的界面来管理您的[容器](/desktop/use-desktop/container)、[镜像](/desktop/use-desktop/images)、[卷](/desktop/use-desktop/volumes)、[构建](/desktop/use-desktop/builds)、[Kubernetes 资源](/desktop/use-desktop/kubernetes)和[日志](/desktop/use-desktop/logs)。

仪表板还为您提供了快速访问 AI 工具、扩展、设置和帮助的入口，因此您很少需要离开 Docker Desktop。随时使用标题栏中的快速搜索功能直接跳转到容器、镜像、扩展、卷或文档。

> [!TIP]
>
> 您可以自定义左侧导航栏，只显示对您重要的选项卡，隐藏不需要的选项卡。右键点击左侧导航栏，选择**自定义**，然后选择、取消选择或重新排序选项卡。

## 登录

Docker 建议使用仪表板右上角的**登录**选项进行登录。登录后您可以：

- 直接从 Docker Desktop 访问您的 Docker Hub 仓库。
- 相比匿名用户，提高您的拉取速率限制。请参阅[使用限制](/docker-hub/usage/)。
- 通过[强化桌面](/desktop/enterprise/hardened-desktop/)增强组织容器化开发的安全态势。

Docker Desktop 会在 90 天后或 30 天无活动后自动登出。

在管理员访问权限受限的大型企业中，管理员可以[强制登录](/desktop/enterprise/enforce-sign-in/)。

> [!TIP]
>
> 探索 [Docker 的核心订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopSignIn)，了解 Docker 还能为您提供哪些服务。

## 使用 AI 功能

- [Gordon](/ai/gordon/)：内置在 Docker Desktop 和 Docker CLI 中的个人 AI 助手，旨在简化您的工作流程并帮助您更好地利用 Docker 生态系统。
- [Docker Model Runner](/ai/model-runner/)：使用 Docker 管理、运行和部署 AI 模型。
- [Docker MCP 工具包](/ai/mcp-catalog-and-toolkit/)：集成到 Docker Desktop 中的管理界面，让您可以在配置文件中设置、管理和运行容器化的 MCP 服务器，并将它们连接到 AI 代理。

### 扩展 Docker Desktop

- [Docker Offload](/offload/)：当本地资源不足时，在云端运行构建和容器。
- [Docker Hub](/docker-hub/)：搜索、浏览、拉取、运行或查看镜像详情。
- [Docker 扩展](/extensions/)：直接在 Docker Desktop 中添加第三方工具。

### 配置、故障排除和保持更新

- **设置**：选择仪表板标题栏中的设置图标来配置 Docker Desktop。
- **故障排除**：选择仪表板标题栏中的故障排除图标来调试问题或重启 Docker Desktop。
- **通知中心**：选择右下角的铃铛图标查看新版本、安装进度和其他更新。
- 学习中心：从仪表板标题栏打开，获取应用内教程和其他学习资源。
