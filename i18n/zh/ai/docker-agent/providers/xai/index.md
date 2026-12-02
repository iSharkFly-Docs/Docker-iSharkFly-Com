---
title: xAI (Grok)
description: 在 Docker Agent 中使用 xAI 的 Grok 模型。
---

# xAI (Grok)

_在 Docker Agent 中使用 xAI 的 Grok 模型。_

## 概述

xAI 通过 OpenAI 兼容 API 提供 Grok 系列模型。Docker Agent 包含对 xAI 的内置支持作为别名提供商。

## 设置

1. 从 [xAI 控制台](https://console.x.ai/)获取 API 密钥
2. 设置环境变量：

   ```bash
   export XAI_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 xAI 的最简单方式：

```yaml
agents:
  root:
    model: xai/grok-4.5
    description: 使用 Grok 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  grok:
    provider: xai
    model: grok-4.5
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: grok
    description: 使用 Grok 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

| 模型       | 描述                              | 上下文 |
| ----------- | ----------------------------------------- | ------- |
| `grok-4.5`  | 默认 Grok 模型；强推理和工具调用 | 500K    |
| `grok-4.6`  | 最新 Grok 发布                        | 500K    |
| `grok-4.3`  | 上一代 Grok 模型             | 1M      |

查看 [xAI 文档](https://docs.x.ai/docs)了解最新可用模型。

## 扩展思考

Docker Agent 的 `thinking_budget` 字段**不适用于** xAI 模型：底层 OpenAI 兼容客户端仅对 OpenAI 推理模型名称（o 系列、gpt-5）发送 `reasoning_effort`。在 Grok 模型上设置 `thinking_budget` 可以通过配置验证，但对请求没有影响。

Grok 推理模型（如 `grok-4.5`）无需配置即可自行推理。对于非推理模型，改用 [think 工具](/ai/docker-agent/tools/think/)。

## 工作原理

xAI 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.x.ai/v1`
- **令牌变量：** `XAI_API_KEY`

## 示例：研究助手

```yaml
agents:
  researcher:
    model: xai/grok-4.5
    description: 具有实时知识的研究助手
    instruction: |
      你是使用 Grok 的研究助手。
      提供经过充分研究的事实性回应。
      在可用时引用来源。
    toolsets:
      - type: mcp
        ref: docker:duckduckgo
      - type: think
```
