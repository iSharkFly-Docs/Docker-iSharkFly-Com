---
title: Docker 沙盒
description: 在隔离环境中运行 AI 编程代理
---

# Docker 沙盒

Docker 沙盒可在您的本地机器或 Docker 托管的云基础设施上的隔离环境中运行 AI 编程代理。使用 `sbx` CLI 创建和管理这两种沙盒。

`sbx` CLI 和本地沙盒计算免费使用，包括商业用途。云计算采用[按需付费订阅](/agentic-platform/signup#billing)。模型提供商的费用另计。

组织管理员可以在开发人员机器上的本地沙盒中[集中管理沙盒网络、文件系统和 MCP 策略](/ai/governance/organization/)。此功能需要单独的付费订阅。

## 快速开始

[安装 `sbx` CLI](/ai/sandboxes/install) 并登录，然后选择运行代理的位置：

| 环境 | 用途 | 从这里开始 |
| --- | --- | --- |
| 本地沙盒 | 使用本地机器上的文件和支持的硬件 | [本地快速开始](/ai/sandboxes/get-started) |
| 云沙盒 | 在 Docker 托管的计算资源上运行，无需本地虚拟化 | [云端快速开始](/ai/sandboxes/cloud/#get-started) |

这两种环境有独立的凭证、网络策略和生命周期控制。在调整工作流程之前，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

要从应用程序创建和管理云沙盒，请参阅[沙盒 API 和 SDK](/ai/sandboxes-api/)。

## 探索文档

以下指南描述本地沙盒工作流程。有关云工作流程，请参阅[云沙盒](/ai/sandboxes/cloud/)。

- [代理](/ai/sandboxes/agents/)：选择代理并为本地沙盒配置。
- [工作流程](/ai/sandboxes/workflows/)：在沙盒中使用 Git、本地开发工具、身份验证和自动化。
- [配置](/ai/sandboxes/configuration/)：管理凭证、项目环境、GPU 透传和上游代理。
- [集成](/ai/sandboxes/integrations/)：通过 SSH 将编辑器和应用程序连接到沙盒。
- [MCP 网关](/ai/sandboxes/mcp-gateway)：注册 MCP 服务器并将其连接到沙盒化的代理。
- [工具包](/ai/sandboxes/customize/)：将工具和配置打包成可重用的沙盒环境。
- [架构](/ai/sandboxes/architecture)：了解微虚拟机隔离、工作空间挂载和网络。
- [安全](/ai/sandboxes/security/)：审查隔离、凭证处理和网络策略。
- [CLI 参考](/reference/cli/sbx/)：查找 `sbx` CLI 的命令和选项。
- [故障排除](/ai/sandboxes/troubleshooting)：诊断常见问题并找到解决方案。
- [常见问题](/ai/sandboxes/faq)：查找有关登录要求、遥测和其他沙盒行为的答案。

## 反馈

您的反馈决定了下一步的开发方向。如果您遇到 bug、缺少功能或有建议，请在 [github.com/docker/sbx-releases/issues](https://github.com/docker/sbx-releases/issues) 提交 issue。
