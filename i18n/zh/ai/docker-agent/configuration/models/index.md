---
title: 模型配置
description: 定义模型的完整参考，包括提供者、参数和推理设置。
---

# 模型配置

_定义模型的完整参考，包括提供者、参数和推理设置。_

## 完整架构

<!-- yaml-lint:skip -->
```yaml
models:
  model_name:
    first_available: [list] # 可选：候选模型引用，按可用凭证顺序尝试。
                            # 与其他模型设置互斥。
    provider: string # 必需，除非使用 first_available。可选：openai、anthropic、google、amazon-bedrock、
                     # dmr、mistral、xai、nebius、nvidia、minimax、baseten、daoxe、ovhcloud、groq、fireworks-ai、deepseek、cerebras、togetherai、huggingface、moonshotai、vercel、cloudflare-workers-ai、cloudflare-ai-gateway、requesty、openrouter、api-route、atlascloud、
                     # azure、ollama、github-copilot，或在顶级 `providers:` 部分下定义的命名提供者。
    model: string # 必需：模型标识符
    description: string # 可选：模型用途或优势的人类可读摘要
    temperature: float # 可选：0.0–2.0（取决于提供者；例如 Anthropic 上限为 1.0）
    max_tokens: integer # 可选：响应长度限制
    top_p: float # 可选：0.0–1.0
    frequency_penalty: float # 可选：-2.0–2.0
    presence_penalty: float # 可选：-2.0–2.0
    base_url: string # 可选：自定义 API 端点
    token_key: string # 可选：API 令牌的环境变量
    thinking_budget: string|int # 可选：推理努力程度
    task_budget: int|object # 可选：总任务令牌预算（Anthropic）
    parallel_tool_calls: boolean # 可选：允许并行工具调用。省略以使用提供者/API 默认值。
    track_usage: boolean # 可选：跟踪令牌使用情况
    routing: [list] # 可选：基于规则的模型路由
    capabilities: # 可选：覆盖附件（输入）能力
      image: boolean # 可选：模型是否接受图像附件
      pdf: boolean # 可选：模型是否接受 PDF 附件
      audio: boolean # 可选：模型是否接受音频附件
      video: boolean # 可选：模型是否接受视频附件
    output_capabilities: # 可选：覆盖生成输出能力（否则从 models.dev 检测）
      image: boolean # 可选：模型是否可以生成图像输出
    cost: # 可选：显式令牌定价（每百万令牌美元）
      input: float # 可选：每百万输入令牌价格
      output: float # 可选：每百万输出令牌价格
      cache_read: float # 可选：每百万缓存输入令牌价格
      cache_write: float # 可选：每百万缓存写入令牌价格
    provider_opts: # 可选：提供者特定选项
      key: value
    title_model: string # 可选：用于会话标题生成的模型
    compaction_model: string # 可选：用于会话压缩（摘要生成）的模型
    compaction_threshold: float # 可选：触发自动压缩的上下文窗口比例（0–1，默认：0.9）
    bypass_models_gateway: boolean # 可选：跳过此模型的模型网关（由自定义 base_url 隐含）
```

## 属性参考

| 属性 | 类型 | 必需 | 描述 |
| --------------------- | ---------- | -------- | ------------------------------------------------------------------------------------- |
| `first_available` | array | ✗ | 按顺序尝试的候选模型引用；选择第一个配置了凭证的候选。与其他模型设置互斥。 |
| `provider` | string | ✓/✗ | 常规模型定义必需；`first_available` 选择器省略。提供者：`openai`、`anthropic`、`google`、`amazon-bedrock`、`dmr`、`mistral`、`xai`、`nebius`、`nvidia`、`minimax`、`baseten`、`daoxe`、`ovhcloud`、`groq`、`fireworks-ai`、`deepseek`、`cerebras`、`togetherai`、`huggingface`、`moonshotai`、`vercel`、`cloudflare-workers-ai`、`cloudflare-ai-gateway`、`requesty`、`openrouter`、`api-route`、`atlascloud`、`azure`、`ollama`、`github-copilot`、`chatgpt`、`opencode`、`opencode-go`，或任何[命名提供者](/ai/docker-agent/providers/custom/)。 |
| `model` | string | ✓/✗ | 常规模型定义必需；`first_available` 选择器省略。模型名称（例如 `gpt-4o`、`claude-sonnet-4-5`、`gemini-3.5-flash`） |
| `description` | string | ✗ | 信息性的、人类可读的模型用途或优势摘要（例如"快速且便宜，适合摘要"）。不会发送给模型。可以与 `first_available` 结合使用（选择器的描述在解析时保留）。 |
| `temperature` | float | ✗ | 采样随机性。范围取决于提供者 — 通常为 `0.0–2.0`（Anthropic 上限为 `1.0`）。`0.0` 是确定性的。 |
| `max_tokens` | int | ✗ | 最大响应长度（令牌数） |
| `top_p` | float | ✗ | 核采样阈值（`0.0–1.0`） |
| `frequency_penalty` | float | ✗ | 惩罚重复令牌（`-2.0–2.0`） |
| `presence_penalty` | float | ✗ | 鼓励主题多样性（`-2.0–2.0`） |
| `base_url` | string | ✗ | 自定义 API 端点 URL（用于自托管或代理端点） |
| `token_key` | string | ✗ | 包含 API 令牌的环境变量名称（覆盖提供者默认值） |
| `thinking_budget` | string/int | ✗ | 推理努力控制。参见[思考预算](#思考预算)。 |
| `task_budget` | int/object | ✗ | 代理任务的总令牌预算（仅 Anthropic）。参见[任务预算](#任务预算)。 |
| `parallel_tool_calls` | boolean | ✗ | 允许模型一次调用多个工具。省略时，Docker Agent 不设置该设置，让所选提供者或 API 应用自己的默认值。 |
| `track_usage` | boolean | ✗ | 跟踪并报告此模型的令牌使用情况 |
| `routing` | array | ✗ | 基于规则的路由到不同模型。参见[模型路由](/ai/docker-agent/configuration/routing/)。 |
| `capabilities` | object | ✗ | 覆盖此模型的附件（输入）能力。参见[附件能力覆盖](#附件能力覆盖)。 |
| `output_capabilities` | object | ✗ | 覆盖此模型的生成输出能力，例如图像生成。省略的标志从 models.dev 检测；显式值优先。不能与 `first_available` 结合使用。参见[输出能力](#输出能力)。 |
| `cost` | object | ✗ | 显式令牌定价（每百万令牌美元），覆盖内置目录。参见[自定义令牌定价](#自定义令牌定价)。 |
| `provider_opts` | object | ✗ | 提供者特定选项（参见提供者页面） |
| `title_model` | string | ✗ | 用于会话标题生成的模型。可以是 `models:` 部分的命名模型或内联 `provider/model` 字符串。省略时，代理的主要模型生成标题。不能与 `first_available` 结合使用。 |
| `compaction_model` | string | ✗ | 用于会话压缩（摘要生成）的模型。可以是命名模型或内联 `provider/model` 字符串。代理级别的 `compaction_model` 优先于此值，此值又优先于提供者级别的默认值。当都未设置时，主要模型进行压缩。不能与 `first_available` 结合使用。参见[上下文和压缩指南](/ai/docker-agent/guides/compaction/)。 |
| `compaction_threshold` | float | ✗ | 对运行此模型的代理触发主动自动压缩的上下文窗口比例。必须大于 `0` 且最多为 `1`。优先于代理级别的 `compaction_threshold`。不能与 `first_available` 结合使用。默认：`0.9`。参见[上下文和压缩指南](/ai/docker-agent/guides/compaction/)。 |
| `bypass_models_gateway` | boolean | ✗ | 当为 `true` 时，即使配置了模型网关（`--models-gateway` / `DOCKER_AGENT_MODELS_GATEWAY`），此模型也直接连接到其提供者。由自定义 `base_url` 隐含。参见[网关绕过](#网关绕过)。 |

内置提供者 ID 使用 models.dev 名称：`fireworks-ai`、`togetherai`、`moonshotai` 和 `opencode`。使用 `fireworks`、`together`、`moonshot` 或 `opencode-zen` 的现有配置继续工作而无警告。使用规范 ID 的新配置需要支持它们的版本。显式命名的自定义提供者仍然优先。

## 附件能力覆盖

对于自定义 OpenAI 兼容提供者、本地模型（Ollama、DMR）以及内置目录未描述的任何模型，Docker Agent 无法自动检测端点是否接受图像、PDF、音频或视频附件。当模型不在目录中时，Docker Agent 会记录诊断信息并回退到纯文本，静默丢弃附件。对于 `chatgpt` 提供者，缺失的条目首先回退到匹配的 `openai` 条目（**仅限图像输入**）；PDF、音频和视频不会被推断。

声明 `capabilities` 以使模型的附件支持具有权威性并完全跳过目录查找：

```yaml
models:
  llava-local:
    provider: ollama
    model: llava
    capabilities:
      image: true   # 接受图像附件
      pdf: false    # 不接受 PDF

  proxy-vision:
    provider: vision-proxy
    model: gpt-4o
    capabilities:
      image: true
      pdf: true

  proxy-multimodal:
    provider: vision-proxy
    model: gemini-2.5-pro
    capabilities:
      image: true
      pdf: true
      audio: true
      video: true
```

| 字段 | 类型 | 描述 |
| ---------------------- | ------- | -------------------------------------------------- |
| `capabilities.image` | boolean | 模型是否接受图像附件 |
| `capabilities.pdf` | boolean | 模型是否接受 PDF 附件 |
| `capabilities.audio` | boolean | 模型是否接受音频附件 |
| `capabilities.video` | boolean | 模型是否接受视频附件 |

这些标志必须与端点实际接受的内容匹配。声明端点不支持的模态会导致提供者端的 API 错误。当省略 `capabilities` 时，输入支持来自目录、上述范围内的 ChatGPT 图像回退或保守的纯文本回退。

### 不支持的媒体在调用前被剥离

在每次模型调用之前，Docker Agent 会移除活动模型的解析能力未涵盖的图像、音频和视频消息部分，而不是让提供者拒绝整个请求。相邻的文本（和 PDF）部分按原始顺序保留，每个被剥离的部分都会在调试日志（`--debug`）中报告其媒体类型和原因。

剥离决定使用与附件路由相同的能力解析：显式 `capabilities` 声明是权威的，因此声明为 `audio: true` 的模型即使目录另有说明也会保留其音频部分。目录中不存在的模型（没有覆盖）解析为保守的纯文本默认值，其媒体部分会被剥离。

有关完整示例，请参见 [`examples/capability-overrides.yaml`](https://github.com/docker/docker-agent/blob/main/examples/capability-overrides.yaml)，以及演示有无覆盖的剥离行为的固定装置，请参见 [`examples/strip-unsupported-media.yaml`](https://github.com/docker/docker-agent/blob/main/examples/strip-unsupported-media.yaml)。

### 输出能力

`output_capabilities` 覆盖模型可以生成的内容，而 `capabilities` 覆盖它接受作为输入的内容。解析遵循一个优先级链：显式 `false`、显式 `true`，然后是 `Modalities.Output` 包含 `image` 的精确 models.dev 记录。因此，省略的图像标志（包括 `output_capabilities: {}`）使用目录元数据；未知模型或不可用的目录使图像输出保持禁用。Docker Agent 从不从模型名称推断此能力。

```yaml
models:
  gemini-image:
    provider: google
    model: gemini-2.5-flash-image
    output_capabilities:
      image: true # 此模型被声明为能够生成图像输出
```

| 字段 | 类型 | 描述 |
| --------------------------- | ------- | -------------------------------------------------------------|
| `output_capabilities.image` | boolean | 模型是否被声明为能够生成图像输出 |

省略 `output_capabilities`、使用空块或省略 `image` 在可用时使用该精确模型的 models.dev 元数据。显式设置 `image` 覆盖目录；显式 `false` 具有最高优先级，即使目录列出图像输出也会禁用图像响应模态。启用图像输出只是让模型选择加入基于该能力的行为（例如，提供者特定的图像输出请求合约）；它不保证提供者会返回图像。

哪些请求要求图像输出，以及启用时哪些请求形状被拒绝，是提供者特定的 — 参见 [Google Gemini: 生成的图像](/ai/docker-agent/providers/google/#generated-images)。返回的图像落在哪里以及如何渲染在[生成的媒体文件](/ai/docker-agent/features/sessions/#generated-media-files)和 TUI 的[生成的媒体](/ai/docker-agent/features/tui/#generated-media)中涵盖。

> [!WARNING]
> **约束**
>
> `output_capabilities` 不能与 `first_available` 模型选择结合使用 — 该组合在验证时被拒绝。请在具体的候选模型上声明它。

有关完整示例，请参见 [`examples/gemini_image_output.yaml`](https://github.com/docker/docker-agent/blob/main/examples/gemini_image_output.yaml)。

## 自定义令牌定价

Docker Agent 从 [models.dev](https://models.dev/) 目录为每个模型调用定价，包括长上下文层级。当总提示（新鲜、缓存和缓存写入的输入）超过层级的阈值时，其费率适用于整个调用。阈值是模型特定的：例如，GPT-5.4 使用 272k 令牌，Gemini 2.5 Pro 使用 200k。目录不知道的模型 — 自定义 OpenAI 兼容提供者、本地模型、私有部署 — 是"未定价的"：每次调用都记录为 $0，尽管消耗了令牌，只有日志警告。

声明 `cost` 以显式定价模型，以**每百万令牌美元**计。设置后，它优先于目录并使未编目的模型定价：

```yaml
models:
  internal-gpt:
    provider: internal-llm
    model: gpt-4o
    cost:
      input: 1.25 # 每百万输入令牌美元
      output: 5.00 # 每百万输出令牌美元
      cache_read: 0.125 # 每百万缓存输入令牌美元
      cache_write: 1.5625 # 每百万缓存写入令牌美元

  # 也适用于编目的模型，例如协商的企业折扣：
  discounted-sonnet:
    provider: anthropic
    model: claude-sonnet-4-5
    cost:
      input: 2.4
      output: 12.0
```

| 字段 | 类型 | 描述 |
| ------------------ | ----- | --------------------------------------- |
| `cost.input` | float | 每百万输入令牌的美元价格 |
| `cost.output` | float | 每百万输出令牌的美元价格 |
| `cost.cache_read` | float | 每百万缓存输入令牌的美元价格 |
| `cost.cache_write` | float | 每百万缓存写入令牌的美元价格 |

声明的价格馈送每轮成本计算、会话成本跟踪、`/model` 选择器和 [`after_llm_call` 钩子](/ai/docker-agent/configuration/hooks/)的 `cost` 字段。价格不能为负；省略的字段默认为 `0`。全零表意味着"已定价，免费" — 与完全省略 `cost`（未定价）不同。不能与 `first_available` 结合使用（在候选模型上设置它）。

有关完整示例，请参见 [`examples/custom-pricing.yaml`](https://github.com/docker/docker-agent/blob/main/examples/custom-pricing.yaml)。

## 委托会话标题生成

`title_model` 字段允许重量级主要模型将廉价的标题生成调用交给更小、更快的模型：

```yaml
model: anthropic/claude-opus-4-7
title_model: anthropic/claude-haiku-4-5
```

值可以是 `models` 节中的命名条目或内联 `provider/model` 字符串。省略时，代理的主要模型生成标题。

> [!WARNING]
> **约束**
>
> `title_model` 不能与 `first_available` 模型选择结合使用 — 该组合在验证时被拒绝。

## 委托会话压缩

> [!TIP]
> **完整指南**
>
> 有关自动与按需压缩、修剪工具结果和读取上下文量表的面向任务的演练，请参见[管理上下文和压缩](/ai/docker-agent/guides/compaction/)。本节涵盖 `compaction_model` 和 `compaction_threshold` 字段本身。

`compaction_model` 字段允许重量级主要模型将昂贵的压缩（摘要生成）调用交给更小、更快的模型：

```yaml
models:
  primary:
    provider: anthropic
    model: claude-sonnet-4-5
    compaction_model: fast
  fast:
    provider: anthropic
    model: claude-haiku-4-5
```

值可以是 `models` 节中的命名条目或内联 `provider/model` 字符串。解析优先级：代理级别的 `compaction_model` 优先，然后是模型级别的值，然后是 `providers` 部分中设置的提供者级别默认值；当都未设置时，主要模型进行压缩。对于列出多个模型的代理（`model: a,b`），第一个设置值的列出模型（或其提供者设置默认值的）在该级别获胜。

```yaml
providers:
  my_anthropic:
    provider: anthropic
    # 使用此提供者的每个代理模型的默认值。
    compaction_model: anthropic/claude-haiku-4-5
```

如果压缩模型的**上下文窗口比主要模型小**，Docker Agent 会针对较小的窗口触发压缩，以便摘要调用始终可以摄取完整的对话。将主要模型与窗口至少与主要模型一样大的压缩模型配对，以保持主动触发器与主要模型的窗口对齐。

默认情况下，当估计的令牌使用量超过上下文窗口的 **90%** 时，主动触发器触发。`compaction_threshold` 字段调整该比例（大于 `0`，最多 `1`）：较低的值更早压缩并保持请求更小，较高的值更晚压缩并保留更多逐字历史。它可以在模型上设置（如上所述，优先）或在代理上设置，自动压缩可以通过 `session_compaction: false` 完全按代理禁用 — 参见[代理配置](/ai/docker-agent/configuration/agents/#properties-reference)。

```yaml
models:
  primary:
    provider: anthropic
    model: claude-sonnet-4-5
    compaction_model: fast
    # 在窗口的 80% 而不是默认的 90% 时压缩。
    compaction_threshold: 0.8
```

> [!WARNING]
> **约束**
>
> `compaction_model` 不能与 `first_available` 模型选择结合使用 — 该组合在验证时被拒绝。

有关完整示例，请参见 [`examples/compaction_model.yaml`](https://github.com/docker/docker-agent/blob/main/examples/compaction_model.yaml) 和 [`examples/compaction_threshold.yaml`](https://github.com/docker/docker-agent/blob/main/examples/compaction_threshold.yaml)。

## 网关绕过

当配置了模型网关（`--models-gateway` / `DOCKER_AGENT_MODELS_GATEWAY`）时，没有自定义 `base_url` 的模型默认通过它路由。在特定模型上设置 `bypass_models_gateway: true` 使其直接连接到其提供者：

```yaml
models:
  gateway-model:
    provider: openai
    model: gpt-5

  direct-model:
    provider: anthropic
    model: claude-sonnet-4-5
    bypass_models_gateway: true  # 直接使用 ANTHROPIC_API_KEY
```

绕过的模型使用提供者自己的凭证（`OPENAI_API_KEY`、`ANTHROPIC_API_KEY`、`token_key` 等）进行身份验证，而不是网关的短期令牌。代理的其余模型继续通过网关路由。

绕过通过路由器模型透明传播：绕过标志的路由模型自动将标志传递给其所有路由目标。

> [!WARNING]
> **安全说明**
>
> 在不受信任的配置上，恶意 `base_url` 与 `bypass_models_gateway: true` 结合可能将提供者凭证路由到攻击者控制的端点。仅在您控制的配置上启用此功能。

> [!WARNING]
> **约束**
>
> `bypass_models_gateway: true` 不能与 `first_available` 结合使用 — 该组合在验证时被拒绝。

有关完整示例，请参见 [`examples/bypass_models_gateway.yaml`](https://github.com/docker/docker-agent/blob/main/examples/bypass_models_gateway.yaml)。

## 首选可用模型

当同一代理应该使用当前环境中可用的任何提供者凭证时，使用 `first_available`。Docker Agent 在加载时按顺序检查候选，并用第一个配置了所需环境变量的候选替换选择器。

```yaml
models:
  smart:
    first_available:
      - anthropic/claude-sonnet-4-6
      - openai/gpt-5
      - google/gemini-3.5-flash
      - dmr/ai/qwen3 # 本地回退；不需要 API 密钥

agents:
  root:
    model: smart
    instruction: 你是一个有帮助的助手。
```

候选可以是内联 `provider/model` 引用或来自同一 `models:` 部分的名称。像 `dmr` 和 `ollama` 这样的本地提供者不需要凭证，因此它们作为最终回退很有用。

如果没有任何候选配置了凭证，Docker Agent 会报告按候选分组的缺失环境变量。您只需要配置一组凭证，而不是列表中的每个提供者。

`first_available` 模型只是一个选择器。除了信息性的 `description` 外，它不能与 `provider`、`model`、`routing`、`token_key`、预算、采样选项或其他模型设置结合使用。将这些设置放在命名的候选模型上：

```yaml
models:
  claude:
    provider: anthropic
    model: claude-sonnet-4-6
    max_tokens: 64000

  gpt:
    provider: openai
    model: gpt-5
    thinking_budget: low

  smart:
    first_available:
      - claude
      - gpt
      - dmr/ai/qwen3
```

有关完整示例，请参见 [`examples/first_available.yaml`](https://github.com/docker/docker-agent/blob/main/examples/first_available.yaml)。

## 思考预算

使用 `thinking_budget`（字符串或整数）控制模型在响应前进行多少推理。接受的值和默认值取决于提供者和模型。有关比较和如何选择努力级别，请参见[思考/推理指南](/ai/docker-agent/guides/thinking/#quick-reference)。

```yaml
models:
  claude:
    provider: anthropic
    model: claude-sonnet-4-5
    max_tokens: 32768
    thinking_budget: 16384
```

### OpenAI

使用字符串努力级别。有关支持的级别和模型限制，请参见 [OpenAI 思考预算](/ai/docker-agent/providers/openai/#thinking-budget)。

### Anthropic

使用整数令牌预算或自适应努力设置，具体取决于模型。有关接受的值、`max_tokens` 约束和模型限制，请参见 [Anthropic 思考预算](/ai/docker-agent/providers/anthropic/#thinking-budget)。

### Google Gemini 2.5

使用整数令牌预算。有关默认值、限制和动态思考，请参见 [Gemini 思考预算](/ai/docker-agent/providers/google/#thinking-budget)。

### Google Gemini 3

使用字符串努力级别。有关支持的值和示例，请参见 [Gemini 思考预算](/ai/docker-agent/providers/google/#thinking-budget)。

### 禁用思考

```yaml
thinking_budget: none # 或 0
```

`none` 和 `0` 都会清除 Docker Agent 的本地思考配置（省略 `thinking_budget` 效果相同）。这是否作为真正的"关闭"开关到达 API 取决于模型 — 参见指南中的[禁用思考](/ai/docker-agent/guides/thinking/#disabling-thinking)。

## 任务预算

**仅限 Anthropic。**

`task_budget` 限制模型在多步代理任务中可能花费的**总**令牌数 — 思考、工具调用和最终输出的总和。Docker Agent 从不按模型名称门控它；哪些 Claude 模型遵守或拒绝该字段，以及如何将其转发到 API，在 [Anthropic 提供者页面](/ai/docker-agent/providers/anthropic/#task-budget)上涵盖。

### 整数简写

```yaml
models:
  opus:
    provider: anthropic
    model: claude-opus-4-7
    task_budget: 128000 # 整个任务的总令牌
    thinking_budget: adaptive # 配合良好
```

### 对象形式

等效，并向前兼容未来的预算类型：

```yaml
models:
  opus:
    provider: anthropic
    model: claude-opus-4-7
    task_budget:
      type: tokens # 目前只支持 "tokens"
      total: 128000
```

设置 `task_budget: 0`（或省略该字段）禁用该功能 — 模型回退到提供者的默认行为。

像其他可继承的模型设置一样，`task_budget` 也可以在[提供者定义](/ai/docker-agent/providers/custom/)上声明，并被引用该提供者的每个模型继承。

有关完整示例，请参见 [`examples/task_budget.yaml`](https://github.com/docker/docker-agent/blob/main/examples/task_budget.yaml)。

## 交错思考

`provider_opts.interleaved_thinking` 控制 Claude 模型工具调用之间的推理。有关自动启用、退出语法和 beta 头处理，请参见 [Anthropic](/ai/docker-agent/providers/anthropic/#interleaved-thinking) 或 [Bedrock](/ai/docker-agent/providers/bedrock/#interleaved-thinking-claude-on-bedrock)。

## 思考显示（Anthropic）

`provider_opts.thinking_display` 控制响应中返回的思考内容。有关接受的值、默认值、覆盖示例和启动验证，请参见 [Anthropic: 思考显示](/ai/docker-agent/providers/anthropic/#thinking-display)。

## 额外请求体

对于 OpenAI 兼容提供者和 Docker Model Runner，`provider_opts.extra_body` 向 **Chat Completions** 请求体添加任意顶级字段。用于 Docker Agent 未直接公开的后端特定选项：

```yaml
models:
  local:
    provider: openai
    model: mlx-community/Qwen3.6-35B-A3B-8bit
    base_url: http://localhost:8080/v1
    provider_opts:
      extra_body:
        chat_template_kwargs:
          enable_thinking: false
```

选择您的服务器支持的开关。其他后端可能接受 `extra_body: {reasoning_effort: none}` 或 `extra_body: {thinking: {type: disabled}}`。Docker Agent 不翻译这些选项或从 `thinking_budget: none` 推断它们。

`extra_body` 必须是对象；其他值会导致请求错误。其内容在顶级合并，没有 `extra_body` 包装器。嵌套对象被替换，而不是深度合并。显式值覆盖生成的字段，包括采样参数、令牌限制和内部无思考设置。当标题生成、压缩和 OpenAI 客户端重排序使用配置的模型的 Chat Completions 端点时，这些覆盖也适用。流式调用始终强制 `stream: true`，无论 `extra_body` 如何。只设置您的服务器接受的字段，避免覆盖请求结构如 `messages`。

此选项不适用于 Responses API、嵌入或 DMR 的模型范围 `_configure` 端点。其他 `provider_opts` 键保持客户端端，除非明确支持。

有关完整的本地服务器配置，请参见 [`examples/extra_body.yaml`](https://github.com/docker/docker-agent/blob/main/examples/extra_body.yaml)。

## 自定义 HTTP 头

对于 OpenAI 兼容提供者（`openai`、`github-copilot`、`mistral`、`xai`、`nebius`、`nvidia`、`minimax`、`baseten`、`daoxe`、`ovhcloud`、`groq`、`fireworks-ai`、`deepseek`、`cerebras`、`togetherai`、`huggingface`、`moonshotai`、`vercel`、`cloudflare-workers-ai`、`cloudflare-ai-gateway`、`requesty`、`openrouter`、`atlascloud`、`ollama` 以及使用 OpenAI API 的任何自定义提供者），`provider_opts.http_headers` 向每个传出请求添加任意 HTTP 头：

```yaml
models:
  my_model:
    provider: openai
    model: gpt-4o
    provider_opts:
      http_headers:
        X-Request-Source: docker-agent
        X-Tenant-Id: my-team
```

头名称不区分大小写匹配。`github-copilot` 提供者自动设置 `Copilot-Integration-Id: copilot-developer-cli` — 有关详细信息，请参见 [GitHub Copilot 提供者页面](/ai/docker-agent/providers/github-copilot/)。

## 按提供者示例

```yaml
models:
  # OpenAI
  gpt:
    provider: openai
    model: gpt-5

  # Anthropic
  claude:
    provider: anthropic
    model: claude-sonnet-4-5
    max_tokens: 64000

  # Google Gemini
  gemini:
    provider: google
    model: gemini-3.5-flash
    temperature: 0.5

  # AWS Bedrock
  bedrock:
    provider: amazon-bedrock
    model: global.anthropic.claude-sonnet-4-5-20250929-v1:0
    provider_opts:
      region: us-east-1

  # OpenRouter
  openrouter:
    provider: openrouter
    model: meta-llama/llama-3.3-70b-instruct

  # Docker Model Runner（本地）
  local:
    provider: dmr
    model: ai/qwen3
    max_tokens: 8192
```

有关详细的提供者设置，请参见[模型提供者](/ai/docker-agent/providers/overview/)部分。

## 自定义端点

使用 `base_url` 指向自定义或自托管端点：

```yaml
models:
  # Azure OpenAI
  azure_gpt:
    provider: openai
    model: gpt-4o
    base_url: https://my-resource.openai.azure.com/openai/deployments/gpt-4o
    token_key: AZURE_OPENAI_API_KEY

  # 自托管 vLLM
  local_llama:
    provider: openai # vLLM 是 OpenAI 兼容的
    model: meta-llama/Llama-3.2-3B-Instruct
    base_url: http://localhost:8000/v1

  # 代理或网关
  proxied:
    provider: openai
    model: gpt-4o
    base_url: https://proxy.internal.company.com/openai/v1
    token_key: INTERNAL_API_KEY
```

`model` 和 `base_url` 字段接受 `${env.VAR}`（或 `${VAR}`）引用，在加载模型时从环境替换。这在模型 ID 或端点由环境提供时将其保留在配置之外，例如 Docker Compose / DMR 设置：

```yaml
models:
  nemotron3:
    provider: dmr
    model: "${env.NEMOTRON3_MODEL}"
    base_url: "${env.DMR_BASE_URL}"
```

有关完整的字段集和支持的语法，请参见[配置字段中的变量展开](/ai/docker-agent/configuration/overview/#variable-expansion-in-config-fields)。

有关自定义端点的更多示例，请参见[本地模型](/ai/docker-agent/providers/local/)。

## 从提供者定义继承

模型可以引用命名提供者以继承共享默认值。模型级别设置优先。有关完整示例和 `compaction_model` 的特殊优先级规则，请参见[默认继承](/ai/docker-agent/providers/custom/#default-inheritance)，有关可继承字段，请参见[提供者属性](/ai/docker-agent/providers/custom/#provider-properties)。
