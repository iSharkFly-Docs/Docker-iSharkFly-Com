---
title: OpenCode Go
description: 在 Docker Agent 中使用 OpenCode Go 模型。
---

# OpenCode Go

_在 Docker Agent 中使用 OpenCode Go 模型。_

## 概述

[OpenCode Go](https://opencode.ai/docs/go) 是一个低成本订阅服务（第一个月 5 美元，之后每月 10 美元），提供对流行开源编码模型的可靠访问。它通过全球分布的端点提供 OpenAI 兼容和 Anthropic 兼容 API 的模型。

Docker Agent 包含对 OpenCode Go 的内置支持作为别名提供商。

## 设置

1. 在 [opencode.ai/auth](https://opencode.ai/auth) 订阅 OpenCode Go
2. 从控制台复制您的 API 密钥
3. 设置环境变量：

   ```bash
   export OPENCODE_API_KEY=your-api-key
   ```

## 使用

### 内联语法

使用 OpenCode Go 的最简单方式：

```yaml
agents:
  root:
    model: opencode-go/deepseek-v4.1-flash
    description: 使用 OpenCode Go 的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  my_model:
    provider: opencode-go
    model: deepseek-v4-pro
    temperature: 0.7
    max_tokens: 8192

agents:
  root:
    model: my_model
    description: 使用 OpenCode Go 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

您可以随时检索完整、最新的模型列表：

```bash
curl https://opencode.ai/zen/go/v1/models
```

### OpenAI 兼容

这些模型使用 `/v1/chat/completions` 端点，直接与 `opencode-go` 别名工作：

| 模型               | 描述                           |
| ------------------- | ------------------------------------- |
| `deepseek-v4.1-flash` | 快速且经济高效的 DeepSeek 模型 |
| `deepseek-v4-pro`   | 最强大的 DeepSeek 模型           |
| `kimi-k2.7-code`    | Kimi K2.7 针对代码优化          |
| `kimi-k2.6`         | Kimi K2.6 模型                       |
| `kimi-k2.5`         | Kimi K2.5 模型                       |
| `glm-5.2`           | GLM 5.2 旗舰模型                |
| `glm-5.1`           | GLM 5.1 模型                         |
| `glm-5`             | GLM 5 模型                           |
| `mimo-v2.5`         | MiMo V2.5 高效模型             |
| `mimo-v2.5-pro`     | MiMo V2.5 Pro 模型                   |
| `mimo-v2-pro`       | MiMo V2 Pro 模型                     |
| `mimo-v2-omni`      | MiMo V2 Omni 模型                    |
| `hy3-preview`       | HY3 预览模型                     |

### Anthropic 兼容

这些模型使用 `/v1/messages` 端点，需要[自定义提供商定义](/ai/docker-agent/providers/custom/)：

| 模型             | 描述              |
| ----------------- | ------------------------ |
| `minimax-m3`      | MiniMax M3 模型         |
| `minimax-m2.7`    | MiniMax M2.7 模型       |
| `minimax-m2.5`    | MiniMax M2.5 模型       |
| `qwen3.7-max`     | Qwen 3.7 Max 模型       |
| `qwen3.7-plus`    | Qwen 3.7 Plus 模型      |
| `qwen3.6-plus`    | Qwen 3.6 Plus 模型      |
| `qwen3.5-plus`    | Qwen 3.5 Plus 模型      |

要使用 Anthropic 兼容模型，定义自定义提供商：

```yaml
providers:
  opengo-ant:
    provider: anthropic
    base_url: https://opencode.ai/zen/go
    token_key: OPENCODE_API_KEY

models:
  qwen:
    provider: opengo-ant
    model: qwen3.7-max

agents:
  root:
    model: qwen
    description: 通过 OpenCode Go 使用 Qwen 的助手
    instruction: 你是一个有帮助的助手。
```

## 工作原理

OpenCode Go 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（`openai_chatcompletions`）
- **基础 URL：** `https://opencode.ai/zen/go/v1`
- **令牌变量：** `OPENCODE_API_KEY`

此别名使用 OpenAI Chat Completions 客户端，而不是上面的自定义 Messages 配置。重用客户端不保证每个上游功能；Messages 签名、beta 支持、缓存和定价默认不继承。请参阅 [Claude 访问路径](/ai/docker-agent/providers/anthropic/#claude-access-paths)。

对于 Anthropic 兼容模型（MiniMax、Qwen），Docker Agent 使用指向 Anthropic 客户端的自定义提供商，位于 `https://opencode.ai/zen/go`，使用相同的令牌。

### 会话头

OpenCode 要求客户端发送 `x-opencode-session` 头，每个对话携带一个稳定的 ID，它用于优化路由和提示缓存。Docker Agent 在每个直接发往 `opencode.ai` 的请求上发送它，无论模型是通过内置别名还是在 OpenAI、Anthropic 或 Google 客户端上的自定义提供商，从代理会话派生一个不透明值，以便每个对话保持相同的 ID，包括在多路复用许多对话的 `serve api` / `serve chat` 部署中。通过模型网关路由的请求改为携带网关自己的会话头，OpenAI 客户端的选择加入 `transport: websocket` 设置对 OpenCode 模型被忽略，它们保持在 SSE 上以便始终发送头。在 OpenAI 客户端上，您可以通过 `provider_opts.http_headers.x-opencode-session` 固定您自己的值；Anthropic 和 Google 客户端不读取 `http_headers`。

## 示例：代码助手

```yaml
agents:
  coder:
    model: opencode-go/deepseek-v4.1-flash
    description: 专家代码助手
    instruction: |
      你是使用 DeepSeek V4.1 Flash 的专家程序员。
      编写干净、高效、文档完善的代码。
      在有帮助时解释你的推理。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```

## 使用限制

OpenCode Go 订阅包括以下限制：

- **5 小时滚动限制** — 12 美元使用量
- **每周限制** — 30 美元使用量
- **每月限制** — 60 美元使用量

限制定义为美元值。更昂贵的模型允许每个限制期间更少的请求。您还可以[添加 Zen 余额](https://opencode.ai/auth)以继续使用超出限制。
