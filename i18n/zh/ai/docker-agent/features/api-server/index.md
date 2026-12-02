---
title: API 服务器
description: 通过 HTTP API 暴露您的代理，用于程序化访问、Web 前端和集成。
---

# API 服务器

_通过 HTTP API 暴露您的代理，用于程序化访问、Web 前端和集成。_

## 概述

`docker agent serve api` 命令启动一个 HTTP 服务器，通过带有服务器发送事件（SSE）流的 REST 风格 API 暴露您的代理。用它来构建 Web UI、与 CI/CD 管道集成或将代理连接到其他服务。

```bash
# 启动 API 服务器
$ docker agent serve api agent.yaml

# 自定义监听地址
$ docker agent serve api agent.yaml --listen 0.0.0.0:8080 --auth-token "$AGENT_TOKEN"

# 带会话持久化
$ docker agent serve api agent.yaml --session-db ./sessions.db

# 每 10 分钟从 OCI 注册表自动刷新
$ docker agent serve api myorg/coder --pull-interval 10
```

> [!TIP]
> **何时使用 API 服务器与聊天服务器**
>
> 当您想完全控制会话、代理执行、工具调用确认和流式运行时事件时，使用 **API 服务器**——这是 Docker Agent 的原生协议。当您想将 Docker Agent 插入现有的 OpenAI 兼容工具（聊天 UI、IDE 集成、OpenAI SDK 客户端）时，使用[聊天服务器](/ai/docker-agent/features/chat-server/)。

## 端点

所有端点都在 `/api` 前缀下。

### 代理

| 方法   | 路径              | 描述                     |
| ------ | ----------------- | ------------------------ |
| `GET`  | `/api/agents`     | 列出所有可用代理         |
| `GET`  | `/api/agents/:id` | 获取代理的完整配置       |

### 会话

| 方法     | 路径                                | 描述                                             |
| -------- | ----------------------------------- | ------------------------------------------------ |
| `GET`    | `/api/sessions`                     | 列出所有会话。传递 `?active=true` 只返回附加到此服务器的运行时 |
| `POST`   | `/api/sessions`                     | 创建新会话。接受可选的 `title` 字段              |
| `GET`    | `/api/sessions/:id`                 | 通过 ID 获取会话（消息、令牌、权限）              |
| `GET`    | `/api/sessions/:id/status`          | 轻量级运行时状态（流式、标题、代理、令牌）        |
| `GET`    | `/api/sessions/:id/snapshot`        | 一次调用中的完整状态用于无间隙重同步              |
| `GET`    | `/api/sessions/:id/events`          | 实时会话事件流（SSE）带序列号和重放              |
| `DELETE` | `/api/sessions/:id`                 | 删除会话                                         |
| `PATCH`  | `/api/sessions/:id/title`           | 更新会话标题                                     |
| `POST`   | `/api/sessions/:id/fork`            | 在用户消息处分叉会话                             |
| `POST`   | `/api/sessions/:id/messages`        | 直接向会话历史追加消息（绕过模型）                |
| `POST`   | `/api/sessions/:id/resume`          | 恢复暂停的会话（工具确认后）                     |
| `POST`   | `/api/sessions/:id/tools/toggle`    | 切换自动批准（YOLO）模式                         |
| `POST`   | `/api/sessions/:id/steer`           | 向运行中的回合注入消息（抢占当前）               |
| `POST`   | `/api/sessions/:id/followup`        | 在当前回合完成后排队消息                         |
| `GET`    | `/api/sessions/:id/models`          | 列出会话当前代理可用的模型                       |

### 代理执行

| 方法   | 路径                                       | 描述                                                                   |
| ------ | ------------------------------------------ | ---------------------------------------------------------------------- |
| `POST` | `/api/sessions/:id/agent/:agent`           | 为会话运行根代理（SSE 流）                                             |
| `POST` | `/api/sessions/:id/agent/:agent/:name`     | 运行特定命名代理（SSE 流）                                             |
| `GET`  | `/api/agents/:id/:agent_name/tools/count`  | 计算当前对 `:agent_name` 可用的工具数量                                |

**路径参数：**

- **`:agent`** — 代理标识符，是**配置文件名去掉 `.yaml` 扩展名**。
- **`:name`** _(可选)_ — 多代理配置中定义的特定子代理的名称。

### 健康检查

| 方法   | 路径        | 描述                               |
| ------ | ----------- | ---------------------------------- |
| `GET`  | `/api/ping` | 健康检查——返回 `{"status": "ok"}` |

## 流式响应

代理执行端点（`POST /api/sessions/:id/agent/:agent`）返回**服务器发送事件（SSE）**。请求体是带有 `messages` 数组和可选 `model` 字段的 JSON 对象。

```bash
# 发送消息并流式传输响应
$ curl -N -X POST http://localhost:8080/api/sessions/$SID/agent/my-agent \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role": "user", "content": "Hello!"}]}'

# 响应（SSE 流）：
data: {"type":"stream_started","session_id":"...","agent_name":"root"}
data: {"type":"agent_choice","content":"Hello! How","agent_name":"root"}
data: {"type":"agent_choice","content":" can I help","agent_name":"root"}
data: {"type":"agent_choice","content":" you today?","agent_name":"root"}
data: {"type":"stream_stopped","session_id":"...","agent_name":"root"}
```

事件类型包括：

- `stream_started` / `stream_stopped` — 代理执行生命周期
- `agent_choice` — 流式文本内容（部分响应）
- `agent_choice_reasoning` — 流式推理内容
- `partial_tool_call` — 流式工具调用参数
- `tool_call` — 代理请求工具执行
- `tool_call_output` — 运行中工具的流式输出
- `tool_call_confirmation` — 等待用户批准的工具调用
- `tool_call_response` — 工具执行结果
- `error` — 执行期间的错误

## 典型工作流

1. **列出代理** — `GET /api/agents` 发现可用代理
2. **创建会话** — `POST /api/sessions` 开始对话
3. **发送消息** — `POST /api/sessions/:id/agent/:agent` 带用户消息
4. **流式响应** — 在代理处理时读取 SSE 事件
5. **处理确认** — 如果工具调用需要批准，`POST /api/sessions/:id/resume`
6. **继续** — 向同一会话发送后续消息

## HTTP 安全性

REST API 使用 Fetch Metadata 和 Origin 检查拒绝跨源浏览器请求。JSON 端点需要 `Content-Type: application/json`；表单和 `text/plain` 体被 HTTP 415 拒绝。

未经身份验证的 TCP 监听器只接受回环 IP 地址和 Host 头中的 `localhost` 以防止 DNS 重绑定。所有非回环 TCP 监听器需要 `--auth-token`；客户端必须发送 `Authorization: Bearer <token>`。

### 使用 CLI 连接

使用 `--remote-auth-token` 与 `run --remote`，或设置 `DOCKER_AGENT_REMOTE_AUTH_TOKEN` 以避免将令牌放在命令行参数中。

```bash
$ export DOCKER_AGENT_REMOTE_AUTH_TOKEN='<server-token>'
$ docker agent run --remote https://agent.example.com agent.yaml
```

## CLI 标志

```bash
docker agent serve api <agent-file>|<agents-dir> [flags]
```

有关所有标志、默认值和共享运行时选项，请参阅 [CLI 参考](/ai/docker-agent/features/cli/#docker-agent-serve-api)。

| 标志                       | 默认值             | 描述                                                                                                |
| -------------------------- | ------------------ | --------------------------------------------------------------------------------------------------- |
| `-l, --listen <addr>`      | `127.0.0.1:8080`   | 监听地址。                                                                                          |
| `--auth-token <token>`     | （无）             | 要求 `Authorization: Bearer <token>` 用于 API 请求。非回环 TCP 监听器必需。                         |
| `--max-request-size <bytes>` | `1048576` (1 MiB) | 最大请求体大小。                                                                                    |
| `--session-workingdir-root <path>` | （无）     | 将通过 `POST /api/sessions` 创建的会话的 `working_dir` 限制在此目录及其后代。                       |
| `-s, --session-db <path>`  | `session.db`       | SQLite 会话数据库的路径。                                                                           |
| `--pull-interval <minutes>`| `0`                | 定期重新拉取 OCI/URL 引用并刷新代理定义。`0` 禁用自动拉取。                                         |

## 会话持久化

会话存储在 SQLite 数据库中（默认：当前目录中的 `session.db`）。这意味着：

- 会话在服务器重启后仍然存在
- 多个服务器实例可以共享数据库
- 使用 `--session-db` 指定自定义路径

## 工具调用批准

默认情况下，工具调用需要批准。在 API 工作流中：

1. 代理进行工具调用 → 服务器发出 `tool_call_confirmation` 事件
2. 客户端审查并发送 `POST /api/sessions/:id/resume` 带决定
3. 执行根据批准/拒绝继续

使用 `POST /api/sessions/:id/tools/toggle` 切换自动批准以用于自动化工作流。

## 使用 `--listen` 驱动运行中的 TUI {#listen}

同一个会话 API 可以由**交互式运行**暴露，以便外部进程可以驱动它——发送后续提示、观察进度、读取标题——而无需抓取终端。启动正常运行并添加 `--listen`：

```bash
# 在 TCP 端口上暴露此运行的控制平面...
$ docker agent run agent.yaml --listen 127.0.0.1:8080

# ...或在 unix 套接字上（无需分配端口；访问由文件权限门控）
$ docker agent run agent.yaml --listen unix:///tmp/my-run.sock
```

## 会话事件流和重新连接

Go 远程客户端从最后收到的 ID 重新连接序列化的 `/events` 流。在重放间隙后，远程 TUI 等待空闲快照并通过消息 ID 恢复丢失的纯助手文本。

`GET /api/sessions/:id/events` 是会话运行时事件的**服务器发送事件**流。与代理执行端点返回的每请求流不同，它是会话范围的，在回合之间存活。

### 无间隙重新连接

`GET /api/sessions/:id/snapshot` 在一个响应中返回会话的完整状态——存储的字段（消息、令牌、权限）、实时运行时状态（`streaming`、当前 `agent`）和 `last_event_seq`：最近事件的序列号。

```bash
# 1. 读取完整状态和它对应的流位置。
$ SEQ=$(curl -s http://127.0.0.1:8080/api/sessions/$SID/snapshot | jq .last_event_seq)

# 2. 跟踪该点之后发生的所有事情（重放两次调用之间发生的任何事情）。
$ curl -N "http://127.0.0.1:8080/api/sessions/$SID/events?since=$SEQ"
```

## 会话分叉

`POST /api/sessions/:id/fork` 创建一个新会话，其历史是父会话到（但**不包括**）指定用户消息的副本。

**请求体：**

```json
{ "user_message_index": 1 }
```

## 幂等后续

`POST /api/sessions/:id/followup` 接受可选的 `Idempotency-Key` 头，使请求在网络超时后可以安全重试。

```bash
$ curl -X POST http://127.0.0.1:8080/api/sessions/$SID/followup \
    -H 'Content-Type: application/json' \
    -H 'Idempotency-Key: 7f3a-...' \
    -d '{"messages":[{"content":"Ship it"}]}'
# => {"status":"queued_streaming","duplicate":false}
```

> [!NOTE]
> **另请参阅**
>
> 对于交互式使用，请参阅[终端 UI](/ai/docker-agent/features/tui/)。对于代理到代理通信，请参阅 [A2A 协议](/ai/docker-agent/features/a2a/)和 [ACP](/ai/docker-agent/features/acp/)。对于 MCP 集成，请参阅 [MCP 模式](/ai/docker-agent/features/mcp-mode/)。对于 OpenAI 兼容的聊天补全 API，请参阅[聊天服务器](/ai/docker-agent/features/chat-server/)。
