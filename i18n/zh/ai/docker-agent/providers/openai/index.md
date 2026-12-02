---
title: OpenAI
description: 在 Docker Agent 中使用 GPT-5.6、GPT-4o、GPT-4.1 和其他 OpenAI 模型。
---

# OpenAI

_在 Docker Agent 中使用 GPT-5.6、GPT-4o、GPT-4.1 和其他 OpenAI 模型。_

## 设置

```bash
# 设置您的 API 密钥
export OPENAI_API_KEY="sk-..."
```

> [!TIP]
> 没有 API 密钥？可以通过 [`chatgpt` 提供商](/ai/docker-agent/providers/chatgpt/)使用 ChatGPT Plus/Pro/Business 订阅：使用 `docker agent setup`（选择 chatgpt）登录一次即可。

## 配置

### 内联

```yaml
agents:
  root:
    model: openai/gpt-5.6
```

### 命名模型

```yaml
models:
  gpt:
    provider: openai
    model: gpt-5.6
    max_tokens: 4000
```

## 可用模型

| 模型             | 最适合                                               |
| ---------------- | ----------------------------------------------------- |
| `gpt-5.6`        | `gpt-5.6-sol` 的别名；跟踪旗舰模型                    |
| `gpt-5.6-sol`    | 前沿模型，最强大，复杂推理                            |
| `gpt-5.6-terra`  | 日常工作马；`-mini` 层的继任者                        |
| `gpt-5.6-luna`   | 高容量，经济高效；`-nano` 层的继任者                  |
| `gpt-4.1`        | 上一代旗舰                                            |
| `gpt-4.1-mini`   | 上一代快速、经济高效的模型                            |
| `gpt-4o`         | 多模态，平衡性能                                      |
| `gpt-4o-mini`    | 最便宜，对简单任务快速                                |

从 GPT-5.6 开始，OpenAI 将 `-mini`/`-nano` 大小层重命名为 `-terra`/`-luna`（`-sol` 表示以前未加后缀的前沿层）。

在 [modelnames.ai](https://modelnames.ai/) 或[官方 OpenAI 文档](https://platform.openai.com/docs/models)中查找更多模型名称。

## 服务层（快速和超快模式）

设置 `provider_opts.service_tier` 以请求 OpenAI 的[快速模式](https://developers.openai.com/api/docs/guides/fast-mode)：

```yaml
models:
  fast-gpt:
    provider: openai
    model: gpt-5.6
    provider_opts:
      service_tier: fast
```

OpenAI 也接受 `priority` 用于快速模式。它在支持的模型上提供更快的处理，同时不降低推理努力，价格更高。这与 `thinking_budget` 无关，适用于使用配置模型的所有请求，包括标题生成和压缩等内部调用。

该值原样转发到 Chat Completions（包括重排序）和 Responses 请求，通过 SSE 或 WebSocket。使用这些 API 的 OpenAI 兼容提供商也会在设置时接收该选项；端点必须支持它。其他层（如 `auto`、`default` 和 `flex`）也可以请求；可用性和有效值取决于 API 和模型。省略或为空时，不发送 `service_tier`，保持 API 的默认行为不变。非字符串值被忽略。

对于支持它的模型（如 GPT-6 Astra 和 GPT-6.1 Sol），使用 `service_tier: ultrafast` 请求[超快模式](https://developers.openai.com/api/docs/guides/ultrafast-mode)。

成本估算使用**实际响应层**，而不是请求的层。对于由官方 OpenAI 端点提供服务的模型（包括显式配置的 `base_url: https://api.openai.com/v1`），当匹配的 Vercel Standard/Fast 条目具有相同的基本费率和跨令牌类型的统一溢价时，实际快速层（`fast` 或 `priority`）使用目录派生的溢价。否则按目录费率的 2 倍估算。`ultrafast` 按费率的 6 倍估算。响应选择层；Docker Agent 不维护模型允许列表。这些调整涵盖输入、缓存输入、缓存写入和输出，包括适用的长上下文带。报告 `default` 的响应保持标准定价，即使请求了快速模式。

> [!WARNING]
> 缺失或无法识别的响应层、自定义端点（包括 `OPENAI_BASE_URL`）、基于规则的路由器和其他提供商保留目录定价。已作为 `-fast` 定价的网关模型 ID 不会再次乘以。响应报告层，而不是价格。目录派生的溢价涵盖不同的快速费率（如 GPT-4o 和 GPT-5.5）；缺失或不一致的层元数据回退到估算。估算不包括端点附加费或协商折扣。当模型的已发布层费率不同或自动定价不适用时，使用模型的 [`cost` 覆盖](/ai/docker-agent/configuration/models/#custom-token-pricing)。覆盖替换整个价格表，包括上下文带，并且永远不会针对服务层调整——即使在降级之后。

请参阅 [`examples/openai-service-tier.yaml`](https://github.com/docker/docker-agent/blob/main/examples/openai-service-tier.yaml) 获取完整示例。

## 托管工具搜索

设置 `provider_opts.native_tool_search: true` 以让 OpenAI 托管的[工具搜索](https://developers.openai.com/api/docs/guides/tools-tool-search)发现代理的[延迟工具](/ai/docker-agent/configuration/tools/#provider-native-tool-search-openai)，而不是内置的 `search_tool`/`add_tool` 对：

```yaml
models:
  gpt:
    provider: openai
    model: gpt-5.6-sol
    provider_opts:
      native_tool_search: true
```

延迟工具在 Responses API 请求上与服务器执行的 `tool_search` 工具一起以 `defer_loading: true` 声明。严格选择加入：只有支持延迟工具的 `openai` 模型（gpt-5.4 及更高版本）才有资格；该选项在其他地方被忽略（`chatgpt`、包括自定义 `base_url` 的 OpenAI 兼容端点、Chat Completions 请求），并保持旧行为。

请参阅 [`examples/deferred_native_tool_search.yaml`](https://github.com/docker/docker-agent/blob/main/examples/deferred_native_tool_search.yaml) 获取完整示例。

## 思考预算

OpenAI 推理模型（o 系列、gpt-5、gpt-5-mini、gpt-5.6 系列、gpt-6 系列）通过 `reasoning_effort` API 参数支持扩展思考。设置 `thinking_budget` 以控制努力级别：

```yaml
models:
  gpt-thinker:
    provider: openai
    model: gpt-5.6
    thinking_budget: high   # none | minimal | low | medium | high | xhigh | max
```

**努力级别：**

| 级别      | 描述                                                 |
| --------- | -------------------------------------------------------- |
| `none`    | 无推理。在 GPT-5.x（从 5.6 开始）和 GPT-6 Sol/Luna 上这是一个真正的 API 值，按原样发送；在 Astra 和旧模型上只是禁用本地 `thinking_budget`（API 自己的默认值仍然适用）。|
| `minimal` | 最快；最轻的推理通过。在 `gpt-5.6`+ 上不接受（从 API 中删除）。|
| `low`     | 对直接任务的快速推理。                               |
| `medium`  | 平衡默认。                                        |
| `high`    | 更彻底；推荐用于复杂任务。            |
| `xhigh`   | 接近最大努力；较慢但最准确。需要 `gpt-5.2`+。|
| `max`     | 最大努力。需要 `gpt-5.6`+（Sol/Terra/Luna）。   |

令牌计数、`adaptive` 和 `adaptive/<effort>` 在请求时以配置错误被拒绝。旧模型（o1、o3-mini）只接受 `low`/`medium`/`high`；`xhigh` 需要 `gpt-5.2`+；`max` 需要 `gpt-5.6`+；`none` 在 GPT-5.x（从 5.6 开始）和 GPT-6 Sol/Luna 上支持，但在 Astra 上不支持；`minimal` 在 `gpt-5.6`+ 上不接受。

GPT-6 Sol/Luna 在 Chat Completions 上也支持 `thinking_budget: none` 的函数工具。带有推理的工具调用需要 Responses API，Docker Agent 自动为这些模型在 `openai` 提供商上选择它。Astra 需要 Responses 进行工具调用。

> [!WARNING]
> **隐藏推理令牌**
>
> OpenAI 推理模型总是产生隐藏的推理令牌，这些令牌计入 `max_tokens` — 即使在旧模型上使用 `thinking_budget: none`。Docker Agent 自动为其内部低努力调用提高输出令牌下限，以便推理不会耗尽可见文本输出。

有关跨提供商概述，请参阅[思考/推理指南](/ai/docker-agent/guides/thinking/)。

> [!TIP]
> **自定义端点**
>
> 对代理和 OpenAI 兼容服务使用 `base_url`。有关完整设置，请参阅[自定义提供商](/ai/docker-agent/providers/custom/)。

## 自定义端点

使用 `base_url` 连接到 OpenAI 兼容的 API：

```yaml
models:
  custom:
    provider: openai
    model: gpt-5.6-terra
    base_url: https://your-proxy.example.com/v1
```

## WebSocket 传输

对于 OpenAI Responses API 模型（gpt-4.1+、o 系列、gpt-5），您可以使用 WebSocket 流式传输而不是默认的 SSE（服务器发送事件）：

```yaml
models:
  fast-gpt:
    provider: openai
    model: gpt-4.1
    provider_opts:
      transport: websocket  # 使用 WebSocket 而不是 SSE
```

### 优势

- **快约 40%** 用于有 20+ 工具调用的工作流
- **持久连接**减少每回合开销
- **服务器端缓存**连接状态
- **自动回退**到 SSE（如果 WebSocket 失败）

### 要求

- 仅适用于 Responses API 模型：`gpt-4.1+`、`o1`、`o3`、`o4`、`gpt-5`
- 与 `--models-gateway` 标志不兼容（配置网关时自动回退到 SSE）
- 需要 `OPENAI_API_KEY` 环境变量

### 示例

请参阅 [`examples/websocket_transport.yaml`](https://github.com/docker/docker-agent/blob/main/examples/websocket_transport.yaml) 获取完整示例。

## 提示缓存诊断

启用 `provider_opts.cache_diagnostics` 以将响应的缓存重用与其前一个助手回合进行比较。在 OpenAI Responses API 上可用于 GPT-5.6 及更高版本支持的模型：

```yaml
models:
  gpt:
    provider: openai
    model: gpt-5.6-sol
    provider_opts:
      cache_diagnostics: true
```

使用 `--debug` 运行以记录诊断结果、缓存未命中原因、可重用和未命中令牌估算以及实际缓存令牌。原因可能包括更改的工具、输入、推理努力或服务层。诊断不会更改缓存行为或加载对话历史。

比较来自当前会话的前一个助手响应，而不是共享客户端状态。第一个回合、模型切换或没有比较 ID 的会话跳过比较。过期的诊断记录和不可用的结果记录但不会使对话失败。此选项对 Chat Completions、`chatgpt` 提供商和自定义 `base_url` 端点被忽略。

## 额外请求体

使用 [`provider_opts.extra_body`](/ai/docker-agent/configuration/models/#extra-request-body) 将后端特定字段传递给 Chat Completions 请求，包括使用自定义 `base_url` 时。例如，本地 Qwen 服务器可能支持 `chat_template_kwargs: {enable_thinking: false}`。显式字段覆盖生成的值。此选项不适用于 Responses API。

## 推理状态保留

推理重放是选择加入的，因此现有配置保持其请求和会话存储行为。为第一方 OpenAI Responses 会话启用它，包括 `chatgpt` 提供商：

```yaml
provider_opts:
  preserve_reasoning: true
```

这会在会话中保留加密的推理项目和助手消息阶段，并与工具结果一起重放有序输出。启用 `native_tool_search` 也会启用输出重放，因为托管搜索需要保留其加载的工具。`cache_diagnostics` 单独只保存响应元数据；它不启用推理重放。

不透明状态仅重放到相同的提供商和解析的模型。当钩子编辑助手文本、推理摘要或工具调用时，Docker Agent 回退到编辑的对话而不是重放过时的输出。当托管工具搜索历史引用不再在允许目录中的工具时，它会被丢弃。其他提供商和自定义端点保留其现有行为。

启用后，这会向本地会话存储添加不透明数据，可能会增加输入令牌使用量并触发更早的压缩；它不会将隐藏的推理公开为可读文本。推理令牌仍然是上下文估算的一部分，现有的会话压缩策略仍然适用。启用重放后，WebSocket 请求重放完整历史，而不是也通过 `previous_response_id` 链接它。

请参阅 [OpenAI 的推理指南](https://developers.openai.com/api/docs/guides/reasoning)和[缓存诊断指南](https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics)。
