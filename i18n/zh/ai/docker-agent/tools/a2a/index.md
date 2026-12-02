---
title: A2A 工具
description: 通过 Agent-to-Agent 协议连接远程智能体。
---

# A2A 工具

_通过 Agent-to-Agent 协议连接远程智能体。_

## 概述

A2A 工具用于连接通过 A2A（Agent-to-Agent）协议暴露的远程智能体。与仅针对同一配置中声明的本地智能体的 [`handoff`](/ai/docker-agent/tools/handoff/) 不同，`a2a` 可以连接网络上运行的智能体。

## 配置

```yaml
toolsets:
  - type: a2a
    url: "http://localhost:8082"
    allow_private_ips: true # 仅用于受信任的本地或内部智能体
    # 可选：每个远程技能工具名称的前缀
    name: research_agent
    # 可选：自定义 HTTP 头（通常用于认证）
    headers:
      Authorization: "Bearer ${env.A2A_TOKEN}"
      X-Tenant: "acme"
```

配置的头信息用于验证调用请求，但不会在获取智能体卡片时发送。因此，当前工具无法发现受 `docker agent serve a2a --auth-token` 保护的服务器，该保护同样适用于智能体卡片端点。

`url` 是用于发现 `/.well-known/agent-card.json` 的服务器基础 URL。本地和私有 IP 服务器需要设置 `allow_private_ips: true`。

该工具集支持读取 A2A 1.0 智能体卡片和旧版 0.3 卡片。对于 0.3 卡片，主 `url` 和完整的 `additionalInterfaces` 条目被视为卡片的接口；缺少 `url` 或 `transport` 的附加条目将被跳过。如果 1.0 卡片的 `supportedInterfaces` 条目没有 URL 或协议绑定，则会被拒绝为格式错误。调用头的作用域限于所选接口的源。

## 属性

| 属性   | 类型             | 必需 | 描述                                                                                              |
| ---------- | ---------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| `url`      | string           | ✓        | A2A 服务器端点 URL（必须包含协议）。                                                           |
| `name`     | string           | ✗        | 每个远程技能工具名称的前缀。如果不设置，名称使用技能 ID 或名称；没有技能的卡片使用智能体名称。     |
| `headers`  | map\[string\]string | ✗     | 随调用请求发送的额外 HTTP 头，不用于智能体卡片发现（适用于认证、租户选择和追踪）。 |

`allow_private_ips` 是可选的布尔值，默认为 `false`。它允许智能体卡片和调用请求访问非公共 IP 地址；仅对受信任的内部智能体启用。

当 Docker Desktop 运行时，符合条件的请求会在环境代理设置之前使用其 PAC 适配器。设置 `DOCKER_AGENT_DISABLE_DESKTOP_PROXY=1`（或 `true`、`yes` 或 `on`）可恢复标准的 `HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY` 和 `NO_PROXY` 路由；`NO_PROXY` 不会绕过 Docker Desktop PAC 选择。Docker Agent 不直接评估 PAC 文件或 URL——请参阅 [Docker Desktop 代理](/ai/docker-agent/tools/fetch/#docker-desktop-proxy)。

## 启动失败行为

启动工具集时会获取远程智能体的卡片（`/.well-known/agent-card.json`）。当该请求因以下固定的可重试 HTTP 状态之一失败时——429 请求过多、408 请求超时、500/502/503/504 或 529（Anthropic 风格的"过载"）——Docker Agent 会使用与远程 MCP 和 RAG 嵌入调用相同的[有界指数退避门控](/ai/docker-agent/tools/rag/#indexing-failures-retries-and-backoff)来控制下次启动尝试的时间，而不是在每个智能体回合重新获取卡片。这是一个固定的枚举，不是完整的 5xx 范围：不常见的代码如 501、505 或 Cloudflare 520-527 系列不会触发门控。如果存在服务器提供的 `Retry-After` 头，则会遵守该值。

其他所有情况都会快速失败，每个回合立即重试，没有人为延迟：DNS 失败、连接被拒绝、SSRF 阻止的私有 IP 目标（除非设置了 `allow_private_ips: true`）、格式错误或无法解析的智能体卡片，以及非可重试的 HTTP 状态如 400/401/403/404/501。只有启动期间的智能体卡片获取会被控制；已启动工具集的每次调用 `SendStreamingMessage` 请求的失败不会被控制。

> [!TIP]
> **另请参阅**
>
> 有关 A2A 协议的完整详细信息以及将智能体作为 A2A 端点提供服务，请参阅 [A2A 协议](/ai/docker-agent/features/a2a/)。
