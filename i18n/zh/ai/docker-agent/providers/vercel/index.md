---
title: Vercel AI Gateway
description: 在 Docker Agent 中使用 Vercel AI Gateway 模型。
---

# Vercel AI Gateway

_在 Docker Agent 中使用 Vercel AI Gateway 模型。_

## 概述

[Vercel AI Gateway](https://vercel.com/docs/ai-gateway) 是一个统一的 OpenAI 兼容端点，以无加价的列表价格路由到 OpenAI、Anthropic、Google、xAI 等的模型，加上提供商路由和故障转移。它允许您使用一个 API 密钥访问多个提供商。Docker Agent 包含对 Vercel AI Gateway 的内置支持作为别名提供商。

## 设置

1. 从 [Vercel AI Gateway 仪表板](https://vercel.com/docs/ai-gateway)创建 API 密钥。
2. 设置环境变量：

   ```bash
   export AI_GATEWAY_API_KEY=your-api-key
   ```

## 使用

Vercel AI Gateway 模型 ID 使用 `creator/model` 形式（例如 `openai/gpt-5.6-sol` 或 `anthropic/claude-sonnet-5`）；网关将每个请求路由到底层提供商。网关只列出显式变体 slug（`openai/gpt-5.6-sol`、`-terra`、`-luna`）— 网关上没有不带后缀的 `openai/gpt-5.6` 别名。

### 内联语法

使用 Vercel AI Gateway 的最简单方式：

```yaml
agents:
  root:
    model: vercel/openai/gpt-5.6-sol
    description: 使用 Vercel AI Gateway 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  vercel_model:
    provider: vercel
    model: openai/gpt-5.6-sol
    max_tokens: 8192

agents:
  root:
    model: vercel_model
    description: 使用 Vercel AI Gateway 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Vercel AI Gateway 在一个端点后面公开来自多个提供商的模型。查看 [Vercel AI Gateway 文档](https://vercel.com/docs/ai-gateway)了解当前模型列表、ID 和定价。

| 模型 | 描述 |
| --- | --- |
| `openai/gpt-5.6-sol` | OpenAI GPT-5.6 Sol（前沿）通过网关路由 |
| `openai/gpt-5.6-terra` | OpenAI GPT-5.6 Terra（工作马）通过网关路由 |
| `openai/gpt-5.6-luna` | OpenAI GPT-5.6 Luna（高容量）通过网关路由 |
| `anthropic/claude-sonnet-5` | Anthropic Claude Sonnet 通过网关路由 |
| `google/gemini-2.5-flash` | Google Gemini 通过网关路由 |

> 模型 ID 区分大小写，必须与网关列出的完全一致，包括 `creator/` 前缀。

## 工作原理

Vercel AI Gateway 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://ai-gateway.vercel.sh/v1`
- **令牌变量：** `AI_GATEWAY_API_KEY`

由于网关可以路由到具有严格聊天模板的开放权重模型，Docker Agent 为此提供商将连续的系统消息合并为单个前导消息。

## 示例：代码助手

```yaml
agents:
  coder:
    model: vercel/anthropic/claude-sonnet-5
    description: 通过 Vercel AI Gateway 的代码助手
    instruction: |
      你是专家程序员。
      编写干净、文档完善的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
