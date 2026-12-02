---
title: 使用 API 检索审计事件
description: 使用审计日志 API 检索和筛选 Docker AI 治理审计事件。
---

# 使用 API 检索审计事件

> **订阅：** AI 治理  
> **适用于：** 管理员

审计日志 API 检索云交付的 Docker AI 治理事件，用于自动化、调查和报告。API 返回与托管审计日志视图中显示的相同事件数据。

## 前提条件

在使用 API 之前，您需要：

- Docker [AI 治理计划](/subscription-billing/plans/ai-governance)
- 在[审计交付设置](/ai/governance/organization/audit/configure)中启用云交付
- 具有 **View audit logs** 权限的组织访问令牌 (OAT)

不支持个人访问令牌和 Docker 账户会话令牌。

## 创建访问令牌

为要检索事件的组织创建 OAT：

1. 登录 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Identity & auth**，然后选择 **Access tokens**。
1. 选择 **Generate access token**。
1. 在 AI 治理组织权限下，选择 **View audit logs**。
1. 选择 **Generate token**，然后将令牌存储在凭据管理器中。

有关令牌过期、轮换和管理说明，请参阅[组织访问令牌](/security/access-tokens/organization-access-tokens)。

为示例设置变量：

```bash
ORG="<YOUR_ORGANIZATION_NAME>"
OAT="<YOUR_ORGANIZATION_ACCESS_TOKEN>"
```

在 bearer 头中传递原始 OAT。不要将其交换为另一个令牌。

## 列出审计事件

请求组织的前 25 个事件：

```console
$ curl --get "https://api.docker.com/v2/auditlogs/governance/$ORG" \
  --header "Authorization: Bearer $OAT" \
  --data-urlencode "page_size=25" | jq .
```

事件按逆时间顺序返回。响应包含事件数组和下一页的不透明游标：

```json
{
  "events": [
    {
      "audit_event_id": "95e7257f-93c9-4f29-bde7-88830e2dae80",
      "org_id": "9f8e7d6c-5b4a-3210-fedc-ba9876543210",
      "event_type": "docker.marlin.audit.event.v1.AuditRecord",
      "category": "AUDIT_CATEGORY_EVALUATION",
      "decision": "AUDIT_DECISION_DENY",
      "action_type": "network_egress",
      "enforcement_mode": "enforce",
      "audit_session_id": "8a3bc076-79d0-4502-baf3-cc6ad35fb578",
      "username": "jordandoe",
      "created_at": "2026-08-25T18:42:31.123Z",
      "ingested_at": "2026-08-25T18:42:31.456Z",
      "payload": {
        "resource_id": "example.com:443",
        "agent": "claude",
        "network_egress": { "protocol": "tcp" }
      }
    }
  ],
  "next_page_token": "eyJ0cyI6IjIwMjYtMDgtMjVUMTg6NDI6MzEuMTIzWiIsImVpZCI6Ijk1ZTcyNTdmLTkzYzktNGYyOS1iZGU3LTg4ODMwZTJkYWU4MCIsImZyb20iOiIyMDI2LTA4LTAxVDAwOjAwOjAwWiIsInRvIjoiMjAyNi0wOC0yNVQyMzo1OTo1OVoifQ"
}
```

有关类别、决策、操作和有效负载字段，请参阅[审计记录参考](/ai/governance/reference/audit-records)。

## 筛选事件

使用查询参数缩小结果集：

| 参数 | 匹配行为 |
| --- | --- |
| `from`、`to` | 在包含的 RFC 3339 时间范围内的事件 |
| `audit_session_id` | 精确会话 ID |
| `username` | 精确 Docker 用户名 |
| `decision` | 精确审计决策 |
| `enforcement_mode` | 精确的 `audit`、`warn` 或 `enforce` 模式 |
| `action_type` | 精确操作类型 |
| `query` | 在用户名、操作类型、决策和事件类型中不区分大小写的文本搜索 |
| `resource_id` | 不区分大小写的资源 ID 前缀 |
| `agent` | 精确代理值 |

例如，检索时间范围内被拒绝的网络事件：

```console
$ curl --get "https://api.docker.com/v2/auditlogs/governance/$ORG" \
  --header "Authorization: Bearer $OAT" \
  --data-urlencode "decision=AUDIT_DECISION_DENY" \
  --data-urlencode "action_type=network_egress" \
  --data-urlencode "from=2026-08-01T00:00:00Z" \
  --data-urlencode "to=2026-08-25T23:59:59Z" | jq .
```

每个请求涵盖 30 天或更短的时间范围。如果省略 `to`，则默认为请求时间。如果省略 `from`，则默认为 `to` 之前 30 天。`from` 时间戳必须早于 `to`。要检索更长的历史记录，请对最多 30 天的时间范围分别发出请求。

`query` 搜索使用相同的时间范围默认值。去除空白后，搜索词必须包含 3 到 256 个字节。去除空白后，`resource_id` 和 `agent` 值必须各不超过 256 个字节。

## 检索下一页

API 默认返回最多 25 个事件，并将 `page_size` 上限设为 100。`page_size` 为 `0` 使用默认值；负值被拒绝。超过 100 的值最多返回 100 个事件。

当 `next_page_token` 不为空时，将其原样作为 `page_token` 传递：

```console
$ curl --get "https://api.docker.com/v2/auditlogs/governance/$ORG" \
  --header "Authorization: Bearer $OAT" \
  --data-urlencode "page_size=25" \
  --data-urlencode "page_token=$NEXT_PAGE_TOKEN" | jq .
```

在分页浏览一个结果集时保持相同的筛选器。游标保留第一个请求的时间范围，包括默认时间戳。您可以在后续页面上省略 `from` 和 `to`；如果提供它们，它们必须与游标的时间范围匹配。当 `next_page_token` 为空时停止。

## 请求限制

API 和网关各自强制每个组织每秒 5 个请求的限制。组织中的所有客户端和令牌共享这些限制。每个分页请求都计数。网关还限制每个源 IP 地址每分钟 600 个请求。网关平台限制也适用。

超过限制的请求会收到 `429 Too Many Requests`。应用程序速率限制响应包括以下字段：

| 字段 | 含义 |
| --- | --- |
| `code` | `rate_limit_exceeded` |
| `policy` | `audit_governance` |
| `scope` | `organization` |
| `limit` | 配置的请求配额 |
| `window_seconds` | 配额窗口的持续时间（秒） |
| `retry_after_seconds` | 重试前等待的秒数（当知道重置时间时） |

使用 `code` 和结构化字段处理应用程序速率限制，而不是匹配人类可读的 `error` 消息。当知道重置时间时，响应包含一个 `Retry-After` 头，具有相同的延迟，向上取整到整秒。被拒绝的请求不会延长配额窗口。

网关速率限制响应可能有不同的正文并省略 `Retry-After`。如果存在 `Retry-After`，则等待其中的延迟。否则，使用指数退避重试，而不是立即发送重复请求。

## 处理查询错误

`400 Bad Request` 响应表示参数无效或页面令牌与提供的时间范围不匹配。在重试之前更正请求。

对于 `503 Service Unavailable`，使用指数退避重试。如果响应报告搜索超时，请使用更窄的时间范围或更简单的查询。`408 Request Timeout` 响应表示超出了请求截止时间。

## API 参考

有关完整的请求和响应架构，请参阅[审计日志 API 参考](/reference/api/ai-governance-audit-logs/latest/)。
