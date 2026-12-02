---
title: 提供商定义
description: 为任何提供商类型定义具有共享默认值的可重用提供商配置 — OpenAI、Anthropic、Google、Bedrock 等。
---

# 提供商定义

_为任何提供商类型定义具有共享默认值的可重用提供商配置 — OpenAI、Anthropic、Google、Bedrock 等。_

## 概述

代理 YAML 中的 `providers` 部分允许您定义模型可以引用的命名提供商配置。这对以下情况很有用：

- **分组共享默认值** — 设置一次 temperature、max_tokens、thinking_budget 并跨模型共享
- **自定义端点** — 连接到自托管模型、API 代理或网关
- **集中凭据** — 为使用提供商的所有模型定义一次 token_key
- **任何提供商类型** — 适用于 OpenAI、Anthropic、Google、Bedrock 和任何 OpenAI 兼容 API

> [!NOTE]
> **适用于任何提供商**
>
> `providers` 部分支持所有提供商类型：`openai`、`anthropic`、`google`、`amazon-bedrock`、`dmr` 和任何内置别名。当未设置 `provider` 字段时，为了向后兼容默认为 `openai`。

## 配置

### OpenAI 兼容端点

```yaml
providers:
  my_gateway:
    base_url: https://api.example.com/v1
    token_key: MY_API_KEY

models:
  my_model:
    provider: my_gateway
    model: gpt-5.6-sol

agents:
  root:
    model: my_model
    instruction: 你是一个有帮助的助手。
```

### 带共享默认值的 Anthropic

使用命名的 Anthropic 提供商在模型之间共享设置，同时允许模型级覆盖。有关示例和优先规则，请参阅[默认继承](#默认继承)。

自定义 Anthropic `base_url` 重用 Messages 客户端但选择不同的主机。它不继承 Claude API 能力、beta、价格或签名可移植性保证。中介前缀重写可能会使签名历史失效。`azure` 别名使用 OpenAI 兼容客户端，而不是原生 Azure AI Foundry Claude。这些自定义配置未经本指南实时测试；请参阅 [Claude 访问路径](/ai/docker-agent/providers/anthropic/#claude-access-paths)。

### 带共享 temperature 的 Google

```yaml
providers:
  my_google:
    provider: google
    temperature: 0.3

models:
  gemini:
    provider: my_google
    model: gemini-3.8-flash
    # 继承 temperature: 0.3

agents:
  root:
    model: gemini
    instruction: 你是一个有帮助的助手。
```

## 提供商属性

| 属性              | 类型       | 描述                                                                           | 默认值                  |
| --------------------- | ---------- | ------------------------------------------------------------------------------------- | ------------------------ |
| `provider`            | string     | 底层提供商类型：`openai`、`anthropic`、`google`、`amazon-bedrock`、`dmr` 等。| `openai`                 |
| `api_type`            | string     | API 模式：`openai_chatcompletions` 或 `openai_responses`。仅用于 OpenAI 兼容提供商。省略时，API 类型根据模型名称自动选择：较新模型（gpt-4.1、o 系列、gpt-5、Codex）默认为 `openai_responses`；其他所有默认为 `openai_chatcompletions`。| `auto（依赖模型）` |
| `base_url`            | string     | API 端点的基础 URL。对于 OpenAI 兼容提供商是必需的，对于原生提供商是可选的。| —                        |
| `token_key`           | string     | 包含 API 令牌的环境变量名称。                                   | —                        |
| `unload_api`          | string     | 提供商模型卸载端点的可选路径（或绝对 URL）。由 [`unload`](/ai/docker-agent/configuration/hooks/#available-built-ins) 内置钩子使用，以在代理切换之间释放模型资源。相对路径相对于 `base_url` 的 scheme + host 解析；绝对 URL 按原样使用。今天只有 Docker Model Runner 附带调用此端点的提供商；云提供商不实现底层接口，钩子静默跳过它们。| —                        |
| `temperature`         | float      | 默认采样温度（0.0–2.0）。                                               | —                        |
| `max_tokens`          | int        | 默认最大响应令牌。                                                      | —                        |
| `top_p`               | float      | 默认核采样阈值（0.0–1.0）。                                         | —                        |
| `frequency_penalty`   | float      | 默认频率惩罚（-2.0–2.0）。                                                 | —                        |
| `presence_penalty`    | float      | 默认存在惩罚（-2.0–2.0）。                                                 | —                        |
| `parallel_tool_calls` | boolean    | 默认是否启用并行工具调用。省略时，使用提供商/API 默认值。         | —                        |
| `track_usage`         | boolean    | 默认是否跟踪令牌使用量。                                              | —                        |
| `thinking_budget`     | string/int | 默认推理努力/预算。                                                      | —                        |
| `task_budget`         | int/object | 代理任务的默认总令牌预算。有关语法，请参阅[任务预算](/ai/docker-agent/configuration/models/#task-budget)，有关模型支持，请参阅 [Anthropic](/ai/docker-agent/providers/anthropic/#task-budget)。| —                        |
| `compaction_model`    | string     | 其模型使用此提供商的代理用于会话压缩（摘要生成）的默认模型。命名模型或内联 `provider/model` 字符串。代理级和模型级 `compaction_model` 优先。| —                        |
| `provider_opts`       | object     | 传递给客户端的提供商特定选项。                               | —                        |

## 默认继承

引用提供商的模型继承其所有默认值。模型级设置始终优先：

```yaml
providers:
  my_anthropic:
    provider: anthropic
    token_key: MY_ANTHROPIC_KEY
    max_tokens: 16384
    temperature: 0.7
    thinking_budget: high

models:
  # 从提供商继承所有内容
  claude_default:
    provider: my_anthropic
    model: claude-sonnet-5

  # 覆盖 temperature 和 thinking_budget，继承其余
  claude_custom:
    provider: my_anthropic
    model: claude-sonnet-5
    temperature: 0.2
    thinking_budget: low
```

`compaction_model` 工作方式略有不同：它不合并到模型中，而是按代理解析，代理级 `compaction_model` 优先于模型级，模型级优先于提供商级默认值。

## 简写语法

一旦定义了提供商，您可以使用简写 `provider_name/model` 语法：

```yaml
agents:
  root:
    model: my_gateway/gpt-5.6-terra  # 使用提供商的默认值
  researcher:
    model: my_anthropic/claude-sonnet-5  # 使用 anthropic 提供商默认值
```

## API 类型

仅适用于 OpenAI 兼容提供商（当 `provider` 是 `openai` 或未设置时）：

- **`openai_chatcompletions`** — 标准 OpenAI Chat Completions API。适用于大多数 OpenAI 兼容端点。
- **`openai_responses`** — OpenAI Responses API。用于需要 Responses API 格式的较新模型。

> 如果未设置 `api_type`，Docker Agent 根据模型名称自动选择 API 类型。只有在需要覆盖检测到的默认值时才需要显式设置 `api_type`。

## 示例

### vLLM / Ollama

```yaml
providers:
  local_llm:
    base_url: http://localhost:8000/v1

agents:
  root:
    model: local_llm/llama-3.1-8b
```

> [!NOTE]
> **来自 OpenAI 兼容提供商的推理令牌**
>
> 完全支持在 `delta.reasoning` 下流式传输推理的模型（例如通过 OVHcloud AI Endpoints、OpenRouter 或自托管的 vLLM / SGLang 部署提供的 Qwen3）。Docker Agent 从流中读取 `delta.reasoning_content` 和 `delta.reasoning` 字段，因此无论服务器使用哪个字段，思考块都会被捕获并显示在 TUI 中。

### API 路由器（Requesty、LiteLLM）

```yaml
providers:
  router:
    base_url: https://router.requesty.ai/v1
    token_key: REQUESTY_API_KEY

agents:
  root:
    model: router/anthropic/claude-sonnet-5
```

### Azure OpenAI

```yaml
models:
  azure_model:
    provider: azure
    model: gpt-5.6-sol
    base_url: https://your-llm.openai.azure.com
    provider_opts:
      api_version: 2024-12-01-preview
```

### Anthropic 团队设置

代理可以使用由同一命名提供商支持的不同模型。从[默认继承](#默认继承)示例开始：

```yaml
agents:
  root:
    model: claude_default
    instruction: 你协调开发团队。
    sub_agents: [code_reviewer]
  code_reviewer:
    model: claude_custom
    instruction: 你审查代码。
```

每个模型独立继承提供商默认值；它的覆盖不影响其他模型。

### 多提供商与共享默认值

```yaml
providers:
  fast_openai:
    base_url: https://api.openai.com/v1
    token_key: OPENAI_API_KEY
    temperature: 0.3
    max_tokens: 8192

  smart_anthropic:
    provider: anthropic
    token_key: ANTHROPIC_API_KEY
    max_tokens: 64000
    thinking_budget: high

agents:
  root:
    model: smart_anthropic/claude-sonnet-5
    sub_agents: [helper]
  helper:
    model: fast_openai/gpt-4.1-mini
```

## 全局提供商（用户配置）

在代理文件中定义的提供商仅适用于该文件。要使自定义提供商对每个命令（`docker agent run`、`new`、`models` 等）可用，在您的用户配置（`~/.config/cagent/config.yaml`）中在同一 `providers` 键下定义一次：

```yaml
# ~/.config/cagent/config.yaml
providers:
  myprovider:
    base_url: https://llm.corp.example.com/v1
    api_type: openai_chatcompletions
    token_key: MYPROVIDER_API_KEY
```

注册一个最简单的方法是交互式向导：

```bash
docker agent setup
# 选择 "3. Custom OpenAI-compatible endpoint"，然后输入基础 URL、
# API 格式和保存 API 密钥的环境变量
```

注册后，提供商在任何地方都可用：

```bash
docker agent models --provider myprovider   # 列出端点的模型
docker agent new --model myprovider/mymodel # 使用它构建代理
docker agent run --model myprovider/mymodel # 与它聊天
```

全局提供商被合并到每个加载的代理配置中；当代理文件定义同名提供商时，代理文件获胜。请注意，自动模型选择（`model: auto`）从不选择自定义提供商，因此使用 `--model <name>/<model>` 或 `default_model` 显式引用其模型。

## 工作原理

当您引用提供商时：

1. 提供商的 `provider` 字段确定使用哪个 API 客户端（默认为 `openai`）
2. 提供商的 `base_url` 和 `token_key` 应用于模型（如果模型上尚未设置）
3. 所有模型级默认值（temperature、max_tokens、thinking_budget 等）被继承（模型设置优先）
4. 对于 OpenAI 兼容提供商，`api_type` 存储在 `provider_opts.api_type` 中
5. 模型与适当的 API 客户端一起使用

具有 `base_url` 的提供商意味着引用它的每个模型都有 `bypass_models_gateway: true`：用户选择的端点永远不会通过配置的模型网关路由，这些模型使用提供商自己的凭据（`token_key`）进行身份验证。请参阅[网关绕过](/ai/docker-agent/configuration/models/#gateway-bypass)。
