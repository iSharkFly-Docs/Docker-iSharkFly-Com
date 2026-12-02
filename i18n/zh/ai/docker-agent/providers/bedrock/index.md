---
title: AWS Bedrock
description: 通过 AWS 基础设施访问 Claude、Nova、Llama 等模型，具备企业级安全性和合规性。
---

# AWS Bedrock

_通过 AWS 基础设施访问 Claude、Nova、Llama 等模型，具备企业级安全性和合规性。_

## 先决条件

- 在您所在区域启用了 Bedrock 的 AWS 账户
- 在 [Bedrock 控制台](https://console.aws.amazon.com/bedrock/)中授予模型访问权限（某些模型需要批准）
- 配置 AWS 凭据（见下方身份验证）

## 配置

```yaml
models:
  bedrock-claude:
    provider: amazon-bedrock
    model: global.anthropic.claude-sonnet-5
    max_tokens: 64000
    provider_opts:
      region: us-east-1
```

## 身份验证

### 选项 1：Bedrock API 密钥（最简单）

```bash
export AWS_BEARER_TOKEN_BEDROCK="your-key"
```

```yaml
models:
  bedrock:
    provider: amazon-bedrock
    model: global.anthropic.claude-sonnet-5
    token_key: AWS_BEARER_TOKEN_BEDROCK # 环境变量名称
    provider_opts:
      region: us-east-1
```

### 选项 2：AWS 凭据（默认）

使用标准 AWS SDK 凭据链：环境变量 → 共享凭据 → 配置 → IAM 角色。

```yaml
models:
  bedrock:
    provider: amazon-bedrock
    model: global.anthropic.claude-sonnet-5
    provider_opts:
      profile: my-aws-profile
      region: us-east-1
```

### 使用 IAM 角色假设

```yaml
models:
  bedrock:
    provider: amazon-bedrock
    model: global.anthropic.claude-sonnet-5
    provider_opts:
      role_arn: "arn:aws:iam::123456789012:role/BedrockAccessRole"
      external_id: "my-external-id"
```

## 提供商选项

| 选项                     | 类型   | 默认值                | 描述                          |
| ------------------------ | ------ | ---------------------- | ------------------------------------ |
| `region`                 | string | us-east-1              | AWS 区域                           |
| `profile`                | string | —                      | AWS 配置文件名称                     |
| `role_arn`               | string | —                      | 用于角色假设的 IAM 角色 ARN         |
| `role_session_name`      | string | docker-agent-bedrock-session | 假设角色的会话名称        |
| `external_id`            | string | —                      | 角色假设的外部 ID      |
| `endpoint_url`           | string | —                      | 自定义端点（VPC/测试）        |
| `interleaved_thinking`   | bool   | auto                   | 允许工具调用之间的推理（Claude）；在 Claude 模型上设置思考预算时自动启用；自动添加所需的 beta 头 |
| `disable_prompt_caching` | bool   | false                  | 禁用自动提示缓存     |

## 推理配置文件

推理配置文件将请求路由到该配置文件支持的区域：

| 前缀    | 路由到                                |
| --------- | ---------------------------------------- |
| `global.` | 支持的商业 AWS 区域         |
| `us.`     | 仅美国区域                          |
| `eu.`     | 支持的欧洲区域               |
| `apac.`   | 仅亚太区域                |

> [!TIP]
> **推理配置文件**
>
> 从该模型 AWS 卡上的集合中选择精确的配置文件；前缀可用性因模型而异。仅路由前缀不能建立 GDPR 合规性。

## Bedrock 上的 Claude：传输和限制

Docker Agent 在 Bedrock 运行时调用 **`ConverseStream`**。此集成未连接原生 Mantle、InvokeModel、Bedrock Messages 和 AWS 上的 Claude Platform。自定义端点不会切换运行时客户端的 API。

[Mythos 5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-mythos-5.html) 仅支持 Mantle，在运行时/Converse 上明确不支持。[Mythos 5.1](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-mythos-5-1.html) 在运行时有文档记录，有受限访问，不是 Mantle。供应商支持并不意味着此客户端的完整 5.x 兼容性工作已发布。

[AWS 压缩](https://docs.aws.amazon.com/bedrock/latest/userguide/claude-messages-compaction.html)对 `compact-2026-01-12` 和 `compact-2026-09-04` 都需要 InvokeModel；两者都不能通过 Converse 工作。Haiku 5.5、Opus 5/5.5 和 Sonnet 5/5.5 卡记录了后者；Fable 5/5.1 和 Mythos 5.1 卡不记录压缩。当前客户端也不连接 Claude API 缓存诊断、服务器端回退或原生 JSON 模式结构化输出。一般 Bedrock 功能声明不覆盖特定模型卡。

有关日期化的九模型证据矩阵、精确的卡来源 ID、结构化输出限制和账户先决条件，请参阅 [Claude 访问路径](/ai/docker-agent/providers/anthropic/#claude-access-paths)。在此审计中，一般配置文件表中的 `apac.` 不是记录的 Claude 5.x 配置文件；不要通过复制前缀生成 ID。

## 思考预算（Bedrock 上的 Claude）

Bedrock Claude 模型支持扩展思考 — 模型产生响应之前的内部推理阶段。将 `thinking_budget` 设置为令牌计数（1024–32768）或自动映射的努力级别字符串：

| 努力级别 | 令牌预算 |
| ------------ | ------------ |
| `minimal`    | 1,024        |
| `low`        | 2,048        |
| `medium`     | 8,192        |
| `high`       | 16,384       |
| `xhigh`/`max`| 32,768       |

```yaml
models:
  bedrock-claude-thinking:
    provider: amazon-bedrock
    model: global.anthropic.claude-sonnet-5
    thinking_budget: 8192   # 令牌，或使用努力字符串如 "medium"
    max_tokens: 16384       # 必须 > thinking_budget
    provider_opts:
      region: us-east-1
```

`thinking_budget` 必须 ≥ 1024 且小于 `max_tokens`。超出此范围的值会记录警告并被忽略。

### 自适应思考（Opus 4.6+）

较新的 Claude Opus 模型（4.6、4.7、4.8）**拒绝基于令牌的思考** — Bedrock 返回 `ValidationException` 要求 `thinking.type=adaptive`。对于这些模型，使用自适应思考：

```yaml
models:
  bedrock-opus-adaptive:
    provider: amazon-bedrock
    model: global.anthropic.claude-opus-4-8
    thinking_budget: adaptive/high   # adaptive | adaptive/low | adaptive/medium | adaptive/high | adaptive/xhigh | adaptive/max
    provider_opts:
      region: us-east-1
```

Docker Agent 识别这些模型（包括 Bedrock 风格的 ID），并透明地将配置的令牌预算或努力级别强制转换为自适应思考，记录警告 — 因此 Opus 4.8 上的 `thinking_budget: 32768` 不会失败，但 `adaptive` 或 `adaptive/<effort>` 是推荐的配置。在仍使用基于令牌思考的旧模型上（如 Sonnet 4.5），`adaptive` 按原样转发并被 Bedrock 拒绝 — 在那里改用令牌计数或努力级别。

> [!NOTE]
> **Temperature 和 top_p**
>
> Bedrock Claude 在扩展思考激活时抑制 `temperature` 和 `top_p` — Anthropic 内部需要 `temperature=1.0`。

### Claude 5.x 模型

[Anthropic 提供商指南](/ai/docker-agent/providers/anthropic/#claude-5x-models)中列出的九个 Claude 5.x 模型在 Bedrock 上遵循相同的规则，包括 Bedrock 风格的 ID（如 `us.anthropic.claude-sonnet-5-5-v1:0`）：

- 努力级别和 `adaptive` 作为自适应思考发送。整数令牌预算变成带有模型默认努力的自适应思考。
- `temperature`、`top_p` 和 `top_k` 从不发送。
- `thinking_budget: none` 在 Haiku 5.5、Opus 5 和 Sonnet 5 上发送 `thinking: {"type": "disabled"}`。其他六个获得带有 `low` 努力的自适应思考和启动警告。
- 推理块按 Bedrock 返回的顺序存储和重放：签名思考（包括仅签名思考，这些模型上的默认显示）、编辑的思考以及它们周围的文本和工具调用。如果消息在收到后更改但其推理没有更改（例如清理的工具名称或编辑的工具参数），其记录的推理仍然在其原始位置重放，当前文本和工具调用被替换。如果推理本身更改，则不带它发送，日志中有警告；在下一个请求继续的工具循环内部，思考开启，请求被拒绝，新用户回合开始新循环。旧版本保存的会话保持该扁平化重放；旧版本忽略存储的块。
- Mythos 5 在启动时被拒绝：AWS 仅通过 Bedrock Mantle 提供服务，Docker Agent 不支持。使用在 Converse 上可用的 Mythos 5.1，或使用 Claude API。

> [!NOTE]
> **尚未实时验证**
>
> `disabled` 值遵循 Claude Messages 合同；尚未针对实时 Bedrock Converse 验证。

## 交错思考（Bedrock 上的 Claude）

交错思考让模型在工具调用之间推理，而不仅仅是在开始时。这对复杂的代理任务很有用。与思考预算一起启用它：

```yaml
models:
  bedrock-claude-interleaved:
    provider: amazon-bedrock
    model: global.anthropic.claude-sonnet-5
    thinking_budget: high
    provider_opts:
      region: us-east-1
      # 设置 thinking_budget 时自动启用 interleaved_thinking
```

每当在 Bedrock 托管的 Claude 模型上配置思考预算时，Docker Agent 自动启用 `interleaved_thinking` 并自动添加 `interleaved-thinking-2025-05-14` beta 头。如果您在思考预算激活时设置 `interleaved_thinking: false`，会记录警告，因为没有 beta 头，Bedrock 可能会忽略预算。

有关完整的跨提供商概述，请参阅[思考/推理指南](/ai/docker-agent/guides/thinking/)。

## 提示缓存

在支持的模型上自动启用以减少延迟和成本。系统提示、工具定义和最近的消息以 5 分钟 TTL 缓存。

```bash
# 如需要可禁用
provider_opts:
  disable_prompt_caching: true
```
