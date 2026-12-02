---
title: 思考/推理
description: 控制模型在响应前进行多少推理。适用于 OpenAI、Anthropic、Google Gemini、AWS Bedrock 和 Docker Model Runner。
---

# 思考/推理

_控制模型在响应前进行多少推理。适用于 OpenAI、Anthropic、Google Gemini、AWS Bedrock 和 Docker Model Runner。_

## 什么是思考？

几个现代模型支持在产生可见输出之前发生的扩展推理阶段。在此阶段，模型计划、评估选项并解决问题——在内部进行，默认不显示在响应中。这通常提高了复杂任务（如编码、数学和多步骤规划）的准确性，代价是更高的 token 使用和延迟。

Docker Agent 通过任何命名模型上的单个 `thinking_budget` 字段暴露此功能。值格式因提供商略有不同，但语义相同：更高的努力意味着更彻底的推理。

> [!NOTE]
> **Think 工具 vs. 思考预算**
>
> [think 工具](/ai/docker-agent/tools/think/)是用于缺乏原生推理的模型的草稿本。如果您的模型支持 `thinking_budget`，则不需要 think 工具。

## 快速参考

| 提供商            | 格式     | 值                                                                                  | 默认            |
| ------------------- | ---------- | --------------------------------------------------------------------------------------- | ------------------ |
| OpenAI              | 字符串     | `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`；gpt-5.2+ 支持 `xhigh`，gpt-5.6+ 支持 `max`；GPT-5.x（从 5.6 开始）和 GPT-6 Sol/Luna 支持 API 级别 `none`，gpt-5.6+ 不支持 `minimal` | `medium`（API 默认） |
| Anthropic           | 整数或字符串 | 1024–32768 token，或 `minimal`–`max`、`adaptive`、`adaptive/<effort>`、`none`          | 关闭                |
| Gemini 2.5          | 整数        | `0`（关闭）、`-1`（动态）或 token 数量（最大 24576 / 32768）                           | `-1`（动态）     |
| Gemini 3            | 字符串     | `minimal`, `low`, `medium`, `high`                                                      | API 默认（取决于模型） |
| AWS Bedrock         | 整数或字符串 | 1024–32768 token（`minimal`–`max` 映射到 token）；Opus 4.6+ 支持 `adaptive`、`adaptive/<effort>`（旧 Claude 模型拒绝） | 关闭                |
| Docker Model Runner | 整数或字符串 | token 数量、`minimal`–`max`（映射到 token）、`adaptive`（无限制）、`none`         | 引擎默认     |

字符串值不区分大小写。接受的字符串完整集是 `none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`、`adaptive` 和 `adaptive/<effort>`——但每个提供商仅接受上面列出的子集。不支持的值要么在请求时失败（OpenAI），要么按下面每个提供商描述的方式映射/忽略。

> `thinking_budget` 仅由上面列出的提供商应用。其他 OpenAI 兼容提供商（xAI、Mistral、Ollama...）目前忽略它——请参阅 [xAI 和 Mistral](#xai-grok-和-mistral)。

## OpenAI

OpenAI 推理模型（o 系列、gpt-5、gpt-5-mini、gpt-5.6 系列、gpt-6 系列）使用映射到其 `reasoning_effort` API 参数的字符串努力级别。`xhigh` 级别需要 gpt-5.2+；`max` 需要 gpt-5.6+；API 级别 `none` 在 GPT-5.x（从 5.6 开始）和 GPT-6 Sol/Luna 上支持，但在 Astra 上不支持；gpt-5.6+ 不支持 `minimal`。

```yaml
models:
  gpt-thinker:
    provider: openai
    model: gpt-5.6
    thinking_budget: high   # none | minimal | low | medium | high | xhigh | max
```

**努力级别：**

| 级别     | 描述                                              |
| --------- | -------------------------------------------------------- |
| `none`    | 无推理。在 GPT-5.x（从 5.6 开始）和 GPT-6 Sol/Luna 上按原样发送（真实的 API 值）；在 Astra 和旧模型上，它只是禁用本地 `thinking_budget`（API 自己的默认值仍然适用）。 |
| `minimal` | 最快；最轻量的推理过程。gpt-5.6+ 不接受（从 API 中删除）。 |
| `low`     | 用于简单任务的快速推理。               |
| `medium`  | 平衡默认值。                                        |
| `high`    | 更彻底；推荐用于复杂任务。            |
| `xhigh`   | 接近最大努力；较慢但最准确。需要 gpt-5.2+。 |
| `max`     | 最大努力。需要 gpt-5.6+。                       |

Token 计数、`adaptive` 和 `adaptive/<effort>` 在请求时以配置错误被拒绝。`xhigh` 仅由 gpt-5.2 及更高次版本（例如 gpt-5.2、gpt-5.4-mini）支持；`max` 由 gpt-5.6 及更高版本支持；API 级别 `none` 在 GPT-5.x（从 5.6 开始）和 GPT-6 Sol/Luna 上支持，但在 Astra 上不支持；gpt-5.6+ 不接受 `minimal`。旧模型（o1、o3-mini）仅接受 `low`/`medium`/`high`——发送不支持的级别返回 API 错误。

> [!WARNING]
> **Token 和 max_tokens**
>
> 旧的 OpenAI 推理模型总是在内部推理——即使使用 `thinking_budget: none`，也有隐藏的推理 token 计入 `max_tokens`。在 GPT-5.x（从 5.6 开始）和 GPT-6 Sol/Luna 上，`none` 是真正禁用推理的真实 API 值。Docker Agent 自动提高其内部低努力调用（如标题生成）的输出 token 下限，以便隐藏推理不会使可见文本输出饥饿。

## Anthropic

Anthropic Claude 支持两种思考模式：**token 预算**（旧模型）和**自适应/基于努力的**思考（新模型）。

### Token 预算（Claude 4 及更早版本）

设置显式的思考 token 数量（1024–32768）。这必须小于 `max_tokens`：

```yaml
models:
  claude-thinker:
    provider: anthropic
    model: claude-sonnet-4-5
    thinking_budget: 16384   # 为内部推理保留的 token
```

当您设置思考预算但将 `max_tokens` 保留为默认值时，Docker Agent 自动调整 `max_tokens`。如果您显式设置 `max_tokens`，它必须大于 `thinking_budget`。

### 自适应思考（Opus 4.6+ 和 Sonnet 4.6）

新的 Claude 模型支持自适应思考，模型自己决定思考多少。**Claude Opus 4.6、4.7、4.8 和 Sonnet 4.6 仅支持自适应思考**——它们拒绝基于 token 的预算。使用 `adaptive`、`adaptive/<effort>` 或裸露的努力级别——在 Anthropic 上，像 `high` 这样的裸露努力级别是该努力下自适应思考的简写：

```yaml
models:
  claude-adaptive:
    provider: anthropic
    model: claude-opus-4-6
    thinking_budget: adaptive          # 模型决定努力（默认为 high）

  claude-adaptive-low:
    provider: anthropic
    model: claude-opus-4-6
    thinking_budget: low               # 与 adaptive/low 相同

  claude-adaptive-max:
    provider: anthropic
    model: claude-opus-4-6
    thinking_budget: adaptive/max      # adaptive/low | adaptive/medium | adaptive/high | adaptive/xhigh | adaptive/max
```

**自适应努力级别和每模型支持：**

| 级别     | Opus 4.5 | Sonnet 4.5 / Haiku | Sonnet 4.6 | Opus 4.6 | Opus 4.7 / 4.8 | Fable 5 | Mythos 5 | Mythos 预览 |
| --------- | :------: | :----------------: | :--------: | :------: | :------------: | :-----: | :------: | :------------: |
| `low`     | ✓        | ✓                  | ✓          | ✓        | ✓              | ✓       | ✓        | ✓              |
| `medium`  | ✓        | ✓                  | ✓          | ✓        | ✓              | ✓       | ✓        | ✓              |
| `high`    | ✓        | ✓                  | ✓          | ✓        | ✓              | ✓       | ✓        | ✓              |
| `xhigh`   | —        | —                  | —          | —        | ✓              | ✓       | ✓        | —              |
| `max`     | —        | —                  | ✓          | ✓        | ✓              | ✓       | ✓        | ✓              |

`minimal` 被视为 `low`（仅裸露形式）。当使用没有努力级别的 `adaptive` 时，`high` 是默认值。

> [!WARNING]
> **努力字符串需要支持自适应的模型**
>
> Anthropic 上的每个字符串努力值都作为自适应思考（`output_config.effort`）发送，只有新的 Claude 模型（Opus 4.6+、Sonnet 4.6）接受。对于像 Sonnet 4.5 这样的旧模型，改用整数 token 预算。相反，_仅_支持自适应思考的模型（Opus 4.6、4.7、4.8、Sonnet 4.6）自动将 token 预算强制转换为 `adaptive`（记录警告）。

### 禁用思考（Claude）

```yaml
thinking_budget: none   # 或 0
```

### 交错思考

交错思考让模型在工具调用之间进行推理——对复杂的 Agent 任务很有用。每当在 Claude 模型上配置思考预算时，Docker Agent 自动启用它，因此您只需要显式设置它来关闭它：

```yaml
models:
  claude-interleaved:
    provider: anthropic
    model: claude-sonnet-4-5
    thinking_budget: 16384
    # 交错思考自动启用；如果需要显式禁用：
    provider_opts:
      interleaved_thinking: false
```

> [!NOTE]
> **Temperature 和 top_p**
>
> 当启用扩展思考时，Anthropic 要求 `temperature=1.0`。Docker Agent 自动抑制您配置的任何 `temperature` 或 `top_p` 设置——它们在思考激活时被静默忽略。

### 思考显示

新的 Claude 模型（Opus 4.7+、Fable 5）默认在 API 级别隐藏思考内容。为了保持推理可见，每当使用没有显式 `thinking_display` 的自适应/基于努力的思考时，Docker Agent 请求 `summarized` 思考。使用 `provider_opts` 中的 `thinking_display` 来覆盖：

```yaml
models:
  opus-47:
    provider: anthropic
    model: claude-opus-4-7
    thinking_budget: adaptive
    provider_opts:
      thinking_display: omitted   # summarized | omitted（display：仅限 pre-4.6 模型）
```

请参阅 [Anthropic：思考显示](/ai/docker-agent/providers/anthropic/#thinking-display)获取值参考和模型限制。无论 `thinking_display` 如何，完整思考 token 都会计费。

### 任务预算（Anthropic）

`task_budget` 限制整个多步骤 Agent 任务的总 token（思考 + 工具调用 + 输出组合）：

```yaml
models:
  opus-bounded:
    provider: anthropic
    model: claude-opus-4-7
    thinking_budget: adaptive
    task_budget: 128000   # 整个任务的总 token 上限
```

请参阅 [Anthropic 提供商页面](/ai/docker-agent/providers/anthropic/#task-budget)获取详细信息。

## Google Gemini

Gemini 2.5 和 Gemini 3 使用不同的格式。

### Gemini 2.5（token 预算）

```yaml
models:
  gemini-off:
    provider: google
    model: gemini-2.5-flash
    thinking_budget: 0      # 禁用思考

  gemini-dynamic:
    provider: google
    model: gemini-2.5-flash
    thinking_budget: -1     # 让模型决定（默认）

  gemini-fixed:
    provider: google
    model: gemini-2.5-flash
    thinking_budget: 8192   # 固定 token 预算（Flash 最大 24576，Pro 最大 32768）
```

### Gemini 3（基于级别）

```yaml
models:
  gemini3-flash:
    provider: google
    model: gemini-3-flash
    thinking_budget: medium   # minimal | low | medium | high

  gemini3-pro:
    provider: google
    model: gemini-3-pro
    thinking_budget: high     # low | high（Pro 支持更少级别）
```

## AWS Bedrock（Claude）

Bedrock Claude 使用像 Anthropic 一样的 token 预算。字符串努力级别（`minimal`–`max`）自动映射：

| 努力级别 | Token 预算 |
| ------------ | ------------ |
| `minimal`    | 1,024        |
| `low`        | 2,048        |
| `medium`     | 8,192        |
| `high`       | 16,384       |
| `xhigh`/`max`| 32,768       |

```yaml
models:
  bedrock-claude-thinker:
    provider: amazon-bedrock
    model: global.anthropic.claude-sonnet-4-5-20250929-v1:0
    thinking_budget: 8192   # 或使用努力级别：medium
    provider_opts:
      region: us-east-1

  bedrock-claude-interleaved:
    provider: amazon-bedrock
    model: global.anthropic.claude-sonnet-4-5-20250929-v1:0
    thinking_budget: high
    provider_opts:
      region: us-east-1
      # 当设置 thinking_budget 时自动启用交错思考
```

**Bedrock 上的 Claude Opus 4.6+ 需要自适应思考**——这些模型拒绝 `thinking.type=enabled`（token 预算）。用 `adaptive` 或 `adaptive/<effort>` 配置它们；Docker Agent 在这些模型上自动强制转换 token 预算和努力级别并记录警告：

```yaml
models:
  bedrock-opus-adaptive:
    provider: amazon-bedrock
    model: global.anthropic.claude-opus-4-8
    thinking_budget: adaptive/high
    provider_opts:
      region: us-east-1
```

> [!WARNING]
> **Bedrock 思考要求**
>
> Bedrock Claude 要求基于 token 的 `thinking_budget` 值 ≥ 1024 且小于 `max_tokens`。如果任一条件不满足，Docker Agent 记录警告并忽略预算。交错思考需要 `interleaved-thinking-2025-05-14` beta 头，Docker Agent 自动添加；每当在 Bedrock 托管的 Claude 模型上设置 token 思考预算时，它会自动启用（自适应思考自己交错）。

## Docker Model Runner（本地模型）

对于本地模型，`thinking_budget` 被转发到推理引擎。Token 计数和努力字符串都有效；努力字符串映射到与 Bedrock 相同的 token 规模（`minimal`=1024 … `xhigh`/`max`=32768），`adaptive` 意味着无限制：

```yaml
models:
  local:
    provider: dmr
    model: ai/qwen3
    thinking_budget: medium   # llama.cpp：reasoning-budget=8192；vLLM：thinking_token_budget=8192
```

- **llama.cpp**：在模型配置时作为 `reasoning-budget` 发送。
- **vLLM**：在每个请求上作为 `thinking_token_budget` 发送。
- **MLX / SGLang**：没有 reasoning-budget 旋钮；值被静默忽略。

请参阅 [Docker Model Runner 提供商页面](/ai/docker-agent/providers/dmr/)获取详细信息。

## xAI（Grok）和 Mistral

xAI 和 Mistral 通过 Docker Agent 的 OpenAI 兼容客户端运行，但 `reasoning_effort` 参数仅对 OpenAI 推理模型名称（o 系列、gpt-5）发送。**在 Grok 或 Mistral 模型上设置 `thinking_budget` 目前没有效果**——值被配置验证接受但永远不会发送到 API。

Grok 和 Mistral 推理模型（例如 `grok-3-mini`、`magistral`）自己管理推理；对于非推理模型，考虑使用 [think 工具](/ai/docker-agent/tools/think/)。

## 禁用思考

<a id="disabling-thinking-1"></a>

使用 `none` 或 `0` 清除 Docker Agent 的思考配置。这是否禁用模型的推理取决于后端：

```yaml
models:
  fast-model:
    provider: openai
    model: gpt-5-mini
    thinking_budget: none

  gemini-no-think:
    provider: google
    model: gemini-2.5-flash
    thinking_budget: 0
```

`none` 和 `0` 清除 Docker Agent 的思考配置——不发送思考参数。总是推理的模型（OpenAI o 系列、gpt-5 到 gpt-5.5、GPT-6 Astra、Gemini 3）然后回退到 API 的默认行为并仍然在内部推理；GPT-5.x（从 5.6 开始）和 GPT-6 Sol/Luna 发送 `none` 作为真正禁用推理的真实 API 值。

即使清除了 `thinking_budget`，本地模型和其他 OpenAI 兼容后端也可能默认推理。使用 [`provider_opts.extra_body`](/ai/docker-agent/configuration/models/#extra-request-body) 在 Chat Completions 请求上发送后端的显式关闭开关，如 `chat_template_kwargs: {enable_thinking: false}`。当其引擎和模型模板支持该字段时，这也适用于 Docker Model Runner。

## 选择努力级别

| 任务复杂度                  | 推荐级别       |
| -------------------------------- | ----------------------- |
| 简单事实问答               | `none` / `minimal`      |
| 通用聊天             | `low` / `medium`        |
| 编码、调试、分析      | `medium` / `high`       |
| 复杂推理、规划      | `high` / `xhigh`        |
| 研究、困难数学/逻辑   | `xhigh` / `max`         |
| 长 Agent 任务（Anthropic）   | `adaptive`              |

## 在运行时更改思考级别

在 TUI 中运行时，按 **Shift+Tab** 循环当前模型的思考努力级别，无需编辑 YAML 配置，或键入 `/effort <level>` 直接跳转到特定级别（例如 `/effort high`）。不带参数运行 `/effort` 会打开一个选择器，列出当前模型支持的级别：

- 级别通过模型支持的范围（模型特定）循环，环绕——例如 OpenAI gpt-5/o 系列上的 `none → minimal → low → medium → high → none`，gpt-5.2+ 上的 `none → minimal → low → medium → high → xhigh → none`，gpt-5.6+ 上的 `none → low → medium → high → xhigh → max → none`（无 `minimal`），Anthropic Opus 4.6 和 Sonnet 4.6 上的 `none → low → medium → high → max → none`，以及 Anthropic Opus 4.7+、Fable 5 和 Mythos 5 上的 `none → low → medium → high → xhigh → max → none`。对于仅接受 token 预算的旧 Anthropic 模型（例如 Sonnet 4.5），努力字符串循环没有效果——改用 YAML 配置中的整数 `thinking_budget`。
- 当前级别显示在侧边栏中模型名称旁边（例如 `openai/gpt-5 • high`）。
- 这作为会话覆盖应用——它**不**保存到配置文件。下一个会话从 YAML 中定义的级别开始。
- 对于不支持推理的模型和远程运行时，Shift+Tab 是 no-op，并显示信息消息。
- `/effort` 仅接受当前模型支持的级别；请求不支持的级别会显示模型支持的列表。像 Shift+Tab 一样，它对非推理模型和远程运行时不可用。
- 在 `/effort` 和空格后按 <kbd>Tab</kbd> 以从当前模型支持的范围完成一个级别；它列出与选择器显示的相同级别（并且，像选择器一样，对非推理模型或远程运行时不提供候选）。

## 跨模型共享思考配置

定义具有默认 `thinking_budget` 的提供商，所有引用它的模型都会继承它：

```yaml
providers:
  deep-anthropic:
    provider: anthropic
    thinking_budget: adaptive/high
    max_tokens: 32768

models:
  claude-smart:
    provider: deep-anthropic
    model: claude-opus-4-6     # 继承 thinking_budget: adaptive/high

  claude-faster:
    provider: deep-anthropic
    model: claude-opus-4-6
    thinking_budget: low       # 覆盖为 adaptive/low
```

## 完整示例

请参阅 [`examples/thinking_budget.yaml`](https://github.com/docker/docker-agent/blob/main/examples/thinking_budget.yaml) 获取涵盖所有提供商的可运行配置。
