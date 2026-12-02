---
title: 模型提供商
description: Docker Agent 支持多种 AI 模型提供商。选择适合您用例的提供商，或在同一配置中使用多个提供商。
---

# 模型提供商

_Docker Agent 支持多种 AI 模型提供商。选择适合您用例的提供商，或在同一配置中使用多个提供商。_

## 支持的提供商

- [**OpenAI**](/ai/docker-agent/providers/openai/) — GPT-5、GPT-5-mini、GPT-4o。最广泛使用的 AI 模型。
- [**Anthropic**](/ai/docker-agent/providers/anthropic/) — 用于编码和分析的 Claude 模型。有关协议、主机和模型特定限制，请参阅 [Claude 访问路径](/ai/docker-agent/providers/anthropic/#claude-access-paths)。
- [**Google Gemini**](/ai/docker-agent/providers/google/) — Gemini 2.5 Flash、Gemini 3 Pro。快速且经济高效。
- [**AWS Bedrock**](/ai/docker-agent/providers/bedrock/) — 通过 AWS 基础设施访问 Claude、Nova、Llama 等模型。
- [**Docker Model Runner**](/ai/docker-agent/providers/dmr/) — 使用 Docker 在本地运行模型。无需 API 密钥，零成本。
- [**本地模型**](/ai/docker-agent/providers/local/) — 在本地运行 Ollama、vLLM 或 LocalAI。无需 API 密钥。
- [**Nativ**](/ai/docker-agent/providers/nativ/) — 通过自定义提供商在 Apple Silicon 上本地运行 MLX 模型。
- [**提供商定义**](/ai/docker-agent/providers/custom/) — 为任何提供商类型定义具有共享默认值的可重用提供商配置。

## 快速对比

| 提供商            | 密钥             | 本地？ | 优势                                                  |
| ----------------- | ---------------- | ------ | ----------------------------------------------------- |
| OpenAI            | `openai`         | 否     | 丰富的模型选择，工具调用，多模态                      |
| Anthropic         | `anthropic`      | 否     | 强大的编码能力，扩展思考，大上下文                    |
| Google            | `google`         | 否     | 快速推理，有竞争力的定价，多模态                      |
| AWS Bedrock       | `amazon-bedrock` | 否     | 企业级功能，多模型，AWS 集成                          |
| Docker Model Runner | `dmr`          | 是     | 无 API 成本，数据隐私，可离线使用                     |
| 本地模型 (Ollama / vLLM) | `ollama` / 自定义 | 是 | 无 API 成本，完全数据隐私，任何 OpenAI 兼容服务器     |

## 提供商凭据

使用此表查找内置提供商的配置密钥和身份验证方法。有关在 YAML 中不嵌入密钥的凭据提供方式，请参阅[密钥管理](/ai/docker-agent/guides/secrets/)。各提供商页面涵盖设置和提供商特定的覆盖选项。

| 提供商       | 别名             | API 密钥 / 环境变量                 |
| ------------ | ---------------- | ----------------------------------- |
| [OpenAI](/ai/docker-agent/providers/openai/) | `openai` | `OPENAI_API_KEY` |
| [Anthropic](/ai/docker-agent/providers/anthropic/) | `anthropic` | `ANTHROPIC_API_KEY`（可用 `token_key` 覆盖）|
| [Google Gemini](/ai/docker-agent/providers/google/) | `google` | `GOOGLE_API_KEY` 或 `GEMINI_API_KEY`（可用 `token_key` 覆盖）|
| [AWS Bedrock](/ai/docker-agent/providers/bedrock/) | `amazon-bedrock` | `AWS_BEARER_TOKEN_BEDROCK` 或标准 AWS 凭据链 |
| [Docker Model Runner](/ai/docker-agent/providers/dmr/) | `dmr` | 无（本地）|
| ChatGPT (OpenAI 账户) | [`chatgpt`](/ai/docker-agent/providers/chatgpt/) | 无（通过 `docker agent setup` 登录）|
| OpenCode Zen   | `opencode`   | `OPENCODE_API_KEY`                  |
| OpenCode Go    | `opencode-go`    | `OPENCODE_API_KEY`                  |
| Mistral        | `mistral`        | `MISTRAL_API_KEY`                   |
| xAI (Grok)     | `xai`            | `XAI_API_KEY`                       |
| Nebius         | `nebius`         | `NEBIUS_API_KEY`                    |
| NVIDIA NIM     | `nvidia`         | `NVIDIA_API_KEY`                    |
| MiniMax        | `minimax`        | `MINIMAX_API_KEY`                   |
| Baseten        | `baseten`        | `BASETEN_API_KEY`                   |
| DaoXE          | `daoxe`          | `DAOXE_API_KEY`                     |
| OVHcloud       | `ovhcloud`       | `OVH_AI_ENDPOINTS_ACCESS_TOKEN`     |
| Groq           | `groq`           | `GROQ_API_KEY`                      |
| Fireworks AI   | `fireworks-ai`      | `FIREWORKS_API_KEY`                 |
| DeepSeek       | `deepseek`       | `DEEPSEEK_API_KEY`                  |
| Cerebras       | `cerebras`       | `CEREBRAS_API_KEY`                  |
| Together AI    | `togetherai`       | `TOGETHER_API_KEY`                  |
| Hugging Face   | `huggingface`    | `HF_TOKEN`                          |
| Cloudflare Workers AI | `cloudflare-workers-ai` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` |
| Moonshot AI    | `moonshotai`       | `MOONSHOT_API_KEY`                  |
| Vercel AI Gateway | `vercel`      | `AI_GATEWAY_API_KEY`                |
| Cloudflare AI Gateway | `cloudflare-ai-gateway` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` + `CLOUDFLARE_GATEWAY_ID` |
| Requesty       | `requesty`       | `REQUESTY_API_KEY`                  |
| OpenRouter     | `openrouter`     | `OPENROUTER_API_KEY`                |
| API Route      | `api-route`      | `API_ROUTE_API_KEY`                 |
| Atlas Cloud    | [`atlascloud`](/ai/docker-agent/providers/atlascloud/) | `ATLASCLOUD_API_KEY`                |
| Azure OpenAI   | `azure`          | `AZURE_API_KEY` + `base_url`（可用 `token_key` 覆盖密钥）|
| [Ollama](/ai/docker-agent/providers/local/) | `ollama` | 无（本地；可选 `base_url`）|
| GitHub Copilot | `github-copilot` | `GITHUB_TOKEN` 或 `GH_TOKEN`（具有 `copilot` 范围的 PAT）|

## 其他内置提供商

[凭据表](#提供商凭据)包含内置别名以及核心提供商。使用下面的内联形式选择一个：

```bash
# 内联使用内置提供商
agents:
  root:
    model: mistral/mistral-large-latest
```

> [!TIP]
> **多提供商团队**
>
> 对复杂推理使用昂贵的模型，对常规任务使用更便宜/本地的模型。请参阅下面的示例。

## 使用多个提供商

不同的代理可以在同一配置中使用不同的提供商：

```yaml
models:
  claude:
    provider: anthropic
    model: claude-sonnet-5
    max_tokens: 64000
  gpt:
    provider: openai
    model: gpt-5.6-sol
  local:
    provider: dmr
    model: ai/qwen3

agents:
  root:
    model: claude # 协调者使用 Claude
    sub_agents: [coder, helper]
  coder:
    model: gpt # 编码者使用 GPT-5
  helper:
    model: local # 助手免费本地运行
```

内置提供商 ID 遵循 models.dev 目录。旧版 ID `fireworks`、`together`、`moonshot` 和 `opencode-zen` 分别作为 `fireworks-ai`、`togetherai`、`moonshotai` 和 `opencode` 继续接受。新配置使用规范 ID；旧版 Docker Agent 二进制文件可能无法识别它们。API 模型名称、URL 和环境变量保持不变。自定义提供商定义优先于内置 ID。
