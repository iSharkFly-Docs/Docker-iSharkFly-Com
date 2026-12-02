---
title: Docker AI 概述
description: Docker 的 AI 工具帮助您构建、运行和管理 AI 驱动的应用程序和工作流。
---

# Docker AI 概述

Docker 提供了在整个开发工作流中使用 AI 的工具。每个工具都有不同的用途。

## 我需要哪个工具？

- [Docker 沙箱](/ai/sandboxes/): 使用 `sbx` CLI 在隔离环境中运行编程代理。
- [沙箱 API 和 SDK](/ai/sandboxes-api/): 从应用程序创建和管理云沙箱。
- [AI 治理](/ai/governance/): 使用 `sbx policy` 和 Docker Home 控制沙箱访问并审计操作。
- [Docker Agentic Platform](/agentic-platform/): 通过实验性 Web 控制台在云沙箱中运行代理。
- [Gordon](/ai/gordon/): 在 Docker Desktop 或使用 `docker ai` 获取 Docker 任务的 AI 帮助。
- [Model Runner](/ai/model-runner/): 使用 OpenAI 兼容的 API 和 `docker model` 在本地运行 AI 模型。
- [MCP 目录和工具包](/ai/mcp-catalog-and-toolkit/): 通过 MCP 和 `docker mcp` 将 AI 工具连接到外部服务。
- [Docker Agent](/ai/docker-agent/): 使用 `docker agent` 构建和编排自定义代理团队。
- [Docker Skills](/ai/skills/): 为兼容的编程代理提供 Docker 任务指导。

## 这些工具之间的关系

**Gordon** 是 Docker 的内置 AI 助手。它帮助处理 Docker 特定任务，如调试容器、编写 Dockerfile 和管理镜像。您可以通过 Docker Desktop 或 `docker ai` 命令与其交互。

**Docker Agent** 是一个开源框架，用于在 YAML 中定义 AI 代理团队。您可以配置具有特定角色、模型和工具的代理，然后从终端运行它们。Docker Agent 是一个通用代理运行时，不特定于 Docker 任务。

**Docker Skills** 是 Docker 官方的开源指令，用于处理 Docker 任务的兼容编程代理。通过代理支持的方法安装它们；它们也可以被 Docker Agent 和在 Docker 沙箱中运行的代理使用。浏览 [Docker Skills 目录](https://github.com/docker/skills#readme) 以获取当前指导。

Docker 沙箱为在[本地](/ai/sandboxes/get-started)或[云端](/ai/sandboxes/cloud/)运行编程代理提供隔离环境。沙箱是隔离层；代理本身是独立的工具。本地和云沙箱之间的代理配置和支持的功能有所不同。

Docker Agentic Platform 是一个实验性服务，用于在 Docker 管理的云沙箱中运行代理。其 Web 控制台提供工具包选择、凭证、网络策略、MCP 工具和沙箱生命周期控制。[激活订阅](/agentic-platform/signup)以使用云计算，按即用即付方式计费。

**Model Runner** 允许您在本地运行大型语言模型。其他工具如 Docker Agent 可以使用 Model Runner 作为模型提供者。

**MCP 目录和工具包**管理使用模型上下文协议在 AI 工具和外部服务之间的连接。Gordon、Docker Agent 和第三方工具都可以使用通过工具包配置的 MCP 服务器。
