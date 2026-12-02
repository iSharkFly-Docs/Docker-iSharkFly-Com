---
title: 组织治理
description: 集中管理组织的沙盒网络、文件系统和 MCP 策略，并查看审计日志。
---

# 组织治理

> **订阅：** AI 治理  
> **适用于：** 管理员

组织治理让您（管理员）可以控制整个组织中沙盒可以执行的操作。您在 Docker Home 中设置一次规则，它们就适用于每个受治理开发者机器上的沙盒，而不是每个开发者使用本地策略决定。组织策略默认拒绝，因此这些沙盒只能访问、挂载和使用您的策略允许的内容。

## 组织治理的工作原理

组织治理有三个部分。许可证和登录强制决定谁受治理，组织策略控制其沙盒可以执行的操作，审计日志记录这些策略做出的决策。

### 许可证和登录强制

组织治理适用于您组织中持有 AI 治理许可证的成员。您可以在 Docker Home 中分配许可证，可以分配给您选择的成员，也可以在成员登录 Docker 沙盒时自动分配。有关更多详细信息，请参阅[管理许可证](/accounts/organization/manage/manage-licenses)。您可以将每个策略应用于整个组织或仅应用于选定的团队。

开发者可以通过使用个人账户登录 Docker 沙盒来避开您的规则。[登录强制](/ai/governance/organization/sign-in-enforcement)通过仅允许您组织的成员在您的托管机器上使用沙盒来弥补这一差距。

### 组织策略

组织策略控制沙盒可以访问哪些目标、开发者可以挂载哪些主机路径，以及开发者可以注册和使用哪些 MCP 服务器。您可以在 Docker Home 中创建它们，或通过 [AI 治理 API](https://docs.docker.com/reference/api/ai-governance/) 以编程方式创建。有关更多详细信息，请参阅[组织策略](/ai/governance/organization/policies/)。

### 审计日志

[审计日志](/ai/governance/organization/audit/)记录您组织的治理活动，例如为每个沙盒请求做出的策略决策。您可以在 Docker Home 中查看和导出它们，或将它们转发到您的 SIEM。

## 开发者体验

开发者继续使用相同的 `sbx` 命令。当组织策略为他们强制执行时，`sbx policy ls` 在其状态行中显示 `Governance: Managed by <org>`，并且只有您的允许规则授予访问权限，因此他们机器上的本地和工具包允许规则停止应用。有关更多详细信息，请参阅[组织策略与本地和工具包规则的关系](/ai/governance/organization/policies/#how-organization-policy-relates-to-local-and-kit-rules)。您的策略阻止的请求返回 `Blocked by org policy`，如果您配置了[支持消息](/ai/governance/organization/policies/create-manage#configure-a-support-message)，则后面会显示该消息。

## 开始使用

要逐步设置组织治理，请参阅[组织治理入门](/ai/governance/organization/get-started)。要获取 AI 治理计划，请[联系 Docker 销售](https://www.docker.com/products/ai-governance/#contact-sales)。
