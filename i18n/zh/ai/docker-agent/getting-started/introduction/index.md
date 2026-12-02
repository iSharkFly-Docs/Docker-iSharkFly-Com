---
title: 简介
description: Docker Agent 是一个多代理运行时，让您可以通过 YAML 或 HCL 配置来构建、运行和共享 AI 代理——无需编写粘合代码。
---

# 简介

_Docker Agent 是一个多代理运行时，让您可以通过 YAML 或 HCL 配置来构建、运行和共享 AI 代理——无需编写粘合代码。_

## 什么是 Docker Agent？

Docker Agent 是 Docker 推出的一款开源工具，用于编排具有专业能力和工具的 AI 代理。您无需编写代码来连接 LLM、工具和工作流，只需在 YAML 或 HCL 中**声明**您的代理——包括它们的模型、个性、工具以及协作方式——Docker Agent 会处理其余一切。

- **多代理架构** — 构建专注于不同任务的层级化代理团队，彼此之间可以委派工作。
- **丰富的工具生态系统** — 内置文件、Shell、记忆和待办事项等工具。可通过 [Docker MCP 目录](https://hub.docker.com/u/mcp) 中的任何 MCP 服务器进行扩展。
- **多模型支持** — OpenAI、Anthropic、Google Gemini、AWS Bedrock、Docker Model Runner，以及具有共享默认值的可复用提供商定义。
- **打包与共享** — 将代理推送到 OCI 注册表，可在任何地方拉取使用，就像 Docker 镜像一样。
- **多种交互界面** — 交互式 TUI、无头 CLI、HTTP API 服务器、MCP 模式和 A2A 协议支持。
- **安全优先设计** — 工具确认提示、通过 Docker 容器化的 MCP 工具、客户端隔离和资源范围限定。

## 为什么选择 Docker Agent？

在使用各种框架构建 AI 代理多年后，Docker 团队一直在问同样的问题：

- **如何让构建代理变得不那么麻烦？** — 大多数代理使用相同的构建模块。Docker Agent 开箱即用地提供了这些模块。
- **我们能重用这些构建模块吗？** — 声明式的 YAML 或 HCL 配置意味着您可以混合搭配代理、模型和工具，无需重写代码。
- **如何轻松共享代理？** — 将代理推送到任何 OCI 注册表，只需一条命令即可在任何地方运行。

Docker Agent 以开源方式构建，以便社区能够利用这项工作并为其未来发展做出贡献。

## 工作原理

Docker Agent 的核心遵循一个简单的循环：

1. **您在 YAML 或 HCL 中定义代理** — 包括它们的模型、指令、工具和子代理。
2. **您通过 TUI、CLI 或 API 运行代理**。
3. **代理处理您的请求** — 调用工具、委派给子代理，并逐步推理。
4. **结果通过事件驱动架构实时流式返回**。

```yaml
# 最小化的代理定义
agents:
  root:
    model: openai/gpt-5
    description: A helpful assistant
    instruction: You are a helpful assistant.
    toolsets:
      - type: think
```

```bash
# 运行它
$ docker agent run agent.yaml
```

> [!TIP]
> 如果您想立即构建第一个代理，请直接跳转到[快速入门](/ai/docker-agent/getting-started/quickstart/)。

## 下一步

- [**安装**](/ai/docker-agent/getting-started/installation/) — 在 macOS、Linux 或 Windows 上安装 Docker Agent。
- [**快速入门**](/ai/docker-agent/getting-started/quickstart/) — 在 5 分钟内构建您的第一个代理。
