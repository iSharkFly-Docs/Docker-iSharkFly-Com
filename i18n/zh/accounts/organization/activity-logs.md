---
title: 活动日志
description: 在 Docker Home 中查看、过滤和导出组织和仓库活动日志。
---

# 活动日志

> **订阅：** Team、Business  
> **适用对象：** 管理员

活动日志在 Docker Home 中显示组织和仓库更改的按时间顺序列表。使用它们来查看更改的内容、更改时间以及谁进行了更改。

组织所有者和具有包含 **View activity logs**（查看活动日志）权限的自定义角色的成员可以打开活动日志。

> [!TIP]
>
> 使用活动日志进行组织和仓库的管理审计跟踪，包括 AI 治理策略和设置更改。有关执行事件，例如策略决策和沙箱会话，请参阅 [AI 治理审计日志](/ai/governance/organization/audit/)。

## 访问活动日志

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 选择 **Activity**（活动）。

要以编程方式查询活动日志，请使用 Docker Hub API 中的[审计日志端点](/reference/api/hub/latest/#tag-audit-logs)。该 API 返回过去 3 个月的事件，每个请求最多 31 天。

### 按日期过滤

默认情况下，**Activity**（活动）页面显示过去 7 天的事件。Docker Home 保留活动日志 90 天，您一次最多可以查询 30 天。

1. 在 **Activity**（活动）页面上，选择 **Date range**（日期范围）字段。
1. 选择预设，例如 **Today**（今天）、**Yesterday**（昨天）、**This week**（本周）、**This month**（本月）、**Last 7 days**（过去 7 天）或 **Last 30 days**（过去 30 天），或输入开始日期和结束日期。

在日历上，您可以选择结束日期之前 30 天内的日期。要查看 90 天保留窗口内较早的时期，请在字段中输入开始日期和结束日期。

日志将更新以仅显示在该期间发生的活动。

### 按类型过滤

要仅显示一类事件：

1. 在 **Activity**（活动）页面上，打开 **All activities**（所有活动）下拉菜单并选择一个类别：
   - **Organization**（组织）：组织管理事件
   - **Repository**（仓库）：属于组织的每个仓库的事件
   - **Enterprise**（企业）：公司设置的配置事件
   - **Billing**（账单）：订阅更改事件
   - **OIDC**：OIDC 设置事件
   - **Offload**：Docker Offload 使用
   - **Governance**（治理）：AI 治理的管理配置事件
1. 可选。从 **All Actions**（所有操作）下拉菜单中，选择该类别中的特定事件类型。

### 导出

要从 **Activity**（活动）页面将活动日志下载为 CSV 文件：

1. 可选。应用日期范围或活动类型过滤器。导出仅包含与您当前过滤器匹配的事件。
1. 选择日期范围旁边的导出图标。

## 活动日志事件参考

<details class="details custom-block">
<summary>组织</summary>

下表列出了涵盖团队、成员、SSO 域、访问令牌和自定义角色的组织事件。

| 事件 | 描述 |
|:------|:------------|
| Team Created | 创建了团队 |
| Team Updated | 修改了团队 |
| Team Deleted | 删除了团队 |
| Team Member Added | 成员被添加到团队 |
| Team Member Removed | 成员从团队中删除 |
| Org Member Invited | 成员被邀请加入组织 |
| Organization Member Added | 成员被添加到组织 |
| Organization Member Removed | 成员从组织中删除 |
| Member Role Changed | 成员在组织中的角色已更改 |
| Organization Created | 创建了组织 |
| Organization Settings Updated | 组织设置已更新 |
| Registry Access Management enabled | 启用了注册表访问管理 |
| Registry Access Management disabled | 禁用了注册表访问管理 |
| Registry Access Management registry added | 添加了注册表 |
| Registry Access Management registry removed | 删除了注册表 |
| Registry Access Management registry updated | 更新了注册表 |
| Single Sign-On domain added | 添加了 SSO 域 |
| Single Sign-On domain deleted | 删除了 SSO 域 |
| Single Sign-On domain verified | 验证了 SSO 域 |
| Organization Auto-Provisioning Toggled | 为域启用或禁用了自动配置 |
| Access token created | 创建了访问令牌 |
| Access token updated | 更新了访问令牌 |
| Access token revoked | 撤销了访问令牌 |
| Access token deleted | 删除了访问令牌 |
| Custom role created | 创建了自定义角色 |
| Custom role updated | 更新了自定义角色 |
| Custom role deleted | 删除了自定义角色 |

</details>

<details class="details custom-block">
<summary>企业</summary>

下表列出了涵盖设置策略和公司级 SSO 和 SCIM 连接的企业事件。

| 事件 | 描述 |
|:------|:------------|
| Policy created | 添加了设置策略 |
| Policy updated | 更新了设置策略 |
| Policy deleted | 删除了设置策略 |
| Policy transferred | 设置策略已转移给另一个所有者 |
| Create SSO Connection | 创建了组织或公司 SSO 连接 |
| Update SSO Connection | 更新了组织或公司 SSO 连接 |
| Delete SSO Connection | 删除了组织或公司 SSO 连接 |
| Enforce SSO | 在连接上切换了 SSO 强制执行 |
| Enforce SCIM | 在连接上切换了 SCIM |
| Refresh SCIM Token | 刷新了 SCIM 令牌 |
| Change SSO Connection Type | 更改了连接类型 |
| Toggle JIT provisioning | 在连接上切换了 JIT 配置 |

</details>

<details class="details custom-block">
<summary>仓库</summary>

下表列出了涵盖创建、删除、隐私、标签和相关仓库更改的仓库事件。

> [!NOTE]
>
> 包含用户操作的事件描述可以引用 Docker 用户名、个人访问令牌（PAT）或组织访问令牌（OAT）。例如，如果用户推送标签，描述可能显示：
> `<user-access-token>` 将标签推送到仓库。

| 事件 | 描述 |
|:------|:------------|
| Repository Created | 创建了仓库 |
| Repository Deleted | 删除了仓库 |
| Repository Updated | 更新了仓库描述、完整描述或状态 |
| Privacy Changed | 更新了仓库隐私设置 |
| Tag Pushed | 推送了标签 |
| Tag Deleted | 删除了标签 |
| Categories updated | 设置或更新了仓库类别 |
| Tag immutability updated | 更新了标签不可变性 |

</details>

<details class="details custom-block">
<summary>账单</summary>

下表列出了涵盖计划更改、席位和许可证分配的账单事件。

| 事件 | 描述 |
|:------|:------------|
| Plan Upgraded | 升级了账单计划 |
| Plan Downgraded | 降级了账单计划 |
| Seat Added | 向账单计划添加了席位 |
| Seat Removed | 从账单计划中删除了席位 |
| Billing Cycle Changed | 更改了账单周期间隔 |
| Plan Downgrade Canceled | 取消了计划的计划降级 |
| Seat Removal Canceled | 取消了计划的席位删除 |
| Plan Upgrade Requested | 用户请求升级计划 |
| Plan Downgrade Requested | 用户请求降级计划 |
| Seat Addition Requested | 用户请求增加席位 |
| Seat Removal Requested | 用户请求减少席位 |
| Billing Cycle Change Requested | 用户请求更改账单周期 |
| Plan Downgrade Cancellation Requested | 用户请求取消计划的计划降级 |
| Seat Removal Cancellation Requested | 用户请求取消计划的席位删除 |
| Billing Product Changed | 更改了订阅产品 |
| License Assigned | 产品许可证已分配给用户 |
| License Removed | 产品许可证已从用户中删除 |
| Auto-assign rule created | 创建了自动许可证分配规则 |
| Auto-assign rule removed | 删除了自动许可证分配规则 |
| Automatic License Assignment Enabled | 为产品启用了自动许可证分配 |
| Automatic License Assignment Disabled | 为产品禁用了自动许可证分配 |
| Licenses Expired | 许可证已过期 |

</details>

<details class="details custom-block">
<summary>OIDC</summary>

下表列出了涵盖创建、更新和删除 OIDC 连接的 OIDC 事件。

| 事件 | 描述 |
|:------|:------------|
| OIDC connection created | 创建了 OIDC 连接 |
| OIDC connection updated | 更新了 OIDC 连接 |
| OIDC connection deleted | 删除了 OIDC 连接 |

</details>

<details class="details custom-block">
<summary>Offload</summary>

下表列出了涵盖租用开始和结束的 Offload 事件。

> [!NOTE]
>
> 事件描述显示操作者的 Docker 用户名以及有关租用的详细信息。

| 事件 | 描述 |
|:------|:------------|
| Offload lease start | Offload 租用开始 |
| Offload lease end | Offload 租用结束 |

</details>

<details class="details custom-block">
<summary>治理</summary>

下表列出了涵盖 AI 治理管理审计跟踪的治理事件，例如策略和设置更改。有关执行事件，例如策略决策和沙箱会话，请参阅 [AI 治理审计日志](/ai/governance/organization/audit/)。

| 事件 | 描述 |
|:------|:------------|
| AI Governance Policy created | 创建了 AI 治理策略 |
| AI Governance Policy updated | 更新了 AI 治理策略 |
| AI Governance Policy deleted | 删除了 AI 治理策略 |
| AI Governance Settings updated | 更新了 AI 治理设置 |

</details>

## 后续步骤

- [角色和权限](/security/roles-and-permissions/) 了解 **View activity logs**（查看活动日志）权限和自定义角色
- [AI 治理审计日志](/ai/governance/organization/audit/) 了解执行事件，例如策略决策和沙箱会话
- [审计日志 API](/reference/api/hub/latest/#tag-audit-logs) 以编程方式查询事件
