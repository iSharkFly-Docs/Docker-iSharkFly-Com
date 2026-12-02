---
title: Fireworks AI
description: 在 Docker Agent 中使用 Fireworks AI 模型。
---

# Fireworks AI

_在 Docker Agent 中使用 Fireworks AI 模型。_

## 概述

[Fireworks AI](https://fireworks.ai/) 是开放权重模型的快速推理托管，通过 OpenAI 兼容 API 提供 Kimi、Qwen、DeepSeek、GLM 等模型。Docker Agent 包含对 Fireworks AI 的内置支持作为别名提供商。

使用提供商 ID `fireworks-ai`。旧版 ID `fireworks` 也被接受。

## 设置

1. 从 [Fireworks 仪表板](https://fireworks.ai/account/api-keys)创建 API 密钥。
2. 设置环境变量：

   ```bash
   export FIREWORKS_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 Fireworks AI 的最简单方式：

```yaml
agents:
  root:
    model: fireworks-ai/accounts/fireworks/models/kimi-k3
    description: 使用 Fireworks AI 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  fireworks_model:
    provider: fireworks-ai
    model: accounts/fireworks/models/kimi-k3
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: fireworks_model
    description: 使用 Fireworks AI 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Fireworks 提供广泛、变化的开放权重模型目录。模型 ID 使用 `accounts/fireworks/models/<name>` 形式。查看 [Fireworks 模型库](https://fireworks.ai/models)了解当前 ID、上下文限制和定价。

| 模型 | 描述 |
| --- | --- |
| `accounts/fireworks/models/kimi-k3` | Kimi K3，大型开放 MoE 聊天和工具调用模型 |
| `accounts/fireworks/models/kimi-k2p7-code` | Kimi K2.7 Code，编码专用变体 |
| `accounts/fireworks/models/glm-5p3` | GLM 5.3 |
| `accounts/fireworks/models/qwen3p8-max` | Qwen 3.8 Max |
| `accounts/fireworks/models/deepseek-v4-pro-0813` | DeepSeek V4 Pro |
| `accounts/fireworks/models/gpt-oss-120b` | GPT OSS 120B |

> 模型 ID 区分大小写，必须与目录列出的完全一致。

## 工作原理

Fireworks AI 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.fireworks.ai/inference/v1`
- **令牌变量：** `FIREWORKS_API_KEY`

由于 Fireworks 前置的开放权重模型的聊天模板可能拒绝多个前导系统消息，Docker Agent 为此提供商将其每个来源的系统消息合并为一个。

## 示例：代码助手

```yaml
agents:
  coder:
    model: fireworks-ai/accounts/fireworks/models/kimi-k2p7-code
    description: 在 Fireworks AI 上使用 Kimi K2.7 Code 的代码助手
    instruction: |
      你是专家程序员。
      编写干净、文档完善的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
