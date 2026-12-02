---
title: Cloudflare AI Gateway
description: 在 Docker Agent 中使用 Cloudflare AI Gateway 模型。
---

# Cloudflare AI Gateway

_在 Docker Agent 中使用 Cloudflare AI Gateway 模型。_

## 概述

[Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) 是一个 OpenAI 兼容端点，可以路由到 OpenAI、Anthropic、Workers AI 等的模型，具有缓存、速率限制和可观测性。Docker Agent 包含对 AI Gateway 的内置支持作为别名提供商。

该别名在标准 `Authorization: Bearer` 头中发送您的令牌，因此它可以开箱即用于**禁用身份验证**（默认）的网关，通常用于通过您拥有的网关路由到您自己的 Workers AI 模型。有关统一计费/经过身份验证的网关注意事项，请参阅下面的[身份验证](#身份验证)。

## 设置

网关端点是账户和网关范围的，因此其基础 URL 从您的账户 ID 和网关 ID 解析。需要三个环境变量：

```bash
export CLOUDFLARE_ACCOUNT_ID=your-account-id
export CLOUDFLARE_GATEWAY_ID=your-gateway-id
export CLOUDFLARE_API_TOKEN=your-api-token
```

从 [AI Gateway 仪表板](https://dash.cloudflare.com/?to=/:account/ai/ai-gateway)创建网关，并创建具有适当权限的 API 令牌。

## 使用

AI Gateway 模型 ID 使用网关的 `provider/model` 形式（例如 `workers-ai/@cf/meta/llama-3.1-8b-instruct` 或 `openai/gpt-5.6-sol`）；网关将每个请求路由到底层提供商。

### 内联语法

```yaml
agents:
  root:
    model: cloudflare-ai-gateway/workers-ai/@cf/meta/llama-3.1-8b-instruct
    description: 使用 Cloudflare AI Gateway 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  cloudflare_model:
    provider: cloudflare-ai-gateway
    model: "workers-ai/@cf/meta/llama-3.1-8b-instruct"
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: cloudflare_model
    description: 使用 Cloudflare AI Gateway 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

AI Gateway 在一个端点后面公开来自多个提供商的模型。查看 [AI Gateway 文档](https://developers.cloudflare.com/ai-gateway/)了解当前提供商列表、模型 ID 以及计费方式。

> 模型 ID 区分大小写，必须与网关列出的完全一致，包括 `provider/` 前缀。

## 工作原理

Cloudflare AI Gateway 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://gateway.ai.cloudflare.com/v1/${CLOUDFLARE_ACCOUNT_ID}/${CLOUDFLARE_GATEWAY_ID}/compat`
- **令牌变量：** `CLOUDFLARE_API_TOKEN`

基础 URL 是模板化的：`${CLOUDFLARE_ACCOUNT_ID}` 和 `${CLOUDFLARE_GATEWAY_ID}` 在构建提供商时从环境中替换，因此除了 `CLOUDFLARE_API_TOKEN` 之外，两者都必须设置。由于网关可以路由到具有严格聊天模板的开放权重模型，Docker Agent 为此提供商将连续的系统消息合并为单个前导消息。

## 身份验证

Docker Agent 通过在标准 `Authorization: Bearer` 头中发送 `CLOUDFLARE_API_TOKEN` 进行身份验证。在 `.../compat` 端点上，该头被视为**提供商**密钥，因此此别名在以下情况下工作：

- 网关**禁用身份验证**（默认），且
- 路由的模型接受该令牌作为其提供商密钥，这适用于 **Workers AI** 模型（`workers-ai/@cf/...`）。

**启用身份验证**的网关（[统一计费](https://developers.cloudflare.com/ai-gateway/features/unified-billing/)所需）期望令牌在 Cloudflare 的 `cf-aig-authorization` 头中。该别名不发送该头，自定义 `provider_opts.http_headers` 值不进行环境扩展，因此今天**不支持开箱即用**的经过身份验证的网关。对于该设置，使用未经身份验证的网关，或针对 Cloudflare AI Gateway REST API 配置[自定义提供商](/ai/docker-agent/providers/custom/)。
