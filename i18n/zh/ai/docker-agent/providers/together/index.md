---
title: Together AI
description: 在 Docker Agent 中使用 Together AI 模型。
---

# Together AI

_在 Docker Agent 中使用 Together AI 模型。_

## 概述

[Together AI](https://www.together.ai/) 是最大的开放模型托管之一，通过 OpenAI 兼容 API 提供 Llama、Qwen、DeepSeek、Kimi、GLM 等模型。Docker Agent 包含对 Together AI 的内置支持作为别名提供商。

使用提供商 ID `togetherai`。旧版 ID `together` 也被接受。

## 设置

1. 从 [Together AI 设置](https://api.together.ai/settings/api-keys)创建 API 密钥。
2. 设置环境变量：

   ```bash
   export TOGETHER_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 Together AI 的最简单方式：

```yaml
agents:
  root:
    model: togetherai/meta-llama/Llama-3.3-70B-Instruct-Turbo
    description: 使用 Together AI 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  together_model:
    provider: togetherai
    model: meta-llama/Llama-3.3-70B-Instruct-Turbo
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: together_model
    description: 使用 Together AI 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Together AI 提供广泛、变化的开放权重模型目录。查看 [Together AI 模型库](https://docs.together.ai/docs/serverless-models)了解当前模型 ID、上下文限制和定价。

| 模型 | 描述 |
| --- | --- |
| `meta-llama/Llama-3.3-70B-Instruct-Turbo` | Llama 3.3 70B，通用聊天和工具调用 |
| `Qwen/Qwen3-235B-A22B-Instruct-2507-tput` | Qwen3 235B 专家混合指令模型 |
| `deepseek-ai/DeepSeek-V3` | DeepSeek-V3，强编码和推理 |

> 模型 ID 区分大小写，必须与目录列出的完全一致。

## 工作原理

Together AI 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.together.xyz/v1`
- **令牌变量：** `TOGETHER_API_KEY`

由于 Together AI 前置的开放权重模型的聊天模板可能拒绝多个前导系统消息，Docker Agent 为此提供商将其每个来源的系统消息合并为一个。

## 示例：代码助手

```yaml
agents:
  coder:
    model: togetherai/Qwen/Qwen3-235B-A22B-Instruct-2507-tput
    description: 在 Together AI 上使用 Qwen3 的代码助手
    instruction: |
      你是专家程序员。
      编写干净、文档完善的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
