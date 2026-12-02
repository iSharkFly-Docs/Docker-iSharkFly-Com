---
title: OpenRouter
description: 在 Docker Agent 中使用 OpenRouter 模型。
---

# OpenRouter

_在 Docker Agent 中使用 OpenRouter 模型。_

## 概述

OpenRouter 通过 OpenAI 兼容 API 提供对多个提供商模型的访问。Docker Agent 包含对 OpenRouter 的内置支持作为别名提供商。

## 设置

1. 从 [OpenRouter](https://openrouter.ai/settings/keys) 获取 API 密钥
2. 设置环境变量：

   ```bash
   export OPENROUTER_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 OpenRouter 的最简单方式：

```yaml
agents:
  root:
    model: openrouter/meta-llama/llama-4-maverick
    description: 使用 OpenRouter 的助手
    instruction: 你是一个有帮助的助手。
```

OpenRouter 模型 ID 通常包含上游提供商名称，如 `anthropic/claude-sonnet-5` 或 `meta-llama/llama-4-maverick`。Docker Agent 只分割第一个斜杠，因此完整的上游模型 ID 被保留。

### 命名模型

更多参数控制：

```yaml
models:
  openrouter_llama:
    provider: openrouter
    model: meta-llama/llama-4-maverick
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: openrouter_llama
    description: 使用 OpenRouter 的助手
    instruction: 你是一个有帮助的助手。
```

## 定价和模型元数据

Docker Agent 从 [models.dev](https://models.dev/) 获取 OpenRouter 模型元数据，包括每百万输入/输出令牌的定价、可用时的缓存定价、上下文限制、输出限制和模态。这与其他一流提供商一样驱动成本跟踪和模型选择器。

如果 models.dev 不可用，Docker Agent 回退到其嵌入的目录快照。

## 工作原理

OpenRouter 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai`）
- **基础 URL：** `https://openrouter.ai/api/v1`
- **令牌变量：** `OPENROUTER_API_KEY`

## 示例：代码助手

```yaml
agents:
  coder:
    model: openrouter/meta-llama/llama-4-maverick
    description: 使用 OpenRouter 的代码助手
    instruction: |
      你是专家程序员。
      编写干净、可维护的代码。
      在有帮助时解释权衡。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
