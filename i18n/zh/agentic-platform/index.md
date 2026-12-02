---
title: Docker 智能代理平台
description: 使用 Docker 智能代理平台在隔离的云沙箱中运行代理和工具。
---

# Docker 智能代理平台

> [!NOTE]
> Docker 智能代理平台是实验性功能。功能和行为可能会发生变化。

Docker 智能代理平台让你能够在隔离的云沙箱中运行代理和工具。当你关闭控制台、断开计算机连接或使其进入睡眠状态时，你的代理会继续工作。

`sbx` CLI 同时支持[本地沙箱](/ai/sandboxes/get-started)和[云沙箱](/ai/sandboxes/cloud/)。这些页面描述了 Web 控制台体验。控制台和 CLI 使用不同的密钥名称；请参阅[云凭证](/ai/sandboxes/cloud/credentials)。

在控制台中，选择一个[工具包](/agentic-platform/kits)并配置沙箱的凭证、网络访问、工具和计算资源大小。一旦启动，使用其终端与代理一起工作。你可以从**沙箱**返回到正在运行或暂停的沙箱。

你可以在多个沙箱中重用这些设置：

- [MCP](/agentic-platform/mcp) 连接外部工具。
- [密钥](/agentic-platform/secrets) 提供凭证而不将其值放置在沙箱内。
- [网络策略](/agentic-platform/policies) 控制沙箱可以访问哪些主机和服务。

首先，[激活你的订阅](/agentic-platform/signup#activate-cloud-access)，然后[启动沙箱](/agentic-platform/get-started)。在沙箱运行期间，你按秒支付计算费用。有关帐户和付款信息，请参阅[注册和计费](/agentic-platform/signup)。

## 浏览文档

- [注册](/agentic-platform/signup)：激活云访问并查看计费。
- [入门指南](/agentic-platform/get-started)：启动你的第一个沙箱。
- [工具包](/agentic-platform/kits)：查找工具包或运行你自己的公共工具包。
- [沙箱](/agentic-platform/sandboxes)：访问、暂停、恢复和删除你的沙箱。
- [指南](/agentic-platform/guides/)：共享应用、远程开发或在云中继续本地工作。
- [计划任务](/agentic-platform/schedules)：在全新的沙箱中运行定期任务。
- [MCP](/agentic-platform/mcp)：连接预定义或自定义的 MCP 服务器。
- [密钥](/agentic-platform/secrets)：管理模型提供商和服务凭证。
- [策略](/agentic-platform/policies)：控制沙箱的出站网络访问。
- [常见问题](/agentic-platform/faq)：查找有关访问、计费和支持功能的答案。
