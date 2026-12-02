---
title: AI Governance Audit Logs API 1
description: AI Governance Audit Logs HTTP API reference, version 1.
---

# AI Governance Audit Logs API 1

Retrieve Docker AI Governance audit events for an organization.

The API returns cloud-delivered governance records in reverse chronological
order. Use filters to investigate policy decisions, principals, resources,
sessions, and agents. Results use cursor-based pagination.

Send an Organization Access Token (OAT) with the **View audit logs**
permission as the bearer token. Personal Access Tokens (PATs) and Docker
account session tokens aren't supported. The organization in the request
path must match the organization associated with the OAT.

An AI Governance subscription and Docker Cloud audit delivery are required.

The API and gateway each enforce a limit of 5 requests per second per
organization. All clients and tokens in an organization share these limits,
and each pagination request counts. The gateway also limits requests to
600 per minute per source IP address. Gateway platform limits also apply.
Application rate-limit responses report the configured quota and window.

## Servers

- `https://api.docker.com`

## Operations

Full request and response details are on [docs.docker.com](/reference/api/ai-governance-audit-logs/latest/).

### audit-events

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/v2/auditlogs/governance/{org_name}` | [List audit events](https://docs.docker.com/reference/api/ai-governance-audit-logs/latest/operations/listAuditEvents/) |
