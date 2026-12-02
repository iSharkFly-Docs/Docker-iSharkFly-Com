---
title: AI 治理
description: 控制沙盒可以访问的内容，从本地开发者规则到组织范围的强制执行。
---

# AI 治理

[Docker 沙盒](/ai/sandboxes/)中的代理可以自主工作。它们会在不事先询问您的情况下安装软件包、调用 API 和使用工具。治理功能让代理可以在限制其访问范围的规则内自由工作。这些规则在沙盒外部强制执行，因此代理无法更改或绕过它们。规则来自三个来源：您的本地策略、沙盒使用的工具包以及您的组织。

> [!NOTE]
> 本节涵盖在您机器上运行的沙盒。云沙盒使用相同类型的允许和拒绝规则，但不使用本地策略或组织策略。它们使用[云网络策略](/ai/sandboxes/cloud/network-policy)，该策略存储在您的 Docker 账户中，可通过 `sbx --cloud policy` 或 Docker Agentic Platform [控制台](/agentic-platform/policies)进行管理。

## 探索文档

- [本地策略](/ai/governance/local/)：控制您机器上的沙盒可以访问哪些网络目标。
- [组织治理](/ai/governance/organization/)：管理组织的沙盒策略、审计日志和许可证。
- [故障排除](/ai/governance/troubleshooting)：诊断治理和策略问题。
- [CLI 参考](/reference/cli/sbx/policy/)：查找用于管理本地沙盒网络规则的 `sbx policy` 命令和选项。

## 规则来源

您设置本地策略并选择沙盒使用的工具包。组织管理员设置组织策略。

### 本地策略和工具包

通过[本地策略](/ai/governance/local/)，您可以决定沙盒可以访问哪些网络目标。您从预设开始，然后使用 `sbx policy` 允许您工作所需的内容并阻止沙盒不应访问的内容。

[工具包](/ai/sandboxes/customize/use-kits)（包括内置的代理工具包）带有自己的规则。工具包的作者定义其代理所需的规则，例如对代理 API 的访问权限，无论您是自己构建还是从注册表或 Git 仓库拉取，这些规则都会随工具包一起提供。它们仅适用于使用该工具包的沙盒。

### 组织治理

如果您的组织拥有 [AI 治理计划](/subscription-billing/plans/ai-governance)，管理员可以通过[组织治理](/ai/governance/organization/)集中设置规则。他们的策略适用于已许可成员的沙盒，并且不仅限于网络，还控制沙盒可以挂载哪些主机路径以及可以使用哪些 MCP 服务器。然后管理员在审计日志中查看这些策略做出的决策。

## 开始使用

如果您是开发者，请从[试用本地策略](/ai/governance/local/try-it-out)开始，这是一个为单个沙盒允许和阻止目标的示例。

如果您是管理员，请从[组织治理入门](/ai/governance/organization/get-started)开始，为您的组织设置策略、审计日志、许可证、登录强制执行和 Docker 沙盒。
