---
title: Cerebras
description: 在 Docker Agent 中使用 Cerebras 模型。
---

# Cerebras

_在 Docker Agent 中使用 Cerebras 模型。_

## 概述

[Cerebras](https://www.cerebras.ai/) 通过 OpenAI 兼容 API 在其晶圆级硬件上提供开放权重模型（如 GPT-OSS 和 GLM），提供一些最高的 tokens/sec 可用性。这种速度使其非常适合对延迟敏感的编码工作流。Docker Agent 包含对 Cerebras 的内置支持作为别名提供商。

## 设置

1. 从 [Cerebras Cloud 控制台](https://cloud.cerebras.ai/)创建 API 密钥。
2. 设置环境变量：

   ```bash
   export CEREBRAS_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 Cerebras 的最简单方式：

```yaml
agents:
  root:
    model: cerebras/gpt-oss-120b
    description: 使用 Cerebras 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  cerebras_model:
    provider: cerebras
    model: gpt-oss-120b
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: cerebras_model
    description: 使用 Cerebras 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Cerebras 托管一组精选的开放权重模型。查看 [Cerebras 模型文档](https://inference-docs.cerebras.ai/models/overview)了解当前模型 ID、上下文限制和定价。

| 模型 | 描述 |
| --- | --- |
| `gpt-oss-120b` | 带工具调用的开放权重 GPT-OSS 推理模型 |
| `zai-glm-4.7` | 带工具调用的 Z.AI GLM-4.7 推理模型 |

> 模型 ID 区分大小写，必须与目录列出的完全一致。Cerebras 可能提供不在内置目录中的其他模型；这些仍然可以工作，但在本地解析为默认能力元数据。

## 工作原理

Cerebras 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.cerebras.ai/v1`
- **令牌变量：** `CEREBRAS_API_KEY`

由于 Cerebras 前置的开放权重模型的聊天模板可能只接受单个前导系统消息，Docker Agent 为此提供商将其每个来源的系统消息（代理指令加上每个工具集的指令）合并为一个再发送请求。

## 示例：代码助手

```yaml
agents:
  coder:
    model: cerebras/gpt-oss-120b
    description: 使用 Cerebras 的快速代码助手
    instruction: |
      你是专家程序员。
      编写干净、文档完善的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
