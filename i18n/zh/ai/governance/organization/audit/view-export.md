---
title: 查看和导出审计事件
description: 从托管审计日志视图搜索、筛选和导出 Docker AI 治理审计事件。
---

# 查看和导出审计事件

> **订阅：** AI 治理  
> **适用于：** 管理员

云交付将 AI 治理审计记录存储在 Docker Cloud 中，并在托管审计日志视图中提供。使用它来调查策略决策，例如开发者的请求为什么被阻止或沙盒在过去一周访问了什么。打开视图查看最近的事件，将其缩小到您关心的事件，然后如果需要离线副本，将其导出为 CSV。

## 开始之前

- 必须为您的组织启用[云交付](/ai/governance/organization/audit/configure)。托管视图仅显示交付到 Docker Cloud 的记录，而不是写入本地磁盘的记录。
- 您需要组织所有者访问权限，或具有 AI 治理审计权限的[自定义角色](/security/roles-and-permissions/custom-roles/)。

## 查看审计事件

1. 登录 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 转到 **AI Platform** > **Audit logs**。
1. 打开 **Audit events**。

**Audit events** 视图包括 **Events**、**Allowed**、**Denied** 和 **Consent required** 的摘要磁贴。**Consent required** 计算具有需要审批决策的事件。事件表包括：

| 列    | 描述                                                         |
| --------- | ------------------------------------------------------------------- |
| Time      | Docker 记录事件的时间。                                     |
| Event     | 事件类型或策略操作。                                    |
| Principal | 与事件关联的 Docker 用户。                          |
| Resource  | 目标资源，如域、文件路径或工具。          |
| Decision  | 治理决策，如允许、拒绝或需要审批。 |
| Agent     | 与事件关联的 AI 代理（当 Docker 知道时）。       |

有关记录中的每个字段及其含义，请参阅[审计记录参考](/ai/governance/reference/audit-records)。

## 筛选和搜索事件

事件表可以包含大量事件，因此将其缩小到您正在调查的事件。使用表格上方的筛选器：

- **Date range**：今天、过去 7 天、过去 14 天、过去 30 天或自定义范围。表格默认显示过去 7 天。
- **Decision**：允许、拒绝、需要审批或审批不可用。
- **Event type**：操作类型，如网络或文件系统评估。有关完整列表，请参阅[操作类型](/ai/governance/reference/audit-records#action-types)。
- **Agent**：与事件关联的 AI 代理。
- **Principal**：Docker 用户名。
- **Session ID**：审计会话 ID。此筛选器显示整个会话，无论日期范围如何。

要在事件、主体、资源和决策中搜索，请在搜索框中输入至少三个字符，然后按 Enter。

例如，将 **Decision** 设置为拒绝，将 **Principal** 设置为开发者的用户名，以查看他们的沙盒被阻止的内容。

表格默认每页显示 25 个事件。您可以改为每页显示 100 个。

## 将事件导出为 CSV

当您需要找到的事件的离线副本时，请导出它们。导出使用您当前的筛选器和搜索词：

1. 打开 **Audit events**。
1. 应用您要导出的事件的筛选器和搜索词。
1. 选择 **Export**。
1. 从 Docker 提供的链接下载生成的 CSV 文件。

CSV 导出最多包含 1,000,000 行。导出在 Docker 生成后 24 小时内可供下载。

要持续监控审计事件而不是手动搜索它们，请[将它们转发到您的 SIEM](/ai/governance/organization/audit/siem)。
