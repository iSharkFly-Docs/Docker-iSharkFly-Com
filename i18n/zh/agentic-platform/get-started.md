---
title: Docker 智能代理平台入门
description: 在云沙箱中使用编码代理查看示例项目，或从 shell 构建和预览项目，无需设置本地开发环境。
---

# Docker 智能代理平台入门

使用云沙箱通过编码代理查看项目，或从 shell 构建和运行应用程序，无需在计算机上设置项目。

两种路径都介绍了相同的云沙箱生命周期：启动环境、运行任务、保存工作以及暂停或删除它。在浏览器中完成任一路径，然后使用[指南](/agentic-platform/guides/)进行共享、远程开发或将本地工作移至云端。

## 开始之前

你需要一个具有有效 [Docker 智能代理平台订阅](/agentic-platform/signup#activate-cloud-access)的个人 Docker 帐户。

两个工作流程都使用公共示例项目，因此你不需要 GitHub 令牌。在启动之前查看计算价格和计时器。选择**停止**作为超时操作以保留文件。沙箱运行时计费计算费用；关闭浏览器不会停止它。

## 选择工作流程

- [使用编码代理](#use-a-coding-agent) 让 Claude Code 查看示例项目并保存其发现。你需要一个 Anthropic API 密钥。
- [使用 shell](#use-a-shell) 构建和运行示例应用程序，并在浏览器中预览它。你不需要模型提供商 API 密钥。

## 使用编码代理

在**密钥**下添加 Anthropic API 密钥，或在启动沙箱时输入它。你的模型提供商单独计费推理费用，与 Docker 的沙箱计算费用分开。有关其他代理及其凭证，请参阅[工具包](/agentic-platform/kits)和[密钥](/agentic-platform/secrets)。

### 启动 Claude Code

1. 打开 [Docker 智能代理平台](https://agentic-platform.docker.com/)并选择 **+ 新建沙箱**。
2. 选择 Claude Code 工具包。
3. 如果尚未保存你的 Anthropic API 密钥，请添加它。不要在代理的提示中或沙箱内的文件中输入它。
4. 保留默认设置并选择**运行**。

在你第一次启动时，默认的**开放**网络策略允许出站访问任何主机。如果你使用自定义策略，请确保它允许访问 GitHub 和你的模型提供商。请参阅[网络策略](/agentic-platform/policies)。

当沙箱准备就绪时，其终端会打开 Claude Code。

### 给代理一个任务

你的本地文件不会挂载到云沙箱中。请 Claude Code 克隆并查看一个公共示例项目：

```text
将 https://github.com/docker/welcome-to-docker.git 克隆到
/home/agent/workspace/project，然后查看应用程序。
阅读源代码、package.json 和 Dockerfile。不要修改应用程序
或安装依赖项。
将以下内容写入 /home/agent/workspace/review.md：
- 对应用程序功能的简短解释。
- package.json 中定义的用于运行和构建的命令。
- Dockerfile 如何构建和提供应用程序的解释。
- 你会推荐的一个小改进，以及相关文件路径。
基于你阅读的文件进行审查。不要声称已运行应用程序。
在你的响应中总结你的发现。
```

Claude Code 在对话中总结项目，并将审查保存到 `/home/agent/workspace/review.md`。你可以在同一会话中提出后续问题或给它另一个任务。

继续到[保留你的工作](#keep-your-work)。

## 使用 shell

### 启动 shell

Shell 工具包启动一个没有代理的 Bash shell。

1. 打开 [Docker 智能代理平台](https://agentic-platform.docker.com/)并选择 **+ 新建沙箱**。
2. 打开工具包选择器并选择 **shell**。
3. 如果选择了保存的密钥或 GitHub 令牌，请取消选择它们以进行此演练。你也不需要 MCP 工具。
4. 在网络策略选择器中，选择**平衡**以允许访问 GitHub、Docker Hub 和 npm。取消选择**开放**（如果已选择）：将其与平衡组合不会限制开放的访问。查看计算价格和计时器，选择**停止**作为超时操作，然后选择**运行**。

如果你使用自定义网络策略，请确保它允许访问 GitHub、Docker Hub 和 npm。请参阅[网络策略](/agentic-platform/policies)。

当沙箱准备就绪时，其终端会打开一个 Bash shell。

### 构建和运行应用程序

你的本地文件不会挂载到云沙箱中。在浏览器终端中，克隆一个公共示例项目：

```console
$ git clone https://github.com/docker/welcome-to-docker.git project
$ cd project
```

Shell 工具包包含 Docker Engine。构建应用程序的容器镜像：

```console
$ docker build -t welcome-to-docker .
```

构建会在沙箱内安装应用程序的依赖项并编译它。完成后，启动容器并发布其端口：

```console
$ docker run -d --name welcome-to-docker -p 3000:3000 welcome-to-docker
```

### 预览应用程序

1. 在沙箱的详细信息页面上选择**连接**。
2. 在**通过端口连接**下，输入 `3000` 并选择**打开端口**。
3. 在浏览器中打开生成的 URL。

你应该会看到欢迎使用 Docker 应用程序。该应用程序在云沙箱中运行，因此你可以在不在计算机上安装 Docker 或 Node.js 的情况下试用它。

生成的 URL 是公开的，Docker 帐户身份验证不会保护它。仅使用非敏感数据。完成预览后，在**连接**中关闭端口，然后重新加载 URL 以确认访问已被撤销。有关完整的共享工作流程，包括从单独的浏览器会话检查访问，请按照[共享应用程序](/agentic-platform/guides/share-app)操作。

继续到[保留你的工作](#keep-your-work)。

## 保留你的工作

克隆的项目和你创建的任何文件都存储在沙箱中。文件不会自动与你的计算机或远程仓库同步。当你暂停并恢复沙箱时，它们仍然可用，但在删除沙箱时会丢失。

要将文件保留在沙箱外，请使用 CLI [传输文件](/ai/sandboxes/cloud/usage#transfer-files)，或提交并推送更改到仓库。在启动需要推送更改的沙箱时包含 [GitHub 凭证](/agentic-platform/secrets#github-credential)。

## 暂停、保持运行或删除沙箱

关闭浏览器会使沙箱保持运行状态。命令和后台进程可以继续运行，直到你暂停或删除沙箱，或其计时器到期。即使没有命令运行，沙箱运行时也会计费。

返回到控制台中的**沙箱**并选择下一步操作：

- 暂停沙箱以停止计算费用并保留其文件。在列表中确认它已暂停。要稍后继续，请重新打开沙箱并恢复它。恢复会以原始持续时间启动一个新的计时器。
- 如果代理仍有工作要做或要保持应用程序可用，则让它继续运行。检查到期时间：默认的**停止**操作会在一小时后停止沙箱（包括后台进程）并保留其文件。
- 当你不再需要它时删除它。首先推送你想保留的任何源代码更改。删除会移除仅存储在沙箱中的文件。

有关更多详细信息，请参阅[生命周期操作](/agentic-platform/sandboxes#manage-the-lifecycle)。

## 沙箱选项

有关启动设置，请参阅[工具包](/agentic-platform/kits)、[密钥](/agentic-platform/secrets)、[网络策略](/agentic-platform/policies)和 [MCP 工具](/agentic-platform/mcp)。有关计算平台和计时器操作，请参阅[沙箱](/agentic-platform/sandboxes)。在启动之前选择这些设置：凭证、工具、网络策略和计算大小之后无法更改。

## 下一步

要从你自己的终端运行任务，请按照[云 CLI 演练](/ai/sandboxes/cloud/#get-started)操作。对于编程工作流程，请参阅 [Sandboxes API 快速入门](/ai/sandboxes-api/get-started)。

继续进行有针对性的工作流程：

- [共享应用程序](/agentic-platform/guides/share-app)通过公共 URL。
- [远程开发](/agentic-platform/guides/remote-development)使用 VS Code 或 Cursor。
- [在云中继续本地工作](/agentic-platform/guides/local-handoff)并检索结果。
