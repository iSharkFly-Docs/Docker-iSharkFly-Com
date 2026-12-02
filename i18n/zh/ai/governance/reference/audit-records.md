---
title: 审计记录参考
description: Docker AI 治理审计记录的参考字段、类别、决策和有效负载类型。
---

# 审计记录参考

Docker AI 治理审计记录在各种交付模式下使用一种架构。本地 JSON Lines 文件和云交付记录包含相同的元数据字段。

记录仅捕获元数据。它们不包含提示内容、代理输出或参数值。当参数键有助于识别操作时，它们可能会出现。

## 通用字段

| 字段                | 描述                                                                                                  |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `audit_event_id`     | 审计事件的唯一 ID。                                                                                               |
| `timestamp`          | Docker 记录事件时的 UTC 时间。                                                                                     |
| `schema_version`     | 记录架构的版本。将 SIEM 字段映射固定到此值。                                                         |
| `category`           | 事件类别，如 `AUDIT_CATEGORY_MANAGEMENT`、`AUDIT_CATEGORY_EVALUATION` 或 `AUDIT_CATEGORY_EXECUTION`。             |
| `decision`           | 评估记录的治理决策。                                                                                  |
| `username`           | 已登录 Docker 用户的 Docker Hub 用户名。                                                                             |
| `user_email`         | 已登录 Docker 用户的电子邮件地址。                                                                                   |
| `org_id`             | 生效策略所属组织的 ID。                                                                           |
| `org_name`           | 生效策略所属组织的显示名称。                                                                 |
| `audit_session_id`   | 标识生成记录的守护进程会话。                                                                      |
| `resource_id`        | 评估目标，如主机和端口、文件路径或工具。                                                       |
| `os`                 | 生成记录的操作系统。                                                                                   |
| `app_version`        | 生成记录的 Docker 组件的版本。                                                                    |
| `client_name`        | 源组件，如 Docker 沙盒的 `sbx`。                                                                        |
| `hostname`           | 生成记录的机器的主机名。                                                            |
| `sandbox_id`         | 沙盒的稳定 ID。它在同一沙盒的重启之间持续存在。                                                   |
| `deny_reason`        | 被拒绝请求被阻止的原因。存在于拒绝决策中。                                                                 |
| `policy_rule`        | 匹配的策略规则的名称，或当没有规则匹配时为 `default-deny`。                                                |
| `policy_id`          | 产生决策的策略的 ID。                                                                                 |
| `policy_type`        | 策略的架构类型，如 `AllowList:V0`。                                                                           |
| `policy_source`      | 策略的来源：`remote`、`local` 或 `system`。                                                                        |
| `policy_denial_code` | 请求被拒绝的原因。仅存在于拒绝决策中。有关更多详细信息，请参阅[拒绝代码](#denial-codes)。               |
| `enforcement_mode`   | Docker 评估请求时生效的治理模式。有关更多详细信息，请参阅[强制模式](#enforcement-modes)。  |
| `approval`           | 审批详细信息。当决策涉及审批时存在。有关更多详细信息，请参阅[审批字段](#approval-fields)。 |
| `action_type`        | 有效负载区分符，标识记录中特定于操作的对象。                                              |
| `agent`              | 与事件关联的 AI 代理（当 Docker 知道时）。                                                                    |

### 拒绝代码 {#denial-codes}

`policy_denial_code` 分类请求被拒绝的原因：

| 代码                                          | 含义                                                                                                                                                             |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `POLICY_DENIAL_CODE_POLICY_DENY`              | 拒绝规则匹配。`policy_id` 和 `policy_rule` 标识它。                                                                                                     |
| `POLICY_DENIAL_CODE_DEFAULT_DENY`             | 没有规则允许请求，因此应用了默认拒绝。                                                                                                               |
| `POLICY_DENIAL_CODE_POLICY_SNAPSHOT_STALE`    | 缓存的策略已过期，因此评估默认关闭。                                                                                                             |
| `POLICY_DENIAL_CODE_POLICY_EVALUATION_FAILED` | 加载或评估策略失败，因此评估默认关闭。                                                                                               |
| `POLICY_DENIAL_CODE_GOVERNANCE_BLOCKED`       | 无法为用户解析治理（例如，因为属于多个组织），因此请求被拒绝而不咨询本地规则。 |
| `POLICY_DENIAL_CODE_INVALID_REQUEST`          | 请求格式错误，因此评估默认关闭。                                                                                                             |

## 类别

| 类别                    | 描述                                                                |
| --------------------------- | -------------------------------------------------------------------------- |
| `AUDIT_CATEGORY_MANAGEMENT` | 会话生命周期、策略同步和配置事件。                  |
| `AUDIT_CATEGORY_EVALUATION` | 单个请求的策略决策，如允许、拒绝或同意。 |
| `AUDIT_CATEGORY_EXECUTION`  | 评估的操作运行后的结果。                                   |

会话生命周期记录标记每个守护进程运行的开始和结束。评估记录共享运行的 `audit_session_id`，因此您可以将每个决策关联回守护进程会话。

## 决策

| 决策                           | 描述                                       |
| ---------------------------------- | ------------------------------------------------- |
| `AUDIT_DECISION_ALLOW`             | Docker 允许了该操作。                        |
| `AUDIT_DECISION_DENY`              | Docker 拒绝了该操作。                         |
| `AUDIT_DECISION_APPROVAL_REQUIRED` | 策略要求用户批准该操作。 |
| `AUDIT_DECISION_APPROVAL_ALLOW`    | 用户批准了待处理的请求。                |
| `AUDIT_DECISION_APPROVAL_DENY`     | 用户拒绝了待处理的请求。                  |

## 强制模式 {#enforcement-modes}

`enforcement_mode` 字段显示 Docker 评估请求时治理如何应用。

| 模式      | 描述                                                                     |
| --------- | ------------------------------------------------------------------------------- |
| `enforce` | 您的组织策略已强制执行。                                           |
| `audit`   | Docker 记录决策以供可观察性，但不强制执行策略。       |
| `off`     | 治理未激活。Docker 仍然将记录写入本地审计日志。 |

解析网络审批的记录不包含 `enforcement_mode`，拒绝的 MCP 审批的记录也不包含。已批准的 MCP 请求会再次评估，因此其记录包含 `enforcement_mode`。

## 审批字段 {#approval-fields}

当网络访问需要审批时，Docker 阻止请求并写入 `AUDIT_DECISION_APPROVAL_REQUIRED` 记录。如果用户批准，Docker 会写入第二条带有 `AUDIT_DECISION_APPROVAL_ALLOW` 的记录。两条记录都带有相同的 `approval.approval_request_id`，因此您可以将它们连接起来重建完整的审批。审批适用于沙盒的后续请求。它不会重试被阻止的请求。如果用户驳回请求，它不会被解决，因此不会写入第二条记录，并且下次沙盒访问时会再次请求目标。有关审批的工作原理，请参阅[需要审批的访问](/ai/governance/organization/policies/network#approval-required-access)。

对于 MCP 审批，已批准的请求会再次评估并记录为 `AUDIT_DECISION_APPROVAL_ALLOW`，拒绝的请求记录为 `AUDIT_DECISION_APPROVAL_DENY`。两种记录都不包含 `approval.approval_request_id` 或 `approval.grant_scope`。

| 字段                          | 描述                                                                                                                                                                              |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `approval.reason_codes`        | 策略要求审批的原因。存在于策略提供原因时的 `AUDIT_DECISION_APPROVAL_REQUIRED` 记录中，以及有原因可用时的拒绝 MCP 审批中。 |
| `approval.approval_request_id` | 将需要审批的记录链接到解决它的记录的 ID。                                                                                                                |
| `approval.grant_scope`         | 用户接受的范围。仅存在于 `AUDIT_DECISION_APPROVAL_ALLOW` 记录中。                                                                                                        |
| `approval.context_digest`      | 被解决请求的 SHA-256 摘要，显示它与被持有的请求匹配。仅存在于拒绝的 MCP 审批中。                                               |

对于网络审批，Docker 沙盒将 `approval.grant_scope` 记录为 `AUDIT_APPROVAL_GRANT_SCOPE_PERSISTENT`，这意味着审批适用于后续请求。

如果用户批准请求但 Docker 无法应用授权，记录具有 `AUDIT_DECISION_DENY` 决策并包含 `approval` 对象。

## 操作类型

`action_type` 字段标识记录中特定于操作的有效负载。

| 操作类型                  | 描述                                                                                   |
| ---------------------------- | --------------------------------------------------------------------------------------------- |
| `session`                    | 沙盒守护进程会话生命周期事件。                                                       |
| `network_egress`             | 网络访问评估。                                                                    |
| `http_request`               | HTTP 请求评估。有关更多详细信息，请参阅 [HTTP 请求有效负载](#http-request-payload)。 |
| `filesystem_mount`           | 文件系统挂载或路径访问评估。                                   |
| `tool_invocation`            | 工具调用评估。                                                   |
| `resource_read`              | 资源读取评估。                                                                     |
| `server_registration`        | 服务器注册事件。                                                                     |
| `prompt`                     | 提示相关元数据事件。                                                                |
| `network_egress_execution`   | 网络操作的结果。                                                                  |
| `filesystem_mount_execution` | 文件系统操作的结果。                                                               |
| `tool_execution`             | 工具调用的结果。                                                                 |
| `resource_read_execution`    | 资源读取的结果。                                                                   |
| `prompt_execution`           | 提示请求的结果。                                                                  |
| `policy_sync`                | 策略同步事件。                                                                 |
| `pii_detection`              | 数据检测结果的元数据事件。                                                   |
| `c_score_report`             | C 分数报告的元数据事件。                                                          |
| `policy_action`              | 策略配置或策略操作事件。                                                  |

## HTTP 请求有效负载 {#http-request-payload}

当网络策略要求对每个 HTTP 请求进行授权时，Docker 除了评估网络连接外，还评估请求方法和路径。这些评估产生 `action_type` 为 `http_request` 的记录，与连接的 `network_egress` 记录分开。

| 字段                 | 描述                                                                 |
| --------------------- | --------------------------------------------------------------------------- |
| `http_request.method` | HTTP 方法，如 `HTTP_METHOD_GET` 或 `HTTP_METHOD_POST`。               |
| `http_request.host`   | 目标主机名或 IP 地址。IPv6 地址不带括号显示。 |
| `http_request.port`   | 目标端口。                                                           |
| `http_request.path`   | URL 路径，不包含查询字符串或片段。                             |

## 示例记录

以下示例显示被拒绝规则阻止的请求：

```json
{
  "audit_event_id": "032d5bf2-6be0-484c-9fd1-296680bb9af4",
  "timestamp": "2026-10-22T21:15:32.674118Z",
  "schema_version": "1.228.0",
  "category": "AUDIT_CATEGORY_EVALUATION",
  "decision": "AUDIT_DECISION_DENY",
  "username": "jordandoe",
  "user_email": "jordandoe@example.com",
  "audit_session_id": "d038717d-e86d-48c5-abbb-19b7f14c37c8",
  "agent": "shell",
  "sandbox_id": "my-sandbox",
  "resource_id": "example.com:443",
  "policy_rule": "local:fa56f4d3-7f16-4144-af84-caa7917b2387",
  "policy_id": "f588126a-8323-47d5-b099-b3d184055733",
  "policy_type": "AllowList:V0",
  "policy_source": "local",
  "policy_denial_code": "POLICY_DENIAL_CODE_POLICY_DENY",
  "org_id": "9f8e7d6c-5b4a-3210-fedc-ba9876543210",
  "org_name": "Acme Inc",
  "os": "windows",
  "app_version": "v0.48.0",
  "client_name": "sbx",
  "hostname": "host-machine",
  "deny_reason": [
    "denied: rule \"local:fa56f4d3-7f16-4144-af84-caa7917b2387\" matched op(action=net:connect:tcp, resource=net:domain:example.com:443)"
  ],
  "enforcement_mode": "audit",
  "action_type": "network_egress",
  "network_egress": { "destination_port": "443", "protocol": "tcp" }
}
```

以下示例显示用户批准需要审批的 HTTP 请求：

```json
{
  "audit_event_id": "3c1f6a2e-8b47-4d0a-9e55-2f7b1d6c9a04",
  "timestamp": "2026-09-25T17:42:08.114502Z",
  "schema_version": "1.216.0",
  "category": "AUDIT_CATEGORY_EVALUATION",
  "decision": "AUDIT_DECISION_APPROVAL_ALLOW",
  "username": "jordandoe",
  "user_email": "jordandoe@example.com",
  "org_id": "9f8e7d6c-5b4a-3210-fedc-ba9876543210",
  "org_name": "Acme Inc",
  "audit_session_id": "8a3bc076-79d0-4502-baf3-cc6ad35fb578",
  "resource_id": "api.example.com:443",
  "os": "macos",
  "app_version": "v0.46.0",
  "client_name": "sbx",
  "hostname": "host-machine",
  "approval": {
    "approval_request_id": "b7e2c9d1-4f60-4a8e-93c2-5d1e8f7a6b30",
    "grant_scope": "AUDIT_APPROVAL_GRANT_SCOPE_PERSISTENT"
  },
  "action_type": "http_request",
  "http_request": {
    "method": "HTTP_METHOD_POST",
    "host": "api.example.com",
    "port": "443",
    "path": "/v1/items"
  },
  "agent": "claude"
}
```
