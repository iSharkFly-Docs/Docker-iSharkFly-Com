---
title: Baseten
description: 在 Docker Agent 中使用 Baseten AI 模型。
---

# Baseten

_在 Docker Agent 中使用 Baseten AI 模型。_

## 概述

Baseten 通过 OpenAI 兼容 API 提供 AI 模型。Docker Agent 包含对 Baseten 的内置支持作为别名提供商。

## 设置

1. 从 [Baseten](https://www.baseten.co/) 获取 API 密钥
2. 设置环境变量：

   ```bash
   export BASETEN_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 Baseten 的最简单方式：

```yaml
agents:
  root:
    model: baseten/deepseek-ai/DeepSeek-V4-Pro
    description: 使用 Baseten 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  baseten_model:
    provider: baseten
    model: deepseek-ai/DeepSeek-V4-Pro
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: baseten_model
    description: 使用 Baseten 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Baseten 通过其 Model APIs 托管各种开放模型。查看 [Baseten 文档](https://docs.baseten.co/)了解当前模型目录。

| 模型                          | 描述                    |
| ------------------------------ | ------------------------------ |
| `deepseek-ai/DeepSeek-V4-Pro`  | DeepSeek V4 Pro 模型           |
| `moonshotai/Kimi-K2.5`         | Moonshot Kimi K2.5 模型       |
| `openai/gpt-oss-120b`          | GPT-OSS 120B 模型             |
| `zai-org/GLM-5`                | GLM-5 模型                    |

## 工作原理

Baseten 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://inference.baseten.co/v1`
- **令牌变量：** `BASETEN_API_KEY`

## 示例：代码助手

```yaml
agents:
  coder:
    model: baseten/deepseek-ai/DeepSeek-V4-Pro
    description: 使用 DeepSeek 的代码助手
    instruction: |
      你是使用 DeepSeek V4 Pro 的专家程序员。
      编写干净、文档完善的代码。
      遵循所用语言的最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
