---
title: MCP 网关
description: Docker 的 MCP 网关通过容器化的 MCP 服务器提供安全、集中和可扩展的 AI 工具编排，为开发人员、运维人员和安全团队赋能。
---

# MCP 网关

> [!NOTE]
> 作为 Docker AI 治理一部分的 MCP 网关是仅限邀请的功能。[联系 Docker 销售](https://www.docker.com/pricing/contact-sales/)了解更多。

MCP 网关是 Docker 的开源解决方案，用于编排模型上下文协议（MCP）服务器。它充当客户端和服务器之间的集中代理，管理配置、凭据和访问控制。

在不使用 MCP 网关的情况下使用 MCP 服务器时，您需要为每个 AI 应用程序单独配置应用程序。使用 MCP 网关，您配置应用程序连接到网关。然后网关处理[配置文件](/ai/mcp-catalog-and-toolkit/profiles)中所有服务器的服务器生命周期、路由和身份验证。

如果您使用启用了 MCP 工具包的 Docker Desktop，网关会在后台自动运行。您无需手动启动或配置它。本文档适用于想要了解网关工作原理或直接运行它以满足高级用例的用户。

## 工作原理

MCP 网关在具有受限权限、网络访问和资源使用的隔离 Docker 容器中运行 MCP 服务器。它包括内置的日志记录和调用追踪功能，以确保对 AI 工具活动的完全可见性和治理。

MCP 网关管理服务器的整个生命周期。当 AI 应用程序需要使用工具时，它向网关发送请求。网关识别哪个服务器处理该工具，如果服务器尚未运行，则将其作为 Docker 容器启动。然后网关注入任何所需的凭据，应用安全限制，并将请求转发到服务器。服务器处理请求并通过网关将结果返回给 AI 应用程序。

MCP 网关解决了一个根本问题：MCP 服务器只是需要在某处运行的程序。直接在您的机器上运行它们意味着要处理安装、依赖项、更新和安全风险。通过将它们作为由网关管理的容器运行，您可以获得隔离、一致的环境和集中控制。

网关与配置文件配合使用以确定哪些服务器可用。当您运行网关时，您使用 `--profile` 标志指定使用哪个配置文件来确定哪些服务器对客户端可用。

## 使用方法

要使用 MCP 网关，您需要启用 MCP 工具包的 Docker Desktop。按照 [MCP 工具包指南](/ai/mcp-catalog-and-toolkit/toolkit)通过 Docker Desktop 界面启用和配置服务器，或参阅[从 CLI 使用 MCP 工具包](/ai/mcp-catalog-and-toolkit/cli)了解基于终端的工作流程。

### 手动安装 MCP 网关

对于没有 Docker Desktop 的 Docker Engine，您需要在运行之前单独下载并安装 MCP 网关。

1. 从 [GitHub 发布页面](https://github.com/docker/mcp-gateway/releases/latest)下载最新的二进制文件。

2. 将二进制文件移动或符号链接到与您的操作系统匹配的目标位置：

   | 操作系统  | 二进制文件目标位置                |
   | --------- | --------------------------------- |
   | Linux     | `~/.docker/cli-plugins/docker-mcp`  |
   | macOS     | `~/.docker/cli-plugins/docker-mcp`  |
   | Windows   | `%USERPROFILE%\.docker\cli-plugins` |

3. 使二进制文件可执行：

   ```bash
   $ chmod +x ~/.docker/cli-plugins/docker-mcp
   ```

现在您可以使用 `docker mcp` 命令：

```bash
docker mcp --help
```

## 附加信息

有关 MCP 网关工作原理和可用自定义选项的更多详细信息，请参阅 [GitHub 上的完整文档](https://github.com/docker/mcp-gateway)。
