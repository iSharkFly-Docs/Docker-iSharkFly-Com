---
title: Mistral
description: 在 Docker Agent 中使用 Mistral AI 模型。
---

# Mistral

_在 Docker Agent 中使用 Mistral AI 模型。_

## 概述

Mistral AI 通过 OpenAI 兼容 API 提供强大的语言模型。Docker Agent 包含对 Mistral 的内置支持作为别名提供商。

## 设置

1. 从 [Mistral 控制台](https://console.mistral.ai/)获取 API 密钥
2. 设置环境变量：

   ```bash
   export MISTRAL_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 Mistral 的最简单方式：

```yaml
agents:
  root:
    model: mistral/mistral-large-latest
    description: 使用 Mistral 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  mistral:
    provider: mistral
    model: mistral-large-latest
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: mistral
    description: 使用 Mistral 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

| 模型                   | 描述                       | 上下文 |
| ----------------------- | --------------------------------- | ------- |
| `mistral-large-latest`  | 最强大的 Mistral 模型        | 128K    |
| `mistral-medium-latest` | 性能和成本平衡     | 128K    |
| `mistral-small-latest`  | 快速且经济高效（默认）| 128K    |
| `codestral-latest`      | 针对代码生成优化     | 32K     |
| `open-mistral-nemo`     | 开放权重模型                 | 128K    |
| `ministral-8b-latest`   | 紧凑的 8B 参数模型        | 128K    |
| `ministral-3b-latest`   | 最小的 Mistral 模型            | 128K    |

查看 [Mistral 模型文档](https://docs.mistral.ai/getting-started/models/)了解最新可用模型。

## 自动检测

当您在未指定配置的情况下运行 `docker agent run`，且不存在项目级 `docker-agent.yaml`、`docker-agent.yml` 或 `docker-agent.hcl` 时，Docker Agent 自动检测可用的提供商。如果设置了 `MISTRAL_API_KEY` 且更高优先级的提供商（OpenAI、Anthropic、Google）不可用，将使用 Mistral，默认模型为 `mistral-small-latest`。

## 扩展思考

Docker Agent 的 `thinking_budget` 字段**不适用于** Mistral 模型：底层 OpenAI 兼容客户端仅对 OpenAI 推理模型名称（o 系列、gpt-5）发送 `reasoning_effort`。在 Mistral 模型上设置 `thinking_budget` 可以通过配置验证，但对请求没有影响。

Mistral 推理模型（如 `magistral`）无需配置即可自行推理。对于非推理模型，改用 [think 工具](/ai/docker-agent/tools/think/)。

## 工作原理

Mistral 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://api.mistral.ai/v1`
- **令牌变量：** `MISTRAL_API_KEY`

这意味着 Mistral 使用与 OpenAI 相同的客户端，使其与 Docker Agent 支持的所有 OpenAI 功能完全兼容。

## 示例：代码助手

```yaml
agents:
  coder:
    model: mistral/codestral-latest
    description: 专家代码助手
    instruction: |
      你是使用 Codestral 的专家程序员。
      编写干净、高效、文档完善的代码。
      在有帮助时解释你的推理。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```
