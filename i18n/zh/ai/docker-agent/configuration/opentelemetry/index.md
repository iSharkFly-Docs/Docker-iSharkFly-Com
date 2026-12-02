---
title: OpenTelemetry 追踪
description: 将 Docker Agent 追踪导出到任何 OTLP 后端，包括 Langfuse 和 LangSmith，用于调试代理工作流。
---

# OpenTelemetry 追踪

_Docker Agent 可以将代理运行的 OpenTelemetry 追踪导出到任何 OTLP/HTTP 后端。这与[产品分析遥测](/ai/docker-agent/configuration/telemetry/)是分开的，通过 `--otel` 标志选择加入。_

启用后，Docker Agent 会发出遵循 [OpenTelemetry 语义约定](https://opentelemetry.io/docs/specs/semconv/gen-ai/) 的 OpenTelemetry GenAI（`gen_ai.*`）和 MCP（`mcp.*`）跨度。跨度涵盖代理轮次、模型调用（带有令牌使用和成本属性）、工具调用、MCP 客户端/服务器活动、子代理交接和提供者回退。W3C `traceparent` 上下文会传播，因此整个运行呈现为单个连接的追踪树。

## 启用

```bash
docker agent run agent.yaml --otel
```

如果没有配置导出器端点，跨度会作为空操作在本地记录。要将它们发送到某处，请设置下面描述的标准 OTLP 环境变量。

## 配置

Docker Agent 读取标准 OTLP 环境变量：

| 变量 | 用途 |
| --- | --- |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | 基础 OTLP/HTTP 端点。信号子路径（`/v1/traces`、`/v1/metrics`、`/v1/logs`）会自动追加。 |
| `OTEL_EXPORTER_OTLP_HEADERS` | 以逗号分隔的 `key=value` 头，随每个导出请求发送（例如，`Authorization` 头）。 |
| `OTEL_RESOURCE_ATTRIBUTES` | 合并到每个跨度的额外资源属性。 |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | 设置为 `true` 以将提示和响应消息内容捕获为跨度属性。默认关闭。 |

> [!NOTE]
> **基础端点，而非完整信号 URL**
>
> 将 `OTEL_EXPORTER_OTLP_ENDPOINT` 设置为**基础**端点（例如 `https://cloud.langfuse.com/api/public/otel`）。Docker Agent 会为您追加 `/v1/traces`，与 Langfuse 和 LangSmith 文档记录的值匹配。也接受裸 `host:port`，会添加 `https://`（localhost 使用 `http://`）。

> [!WARNING]
> **消息内容可能包含敏感数据**
>
> `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` 默认关闭，因为聊天历史通常包含个人身份信息、机密和内部文档。仅在导出该内容可接受的后端和环境中启用它。

## 后端

协议支持是 HTTP 上的 OTLP（`http/protobuf`）。目前不支持 gRPC 端点。

### Langfuse

[Langfuse](https://langfuse.com) 公开 OTLP 端点，使用从项目的公钥和私钥构建的 HTTP Basic 认证进行身份验证。

```bash
# "public_key:secret_key" 的 Base64
LANGFUSE_AUTH=$(echo -n "pk-lf-...:sk-lf-..." | base64)

export OTEL_EXPORTER_OTLP_ENDPOINT="https://cloud.langfuse.com/api/public/otel"
export OTEL_EXPORTER_OTLP_HEADERS="Authorization=Basic ${LANGFUSE_AUTH}"

docker agent run agent.yaml --otel
```

区域和自托管主机使用相同的 `/api/public/otel` 基础路径：

| 区域 | 端点 |
| --- | --- |
| 欧盟 | `https://cloud.langfuse.com/api/public/otel` |
| 美国 | `https://us.cloud.langfuse.com/api/public/otel` |
| 自托管（>= v3.22.0） | `http://localhost:3000/api/public/otel` |

### LangSmith

[LangSmith](https://docs.langchain.com/langsmith/trace-with-opentelemetry) 使用 `x-api-key` 头进行身份验证（原始 API 密钥，没有 `Basic`/`Bearer` 前缀）。可选的 `Langsmith-Project` 头将追踪路由到命名项目。

```bash
export OTEL_EXPORTER_OTLP_ENDPOINT="https://api.smith.langchain.com/otel"
export OTEL_EXPORTER_OTLP_HEADERS="x-api-key=<your-api-key>,Langsmith-Project=<project>"

docker agent run agent.yaml --otel
```

### OpenTelemetry Collector

任何 OTLP/HTTP 收集器（OpenTelemetry Collector、Grafana Alloy、Jaeger 等）都可以通过指向其基础端点工作：

```bash
export OTEL_EXPORTER_OTLP_ENDPOINT="http://localhost:4318"
docker agent run agent.yaml --otel
```

> [!NOTE]
> **Langfuse 和 LangSmith 仅接收追踪**
>
> 两个后端只接受追踪信号。Docker Agent 还在同一端点连接指标和日志导出器，因此它们的定期导出会对仅追踪的后端返回 `404`。这对追踪无害，但会出现在调试日志中。如果您还想要指标和日志，请将完整的 OTLP 收集器指向该端点。

## Schema URL

每个 OTLP 导出 — 追踪、指标和日志 — 都携带一个资源 `schema_url`，声明资源属性遵循的[语义约定](https://opentelemetry.io/docs/specs/semconv/)版本。Docker Agent 发出：

```text
https://opentelemetry.io/schemas/1.43.0
```

该 URL 解析为已发布的 [1.43.0 架构](https://opentelemetry.io/schemas/1.43.0)，标识数据生成时使用的约定。Docker Agent 在自己的追踪器、指标器或日志记录器作用域上不设置架构 URL，因此它们的检测作用域 `schema_url` 字段为空。捆绑的检测可以设置一个 — ADK 追踪器（`gcp.vertex.agent`，在服务 A2A 时激活）在其作用域上声明 `1.36.0`。非空作用域 `schema_url` 仅适用于该作用域的数据，与资源 `schema_url` 无关。

对于大多数消费者，这是透传元数据：接收或转发 OTLP 的收集器和后端在版本升级时不需要更改。模式感知消费者可以使用 URL 在约定版本之间转换遥测数据。

> [!NOTE]
> **验证或转换架构的管道**
>
> 如果您的管道针对允许列表检查架构 URL 或从捆绑的架构定义转换遥测数据（例如 Collector 的架构处理器），请在升级 Docker Agent 时将 `1.43.0` 添加到其支持的版本 — 在 OTel SDK 1.45 迁移之前，Docker Agent 发出 `https://opentelemetry.io/schemas/1.41.0`。在从 `1.41.0` 迁移到 `1.43.0` 的过程中，没有已发布的架构转换适用于 Docker Agent 遥测：`1.42.0` 架构唯一的转换是重命名 Docker Agent 不发出的 `v8js` 指标，`1.43.0` 没有列出转换。

## 本地检查追踪

使用 `--debug` 将遥测活动打印到调试日志（默认为 `~/.cagent/cagent.debug.log`），而无需设置后端：

```bash
docker agent run agent.yaml --otel --debug
```
