---
title: Hugging Face
description: 在 Docker Agent 中使用 Hugging Face Inference Providers。
---

# Hugging Face

_在 Docker Agent 中使用 Hugging Face Inference Providers。_

## 概述

[Hugging Face Inference Providers](https://huggingface.co/docs/inference-providers/index) 通过单一 OpenAI 兼容端点将请求路由到开放模型（Llama、Qwen、DeepSeek、Kimi、GLM 等），跨多个后端。Docker Agent 包含对 Hugging Face 的内置支持作为别名提供商。

## 设置

1. 从 [Hugging Face 令牌设置](https://huggingface.co/settings/tokens)创建令牌。
2. 设置环境变量：

   ```bash
   export HF_TOKEN=your-token
   ```

## 使用

### 内联语法

使用 Hugging Face 的最简单方式：

```yaml
agents:
  root:
    model: huggingface/meta-llama/Llama-3.3-70B-Instruct
    description: 使用 Hugging Face Inference Providers 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  huggingface_model:
    provider: huggingface
    model: meta-llama/Llama-3.3-70B-Instruct
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: huggingface_model
    description: 使用 Hugging Face Inference Providers 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Hugging Face 路由到广泛、变化的开放权重模型目录。查看 [Hugging Face 模型页面](https://huggingface.co/models?inference_provider=all)了解当前模型 ID、上下文限制和定价。

| 模型 | 描述 |
| --- | --- |
| `meta-llama/Llama-3.3-70B-Instruct` | Llama 3.3 70B，通用聊天和工具调用 |
| `Qwen/Qwen3-235B-A22B` | Qwen3 235B 专家混合指令模型 |
| `deepseek-ai/DeepSeek-V3.2` | DeepSeek，强编码和推理 |

> 模型 ID 区分大小写，必须与目录列出的完全一致。

## 工作原理

Hugging Face 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://router.huggingface.co/v1`
- **令牌变量：** `HF_TOKEN`

由于 Hugging Face 前置的开放权重模型的聊天模板可能拒绝多个前导系统消息，Docker Agent 为此提供商将其每个来源的系统消息合并为一个。

## 示例：代码助手

```yaml
agents:
  coder:
    model: huggingface/Qwen/Qwen3-Coder-480B-A35B-Instruct
    description: 在 Hugging Face 上使用 Qwen3 Coder 的代码助手
    instruction: |
      你是专家程序员。
      编写干净、文档完善的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
