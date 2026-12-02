---
title: Docker Agent
description: Docker Agent 允许您构建、编排和共享作为团队协作的 AI 代理。
---

# Docker Agent

[Docker Agent](https://github.com/docker/docker-agent) 是一个用于构建专业 AI 代理团队的开源框架。您无需向单一的通用模型提问，而是可以定义具有特定角色和指令的代理，让它们协作解决问题。使用任何 LLM 提供商从终端运行这些代理团队。

> [!NOTE]
> Docker Agent 是用于构建和运行自定义代理团队的框架。
> 有关 Docker 内置的 AI 助手，请参阅 [Gordon](/ai/gordon/)（`docker ai`）。

## 为什么需要代理团队

让一个代理处理复杂工作意味着持续的上下文切换。相反，可以将工作分配给专注的代理——每个代理处理其最擅长的部分。Docker Agent 负责协调。

以下是一个调试问题的双代理团队：

```yaml
agents:
  root:
    model: openai/gpt-5-mini # 更改为您想要使用的模型
    description: Bug investigator
    instruction: |
      Analyze error messages, stack traces, and code to find bug root causes.
      Explain what's wrong and why it's happening.
      Delegate fix implementation to the fixer agent.
    sub_agents: [fixer]
    toolsets:
      - type: filesystem
      - type: mcp
        ref: docker:duckduckgo

  fixer:
    model: anthropic/claude-sonnet-4-5 # 更改为您想要使用的模型
    description: Fix implementer
    instruction: |
      Write fixes for bugs diagnosed by the investigator.
      Make minimal, targeted changes and add tests to prevent regression.
    toolsets:
      - type: filesystem
      - type: shell
```

根代理调查并解释问题。当它理解问题后，会将任务交给 `fixer` 进行实现。每个代理都专注于其专长领域。

## 安装

Docker Agent 包含在 Docker Desktop 4.63 及更高版本中。在 Docker Desktop 4.49 到 4.62 版本中，此功能称为 cagent。

对于 Docker Engine 用户或自定义安装：

- **Homebrew**: `brew install docker-agent`
- **Winget**: `winget install Docker.Agent`
- **预构建二进制文件**: [GitHub releases](https://github.com/docker/docker-agent/releases)
- **从源代码构建**: 请参阅 [Docker Agent 仓库](https://github.com/docker/docker-agent?tab=readme-ov-file#build-from-source)

`docker-agent` 二进制文件应复制到 `~/.docker/cli-plugins`，然后可以使用 `docker agent` 命令。或者，它可以作为独立二进制文件使用。

## 快速入门

尝试 bug 分析器团队：

1. 为您想要使用的模型提供商设置 API 密钥：

   ```console
   $ export ANTHROPIC_API_KEY=<your_key>  # 用于 Claude 模型
   $ export OPENAI_API_KEY=<your_key>     # 用于 OpenAI 模型
   $ export GOOGLE_API_KEY=<your_key>     # 用于 Gemini 模型
   ```

2. 将[示例配置](#why-agent-teams)保存为 `debugger.yaml`。

3. 运行您的代理团队：

   ```console
   $ docker agent run debugger.yaml
   ```

您将看到一个提示符，可以在其中描述 bug 或粘贴错误消息。调查员分析问题，然后将任务交给修复者进行实现。

## 工作原理

您与_根代理_交互，它可以将工作委托给您定义的子代理。每个代理：

- 使用自己的模型和参数
- 拥有自己的上下文（代理之间不共享知识）
- 可以访问内置工具，如待办事项列表、记忆和任务委托
- 可以通过 [MCP 服务器](/ai/mcp-catalog-and-toolkit/mcp-gateway)使用外部工具

根代理将任务委托给 `sub_agents` 下列出的代理。子代理可以拥有自己的子代理，形成更深的层次结构。

## 配置选项

代理配置是 YAML 文件。基本结构如下：

```yaml
agents:
  root:
    model: claude-sonnet-4-0
    description: Brief role summary
    instruction: |
      Detailed instructions for this agent...
    sub_agents: [helper]

  helper:
    model: gpt-5-mini
    description: Specialist agent role
    instruction: |
      Instructions for the helper agent...
```

您还可以配置模型设置（如上下文限制）、工具（包括 MCP 服务器）等。有关完整详情，请参阅[配置参考](/ai/docker-agent/configuration/overview/)。

## 共享代理团队

代理配置被打包为 OCI 制品。像容器镜像一样推送和拉取它们：

```console
$ docker agent share push ./debugger.yaml myusername/debugger
$ docker agent share pull myusername/debugger
```

使用 Docker Hub 或任何 OCI 兼容的注册表。如果仓库不存在，推送会创建它。

## 浏览文档

- [快速入门](/ai/docker-agent/getting-started/quickstart/)：构建并运行您的第一个代理团队。
- [最佳实践](/ai/docker-agent/guides/tips/)：构建有效的代理团队。
- [编辑器集成](/ai/docker-agent/features/acp/)：通过 ACP 从编辑器使用 Docker Agent。
- [MCP 客户端](/ai/docker-agent/tools/mcp/)：在 MCP 客户端中将代理用作工具。
- [MCP 网关](/ai/mcp-catalog-and-toolkit/mcp-gateway)：通过 Docker MCP 网关将代理连接到外部工具。
- [配置参考](/ai/docker-agent/configuration/overview/)：配置代理、模型设置和工具。
- [CLI 参考](/ai/docker-agent/features/cli/)：查找用于运行和共享代理团队的 Docker Agent 命令和标志。

在 [Docker Agent 仓库](https://github.com/docker/docker-agent/tree/main/examples)中浏览示例代理配置。
