---
title: Moonshot AI
description: 在 Docker Agent 中使用 Moonshot AI (Kimi) 模型。
---

# Moonshot AI

_在 Docker Agent 中使用 Moonshot AI (Kimi) 模型。_

## 概述

[Moonshot AI](https://www.moonshot.ai/) 通过 OpenAI 兼容 API 提供其 Kimi 模型系列。Kimi K2 模型在编码和代理任务方面势头强劲。Docker Agent 包含对 Moonshot AI 的内置支持作为别名提供商。

使用提供商 ID `moonshotai`。旧版 ID `moonshot` 也被接受。

## 设置

1. 从 [Moonshot AI 控制台](https://platform.moonshot.ai/console/api-keys)创建 API 密钥。
2. 设置环境变量：

   ```bash
   export MOONSHOT_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 Moonshot AI 的最简单方式：

```yaml
agents:
  root:
    model: moonshotai/kimi-k3
    description: 使用 Moonshot AI 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  moonshot_model:
    provider: moonshotai
    model: kimi-k3
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: moonshot_model
    description: 使用 Moonshot AI 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

Moonshot AI 公开供应商控制的 Kimi 模型阵容。查看 [Moonshot API 文档](https://platform.moonshot.ai/docs/api)了解当前模型 ID、上下文限制和定价。

| 模型 | 描述 |
| --- | --- |
| `kimi-k3` | Kimi K3，通用聊天、编码和工具调用 |
| `kimi-k2-turbo-preview` | Kimi K2 针对更高吞吐量优化 |
| `kimi-k2-thinking` | Kimi K2 扩展推理模型 |

> 模型 ID 区分大小写，必须与目录列出的完全一致。

## 工作原理

Moonshot AI 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.moonshot.ai/v1`
- **令牌变量：** `MOONSHOT_API_KEY`

## 示例：代码助手

```yaml
agents:
  coder:
    model: moonshotai/kimi-k3
    description: 使用 Kimi K2 的代码助手
    instruction: |
      你是专家程序员。
      编写干净、文档完善的代码，遵循语言最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
