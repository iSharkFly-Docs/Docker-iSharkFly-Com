---
title: Nebius
description: 在 Docker Agent 中使用 Nebius AI 模型。
---

# Nebius

_在 Docker Agent 中使用 Nebius AI 模型。_

## 概述

Nebius 通过 OpenAI 兼容 API 提供 AI 模型。Docker Agent 包含对 Nebius 的内置支持作为别名提供商。

## 设置

1. 从 [Nebius AI](https://nebius.ai/) 获取 API 密钥
2. 设置环境变量：

   ```bash
   export NEBIUS_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 Nebius 的最简单方式：

```yaml
agents:
  root:
    model: nebius/deepseek-ai/DeepSeek-V3
    description: 使用 Nebius 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  nebius_model:
    provider: nebius
    model: deepseek-ai/DeepSeek-V3
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: nebius_model
    description: 使用 Nebius 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Nebius 托管各种开放模型。查看 [Nebius 文档](https://nebius.ai/docs)了解当前模型目录。

| 模型                               | 描述                     |
| ----------------------------------- | ------------------------------- |
| `deepseek-ai/DeepSeek-V3`           | DeepSeek V3 模型               |
| `Qwen/Qwen2.5-72B-Instruct`         | Qwen 2.5 72B 指令调优  |
| `meta-llama/Llama-3.3-70B-Instruct` | Llama 3.3 70B 指令调优 |

## 工作原理

Nebius 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.studio.nebius.com/v1`
- **令牌变量：** `NEBIUS_API_KEY`

## 示例：代码助手

```yaml
agents:
  coder:
    model: nebius/deepseek-ai/DeepSeek-V3
    description: 使用 DeepSeek 的代码助手
    instruction: |
      你是使用 DeepSeek V3 的专家程序员。
      编写干净、文档完善的代码。
      遵循所用语言的最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
