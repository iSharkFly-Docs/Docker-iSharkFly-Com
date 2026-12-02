---
title: AI 治理审计日志 API 1
description: AI 治理审计日志 HTTP API 参考，版本 1。
---

# AI 治理审计日志 API 1

检索组织的 Docker AI 治理审计事件。

该 API 以逆时间顺序返回云端提供的治理记录。使用过滤器来调查策略决策、主体、资源、
会话和代理。结果使用基于游标的分页。

发送带有 **查看审计日志** 权限的组织访问令牌（OAT）作为承载令牌。不支持个人访问
令牌（PAT）和 Docker 账户会话令牌。请求路径中的组织必须与 OAT 关联的组织匹配。

需要 AI 治理订阅和 Docker Cloud 审计传递。

API 和网关各自对每个组织强制执行每秒 5 个请求的限制。组织中的所有客户端和令牌
共享这些限制，每个分页请求都计数。网关还限制每个源 IP 地址每分钟 600 个请求。
网关平台限制也适用。应用程序速率限制响应报告配置的配额和窗口。

## 服务器

- `https://api.docker.com`

## 操作

完整的请求和响应详细信息请参见 [docs.docker.com](/reference/api/ai-governance-audit-logs/latest/)。

### audit-events

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/auditlogs/governance/{org_name}` | [列出审计事件](https://docs.docker.com/reference/api/ai-governance-audit-logs/latest/operations/listAuditEvents/) |
