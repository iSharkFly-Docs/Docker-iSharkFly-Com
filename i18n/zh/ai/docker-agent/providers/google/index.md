---
title: Google Gemini
description: 在 Docker Agent 中使用 Gemini 2.5 Flash、Gemini 3.1 Pro 和其他 Google 模型。
---

# Google Gemini

_在 Docker Agent 中使用 Gemini 2.5 Flash、Gemini 3.1 Pro 和其他 Google 模型。_

## 设置

Docker Agent 从以下环境变量中读取找到的第一个凭据（参见 `pkg/model/provider/gemini/client.go`）：

| 变量                        | 用途                                                                             |
| --------------------------- | ----------------------------------------------------------------------------------- |
| `GOOGLE_API_KEY`            | 主要 Gemini API 密钥。                                                             |
| `GEMINI_API_KEY`            | Gemini API 密钥的替代名称（官方 Google SDK 也使用）。     |
| `GOOGLE_GENAI_USE_VERTEXAI` | 布尔标志（`true` 或 `1` 启用 Vertex AI）；未设置、为空、`false`、`0` 或无效值不启用它。|
| `GOOGLE_CLOUD_PROJECT`      | 启用 `GOOGLE_GENAI_USE_VERTEXAI` 时使用的 GCP 项目，或用于 Vertex AI Model Garden。|
| `GOOGLE_CLOUD_LOCATION`     | Vertex AI 的 GCP 区域（默认为 SDK 默认值）。                             |

显式的 `provider_opts.project` 或 `provider_opts.location` 无论标志如何都选择 Vertex AI。

在 Gemini Developer API 上，设置了 `token_key` 的模型或[自定义提供商](/ai/docker-agent/providers/custom/)从该变量而不是 `GOOGLE_API_KEY` / `GEMINI_API_KEY` 读取其密钥。Vertex AI 后端使用应用程序默认凭据并忽略 `token_key`。

```bash
# Gemini Developer API
export GOOGLE_API_KEY="AI..."   # 或 GEMINI_API_KEY

# Vertex AI（无 API 密钥；使用应用程序默认凭据）
gcloud auth application-default login
export GOOGLE_GENAI_USE_VERTEXAI=1
export GOOGLE_CLOUD_PROJECT="my-gcp-project"
export GOOGLE_CLOUD_LOCATION="us-central1"
```

## 配置

### 内联

```yaml
agents:
  root:
    model: google/gemini-3.8-flash
```

### 命名模型

```yaml
models:
  gemini:
    provider: google
    model: gemini-3.8-flash
    temperature: 0.5
```

## 可用模型

| 模型                      | 最适合                        |
| -------------------------- | ------------------------------- |
| `gemini-3.1-pro-preview`  | 最强大的 Gemini 模型       |
| `gemini-3.8-flash`        | 快速、高效、良好平衡   |
| `gemini-2.5-flash`        | 快速推理，经济高效  |
| `gemini-2.5-pro`          | 强推理，大上下文 |

## 生成的图像

一些 Gemini 模型（如 `gemini-2.5-flash-image`）旨在直接在其回复中生成图像，而不仅仅是描述。当模型的图像输出能力解析为启用时 — 请参阅[输出能力](/ai/docker-agent/configuration/models/#output-capabilities)了解 `output_capabilities.image` / models.dev 优先规则 — Docker Agent 在支持的 Google 表面上请求该图像输出：模型网关、直接 Gemini API 和 Vertex AI。每个符合条件的普通聊天请求请求文本*和*图像输出。Vertex AI 具有确定性守卫/谓词覆盖；实时图像生成验证被延迟。

```yaml
models:
  gemini-image:
    provider: google
    model: gemini-2.5-flash-image
```

对于 models.dev 列出具有图像输出的模型，可以省略 `output_capabilities.image`；对于自定义模型或覆盖不正确的目录数据，请显式设置它。能力从不从模型名称猜测。

会话标题和压缩请求省略图像响应模态，即使对于具有图像输出能力的模型也绕过守卫。它们不会显式强制仅文本输出。带有自定义函数工具或结构化输出的普通图像输出请求在发送任何请求之前在本地被拒绝。Google 搜索、地图和代码执行内置功能仍然可用。当自定义工具冲突时，Docker Agent 使用 models.dev 的 `tool_call` 能力来澄清模型根本无法调用工具还是仅在图像输出请求之外支持工具。未知的目录数据保持保守的通用消息。

需要知道的一些提供商端行为：

- **提供商决定图像格式**（通常是 PNG）。要求 `.gif` 或 `.svg` 文件名不会转码任何内容 — 保存的文件扩展名被更正以匹配实际返回的数据。
- **不保证图像。** 即使正确配置的图像模型也可以只用文本回答而不生成图像；这是提供商行为，所以重新措辞或重复提示。在纯文本停止时，Docker Agent 可能会向该回合添加非致命的基于短语的警告 — 有关确切检查及其限制，请参阅[生成的媒体](/ai/docker-agent/features/tui/#generated-media)。

Docker Agent 尝试将每个返回的图像保存到会话工作空间，在会话数据库中保留可移植副本，并在 TUI 中显示它。有关持久性和可移植性，请参阅[生成的媒体文件](/ai/docker-agent/features/sessions/#generated-media-files)，有关文件命名、冲突处理和渲染，请参阅[生成的媒体](/ai/docker-agent/features/tui/#generated-media)。

## 思考预算

Gemini 支持两种方法，取决于模型版本：

> [!WARNING]
> **不同的思考格式**
>
> Gemini 2.5 使用**基于令牌**的预算（整数）。Gemini 3 使用**基于级别**的预算（如 `low`、`high` 的字符串）。确保为您的模型版本使用正确的格式。

### Gemini 2.5（基于令牌）

```yaml
models:
  gemini-no-thinking:
    provider: google
    model: gemini-2.5-flash
    thinking_budget: 0 # 禁用思考

  gemini-dynamic:
    provider: google
    model: gemini-2.5-flash
    thinking_budget: -1 # 动态（模型决定）— 默认

  gemini-fixed:
    provider: google
    model: gemini-2.5-flash
    thinking_budget: 8192 # 固定令牌预算
```

### Gemini 3（基于级别）

```yaml
models:
  gemini-pro:
    provider: google
    model: gemini-3.1-pro-preview
    thinking_budget: high # Pro 默认：low | high

  gemini-flash:
    provider: google
    model: gemini-3.8-flash
    thinking_budget: medium # Flash 默认：minimal | low | medium | high
```

## 内置工具（接地）

Gemini 模型支持内置工具，让模型可以访问 Google 搜索、Google 地图和公共 URL，或在生成期间直接执行代码。通过 `provider_opts` 启用它们：

```yaml
models:
  gemini-grounded:
    provider: google
    model: gemini-2.5-flash
    provider_opts:
      google_search: true
      google_maps: true
      code_execution: true
```

| 选项             | 描述                                          |
| ---------------- | ---------------------------------------------------- |
| `google_search`  | 启用 Google 搜索接地以获取最新信息  |
| `google_maps`    | 启用 Google 地图接地以处理位置查询   |
| `code_execution` | 启用服务器端代码执行以进行计算  |
| `url_context`    | 让 Gemini 读取提示中提供的公共 URL   |

### URL 上下文

启用 `url_context` 以让 Gemini 读取提示中提供的链接，而无需单独的获取工具：

```yaml
models:
  reader:
    provider: google
    model: gemini-3.8-flash
    provider_opts:
      url_context: true
      google_search: true # 可选：发现来源以及读取链接
```

然后例如询问 `总结 https://docs.docker.com/ai/docker-agent/`。Google 在其服务器上获取内容；它无法读取本地文件、私有网络 URL 或需要浏览器身份验证的页面。该选项是选择加入的，接受 YAML 布尔值，而不是字符串 `"true"`。

Docker Agent 在 Gemini Developer API、模型网关和原生 Gemini Vertex AI 路径上转发此工具。模型、后端、区域和工具组合支持仍然取决于 Google 和网关。在支持的模型上，它可以与 Google 搜索组合。混合内置和自定义函数工具目前使用 Go SDK 仅在 Gemini Developer API 路径（包括转发到该 API 的网关）上接受的标志，而不是 Vertex AI。这不是通用浏览器或用于经过身份验证的请求的本地获取工具的替代品。

请参阅 Google 的 [URL 上下文指南](https://ai.google.dev/gemini-api/docs/url-context)了解支持的内容类型、限制和模型，以及 [`examples/gemini_url_context.yaml`](https://github.com/docker/docker-agent/blob/main/examples/gemini_url_context.yaml) 获取完整代理。

## 嵌入

Gemini 嵌入模型可以支持 [RAG](/ai/docker-agent/tools/rag/) `chunked-embeddings` 和 `semantic-embeddings` 策略。文本通过 Gemini API（`batchEmbedContents`）或 Vertex AI 本地嵌入，向量按输入顺序返回。在 Vertex AI 上，Gemini Embedding 2 模型每个请求接受一个输入，因此批次在那里一次发送一个文本。

```yaml
models:
  gemini-embed:
    provider: google
    model: gemini-embedding-2
    provider_opts:
      output_dimensionality: 768   # 可选；默认为模型的原生大小

rag:
  docs:
    docs: [./docs]
    strategies:
      - type: chunked-embeddings
        embedding_model: gemini-embed
        database: ./docs.db
        vector_dimensions: 768       # 必须匹配 output_dimensionality（或原生大小）
```

| 选项                  | 描述                                                                                                           |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `output_dimensionality` | 正整数。在支持它的模型上将向量截断为此大小（Matryoshka）。省略以使用原生大小。|

`gemini-embedding-001` 以相同方式工作。来自不同模型（或不同 `output_dimensionality` 值）的向量位于不同的向量空间中，因此在更改任一值后重建索引。

只嵌入文本，不发送 `task_type`：查询和文档共享一个向量空间，没有自动任务前缀，同一配置适用于拒绝 `task_type` 的 Gemini Embedding 2。Gemini Developer API 不报告嵌入的令牌使用量，因此 RAG 成本统计保持为零；存在时，Vertex AI 每输入令牌统计汇总到输入令牌计数中。

## 服务层

设置 `provider_opts.service_tier` 以选择 Gemini API [Flex](https://ai.google.dev/gemini-api/docs/flex-inference) 或 [Priority](https://ai.google.dev/gemini-api/docs/priority-inference) 推理层：

```yaml
models:
  gemini-flex:
    provider: google
    model: gemini-2.5-flash
    provider_opts:
      service_tier: flex
```

| 层       | 描述                                                                 |
| ---------- | --------------------------------------------------------------------------- |
| `flex`     | 折扣、排队处理；请求可能在模型回答之前等待。|
| `standard` | 默认层；与省略该选项相同。                              |
| `priority` | 更快、更一致处理的高级定价。                     |

该值作为每个 `generateContent` 请求的顶级 `serviceTier` 原样转发到 Gemini Developer API、Vertex AI 和 Docker 模型网关；端点必须支持它。它适用于使用配置模型的所有请求，包括重排序、标题生成和压缩。其他值传递给 API 进行验证。省略或为空时，不发送 `serviceTier`，保持 API 的默认行为不变。非字符串值被忽略。[Vertex AI Model Garden](#vertex-ai-model-garden) 模型不使用此选项。

Flex 请求可以在第一个字节到达之前在 Google 的队列中等待最多 15 分钟。Docker Agent 通常将保持静默 5 分钟的流视为停滞；对于 `service_tier: flex` 的 `google` 模型，它等待 15 分钟。其他层和提供商保持 5 分钟限制。速率限制（`429`）和过载（`503`）响应像任何其他 Gemini 请求一样重试；Docker Agent 从不代您将请求升级到不同的层。

> [!WARNING]
> Docker Agent 的成本估算不针对 `service_tier` 调整。它们使用目录的标准定价，这会高估 `flex` 并低估 `priority` 费用。将模型的 [`cost` 覆盖](/ai/docker-agent/configuration/models/#custom-token-pricing) 设置为您层的适用输入、输出和缓存令牌费率。

请参阅 [`examples/gemini_service_tier.yaml`](https://github.com/docker/docker-agent/blob/main/examples/gemini_service_tier.yaml) 获取完整示例。

## Vertex AI Model Garden

您可以通过 `google` 提供商使用托管在 Google Cloud [Vertex AI Model Garden](https://cloud.google.com/vertex-ai/generative-ai/docs/partner-models/use-partner-models) 上的非 Gemini 模型（如 Claude、Llama）。当在 `provider_opts` 中指定 `publisher` 时，请求通过适当的 Vertex AI 端点路由，而不是 Gemini SDK：

- **Anthropic Claude**（`publisher: anthropic`）使用 Anthropic 原生 `:rawPredict` / `:streamRawPredict` 端点。Vertex AI 上的 Claude 模型不支持 OpenAI `/chat/completions` 路径。
- **其他发布者**（如 `meta`、`mistral`）使用 Vertex AI 的 OpenAI 兼容 `/chat/completions` 端点。

对于 Claude，SDK 将模型放在 URL 中，`anthropic_version` 放在请求体中。ADC OAuth 对请求进行身份验证；`token_key` 不替换 ADC，客户端清除任何继承的 Anthropic `X-Api-Key` 头。

`native_compaction` 和 `cache_diagnostics` 被当前 Vertex 客户端拒绝。Anthropic 记录了按需压缩的 Google Cloud beta 支持；该服务功能在此处**未集成**。结构化输出也需要显式的组织策略允许。Mythos 5/5.1 有有限访问公告，但在 2026-10-13 审计中没有专门的 Google 卡；这既不证明不可用也不证明账户授权。有关模型 ID、证据和策略先决条件，请参阅 [Claude 访问路径](/ai/docker-agent/providers/anthropic/#claude-access-paths)。

标题、采样和压缩克隆保持选定的 Model Garden 传输。Claude 请求保持在 Anthropic 原生 Vertex 端点上，URL 中有模型，body 中有 `anthropic_version: vertex-2023-10-16`。项目、位置、区域/全局主机选择和 Google OAuth 身份验证在克隆后存活；克隆从不切换到直接 Claude API 或发送其 API 密钥。

### 身份验证

Vertex AI 使用 Google Cloud 应用程序默认凭据（ADC）。确保您已通过身份验证：

```bash
gcloud auth application-default login
```

Go 嵌入器也可以通过 `vertexai.NewClientWithTokenSource` 或 `options.WithTokenSource` 提供请求上下文令牌源。与 `token_key` 不同，该源替换 ADC，包括凭据文件和元数据查找，并在克隆后保留。HTTP 传输包装器在两种身份验证路径上都保留；ADC 仍然在包装的传输周围应用 OAuth 授权。

### 配置

使用特定模型供应商文档中列出的位置。Anthropic 为比 Sonnet 4.6 更新的模型指定全局或多区域端点；不要重用旧模型的单区域示例。

```yaml
models:
  claude-on-vertex:
    provider: google
    model: claude-sonnet-5
    provider_opts:
      project: my-gcp-project       # GCP 项目 ID（或设置 GOOGLE_CLOUD_PROJECT）
      location: global              # 使用此模型支持的位置（或 GOOGLE_CLOUD_LOCATION）
      publisher: anthropic           # 模型发布者（anthropic、meta 等）
```

| 选项      | 描述                                                                          |
| ----------- | ------------------------------------------------------------------------------------ |
| `project`   | GCP 项目 ID。回退到 `GOOGLE_CLOUD_PROJECT` 环境变量                         |
| `location`  | 模型支持的位置（全局、多区域或区域）。回退到 `GOOGLE_CLOUD_LOCATION` |
| `publisher` | 模型发布者（如 `anthropic`、`meta`、`mistral`）。不能是 `google`          |

> [!NOTE]
> **Vertex AI 上的 Gemini 模型**
>
> 设置 `publisher: google`（或省略 `publisher`）使用原生 Gemini SDK 路径。Model Garden 端点仅用于非 Google 发布者。
