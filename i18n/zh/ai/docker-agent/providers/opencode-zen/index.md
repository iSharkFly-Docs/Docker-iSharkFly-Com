---
title: OpenCode Zen
description: 在 Docker Agent 中使用 OpenCode Zen 模型。
---

# OpenCode Zen

_在 Docker Agent 中使用 OpenCode Zen 模型。_

## 概述

[OpenCode Zen](https://opencode.ai/docs/zen) 是由 OpenCode 团队提供的经过测试和验证的 AI 模型策划网关。它提供对广泛模型的按使用付费访问 — 从 GPT 和 Claude 到开源模型 — 全部通过单个 API 密钥。还有几个免费模型可用。

Docker Agent 包含对 OpenCode Zen 的内置支持作为 OpenAI 兼容模型的别名提供商。Anthropic 和 Google 模型通过自定义提供商定义支持。

使用提供商 ID `opencode`。旧版 ID `opencode-zen` 也被接受。对于 Claude，此别名选择 OpenAI 兼容的 Chat Completions，而不是 Messages。下面的自定义 Messages 配置是单独的路径；两条路径默认都不继承 Claude API 签名、beta 支持、提示缓存行为或价格。请参阅 [Claude 访问路径](/ai/docker-agent/providers/anthropic/#claude-access-paths)。

## 设置

1. 登录 [OpenCode Zen](https://opencode.ai/auth)，添加账单信息，并复制您的 API 密钥
2. 设置环境变量：

   ```bash
   export OPENCODE_API_KEY=your-api-key
   ```

3. 验证可用模型：

   ```bash
   curl https://opencode.ai/zen/v1/models
   ```

## 使用

### 内联语法

使用免费模型的最简单方式：

```yaml
agents:
  root:
    model: opencode/deepseek-v4-flash-free
    description: 使用 OpenCode Zen（免费）的助手
    instruction: 你是一个有帮助的助手。
```

### 命名模型

更多参数控制：

```yaml
models:
  zen_model:
    provider: opencode
    model: gpt-5.5
    temperature: 0.7
    max_tokens: 16384

agents:
  root:
    model: zen_model
    description: 使用 OpenCode Zen 的助手
    instruction: 你是一个有帮助的助手。
```

## 可用模型

### 免费模型

这些模型免费提供：

| 模型                     | 描述                        |
| ------------------------- | ---------------------------------- |
| `deepseek-v4-flash-free`  | 免费 DeepSeek V4 Flash             |
| `mimo-v2.5-free`          | 免费 MiMo V2.5 模型               |
| `qwen3.6-plus-free`       | 免费 Qwen 3.6 Plus 模型           |
| `minimax-m3-free`         | 免费 MiniMax M3 模型              |
| `nemotron-3-ultra-free`   | 免费 Nemotron 3 Ultra 模型        |
| `north-mini-code-free`    | 免费 North Mini Code 模型         |
| `big-pickle`              | 免费隐身模型                 |

### OpenAI 兼容（Chat Completions）

这些模型使用 `/v1/chat/completions` 端点，直接与 `opencode` 提供商工作：

| 模型                 | 描述                        |
| --------------------- | ---------------------------------- |
| `deepseek-v4-pro`     | DeepSeek V4 Pro 模型              |
| `deepseek-v4-flash`   | 快速 DeepSeek V4 模型             |
| `glm-5.2`             | GLM 5.2 模型                      |
| `glm-5.1`             | GLM 5.1 模型                      |
| `glm-5`               | GLM 5 模型                        |
| `kimi-k2.6`           | Kimi K2.6 模型                    |
| `kimi-k2.5`           | Kimi K2.5 模型                    |
| `minimax-m2.7`        | MiniMax M2.7 模型                 |
| `minimax-m2.5`        | MiniMax M2.5 模型                 |
| `grok-build-0.1`      | Grok Build 0.1 模型               |

### OpenAI 兼容（Responses API）

这些模型使用 `/v1/responses` 端点，Docker Agent 根据模型名称自动检测：

| 模型                  | 描述                       |
| ---------------------- | --------------------------------- |
| `gpt-5.5`              | 最新 GPT 模型                  |
| `gpt-5.5-pro`          | GPT 5.5 Pro，最高能力   |
| `gpt-5.4`              | GPT 5.4 模型                     |
| `gpt-5.4-pro`          | GPT 5.4 Pro 模型                 |
| `gpt-5.4-mini`         | GPT 5.4 Mini 模型                |
| `gpt-5.4-nano`         | GPT 5.4 Nano，最快             |
| `gpt-5.3-codex`        | GPT 5.3 Codex 用于编码          |
| `gpt-5.3-codex-spark`  | GPT 5.3 Codex Spark               |
| `gpt-5.2`              | GPT 5.2 模型                     |
| `gpt-5.2-codex`        | GPT 5.2 Codex                     |
| `gpt-5.1`              | GPT 5.1 模型                     |
| `gpt-5.1-codex`        | GPT 5.1 Codex                     |
| `gpt-5.1-codex-max`    | GPT 5.1 Codex Max                 |
| `gpt-5.1-codex-mini`   | GPT 5.1 Codex Mini                |
| `gpt-5`                | GPT 5 模型                       |
| `gpt-5-codex`          | GPT 5 Codex                       |
| `gpt-5-nano`           | GPT 5 Nano                        |

### Anthropic 兼容（Messages API）

这些模型使用 `/v1/messages` 端点，需要[自定义提供商定义](/ai/docker-agent/providers/custom/)：

| 模型                   | 描述                   |
| ----------------------- | ----------------------------- |
| `claude-fable-5`        | Claude Fable 5 模型          |
| `claude-opus-4-8`       | Claude Opus 4.8 模型         |
| `claude-opus-4-7`       | Claude Opus 4.7 模型         |
| `claude-opus-4-6`       | Claude Opus 4.6 模型         |
| `claude-opus-4-5`       | Claude Opus 4.5 模型         |
| `claude-opus-4-1`       | Claude Opus 4.1 模型         |
| `claude-sonnet-4-6`     | Claude Sonnet 4.6 模型       |
| `claude-sonnet-4-5`     | Claude Sonnet 4.5 模型       |
| `claude-sonnet-4`       | Claude Sonnet 4 模型         |
| `claude-haiku-4-5`      | Claude Haiku 4.5 模型        |
| `qwen3.7-max`           | Qwen 3.7 Max 模型            |
| `qwen3.7-plus`          | Qwen 3.7 Plus 模型           |
| `qwen3.6-plus`          | Qwen 3.6 Plus 模型           |
| `qwen3.5-plus`          | Qwen 3.5 Plus 模型           |

要使用 Anthropic 兼容模型：

```yaml
providers:
  opencode-zen-claude:
    provider: anthropic
    base_url: https://opencode.ai/zen
    token_key: OPENCODE_API_KEY

models:
  claude:
    provider: opencode-zen-claude
    model: claude-sonnet-4-6

agents:
  root:
    model: claude
    description: 通过 OpenCode Zen 使用 Claude 的助手
    instruction: 你是一个有帮助的助手。
```

### Google 兼容

这些模型需要使用 Google 兼容客户端的[自定义提供商定义](/ai/docker-agent/providers/custom/)：

| 模型               | 描述              |
| ------------------- | ------------------------ |
| `gemini-3.5-flash`  | Gemini 3.5 Flash 模型   |
| `gemini-3.1-pro`    | Gemini 3.1 Pro 模型     |
| `gemini-3-flash`    | Gemini 3 Flash 模型     |

要使用 Google 模型：

```yaml
providers:
  opencode-zen-gemini:
    provider: google
    base_url: https://opencode.ai/zen
    token_key: OPENCODE_API_KEY

models:
  gemini:
    provider: opencode-zen-gemini
    model: gemini-3.5-flash

agents:
  root:
    model: gemini
    description: 通过 OpenCode Zen 使用 Gemini 的助手
    instruction: 你是一个有帮助的助手。
```

## 工作原理

OpenCode Zen 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容（对 GPT 模型自动检测 Responses API，对其他使用 Chat Completions）
- **基础 URL：** `https://opencode.ai/zen/v1`
- **令牌变量：** `OPENCODE_API_KEY`

相同的 API 密钥对 OpenCode Go 和 OpenCode Zen 都有效 — 它们是同一平台的一部分。Zen 使用按使用付费计费模式，而 Go 使用固定订阅。

对于 Anthropic 兼容模型，Docker Agent 使用指向 Anthropic 客户端的自定义提供商，位于 `https://opencode.ai/zen`，使用相同的令牌。对于 Google 模型，自定义提供商指向 Google 客户端，位于 `https://opencode.ai/zen`（Google SDK 附加自己的 `/v1beta/models/...` 路径段）。

### 会话头

OpenCode 的 [Go 文档](https://opencode.ai/docs/go/#where-can-i-use-it)要求客户端发送 `x-opencode-session` 头，每个对话携带一个稳定的 ID，它用于优化路由和提示缓存。Docker Agent 在每个直接发往 `opencode.ai` 的请求上发送相同的头，包括 Zen，无论模型是通过内置别名还是在 OpenAI、Anthropic 或 Google 客户端上的自定义提供商，从代理会话派生一个不透明值，以便每个对话保持相同的 ID，包括在多路复用许多对话的 `serve api` / `serve chat` 部署中。通过模型网关路由的请求改为携带网关自己的会话头，OpenAI 客户端的选择加入 `transport: websocket` 设置对 OpenCode 模型被忽略，它们保持在 SSE 上以便始终发送头。在 OpenAI 客户端上，您可以通过 `provider_opts.http_headers.x-opencode-session` 固定您自己的值；Anthropic 和 Google 客户端不读取 `http_headers`。

### 与 OpenCode Go 的区别

| 方面 | OpenCode Zen | OpenCode Go |
|--------|-------------|-------------|
| 计费 | 按使用付费 | 每月 10 美元订阅 |
| 模型 | GPT-5.x、Claude、Gemini、开源 | 仅开源 |
| 免费模型 | 是（7 个模型）| 否 |
| 基础 URL | `https://opencode.ai/zen/v1` | `https://opencode.ai/zen/go/v1` |

## 使用限制和定价

OpenCode Zen 使用按使用付费模式。有关当前定价，请参阅 [OpenCode Zen 文档](https://opencode.ai/docs/zen)。自动充值和每月使用限制可从控制台获得。

您可以随时检索完整的模型目录：

```bash
curl https://opencode.ai/zen/v1/models
```
