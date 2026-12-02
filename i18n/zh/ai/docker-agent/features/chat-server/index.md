---
title: 聊天服务器
description: 通过 OpenAI 兼容的聊天补全 API 暴露您的代理，以便任何已经支持 OpenAI 的工具都可以驱动 Docker Agent 代理。
---

# 聊天服务器

_通过 OpenAI 兼容的聊天补全 API 暴露您的代理，以便任何已经支持 OpenAI 的工具都可以驱动 Docker Agent 代理。_

## 概述

`docker agent serve chat` 命令启动一个 HTTP 服务器，通过 `/v1/chat/completions` 和 `/v1/models` 上的 **OpenAI 兼容聊天补全 API** 暴露一个或多个代理。任何已经支持 OpenAI 协议的客户端——例如 [Open WebUI](https://github.com/open-webui/open-webui)、`curl`、OpenAI Python SDK 或 LangChain——都可以驱动 Docker Agent 代理，无需任何自定义集成。

```bash
# 单个代理——暴露为模型 `root`
$ docker agent serve chat agent.yaml

# 多代理配置——团队中的每个代理都成为一个模型
$ docker agent serve chat ./team.yaml

# 从多代理配置中选择特定代理
$ docker agent serve chat ./team.yaml --agent reviewer

# 直接从注册表运行代理
$ docker agent serve chat myorg/agent:tag --listen 127.0.0.1:9090

# 要求 Bearer 令牌，从环境变量获取
$ docker agent serve chat agent.yaml --api-key-env CHAT_BEARER_TOKEN
```

> [!TIP]
> **何时使用聊天服务器与 API 服务器**
>
> 当您想将 Docker Agent 插入现有的 OpenAI 兼容工具（聊天 UI、IDE 集成、OpenAI SDK 客户端）时，使用**聊天服务器**。当您想完全控制会话、代理执行、工具调用确认和流式运行时事件时，使用 [API 服务器](/ai/docker-agent/features/api-server/)。

## 端点

OpenAI 兼容端点位于 `/v1` 前缀下，以匹配 OpenAI API 表面。OpenAPI 规范在顶级提供，因此可以在无需身份验证的情况下发现。

| 方法   | 路径                   | 描述                                                           |
| ------ | ---------------------- | -------------------------------------------------------------- |
| `GET`  | `/v1/models`           | 列出此服务器作为模型暴露的代理                                 |
| `POST` | `/v1/chat/completions` | 发送消息并接收补全（常规或流式）                               |
| `GET`  | `/openapi.json`        | 聊天服务器的 OpenAPI 规范                                      |

`POST /v1/chat/completions` 中的模型标识符是**代理名称**。对于单代理配置，通常是 `root`；对于多代理配置，每个命名代理都成为自己的可选模型。

## 快速开始

```bash
# 1. 启动服务器
$ docker agent serve chat agent.yaml
Listening on 127.0.0.1:8083
OpenAI-compatible chat completions endpoint: http://127.0.0.1:8083/v1/chat/completions

# 2. 列出暴露的代理（模型）
$ curl http://127.0.0.1:8083/v1/models
{"object":"list","data":[{"id":"root","object":"model","owned_by":"docker-agent"}]}

# 3. 发送聊天请求
$ curl http://127.0.0.1:8083/v1/chat/completions \
    -H 'Content-Type: application/json' \
    -d '{
      "model": "root",
      "messages": [{"role": "user", "content": "Hello!"}]
    }'
```

### 流式传输

在请求体中设置 `"stream": true` 以接收 OpenAI 格式 `chat.completion.chunk` 增量的服务器发送事件（SSE）流：

```bash
$ curl -N http://127.0.0.1:8083/v1/chat/completions \
    -H 'Content-Type: application/json' \
    -d '{
      "model": "root",
      "stream": true,
      "messages": [{"role": "user", "content": "Stream a poem"}]
    }'
```

### 从 OpenAI Python SDK 驱动它

因为传输格式是 OpenAI 兼容的，所以将任何 OpenAI 客户端指向聊天服务器的 `base_url` 并使用代理名称作为模型：

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:8083/v1",
    api_key="not-needed-when-no-api-key-flag",  # SDK 需要，如果没有身份验证则忽略
)

resp = client.chat.completions.create(
    model="root",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(resp.choices[0].message.content)
```

## 服务器端对话缓存

默认情况下，服务器是**无状态的**：每个请求必须包含完整的消息历史，与 OpenAI 的 API 完全一样。通过将 `--conversations-max` 设置为正值来启用服务器端缓存，然后在每个请求上发送稳定的 `X-Conversation-Id` 头：

```bash
$ docker agent serve chat agent.yaml --conversations-max 100 --conversation-ttl 30m
```

```bash
$ curl http://127.0.0.1:8083/v1/chat/completions \
    -H 'Content-Type: application/json' \
    -H 'X-Conversation-Id: my-thread-1' \
    -d '{
      "model": "root",
      "messages": [{"role": "user", "content": "Remember my name is Alice"}]
    }'

$ curl http://127.0.0.1:8083/v1/chat/completions \
    -H 'Content-Type: application/json' \
    -H 'X-Conversation-Id: my-thread-1' \
    -d '{
      "model": "root",
      "messages": [{"role": "user", "content": "What is my name?"}]
    }'
```

缓存的对话在 `--conversation-ttl` 不活动后被驱逐，或者当缓存达到 `--conversations-max` 条目时（最旧的条目首先被驱逐）。

### 故障安全缓存

当代理执行失败时——例如因为模型返回错误或 `--request-timeout` 中断了运行——对话缓存**不会更新**。服务器在处理每个请求之前克隆缓存的会话，只有当代理运行成功完成时才提交更新的会话。

服务器在发送最终 JSON 响应或终端 SSE 事件（错误、完成原因、使用情况和 `[DONE]`）之前提交或回滚回合并释放对话。然后具有相同 `X-Conversation-Id` 的后续请求可以继续。与活动运行重叠的请求会收到 `409 Conflict`。

报告的执行失败使缓存历史保持不变，因此使用相同 `X-Conversation-Id` 的重试从最后一次成功的回合开始。这不会撤消工具的副作用。

成功的运行即使写入其响应失败或客户端断开连接也会被提交。如果响应丢失、在传输中超时或不完整，客户端可能不知道回合是否成功。重试可以再次执行回合及其工具；对话 ID 不是幂等键，服务器不保证精确一次执行。

## 身份验证

聊天服务器默认绑定到回环地址。非回环的 `--listen` 地址需要 `--api-key`、`--api-key-env` 或明确的 `--insecure-no-auth` 覆盖。由 `--api-key-env` 选择的环境变量必须已设置且非空。

要要求 Bearer 令牌，传递 `--api-key`（字面值）或 `--api-key-env`（包含该值的环境变量名称）：

```bash
$ docker agent serve chat agent.yaml --api-key-env CHAT_BEARER_TOKEN
```

然后客户端必须在每个对 `/v1/*` 的请求上发送 `Authorization: Bearer <token>` 头。一旦设置了密钥，`/v1/models` 和 `/v1/chat/completions` 都受保护。

> [!WARNING]
> **公开暴露**
>
> 默认监听地址是 `127.0.0.1:8083`。除非提供 `--api-key`、`--api-key-env` 或 `--insecure-no-auth`，否则非回环绑定会被拒绝。仅在受信任的身份验证边界后面使用不安全覆盖。

## 工具安全性

聊天服务器按以下顺序解析其安全策略：`--safety`、代理配置、运行时配置，然后是 `restricted`。缓存的对话保留其先前策略和服务器策略中更严格的一个，因此在服务器策略变得更严格后，继续不能重新获得权限。

## CORS

CORS 默认**禁用**。要允许基于浏览器的客户端调用服务器，将 `--cors-origin` 设置为应该允许的确切来源（方案 + 主机 + 端口）：

```bash
$ docker agent serve chat agent.yaml --cors-origin https://my-ui.example.com
```

## CLI 标志

```bash
docker agent serve chat <agent-file>|<registry-ref> [flags]
```

有关所有标志、默认值和共享运行时选项，请参阅 [CLI 参考](/ai/docker-agent/features/cli/#docker-agent-serve-chat)。

> [!NOTE]
> **`--max-request-size` 的作用和限制**
>
> 这是对一个序列化入站 HTTP 请求体的有限、进程范围的上限——它不是模型上下文窗口限制，增加它不会增加提供商/模型接受的内容或本地附件/提示文件可以有多大。更大的上限也意味着服务器为来自未经身份验证或恶意客户端的每个请求缓冲更多内存，因此要根据您的部署暴露程度权衡这一点。如果反向代理或网关位于此服务器前面，它可能会强制执行自己的、更低的上限，而不管此标志如何。有关完整诊断，请参阅[故障排除：HTTP 413](/ai/docker-agent/guides/troubleshooting/#http-413-request-body-too-large)。

## 图像输入

消息可以在 `text` 旁边包含 OpenAI 风格的 `image_url` 内容部分：

```json
{"type": "image_url", "image_url": {"url": "data:image/png;base64,..."}}
```

`data:` URL 将图像字节直接嵌入 JSON 体中，因此其 base64 编码大小与任何其他请求内容一样计入上面的 `--max-request-size`。远程 `http(s)://` URL 被传递到所选模型提供商，而不是由聊天服务器本身获取——它是否工作取决于该提供商和模型：有些直接接受远程 URL，其他只接受 `data:` URL，没有图像支持的提供商/模型会丢弃该部分。不要假设远程图像 URL 会被普遍获取或渲染；请针对您配置的特定提供商/模型进行验证。

## Open WebUI 集成

Open WebUI 可以与任何 OpenAI 兼容端点通信。要插入 Docker Agent：

1. 启动聊天服务器，可选择带身份验证：

    ```bash
    $ docker agent serve chat agent.yaml \
        --listen 127.0.0.1:8083 \
        --cors-origin http://localhost:3000 \
        --api-key-env OPEN_WEBUI_TOKEN
    ```

2. 在 Open WebUI 中，添加 OpenAI 兼容连接：

    - **API 基础 URL：** `http://127.0.0.1:8083/v1`
    - **API 密钥：** `OPEN_WEBUI_TOKEN` 的值

3. 您配置中的每个代理都显示为可选模型。

> [!NOTE]
> **另请参阅**
>
> 有关 Docker Agent 原生 HTTP API（会话、工具调用确认、运行时事件），请参阅 [API 服务器](/ai/docker-agent/features/api-server/)。有关完整的 CLI 标志文档，请参阅 [CLI 参考](/ai/docker-agent/features/cli/#docker-agent-serve-chat)。
