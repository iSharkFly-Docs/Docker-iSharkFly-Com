---
title: DeepSeek
description: 在 Docker Agent 中使用 DeepSeek 模型。
---

# DeepSeek

_在 Docker Agent 中使用 DeepSeek 模型。_

## 概述

[DeepSeek](https://www.deepseek.com/) 通过 OpenAI 兼容 API 提供其前沿聊天和推理模型，在编码和推理任务上具有强大的性价比。Docker Agent 包含对 DeepSeek 的内置支持作为别名提供商。

## 设置

1. 从 [DeepSeek 平台](https://platform.deepseek.com/api_keys)创建 API 密钥。
2. 设置环境变量：

   ```bash
   export DEEPSEEK_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 DeepSeek 的最简单方式：

```yaml
agents:
  root:
    model: deepseek/deepseek-v4-pro
    description: 使用 DeepSeek 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  deepseek_model:
    provider: deepseek
    model: deepseek-v4-pro
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: deepseek_model
    description: 使用 DeepSeek 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

DeepSeek 公开小型、供应商控制的模型阵容。查看 [DeepSeek 模型文档](https://api-docs.deepseek.com/quick_start/pricing)了解当前模型 ID、上下文限制和定价。

| 模型 | 描述 |
| --- | --- |
| `deepseek-v4-pro` | DeepSeek V4 Pro，带工具调用的扩展推理模型 |
| `deepseek-v4-flash` | DeepSeek V4 Flash，带工具调用的快速通用模型 |
| `deepseek-v4-flash-vision-exp` | DeepSeek V4 Flash Vision（实验性），带图像输入的多模态模型 |

> 模型 ID 区分大小写，必须与目录列出的完全一致。

## 工作原理

DeepSeek 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.deepseek.com/v1`
- **令牌变量：** `DEEPSEEK_API_KEY`

## 示例：代码助手

```yaml
agents:
  coder:
    model: deepseek/deepseek-v4-pro
    description: 使用 DeepSeek V4 Pro 的代码助手
    instruction: |
      你是专家程序员。
      编写干净、文档完善的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
