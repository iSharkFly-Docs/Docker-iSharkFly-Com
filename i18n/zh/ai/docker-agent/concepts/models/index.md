---
title: 模型
description: 模型是代理背后的 AI 大脑。Docker Agent 支持多个提供商和灵活的配置。
---

# 模型

_模型是代理背后的 AI 大脑。Docker Agent 支持多个提供商和灵活的配置。_

## 内联模型 vs. 命名模型

有两种方式为代理分配模型：

### 内联（快速）

直接在代理定义中使用 `provider/model` 简写形式：

```yaml
agents:
  root:
    model: openai/gpt-5
    instruction: 您是一个有用的助手。
```

### 命名（完全控制）

在 `models` 部分定义模型并按名称引用它们：

```yaml
models:
  claude:
    provider: anthropic
    model: claude-sonnet-4-5
    max_tokens: 64000
    temperature: 0.7

agents:
  root:
    model: claude
    instruction: 您是一个有用的助手。
```

命名模型允许您配置温度、令牌限制、思考预算和其他参数。它们还可以在多个代理之间重用。

## 首个可用模型

命名模型还可以从优先级列表中选择第一个可用的模型。这对于共享配置很有用，当 API 密钥存在时应优先使用付费云模型，但仍可使用本地后备：

```yaml
models:
  smart:
    first_available:
      - anthropic/claude-sonnet-4-5
      - openai/gpt-5
      - dmr/ai/qwen3

agents:
  root:
    model: smart
    instruction: 您是一个有用的助手。
```

在加载时，Docker Agent 选择第一个配置了凭据的候选者。您只需要为一个候选者提供凭据。有关详细信息，请参阅[模型配置](/ai/docker-agent/configuration/models/#first-available-models)。

## 支持的提供商

有关提供商比较和完整的[提供商密钥和凭据表](/ai/docker-agent/providers/overview/#provider-credentials)，请参阅[模型提供商](/ai/docker-agent/providers/overview/)。每个提供商的页面都介绍了其模型和设置。

## 模型属性

| 属性                | 类型       | 描述                                              |
| ------------------- | ---------- | ------------------------------------------------- |
| `provider`          | string     | 提供商标识符（必需）                               |
| `model`             | string     | 模型名称（必需）                                   |
| `description`       | string     | 模型用途的可读性摘要                               |
| `temperature`       | float      | 随机性：0.0（确定性）到 1.0（创造性）              |
| `max_tokens`        | int        | 最大响应长度                                       |
| `top_p`             | float      | 核采样：0.0 到 1.0                                |
| `frequency_penalty` | float      | 减少重复：0.0 到 2.0                              |
| `presence_penalty`  | float      | 鼓励话题多样性：0.0 到 2.0                         |
| `base_url`          | string     | 自定义 API 端点                                    |
| `thinking_budget`   | string/int | 推理努力配置                                       |
| `task_budget`       | int/object | 代理任务的总令牌预算（Anthropic；目前由 Opus 4.7 遵守） |
| `provider_opts`     | object     | 提供商特定选项                                     |

## 推理 / 思考预算

控制模型在响应之前"思考"多少：

| 提供商     | 格式       | 值                                                                  | 默认                             |
| ---------- | ---------- | ------------------------------------------------------------------- | -------------------------------- |
| OpenAI     | string     | `minimal`、`low`、`medium`、`high`、`xhigh`、`max`                  | `medium`（仅限始终推理模型）      |
| Anthropic  | int or str | 1024–32768 令牌，或 `adaptive`、`adaptive/<effort>`、努力级别        | 关闭                             |
| Gemini 2.5 | int        | 0（关闭）、-1（动态）或令牌计数                                      | -1（动态）                       |
| Gemini 3   | string     | `minimal`、`low`、`medium`、`high`                                  | 各不相同                         |
| All        | string/int | `none` 或 `0` 清除 Docker Agent 的本地配置                          | —                                |

`none` 和 `0` 不是通用的 API 级禁用开关。在运行 GPT-5.x（5.6 及更高版本）或 GPT-6 Sol/Luna 的真正 OpenAI 端点上，`none` 是 Docker Agent 按原样发送的真正 `reasoning_effort` 值，模型不进行推理。在 GPT-6 Astra 和较旧的 OpenAI 模型上，`none`/`0` 仅清除本地 `thinking_budget` — 省略该字段具有相同的效果 — 模型回退到 API 自己的默认努力（对于像 o 系列这样的始终推理模型，仍然在内部推理）。具有真正可选思考开关的提供商（Gemini 2.5、Claude、本地模型）可通过 `none`/`0` 完全禁用。有关完整的每个提供商分解，请参阅[思考/推理指南](/ai/docker-agent/guides/thinking/#disabling-thinking)。

```yaml
models:
  deep-thinker:
    provider: anthropic
    model: claude-sonnet-4-5
    thinking_budget: 16384

  fast-responder:
    provider: openai
    model: gpt-5.6
    thinking_budget: none # 在 gpt-5.6 上真正的 API 级禁用
```

> [!NOTE]
> **多提供商团队**
>
> 不同的代理可以在同一配置中使用不同的提供商。有关模式，请参阅[多代理](/ai/docker-agent/concepts/multi-agent/)。

## 合金模型

"合金模型"允许您在同一对话中使用多个模型 — Docker Agent 在它们之间交替以利用每个模型的优势：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5,openai/gpt-5
    instruction: 您是一个有用的助手。
```

在 [xbow.com/blog/alloy-agents](https://xbow.com/blog/alloy-agents) 阅读更多关于合金模型概念的信息。
