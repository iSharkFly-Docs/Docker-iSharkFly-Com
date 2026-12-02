---
title: Cloudflare Workers AI
description: 在 Docker Agent 中使用 Cloudflare Workers AI 模型。
---

# Cloudflare Workers AI

_在 Docker Agent 中使用 Cloudflare Workers AI 模型。_

## 概述

[Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/) 通过 OpenAI 兼容端点在 Cloudflare 的全球边缘网络上运行开放权重模型（Llama、Mistral、Qwen、Gemma 等）。支持的模型不需要单独的提供商账户。Docker Agent 包含对 Workers AI 的内置支持作为别名提供商。

## 设置

Workers AI 是账户范围的，因此其基础 URL 从您的账户 ID 解析。需要两个环境变量：

```bash
export CLOUDFLARE_ACCOUNT_ID=your-account-id
export CLOUDFLARE_API_TOKEN=your-api-token
```

从 [Cloudflare 仪表板](https://dash.cloudflare.com/profile/api-tokens)创建具有 `Workers AI` 权限的 API 令牌。您的账户 ID 显示在 Workers AI 页面上。

## 使用

Workers AI 模型 ID 使用 `@cf/...` 形式（例如 `@cf/meta/llama-3.1-8b-instruct`）。

### 内联语法

```yaml
agents:
  root:
    model: cloudflare-workers-ai/@cf/meta/llama-3.1-8b-instruct
    description: 使用 Cloudflare Workers AI 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  cloudflare_model:
    provider: cloudflare-workers-ai
    model: "@cf/meta/llama-3.1-8b-instruct"
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: cloudflare_model
    description: 使用 Cloudflare Workers AI 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

查看 [Workers AI 模型目录](https://developers.cloudflare.com/workers-ai/models/)了解当前列表、ID 和定价。

| 模型 | 描述 |
| --- | --- |
| `@cf/meta/llama-3.1-8b-instruct` | Meta Llama 3.1 8B Instruct |
| `@cf/mistralai/mistral-small-3.1-24b-instruct` | Mistral Small 3.1 24B Instruct |
| `@cf/qwen/qwen2.5-coder-32b-instruct` | Qwen 2.5 Coder 32B Instruct |

## 工作原理

Cloudflare Workers AI 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.cloudflare.com/client/v4/accounts/${CLOUDFLARE_ACCOUNT_ID}/ai/v1`
- **令牌变量：** `CLOUDFLARE_API_TOKEN`

基础 URL 是模板化的：`${CLOUDFLARE_ACCOUNT_ID}` 在构建提供商时从环境中替换，因此除了 `CLOUDFLARE_API_TOKEN` 之外，`CLOUDFLARE_ACCOUNT_ID` 也必须设置。由于 Workers AI 提供具有严格聊天模板的开放权重模型，Docker Agent 为此提供商将连续的系统消息合并为单个前导消息。
