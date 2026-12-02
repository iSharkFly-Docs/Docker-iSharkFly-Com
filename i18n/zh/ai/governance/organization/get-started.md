---
title: 组织治理入门
description: 设置 Docker 沙盒的组织治理，从规划策略和配置审计日志到启用 AI 治理、分配许可证、强制登录、部署 Docker 沙盒和验证。
---

# 组织治理入门

> **订阅：** AI 治理  
> **适用于：** 管理员

本页引导您完成设置组织治理的过程，从规划您的第一批策略到确认它们在开发者机器上正常工作。每个步骤都说明要做什么和要决定什么，并链接到包含完整说明的页面。

## 开始之前

您需要：

- 组织的 Docker [AI 治理计划](/subscription-billing/plans/ai-governance)。
- 将您的开发者添加为[组织成员](/accounts/organization/manage/members)。要将策略限定为开发者组（例如试点团队），还要为他们[创建团队](/accounts/organization/manage/manage-a-team)。
- 组织[所有者](/security/roles-and-permissions/core-roles)角色，或具有**治理**权限的[自定义角色](/security/roles-and-permissions/custom-roles/)。
- 访问开发者机器的端点管理工具，例如 MDM 解决方案或组策略，以强制登录。

## 步骤 1：规划允许的内容

组织策略默认拒绝。一旦为开发者强制执行组织策略，他们的沙盒只能访问您的策略允许的网络目标、挂载您的策略允许的主机路径，并且只能按照您的策略允许使用 MCP 服务器。有关更多详细信息，请参阅[组织策略](/ai/governance/organization/policies/)。

在治理任何人之前，确定他们的沙盒需要什么：

- 网络目标，例如 AI 提供商 API、包注册表和代码托管。
- 沙盒挂载为工作区的主机路径。默认情况下，`sbx run` 挂载运行它的目录，因此允许开发者保存项目的目录。如果沙盒的工作区不被允许，它将无法启动。
- 开发者使用 `sbx mcp add` 添加的 MCP 服务器。代理直接连接（不通过 `sbx`）的服务器是网络目标，因此请使用网络规则来规划它。

在分配许可证之前，您可以在开发者的机器上运行 `sbx policy log` 以查看其沙盒发出的网络请求。一旦开发者受治理，您的审计日志会更详细地记录他们的网络请求、挂载和 MCP 活动。如果您不确定沙盒需要什么，请先用您确信的规则启动试点团队，然后查看您的审计日志中被策略拒绝的请求，并在开发者需要的地方添加允许规则。配置审计交付和分配许可证后即可获得审计记录。

然后决定如何确定策略的范围。对于必须在所有地方应用的护栏（例如即使团队范围策略允许也阻止目标的拒绝规则）使用组织范围策略，对于只有某些团队需要的访问使用团队范围策略。有关两者如何组合的示例，请参阅[规则如何决定请求](/ai/governance/organization/policies/#how-rules-decide-a-request)。计划在向所有人推出之前先从一个试点团队开始。

## 步骤 2：创建您的策略

在 [Docker Home](https://app.docker.com) 中，展开 **AI Platform** 并在 **Network access**、**Filesystem access** 和 **MCP access** 下创建您的策略。在分配任何许可证之前，至少创建一个网络策略和一个文件系统策略，以便受治理的开发者可以继续工作。将您的第一批策略范围限定为试点团队。

有关步骤，请参阅[创建和管理组织策略](/ai/governance/organization/policies/create-manage)。

## 步骤 3：配置审计交付

审计日志记录为开发者沙盒做出的策略决策。在分配许可证之前配置交付，以便从第一个受治理请求开始收集记录。在 Docker Home 中，转到 **AI Platform** > **Audit logs** 以选择记录的交付位置。有关更多详细信息，请参阅[配置审计交付](/ai/governance/organization/audit/configure)。

## 步骤 4：启用 AI 治理

您的策略仅在为您的组织启用 AI 治理时才生效。在 Docker Home 中，展开 **AI Platform**，选择 **Manage**，然后启用 **AI governance**。如果您尚未创建文件系统策略，Docker Home 会首先警告您，因为受治理的开发者没有文件系统策略将无法使用 Docker 沙盒。

启用 AI 治理不会立即治理任何人。组织策略仅适用于持有 AI 治理许可证的成员，您在[步骤 5](#step-5-assign-licenses) 中分配许可证。

启用后，还要考虑在同一页面上[配置支持消息](/ai/governance/organization/policies/create-manage#configure-a-support-message)。当您的策略阻止请求时，开发者会看到它，因此您可以告诉他们如何请求访问。

## 步骤 5：分配许可证 {#step-5-assign-licenses}

组织策略仅适用于持有 AI 治理许可证的成员。首先将许可证分配给试点团队的成员。有关更多详细信息，请参阅[管理许可证](/accounts/organization/manage/manage-licenses)。

如果为 AI 治理启用了自动许可证分配，则每个登录 Docker 沙盒的成员都会收到许可证，并从首次登录开始受治理。在试点期间保持关闭。

## 步骤 6：强制登录

没有登录强制，开发者可以使用个人账户登录 Docker 沙盒并避开您的策略。使用您的端点管理工具将强制配置部署到开发者的机器，列出开发者必须属于的组织。有关更多详细信息，请参阅[强制登录](/ai/governance/organization/sign-in-enforcement)。

## 步骤 7：部署 Docker 沙盒

如果您的开发者还没有 Docker 沙盒，请在分配许可证和强制登录后部署它，以便开发者从首次登录开始就受治理。有关安装选项，请参阅[安装 Docker 沙盒](/ai/sandboxes/install)。

## 步骤 8：在开发者机器上验证

在试点团队开发者的机器上，立即获取最新的组织策略，而不是等待下一次同步：

```console
$ sbx policy refresh
```

确认组织策略已强制执行。状态行应显示您的组织：

```console
$ sbx policy ls
```

检查您的策略允许的目标和不允许的目标：

```console
$ sbx policy check network api.anthropic.com
$ sbx policy check network blocked.example.com
```

第一个检查应报告 `Allowed`，第二个报告 `Denied`。然后运行一个沙盒并使用 `sbx policy log` 查看它发出了哪些请求以及匹配了哪些规则。有关更多详细信息，请参阅[检查策略状态和规则](/ai/governance/local/inspect)和[测试和监控网络策略](/ai/governance/local/test-monitor)。

## 步骤 9：推广到更多团队

当试点团队按预期工作时，向更多成员分配许可证，将 Docker 沙盒部署到他们的机器，并扩大策略范围，或为需要不同访问权限的团队添加团队范围策略。随着更多开发者受治理，继续查看您的审计日志中被策略阻止的请求，并在开发者需要的地方添加允许规则。您所做的每项更改会在 5 分钟内到达开发者机器。有关更多详细信息，请参阅[策略更改何时到达开发者](/ai/governance/organization/policies/#when-policy-changes-reach-developers)。
