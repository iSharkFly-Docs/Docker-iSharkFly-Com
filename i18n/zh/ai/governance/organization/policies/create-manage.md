---
title: 创建和管理组织策略
description: 在 Docker Home 中创建、限定范围、编辑和删除组织网络、文件系统和 MCP 策略。
---

# 创建和管理组织策略

> **订阅：** AI 治理  
> **适用于：** 管理员

在 Docker Home 中创建和管理组织策略。网络、文件系统和 MCP 策略的步骤相同，只有您添加的规则不同。要以编程方式管理策略，请使用 [AI 治理 API](https://docs.docker.com/reference/api/ai-governance/)。有关范围、规则评估和优先级的工作原理，请参阅[组织策略](/ai/governance/organization/policies/)。

## 开始之前

您需要组织[所有者](/security/roles-and-permissions/core-roles)角色，或具有**治理**权限的[自定义角色](/security/roles-and-permissions/custom-roles/)。

## 创建策略

1. 登录 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 在左侧导航中，展开 **AI Platform** 并选择 **Network access**、**Filesystem access** 或 **MCP access**。
1. 选择 **Create policy**。
1. 输入 **Policy name**。
1. 将 **Scope** 设置为 **Organization** 或 **Teams**。如果选择 **Teams**，请选择策略适用的团队。有关更多详细信息，请参阅[将策略范围限定为团队](#scope-policies-to-teams)。
1. 定义策略规则。
   - 网络和文件系统策略：为每个规则选择 **Add rule**。对于网络策略，请参阅[网络规则可以匹配什么](/ai/governance/organization/policies/network#what-a-network-rule-can-match)。对于文件系统策略，请参阅[文件系统挂载规则语法](/ai/governance/reference/filesystem-rules)。
   - MCP 策略：在策略编辑器中输入 Cedar 语句。有关更多详细信息，请参阅[组织 MCP 访问策略](/ai/governance/organization/policies/mcp)。
1. 对于网络策略，如果开发者应在沙盒可以访问之前确认每个目标，请设置 **Require approval before access**。策略的详细信息页面将审批报告为 **Required** 或 **Not required**。有关更多详细信息，请参阅[需要审批的访问](/ai/governance/organization/policies/network#approval-required-access)。

有关您可以创建的策略和规则数量，请参阅[组织策略限制](/ai/governance/reference/policy-limits)。

## 将策略范围限定为团队 {#scope-policies-to-teams}

要将策略范围限定为团队，团队必须已经存在于您的组织中。通过以下两种方式之一创建团队并管理其成员：

- 手动，通过在 Docker Home 中[创建团队](/accounts/organization/manage/manage-a-team)。
- 自动，通过使用[组映射](/security/provisioning/scim/group-mapping)将身份提供商的组与组织中的团队同步。组映射会创建尚不存在的团队，并使其成员资格与您的 IdP 组保持同步。

团队范围策略跟随团队成员资格，因此当有人加入或离开团队（包括通过 IdP 同步）时，适用于他们的策略会自动更新。有关组织范围和团队范围策略如何组合，请参阅[策略范围](/ai/governance/organization/policies/#policy-scope)。

## 编辑或删除策略

1. 登录 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 在左侧导航中，展开 **AI Platform** 并选择 **Network access**、**Filesystem access** 或 **MCP access**。
1. 在列表中找到策略。每个策略都列出其名称、范围、规则数量和上次更新时间。
1. 选择策略的操作菜单 (⋮)，然后选择 **Edit** 或删除策略。
1. 如果您正在编辑，请进行更改并选择 **Save**。

编辑策略会完全替换它。例如，关闭网络策略上的 **Require approval before access** 会从该策略中的每个规则中删除要求。更改在 5 分钟内到达开发者机器。有关更多详细信息，请参阅[策略更改何时到达开发者](/ai/governance/organization/policies/#when-policy-changes-reach-developers)。

## 配置支持消息 {#configure-a-support-message}

管理员可以添加一个可选的支持消息，当组织策略阻止沙盒操作时，它会在策略拒绝详细信息之后显示。使用它将成员指向内部支持渠道、工单队列或安全联系人。

要设置消息：

1. 登录 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 在左侧导航中，展开 **AI Platform** 并选择 **Manage**。
1. 在 **Support message** 中，输入最多 500 个字符。

   **Support message** 字段仅在 **AI governance** 启用时显示。有关更多详细信息，请参阅[启用 AI 治理](/ai/governance/organization/get-started#step-4-turn-on-ai-governance)。
1. 选择 **Save changes**。

Docker 仅对由组织策略导致的拒绝以及[需要审批的策略](/ai/governance/organization/policies/network#approval-required-access)阻止的请求显示该消息。如果您将其留空，Docker 会显示策略拒绝而没有额外的联系文本。
