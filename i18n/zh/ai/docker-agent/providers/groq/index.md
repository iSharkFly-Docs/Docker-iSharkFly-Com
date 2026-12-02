---
title: Groq
description: 在 Docker Agent 中使用 Groq 快速推理模型。
---

# Groq

_在 Docker Agent 中使用 Groq 模型。_

## 概述

[Groq](https://groq.com/) 通过 OpenAI 兼容 API 在其 LPU 推理引擎上提供开放权重模型，专注于非常低的延迟。Docker Agent 包含对 Groq 的内置支持作为别名提供商。

## 设置

1. 从 [Groq 控制台](https://console.groq.com/keys)创建 API 密钥。
2. 设置环境变量：

   ```bash
   export GROQ_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 Groq 的最简单方式：

```yaml
agents:
  root:
    model: groq/llama-3.3-70b-versatile
    description: 使用 Groq 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  groq_model:
    provider: groq
    model: llama-3.3-70b-versatile
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: groq_model
    description: 使用 Groq 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Groq 托管一个轮换的开放权重模型目录。查看 [Groq 模型文档](https://console.groq.com/docs/models)了解当前模型 ID、上下文限制和速率限制。

| 模型 | 描述 |
| --- | --- |
| `llama-3.3-70b-versatile` | Llama 3.3 70B，可靠的通用聊天和工具调用 |
| `llama-3.1-8b-instant` | Llama 3.1 8B，最快且最便宜 |
| `openai/gpt-oss-120b` | GPT-OSS 120B，强推理和工具调用 |
| `openai/gpt-oss-20b` | GPT-OSS 20B，紧凑推理模型 |
| `qwen/qwen3-32b` | Qwen3 32B，推理和工具调用 |
| `meta-llama/llama-4-scout-17b-16e-instruct` | Llama 4 Scout MoE |

> 模型 ID 区分大小写，必须与目录列出的完全一致。

## 工作原理

Groq 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.groq.com/openai/v1`
- **令牌变量：** `GROQ_API_KEY`

## 示例：代码助手

```yaml
agents:
  coder:
    model: groq/llama-3.3-70b-versatile
    description: 使用 Llama 3.3 的代码助手
    instruction: |
      你是专家程序员。
      编写干净、文档完善的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
