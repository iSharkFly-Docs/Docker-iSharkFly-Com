---
title: Anthropic
description: 在 Docker Agent 中使用 Claude Sonnet 5、Claude Opus 5 和其他 Anthropic 模型。
---

# Anthropic

_在 Docker Agent 中使用 Claude Sonnet 5、Claude Opus 5 和其他 Anthropic 模型。_

## 设置

```bash
# 设置您的 API 密钥
export ANTHROPIC_API_KEY="sk-ant-..."
```

当未配置 `auth` 块时，设置了 `token_key` 的模型或[自定义提供商](/ai/docker-agent/providers/custom/)将从该变量而不是 `ANTHROPIC_API_KEY` 读取其密钥。

### 工作负载身份联合（无 API 密钥）

使用从您自己的 OIDC 身份提供商铸造的短期令牌进行身份验证，而不是使用长期 API 密钥。请参阅 Anthropic 的[工作负载身份联合指南](https://platform.claude.com/docs/en/build-with-claude/workload-identity-federation)以配置联合规则，然后使用类型化的 `auth:` 块配置 Docker Agent：

```yaml
providers:
  anthropic-wif:
    provider: anthropic
    auth:
      type: workload_identity_federation
      workload_identity_federation:
        federation_rule_id: fdrl_REPLACE_ME
        organization_id: 00000000-0000-0000-0000-000000000000
        # 可选：仅对 target_type=SERVICE_ACCOUNT 规则需要。
        service_account_id: svac_REPLACE_ME
        identity_token:
          # 选择以下之一：file、env、command、url
          file: /var/run/secrets/anthropic.com/token

models:
  claude:
    provider: anthropic-wif
    model: claude-sonnet-5
```

`identity_token` 接受四种互斥的来源：

| 来源      | 使用场景                                                                                                              |
| --------- | ------------------------------------------------------------------------------------------------------------------------ |
| `file`    | Kubernetes 投射服务账户令牌、SPIFFE/SPIRE 助手、Vault sidecar — 任何在磁盘上轮换文件的方式 |
| `env`     | 令牌已在环境变量中导出                                                                 |
| `command` | 每次刷新时调用 CLI（`gcloud auth print-identity-token`、`az account get-access-token` 等）              |
| `url`     | 从 HTTP(S) 端点获取（云元数据服务器、GitHub Actions OIDC 令牌 URL 等）                              |

对于 `url`，URL 和任何头部值都支持针对运行时环境的 `${env.VAR}` 扩展（也接受旧形式 `${VAR}`），这使您可以在不将密钥放入 YAML 的情况下连接 GitHub Actions OIDC 令牌端点：

```yaml
identity_token:
  url: ${env.ACTIONS_ID_TOKEN_REQUEST_URL}&audience=https://api.anthropic.com
  headers:
    Authorization: bearer ${env.ACTIONS_ID_TOKEN_REQUEST_TOKEN}
  response_field: value
```

`auth:` 与 `--models-gateway` 互斥。令牌刷新失败通过正常错误路径显示，TUI 中会显示清晰的 `anthropic workload identity federation: failed to refresh identity token from <kind> source (federation_rule=fdrl_...): ...` 消息。

所有四种来源的完整演练位于 [`examples/anthropic_wif.yaml`](https://github.com/docker/docker-agent/blob/main/examples/anthropic_wif.yaml)。

## 配置

### 内联

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-5
```

### 命名模型

```yaml
models:
  claude:
    provider: anthropic
    model: claude-sonnet-5
    max_tokens: 64000
```

## 可用模型

这些是 Claude API ID。有关平台特定的 ID、证据和兼容性限制，请参阅 [Claude 访问路径](#claude-访问路径)。

| 模型 ID             | 描述                                         |
| ------------------- | --------------------------------------------------- |
| `claude-opus-5`     | 最高能力的 Opus 模型；完整努力阶梯（low–max）|
| `claude-opus-4-8`   | 上一代 Opus 旗舰；支持任务预算        |
| `claude-sonnet-5`   | 最强大的 Sonnet；支持扩展思考     |
| `claude-sonnet-4-6` | 上一代 Sonnet，仍然支持         |
| `claude-haiku-4-5`  | 快速且便宜，适合紧密循环          |

## Claude 访问路径

供应商文档审计日期：**2026-10-13**；集成行为在仓库修订版 [`49e4ca6`](https://github.com/docker/docker-agent/tree/49e4ca657fd454e9d46ea258e8cf61c517df9aab) 检查。一起选择协议、主机和凭据。Claude 模型名称不会使两个端点可互换。

| 路径 | 客户端和线路协议 | 主机 | 身份验证 | 模型标识 |
| --- | --- | --- | --- | --- |
| Claude API | Anthropic Messages / Beta Messages | `api.anthropic.com` | API 密钥（`ANTHROPIC_API_KEY` 或 `token_key`），或工作负载身份联合 | Claude API ID |
| 自定义 Messages 主机 | Anthropic 客户端，Messages 方言 | 您的 `base_url` | 直接身份验证：`token_key`，或未设置时为 `ANTHROPIC_API_KEY`；配置的工作负载身份联合也适用 | 主机的模型 ID |
| Models Gateway | 通过网关的 Anthropic 客户端 | `--models-gateway` / `DOCKER_AGENT_MODELS_GATEWAY` | Docker 域网关使用 Docker JWT；排除 `auth:` | 配置的 provider/model 转发到网关 |
| 原生 Vertex Claude | `google` + `publisher: anthropic`；`:rawPredict` / `:streamRawPredict` | 项目/位置的 Google 预测端点 | ADC OAuth；不是 Anthropic API 密钥 | URL 中的模型；body 中的 `anthropic_version` |
| Bedrock 运行时 | `amazon-bedrock`；**`ConverseStream`** | 区域 Bedrock 运行时端点 | AWS SigV4 凭据或 Bedrock 持有者令牌 | 精确的 AWS 模型或推理配置文件 ID |
| OpenAI 兼容聚合器 | OpenAI 客户端，Claude 的 Chat Completions | 别名/自定义端点（如 OpenRouter、Vercel、Azure、OpenCode）| 主机特定密钥 | 主机的目录 ID，不一定是 Claude API ID |

这些是现有的适配器路径，不保证完全的 Claude 5.x 兼容性。模型特定的请求规则、签名历史、思考和回退兼容性仍然是计划中的[核心工作 (#4583)](https://github.com/docker/docker-agent/issues/4583) 和[回退工作 (#4584)](https://github.com/docker/docker-agent/issues/4584) 的主题。本指南不将这些更改标记为已实现。

- 内置的 `opencode` 别名是 OpenAI 兼容的；[自定义 OpenCode Messages 提供商](/ai/docker-agent/providers/opencode-zen/#anthropic-compatible-messages-api)是单独的配置。`azure` 别名不是原生的 Azure AI Foundry Claude。
- 原生 **Mantle、InvokeModel、Bedrock Messages、Azure AI Foundry Claude 和 AWS 上的 Claude Platform** 未被此集成连接。可能存在兼容的自定义端点；它们未在此测试。
- [路由](/ai/docker-agent/configuration/routing/)、`first_available`、网关和检测组合现有客户端；它们不是额外的线路协议。有关组合约束，请参阅[模型配置](/ai/docker-agent/configuration/models/)。
- 自定义 `base_url` 意味着[网关绕过](/ai/docker-agent/configuration/models/#gateway-bypass)。它不隔离凭据：自定义主机接收配置的 API 密钥（未设置 `token_key` 时默认为 `ANTHROPIC_API_KEY`）或联合凭据。仅使用您信任这些凭据的端点。

[Anthropic 构造](https://github.com/docker/docker-agent/blob/49e4ca657fd454e9d46ea258e8cf61c517df9aab/pkg/model/provider/anthropic/client.go)、[Vertex 分发](https://github.com/docker/docker-agent/blob/49e4ca657fd454e9d46ea258e8cf61c517df9aab/pkg/model/provider/vertexai/modelgarden.go)、[Bedrock 客户端](https://github.com/docker/docker-agent/blob/49e4ca657fd454e9d46ea258e8cf61c517df9aab/pkg/model/provider/bedrock/client.go)和[别名定义](https://github.com/docker/docker-agent/blob/49e4ca657fd454e9d46ea258e8cf61c517df9aab/pkg/model/provider/aliases.go)是该表的仓库证据。

### Claude 5.x 模型可用性

**已记录**意味着由官方供应商文档证实，不是已集成、已启用账户或实时测试。**有限公告**意味着 Anthropic 宣布有限的 Google 访问，但审计的 Google 目录没有专门的模型卡。**不支持**意味着供应商明确排除该端点。

| 模型 | 规范 Claude API ID | Claude API | 原生 Vertex | Bedrock 运行时 / Converse |
| --- | --- | --- | --- | --- |
| Haiku 5.5 | `claude-haiku-5-5` | 已记录 | 已记录 | 已记录 |
| Opus 5 | `claude-opus-5` | 已记录 | 已记录 | 已记录 |
| Opus 5.5 | `claude-opus-5-5` | 已记录 | 已记录 | 已记录 |
| Sonnet 5 | `claude-sonnet-5` | 已记录 | 已记录 | 已记录 |
| Sonnet 5.5 | `claude-sonnet-5-5` | 已记录 | 已记录 | 已记录 |
| Fable 5 | `claude-fable-5` | 已记录 | 已记录 | 已记录 |
| Fable 5.1 | `claude-fable-5-1` | 已记录 | 已记录 | 已记录 |
| Mythos 5 | `claude-mythos-5` | 已记录，受限 | 有限公告 | **不支持**（仅 Mantle）|
| Mythos 5.1 | `claude-mythos-5-1` | 已记录，受限 | 有限公告 | 已记录，受限（非 Mantle）|

审计发现 **24 个已证实的原生模型/平台对**（9 个 Claude API + 7 个 Vertex + 8 个 Bedrock 运行时）、**2 个有限访问的 Mythos/Google 公告**和 **1 个明确不支持的 Mythos 5/Converse 对**。这不是 26 个已实现或实时测试的成功。所有记录的行仍然需要您的账户和所选端点的模型访问权限。缺少 Google 卡既不证明不可用也不证明有权限。

来源：[Claude 模型概述](https://platform.claude.com/docs/en/models/overview)、[Vertex 上的 Claude](https://platform.claude.com/docs/en/build-with-claude/claude-on-vertex-ai)、[Google 的 Claude 目录](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude)、[Mythos 5](https://platform.claude.com/docs/en/models/mythos-5/overview)、[Mythos 5.1](https://platform.claude.com/docs/en/models/mythos-5-1/overview) 和 [AWS 端点可用性](https://docs.aws.amazon.com/bedrock/latest/userguide/models-endpoint-availability.html)。

根据[模型 ID 和版本](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)，无日期的 5.x ID 是**固定快照，不是滚动别名**。服务基础设施可以在不替换模型 ID 的情况下更改。Vertex 记录的 ID 与上述裸 Claude ID 匹配；捆绑的 models.dev 快照使用 `@default` 目录键。目录存在不是端点支持或附加该后缀的指令。

### Bedrock 模型和配置文件 ID

使用特定 AWS 模型卡中的精确 ID。下面的全局配置文件是从这些卡复制的，不是通过向每个 Claude 名称添加前缀生成的。有关区域配置文件、区域和访问要求，请按照链接的卡操作。

| 模型卡 | AWS 模型 ID | 记录的全局推理配置文件 ID |
| --- | --- | --- |
| [Haiku 5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html) | `anthropic.claude-haiku-5-5` | `global.anthropic.claude-haiku-5-5` |
| [Opus 5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5.html) | `anthropic.claude-opus-5` | `global.anthropic.claude-opus-5` |
| [Opus 5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html) | `anthropic.claude-opus-5-5` | `global.anthropic.claude-opus-5-5` |
| [Sonnet 5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5.html) | `anthropic.claude-sonnet-5` | `global.anthropic.claude-sonnet-5` |
| [Sonnet 5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html) | `anthropic.claude-sonnet-5-5` | `global.anthropic.claude-sonnet-5-5` |
| [Fable 5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5.html) | `anthropic.claude-fable-5` | `global.anthropic.claude-fable-5` |
| [Fable 5.1](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-1.html) | `anthropic.claude-fable-5-1` | `global.anthropic.claude-fable-5-1` |
| [Mythos 5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-mythos-5.html) | `anthropic.claude-mythos-5`（仅 Mantle）| 无；无运行时访问 |
| [Mythos 5.1](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-mythos-5-1.html) | `anthropic.claude-mythos-5-1` | `global.anthropic.claude-mythos-5-1` |

不要将一个模型的区域前缀集复制到另一个。捆绑的 models.dev 快照的前缀覆盖范围在两个方向上都与这些卡不同；它是目录工件，不是可用性声明。在检查的修订版中它没有 Mythos 条目。

### 功能和访问限制

- **原生结构化输出：** Anthropic 客户端通过 Beta Messages（`structured-outputs-2025-11-13`，`output_config.format`）发送 JSON 模式。强制执行取决于端点和模型，而不仅仅是 YAML 中存在模式。
- **Google 策略：** [结构化输出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/structured-outputs)默认通过 `constraints/vertexai.allowedPartnerModelFeatures` 禁用；您的管理员必须明确允许 `structured_outputs`。`constraints/vertexai.allowedModels` 也可以限制对 Claude 模型的访问。
- **Bedrock：** 此客户端没有原生 JSON 模式结构化输出连接。审计的 Haiku 5.5、Opus 5/5.5 和 Sonnet 5/5.5 卡明确标记结构化输出不支持；Fable/Mythos 卡不记录它们。缺少文档与明确排除不同。
- **兼容主机：** 前置 Claude 的 OpenAI 兼容端点可能会忽略 `response_format.json_schema`。Docker Agent [在提示中重复模式](https://github.com/docker/docker-agent/blob/49e4ca657fd454e9d46ea258e8cf61c517df9aab/pkg/model/provider/openai/claude_structured_output.go)作为缓解措施，而不是受限解码保证。[工具模式](/ai/docker-agent/configuration/structured-output/#tool)在模型支持所需工具调用的地方提供客户端验证。
- **模型规则覆盖通用示例：** 特别是，[Fable 5.1 / Mythos 5.1](https://platform.claude.com/docs/en/models/fable-5-1/migration-guide) 和 [Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide) 指南禁止助手预填和强制工具选择，并要求思考。不要从平台范围的结构化输出示例推断许可。
- **签名历史和代理：** 这些迁移指南描述了签名前缀被重写后的错误或丢弃的块。兼容的自定义主机或网关默认不保证保留思考/压缩签名、beta 头、受限解码、模型可用性或 Claude API 价格。在依赖这些功能之前确认中介的合同。

访问先决条件与集成支持分开。AWS Fable/Mythos 卡需要数据保留选择加入（`aws_review` 或 `provider_data_share`）。[Google Fable 5.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-1) 需要高级 AI 安全附录、每个位置的模型启用和提示响应共享。Anthropic 的 Vertex 文档描述了 Mythos 的网络验证计划限制。**Docker Agent 不更改任何同意、保留或云设置。**

## 思考预算

Anthropic 接受整数令牌预算或字符串努力值。当 `thinking_budget` 未设置时，模型保持其 API 默认值。显式预算启用交错思考。在拒绝采样设置的模型上省略采样设置。

### Claude 5.x 模型

Docker Agent 通过 ID 识别九个 Claude 5.x 模型：`claude-haiku-5-5`、`claude-opus-5`、`claude-opus-5-5`、`claude-sonnet-5`、`claude-sonnet-5-5`、`claude-fable-5`、`claude-fable-5-1`、`claude-mythos-5` 和 `claude-mythos-5-1`。Bedrock（`us.anthropic.…`）和 Vertex（`…@date`）拼写也被识别。对于这些模型：

- 思考默认是自适应的，接受每个努力级别：`low`、`medium`、`high`、`xhigh` 和 `max`。
- 在 `thinking_budget` 未设置时，Haiku 5.5、Opus 5.5、Sonnet 5.5 和 Fable 5.1 发送显式自适应思考（摘要显示，无努力），以便服务器可以检查重放的思考块；其他五个保持其 API 默认值。
- 整数令牌预算变成带有模型默认努力的自适应思考；`max_tokens` 不会提高。
- `temperature`、`top_p` 和 `top_k` 从不发送。
- `thinking_budget: none`（或 `0`）在 Haiku 5.5、Opus 5 和 Sonnet 5 上发送 `thinking: disabled`。其他六个无法禁用思考：它们获得带有 `low` 努力的自适应思考，Docker Agent 在启动时记录警告。
- 涉及这些模型中任何一个的服务器端 `fallbacks` 在 [#4584](https://github.com/docker/docker-agent/issues/4584) 之前在启动时被拒绝。
- 以助手消息结尾的请求（响应预填）在发送之前被拒绝。因此，工具模式结构化输出在第一个纯文本答案之后失败，而不是使用提醒重试。

其他 Claude ID 保持现有的基于名称的规则。

**令牌预算**（在接受手动扩展思考的模型上为 1024–32768）：

```yaml
models:
  claude-deep:
    provider: anthropic
    model: claude-sonnet-4-5
    thinking_budget: 16384 # 必须 < max_tokens
```

**自适应/基于努力**（Claude Opus 4.6+、Sonnet 4.6 — 每个字符串值都作为自适应思考通过 `output_config.effort` 发送）：

```yaml
models:
  opus-adaptive:
    provider: anthropic
    model: claude-opus-5
    thinking_budget: adaptive # 模型决定努力（默认为 high）

  opus-effort:
    provider: anthropic
    model: claude-opus-5
    thinking_budget: high # low | medium | high | xhigh | max（与 adaptive/<effort> 相同）
```

在拒绝基于令牌的思考的模型上（Opus 4.6+、Sonnet 5、Fable 和 Mythos），整数预算会自动强制转换为 `adaptive` 并记录警告。有关完整的跨提供商参考，请参阅[思考/推理指南](/ai/docker-agent/guides/thinking/)。

## 交错思考

在 Claude 模型上配置思考预算时自动启用。允许在模型推理期间进行工具调用，以实现更集成的问题解决：

```yaml
models:
  claude:
    provider: anthropic
    model: claude-sonnet-5
    provider_opts:
      interleaved_thinking: false # 如需要可禁用
```

## 任务预算

`task_budget` 限制模型在多步骤代理任务中可能花费的**总**令牌数 — 组合思考、工具调用和最终输出。它作为 [`output_config.task_budget`](https://platform.claude.com/docs/en/build-with-claude/task-budgets) 转发，非常适合让长时间运行的代理自我调节努力，而无需在每次调用时收紧 `max_tokens`。

每当设置此字段时，Docker Agent 会自动附加所需的 `task-budgets-2026-03-13` beta 头。您可以在**任何** Claude 模型上配置 `task_budget` — Docker Agent 从不按模型名称限制它。**Claude Opus 4.7、4.8 和 5** 都以相同方式处理该字段；其他 Claude 模型（Sonnet、Haiku 等）预计会拒绝包含它的请求。请查看上面链接的 Anthropic 文档以获取当前支持的模型列表。

```yaml
models:
  opus:
    provider: anthropic
    model: claude-opus-5
    task_budget: 128000 # 整数简写 → { type: tokens, total: 128000 }
    thinking_budget: adaptive
```

对象形式（前向兼容未来的预算类型）：

```yaml
  opus:
    provider: anthropic
    model: claude-opus-5
    task_budget:
      type: tokens
      total: 128000
```

请参阅[模型配置](/ai/docker-agent/configuration/models/#task-budget)页面上的完整模式。

## 服务器端回退

当主要模型拒绝请求（停止原因 `refusal`）时，Anthropic 可以在单次往返中使用备用模型重试请求。在 `provider_opts` 中按优先级顺序将 `fallbacks` 设置为模型 ID 列表：

```yaml
models:
  opus:
    provider: anthropic
    model: claude-opus-4-8
    provider_opts:
      fallbacks:
        - claude-opus-4-7
        - claude-sonnet-4-6
```

> [!WARNING]
> **尚不可用于 Claude 5.x**
>
> 回退可以在响应中途更改服务模型，Docker Agent 尚未处理这种情况。当主要模型或任何回退是 Claude 5.x 模型（Haiku 5.5、Opus 5/5.5、Sonnet 5/5.5、Fable 5/5.1、Mythos 5/5.1）时，`fallbacks` 列表在启动时被拒绝。支持在 [#4584](https://github.com/docker/docker-agent/issues/4584) 中跟踪。

Docker Agent 自动附加所需的 `server-side-fallback-2026-06-01` beta 头，并将选项作为 `fallbacks: [{"model": "..."}]` 转发。响应的 `model` 字段报告实际服务请求的模型。

回退模型接收与主要模型完全相同的请求（思考配置、任务预算、beta 功能等），因此只列出接受相同请求形状的模型。在 Bedrock、Vertex AI 或 Message Batches API 上不可用。

## 原生压缩

在 `provider_opts` 中设置 `native_compaction` 以让 Claude API 在服务器端压缩对话，而不是运行 LLM 摘要策略：

```yaml
models:
  sonnet:
    provider: anthropic
    model: claude-sonnet-4-6
    provider_opts:
      native_compaction: true
```

压缩发送组装的对话、当前工具和存储的指令，并用签名压缩块替换整个历史。这个第一版实现是同步的并压缩整个历史：它不在后台运行或保留最近的尾部。旧版每次调用钩子额外内容不包含在压缩快照中；它们在下一个正常回合再次应用。该块与可读摘要一起持久化；Anthropic 提供商在后续请求（包括模型切换后）重放该块，而其他提供商接收可读文本。

- 压缩请求通过与常规模型调用相同的 `before_llm_call` 钩子和消息转换，因此 `redact_secrets` 等内置功能适用于它。
- 之后编辑摘要 — 通过钩子重写或手动编辑 — 会禁用块的重放；改为发送编辑后的文本。
- 该选项是显式的：不支持原生压缩的模型会因错误而失败压缩，而不是静默回退到 LLM 策略，指向另一个模型的 `compaction_model` 会被拒绝。

在 Claude API 上使用 `compact-2026-09-04`。Anthropic 记录了[按需压缩的 Google Cloud beta 支持](https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand)，但 Docker Agent 的 Vertex 客户端在构建时拒绝 `native_compaction`：**未集成**，不是 Google 不支持。AWS 记录了[两种压缩机制都需要 InvokeModel，而不是 Converse](https://docs.aws.amazon.com/bedrock/latest/userguide/claude-messages-compaction.html)；Docker Agent 使用 `ConverseStream`，因此它没有 Bedrock 压缩路径。摘要使用对话模型并按其正常费率收费。压缩使用量从 `usage.iterations` 读取。不完整、未签名或失败的响应永远不会替换存储的历史。在超过模型的上下文窗口之前进行压缩。

## 缓存保留更新

Anthropic 按顺序对请求前缀进行哈希：`tools`，然后是 `system`，然后是 `messages`。因此，对系统提示、工具列表或顶级 `output_config.effort` 的任何更改都会使整个对话的提示缓存失效。在 `provider_opts` 中设置 `cache_preserving_updates` 以将这些更改表示为[对话中的系统消息](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages)：

```yaml
models:
  opus:
    provider: anthropic
    model: claude-opus-5
    provider_opts:
      cache_preserving_updates: true
```

对话的第一个请求固定一个基线：它的 `system` 块、`tools` 和努力。后续请求逐字节重新发送该基线，并在最后一个用户回合之后附加一个仅携带自那以后更改内容的 `role: system` 消息：

- 附加到提示的系统块变成 `text` 块；
- 消失或重新出现的工具变成 `tool_removal` / `tool_addition` 块（完整定义保留在 `tools` 中）；从未见过的工具在 `tools` 末尾声明为 `defer_loading: true` 并通过 `tool_addition` 显示；
- 努力更改在 Claude Opus 5、Fable 5.1 和 Mythos 5.1 上变成每条消息的 `output_config.effort`；
- 每次调用的系统额外内容（环境信息、提示文件和钩子提醒）变成仅文本、回合范围的系统消息。它们按原样保留在历史中，但在下一个用户回合停止应用。如果提示以助手回合结尾，提醒保持顶级而不是使用无效的系统消息位置。

每个助手回复记录其之前的更新，因此下一个请求在其原始位置重放每个更新，缓存前缀继续匹配。记录随会话移动（`provider_state.request_context`）并在重新加载、消息编辑和原生压缩后存活。基线在会话存储中持久化系统指令和工具模式；以与您的配置和对话历史相同的谨慎对待会话导出。

没有缓存保留形式的更改从当前请求重新启动基线（一次缓存未命中，记录为警告）而不是保持过时指令有效：重写或删除的系统块、编辑的工具定义、重置为模型默认值的努力，或 Opus 4.8 / Fable 5 上的努力更改。只有仅附加的系统提示更改被表示为更新。

Docker Agent 仅在实际携带工具更改、每条消息努力或回合范围提醒的请求上附加 `mid-conversation-tool-changes-2026-07-01`、`mid-conversation-output-config-2026-07-01` 和 `mid-conversation-system-clear-at-2026-08-21` beta 头。

在 Claude Opus 4.8、Opus 5、Fable 5、Fable 5.1、Mythos 5 和 Mythos 5.1（及其服务器端回退）上支持；Sonnet 5 和较旧模型在配置时被拒绝。回退模型还必须支持请求的每条消息努力功能。该选项需要 Beta Messages API。

## 思考显示

控制启用思考时是否在响应中返回思考块。较新的 Claude 模型（Opus 4.7+、Fable 5）默认隐藏思考内容（`omitted`）；Docker Agent 通过在使用自适应/基于努力的预算时请求 `summarized` 思考来反制这一点，而无需显式 `thinking_display`，以便推理在 UI 中保持可见。在 `provider_opts` 中设置 `thinking_display` 以覆盖：

```yaml
models:
  claude-opus-5:
    provider: anthropic
    model: claude-opus-5
    thinking_budget: adaptive
    provider_opts:
      thinking_display: omitted # "summarized" 或 "omitted"（仅预 4.6 模型为 "display"）
```

有效值：

- `summarized`：返回带有摘要思考文本的思考块（Docker Agent 对自适应/基于努力预算的默认值）。
- `display`：返回用于显示的思考块。仅被预 4.6 令牌思考模型（如 Sonnet 4.5、Haiku 4.5）接受；从自适应思考一代开始的模型（Opus/Sonnet 4.6+、Sonnet 5、Fable 5）拒绝它，Docker Agent 以配置错误快速失败，而不是发送 API 会拒绝的请求。
- `updates`：工具调用之间的简短进度更新，推理文本省略。在 Fable 5/5.1 和 Mythos 5.1 上可用；自动启用 `thinking-display-updates-2026-08-18`。不需要显式预算，未设置的努力保持模型默认值。其他模型（包括配置的回退）在本地被拒绝。
- `omitted`：返回带有空思考字段的思考块；签名仍然返回以保持多回合连续性。在流式传输时减少首字节到文本令牌的时间很有用。

注意：`thinking_display` 适用于带有令牌计数的 `thinking_budget` 和自适应/基于努力的预算。对于令牌计数预算，不应用默认值（API 已默认为 `summarized`）。无论 `thinking_display` 值如何，完整思考令牌都会计费。

> [!NOTE]
> 低于 1024 或大于等于 `max_tokens` 的 Anthropic 思考预算值会被忽略（记录警告）。

## 保留思考兼容性

Docker Agent 保留原始有序的助手内容块，包括多个思考块、省略的思考、编辑的思考及其签名。钩子或用户编辑会使原始重放失效，因此过时内容无法覆盖它。当只有回合的其余部分更改（例如清理的工具名称或编辑的工具参数）时，其记录的思考仍然在其原始位置重放，当前文本和工具调用被替换。当思考本身更改时，该回合失去它，日志中有警告。如果该回合属于下一个请求继续的工具循环，并且思考开启，API 需要其原始签名思考：Docker Agent 以错误拒绝请求，新用户回合开始新循环。

在服务器检查思考前缀的 Claude 模型上（Haiku 5.5、Opus 5.5、Sonnet 5.5 和 Fable 5.1），Docker Agent 默认为 `thinking.block_binding.prefix_mismatch_behavior: drop_block`：当早期历史更改时，API 丢弃无效的思考而不是拒绝请求。丢弃的块在日志中报告。Docker Agent 不默认为 `error` 因为它在会话期间自己更改早期历史：自动压缩（默认开启）和代理交接重写历史，或系统提示和工具，通常在工具循环中间，在 `error` 下会话中的每个后续请求都会被拒绝。要严格强制仅附加历史，设置 `provider_opts.thinking_prefix_mismatch: error`，并避免压缩、交接、`num_history_items` 和延迟启动的工具集。您也可以在其他支持的 Claude 模型上显式选择 `drop_block`。两种模式都附加 `thinking-binding-controls-2026-08-01`；两者都不修复损坏的签名。

## 严格工具参数

设置 `provider_opts.strict_tools: true` 以启用兼容工具模式的严格参数生成，或使用列表如 `strict_tools: [read_file]` 要求请求中存在的命名工具的严格模式。代理工具集中不存在的名称被忽略，因为模型配置可以共享。

- 布尔模式使不兼容的工具保持非严格并在调试级别记录原因。
- 命名模式在发送请求之前如果选定的工具不兼容则失败。
- 模式不会重写：可选属性保持可选；对象模式必须已经设置 `additionalProperties: false`。
- 资格检查是保守的（例如，正则表达式模式和递归引用保持非严格）。限制涵盖 20 个严格工具、24 个可选参数和 16 个联合参数，包括配置的 JSON 输出模式。

严格参数与结构化 JSON 响应分开。没有 `strict_tools` 的正常请求保留其现有的工具模式表示。

## 缓存诊断

设置 `provider_opts.cache_diagnostics: true` 以启用 Claude API 缓存诊断（`cache-diagnosis-2026-04-07`）。Docker Agent 发送此对话中前一个 Anthropic 响应 ID，并将诊断与回复一起记录。调试日志报告原因；带有令牌计数的未命中也会产生运行时警告。原因包括更改的指令、工具、消息或模型，以及不可用的前一个请求。空/待处理的诊断不会报告为未命中。

ID 和请求状态属于对话，而不是提供商客户端，因此并行会话无法借用彼此的缓存历史。Docker Agent 的 Vertex 客户端在构建时拒绝 `cache_diagnostics`；Bedrock `ConverseStream` 集成不连接此 Claude API 选项。

请参阅 [`examples/anthropic-context.yaml`](https://github.com/docker/docker-agent/blob/main/examples/anthropic-context.yaml) 获取组合配置。
