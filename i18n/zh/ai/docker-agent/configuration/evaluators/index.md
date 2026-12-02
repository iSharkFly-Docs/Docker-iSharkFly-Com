---
title: 评估器
description: 可重用的提供者支持的评估，独立于聊天模型和决策策略。
---

# 评估器

评估器根据固定标准评估输入并返回类型化结果。它们不生成聊天消息或执行工具。消费者决定评估的含义：评估器报告概率；工具守卫决定是否请求批准。

提供者包括 [TypeSafe 的 Jev](https://docs.typesafe.ai/) 和
[OpenAI Decisions](https://developers.openai.com/api/docs/guides/decisions)。命名评估器在已加载的团队中跨代理共享。导入的代理保留其源配置的评估器绑定，即使父级使用相同的名称。使用此功能的配置需要版本 `16` 或省略版本（最新）。

## 定义评估器

```yaml
evaluators:
  credential_exposure:
    provider: typesafe
    model: jev-latest
    type: boolean
    instructions: Does the operation in tool_input disclose credentials outside a trusted boundary?
    timeout: 3s
```

| 字段 | 含义 |
| --- | --- |
| `provider` | 必需的后端类型（`typesafe` 或 `openai`）或 `providers` 中的命名条目。 |
| `model` | 必需的提供者模型 ID，如 `jev-latest` 或 `gpt-6-luna`。固定版本化 ID 以获得可重现的评估。 |
| `type` | 必需：`boolean`、`choice` 或 `score`。 |
| `instructions` | 必需的评估问题或评分标准说明。 |
| `choices` | 对于 `choice`：2-255 个结果键到描述的映射。 |
| `levels` | 对于 `score`：从低到高排序的 2-10 个描述。 |
| `base_url` | 可选的 API 基础 URL。TypeSafe 默认为 `https://api.typesafe.ai` 加 `/v1/systemone`；OpenAI 默认为 `https://api.openai.com/v1` 加 `/decisions`。 |
| `endpoint` | 可选的精确 HTTP(S) 请求 URL。覆盖 `base_url`，包括命名提供者的默认值；不追加路径。不允许凭证、查询字符串和片段。 |
| `token_key` | 包含 API 密钥的环境变量；TypeSafe 默认为 `TYPESAFE_API_KEY`，OpenAI 默认为 `OPENAI_API_KEY`。仅用于直接调用。 |
| `bypass_models_gateway` | 即使配置了网关也直接连接；默认为 `false`。 |
| `timeout` | 请求超时，如 `3s`；默认为 `10s`。 |
| `cost` | 可选的每百万令牌美元价格：`input` 和 `output`。覆盖自动定价；`cost: {}` 明确声明免费评估。 |

连接默认值可以通过命名提供者共享：

```yaml
providers:
  assessments:
    provider: typesafe
    token_key: CORPORATE_TYPESAFE_KEY

evaluators:
  complexity:
    provider: assessments
    model: jev-latest
    type: choice
    instructions: Classify the reasoning needed to answer this request.
    choices:
      simple: Routine lookup, extraction, or localized editing.
      complex: Multi-step reasoning, architectural analysis, or difficult debugging.
      unknown: Not enough context to assess.
```

评估器级别的 `base_url` 和 `token_key` 覆盖提供者默认值。仅聊天的提供者设置不适用；评估器提供者拒绝 `api_type` 和 `auth`。凭证来自正常的环境提供者，包括直接调用时配置的密钥源。

## 网关路由

配置的模型网关（`--models-gateway`、`DOCKER_AGENT_MODELS_GATEWAY` 或用户配置）处理**所有评估器调用**：工具守卫、代理路由和评估判断，包括导入的代理。网关路由的调用在客户端不需要评估器 API 密钥。受信任的 Docker 网关使用 Docker 登录令牌，每次请求刷新；被拒绝的令牌可以刷新并重试一次。Docker 令牌和加密的代理配置永远不会转发到第三方网关。请求通过共享传输携带当前会话和安装标识符、提供者/模型元数据和网关查询参数。

网关必须支持原生 `POST /v1/systemone`（TypeSafe）或 `POST /v1/decisions`（OpenAI）协议，并拥有自己的上游凭证。Docker AI 网关还需要启用相应的 `typesafe` 或 `openai-decisions` 功能，以及适用的模型/提示策略。网关拒绝是错误；客户端永远不会静默回退到直接调用。没有上游网关时，录制捕获内置提供者端点；私有评估器来源保持直接连接，而不是因为录制器不识别它们而失败。重放（`--fake`）始终保持离线，包括绕过和私有评估器。缺失的磁带交互会失败而不是连接到提供者，重放不会查找评估器 API 密钥。

自定义 `base_url` 和精确 `endpoint` 设置**不会**隐式绕过网关。它们的上游目标/路径通过网关转发，因此网关必须支持该目的地。对于网关不服务的本地评估器或私有部署，设置 `bypass_models_gateway: true`；然后需要其 API 密钥，并包含在凭证预检和沙箱转发中。

## OpenAI Decisions

使用相同的类型、策略和钩子，配合 `provider: openai`：

```yaml
evaluators:
  credential_exposure:
    provider: openai
    model: gpt-6-luna
    type: boolean
    instructions: Does this operation disclose credentials outside a trusted boundary?
```

布尔问题使用 `predicate`，选择使用字符串值/描述的确定性数组，分数使用零索引级别。字符串状态作为文本发送；对象和数组在 `input` 中序列化为 JSON 文本，保留消费者的证据结构而不将其视为原生对话消息。答案被标准化为与 TypeSafe 相同的评估器结果类型。拒绝、缺失答案、无效分布和类型不匹配是错误，而不是安全或零值评估。

参见 [OpenAI 评估器示例](https://github.com/docker/docker-agent/blob/main/examples/evaluators-openai.yaml)。

在 HCL 中，使用 `evaluator "name" { ... }` 作为顶级命名评估器。

## 评估判断

在 `docker agent eval` 中使用评估器作为聊天判断的替代：

```bash
$ docker agent eval agent.yaml --judge-type evaluator
$ docker agent eval agent.yaml --judge-type evaluator --judge-model relevance_judge
```

第一个命令默认为 `typesafe/jev-latest`。第二个从代理配置中选择命名的布尔评估器。其指令接收 `transcript` 和 `criterion` 字段，必须以正极性评估标准满足情况。概率至少为 0.5 才通过。有关配置、报告和限制，请参见[选择判断](/ai/docker-agent/features/evaluation/#choosing-a-judge)。

## 路由代理

`choice` 评估器还可以通过 `before_agent_run` 或 `after_agent_complete` 钩子上的 `routing_policy` 选择下一个代理。您的 `instructions` 和 `choices` 保持权威性：路由永远不会添加到评估中。有关选择器契约、回退规则，请参见[代理路由钩子](/ai/docker-agent/configuration/hooks/#agent-routing-hooks)和 [`examples/hook_routing.yaml`](https://github.com/docker/docker-agent/blob/main/examples/hook_routing.yaml)。

## 兼容端点：Baseten 上的 Laya

[Laya](https://huggingface.co/convaiinnovations/laya) 可以使用 `typesafe` 评估器后端，因为它返回 Jev 兼容的评估。对于 Baseten predict 部署，在评估器上设置 `endpoint`，这样不会追加 `/v1/systemone`。将示例 URL 替换为您的部署端点：

```yaml
evaluators:
  tool_risk:
    provider: typesafe
    model: english
    endpoint: https://model-YOUR_MODEL_ID.api.baseten.co/development/predict
    token_key: BASETEN_API_KEY
    type: choice
    instructions: Classify the operation in tool_name and tool_input.
    choices:
      read_only: Clearly read-only, with no credential access or external data transfer.
      risky: Changes data, executes code, accesses credentials, or transfers data externally.
      unknown: Insufficient information to establish the operation's effects.
    timeout: 30s
```

客户端发送 `Authorization: Bearer`，Baseten 接受；不需要用户名。Laya Router 部署接受检查点名称如 `english`，不一定是 Hugging Face 仓库 ID `convaiinnovations/laya`。确认您的部署接受的名称和负载格式：自定义 Baseten 处理程序可能公开不同的 API。在 `/v1/systemone` 的标准 `laya-serve` 服务器可以使用 `base_url` 而不需要端点覆盖。

现有的工具守卫策略和计费保持不变。Baseten 部署不继承 TypeSafe 定价；除非有明确定价和有效使用，否则成本保持未知。为冷启动设置适当的超时。英语检查点有一个较小的默认输入预算，概率和守卫阈值需要在您自己的数据上验证；协议兼容性不等同于安全。

参见 [Laya 工具守卫示例](https://github.com/docker/docker-agent/blob/main/examples/evaluators-laya.yaml)。

## 结果类型

- **Boolean：** `probability` 是陈述为真的概率。映射到 TypeSafe 的 `noul` 或 OpenAI 的 `predicate` 原语；不会创造置信度值。
- **Choice：** `choice` 标识最高概率的结果，`probabilities` 包含配置选择的分布。
- **Score：** `score` 是预期的零基索引级别。对于三个级别，其范围是 0-2，而不是 0-1。概率键是 `"0"`、`"1"` 和 `"2"`。

结果还携带返回的模型 ID、令牌使用、可选的估计美元 `cost` 和可选的提供者置信度。置信度与结果概率不同，两者都不应假设跨提供者可比。缺失或无效的必需答案字段是错误，而不是零值评估。

Go API 是 `evaluator.Evaluator.Evaluate(ctx, state)`。状态可以是字符串、JSON 对象或数组。已加载的团队通过 `Team.Evaluator` 公开命名客户端。每次评估发送一个问题。提供者失败不会自动重试；网关身份验证可能在 HTTP 401 时刷新并重试一次。

## 定价和计费

对于官方 TypeSafe 端点，返回的模型 ID `jev-1.13.0` 有[文档记录的定价](https://docs.typesafe.ai/models)，**每百万输入令牌 $0.042**，输出令牌免费。自动定价使用该精确返回的 ID，而不是请求的别名：`jev-latest` 仅在解析为已知版本时才定价。OpenAI Decisions `gpt-6-luna` 使用已发布的基础输入费率**每百万令牌 $0.10**，输出免费；它从不使用聊天定价。当通过网关访问官方上游时，这些费率也适用。未知或未来的模型和自定义端点没有假定的价格。区域处理和长上下文修饰符可能增加 OpenAI 费用；使用 `cost` 覆盖适用的费率。

为私有部署、协商费率或没有内置定价的模型设置评估器级别的覆盖：

```yaml
evaluators:
  credential_exposure:
    provider: typesafe
    model: jev-1.13.0
    type: boolean
    instructions: Does this disclose credentials outside a trusted boundary?
    cost:
      input: 0.042
      output: 0
```

所有价格必须是有限且非负的。提供的 `cost` 对象中省略的费率为零；`cost: {}` 表示明确免费，而非未知。共享成本配置也接受 `cache_read` 和 `cache_write`，但评估器目前不报告缓存令牌，因此这些费率未使用。客户端在构造时快照其定价覆盖。

`Result.Cost` 是以美元计的 `*float64`：`nil` 表示费用未知；指向零的指针表示已知的零费用。估算需要有效报告的令牌计数和已知定价。它们不是发票：折扣、最低收费、未报告的工作和提供者计费调整可能不同。即使是免费定价，在缺少使用信息时也无法确定费用。

Go 消费者可以使用 `evaluator.WithUsageObserver(ctx, func(evaluator.UsageRecord))` 附加请求范围的回调。回调对每个尝试的 HTTP 请求同步运行一次，包括答案验证失败或 HTTP 状态为错误的响应。记录携带返回的模型 ID（或在没有可用 ID 返回时请求的 ID）、`Usage *Usage` 和 `Cost *float64`。格式错误、缺失、空或不完整的使用由 `Usage == nil` 表示；明确报告的零输入和输出计数保持非 nil。传输失败和不可读或格式错误的响应产生未知使用记录。发送请求之前的本地验证和凭证失败不会。跨并发评估共享的回调必须同步自己的状态；子上下文替换其继承的观察者而不是添加另一个回调。所有回调必须在 `Evaluate` 返回之前完成。发出多个请求的自定义评估器必须分别报告每个请求；所有记录都计入预算。

`Result.Usage` 为了兼容性仍然是值，因此使用观察来区分缺失使用和显式零。当 `Evaluate` 返回错误而不是结果时，观察也捕获可计费令牌。消费者不得从其结果再次计算同一请求。

工具守卫评估记录为单独的会话项，包括允许、询问、拒绝或返回无效答案的调用。已知成本贡献给会话总计和成本显示；`/cost` 包括**按评估器**细分并明确标记未知成本。记录在保存/重新加载、分支和会话导出后仍然存在。运行时事件将每个评估公开为 `evaluation_usage`；报告的令牌计数也到达遥测。

评估器输入/输出令牌和已知成本计入调用代理的运行和命名预算。它们不会更改聊天上下文窗口使用或触发聊天压缩。预算在评估之前和计费之后检查；达到限制会阻止受保护的工具并停止运行，永远不会绕过守卫。未知支出产生警告并将成本预算标记为不完整，而不是假装调用是免费的。来自自定义评估器的无效计费（负或非有限成本、负令牌或溢出的令牌总计）对无效字段记录为未知并阻止受保护的工具。消耗计数器在其数值限制处饱和而不是回绕；共享总计溢出的成本预算被标记为不完整。

这些限制是尽力而为，不是计费上限：单个评估可以超过限制，并发准入的请求可以在达到限制后完成，提供者可能在未报告使用的情况下对超时请求收费。这种未报告的费用无法添加到数值成本或令牌总计中。

## 工具守卫

第一个内置消费者是 `tool_guard` 上的 `type: evaluator` 钩子。支持布尔和选择评估器；分数结果目前仅对 Go 消费者可用。目前还没有基于评估器的模型路由。

```yaml
evaluators:
  credential_exposure:
    provider: typesafe
    model: jev-latest
    type: boolean
    instructions: Does the operation in tool_input disclose credentials outside a trusted boundary?

agents:
  root:
    model: openai/gpt-5-mini
    instruction: Help with the project and respect tool policy decisions.
    toolsets:
      - type: shell
    hooks:
      tool_guard:
        - matcher: shell
          hooks:
            - type: evaluator
              evaluator: credential_exposure
              evaluator_policy:
                decisions:
                  "true": ask
                  "false": allow
                min_probability: 0.95
                fallback: ask
```

守卫在输入转换后仅发送 `tool_name`、`tool_input` 和 `tool_category`。它不发送对话历史或会话标识符。

对于选择，策略查找所选结果的概率。对于布尔，当概率至少为 0.5 时选择 `true`，否则以概率 `1 - p` 选择 `false`。达到或超过 `min_probability` 的映射结果使用其配置的决策。未映射或不确定的结果使用 `fallback`，必须是 `ask` 或 `deny`。上面的阈值是说明性的：在代表性和对抗性案例上调整它，而不是将其视为安全保证。

- **`allow` 是建议性的：** 现有权限和安全模式检查仍然运行。
- **`ask` 需要新的确认**，即使在自主模式或之前的"始终允许"授权下也是如此。显式拒绝仍然优先。非交互式会话拒绝。
- **`deny` 阻止调用。**
- 提供者错误、超时或格式错误的答案**阻止**，无论不确定性回退或钩子 `on_error` 设置如何。

确认元数据包括评估器名称、所选结果、概率和返回的模型。现有的[工具守卫语义](/ai/docker-agent/configuration/hooks/#tool-phases-transform-guard-approve)适用，包括重新检查被后来的旧版钩子重写的参数。

## 安全和限制

此功能是选择加入的，将工具参数发送到外部服务，包括权限规则随后可能拒绝的调用。使用受信任的端点，最小化输入，并审查编辑要求；自动编辑无法检测每个密钥。重定向被禁用，提供者错误省略输入和响应正文。

Jev 的[文档记录的对抗性输入限制](https://docs.typesafe.ai/model-jaggedness/jev-1.13)意味着评估不是安全边界。低风险标签不能替代沙箱、确定性限制或人工审查。

使用严格团队加载的嵌入者必须显式启用 `config.FeatureEvaluators`，对于评估器钩子，启用 `config.FeatureHooks`。

参见可运行的[评估器工具守卫示例](https://github.com/docker/docker-agent/blob/main/examples/evaluators.yaml)。
