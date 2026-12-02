---
title: 故障排除
description: 使用 Docker Agent 时常见问题及其解决方法。
---

# 故障排除

_使用 Docker Agent 时常见问题及其解决方法。_

## 常见错误

### 上下文窗口超出

错误消息：`context_length_exceeded` 或类似消息。

- 在 TUI 中使用 `/compact` 来摘要和减少对话历史
- 在 Agent 配置中设置 `num_history_items` 以限制发送给模型的消息
- 切换到具有更大上下文的模型（Claude Sonnet 4.5 支持 1M token，Gemini 最高支持 2M）
- 将大型任务分解为更小的对话

### 达到最大迭代次数

Agent 在未完成任务的情况下达到了其 `max_iterations` 限制。

- 在 Agent 配置中增加 `max_iterations`（默认无限制，但许多 Agent 设置 20-50）
- 检查 Agent 是否陷入循环（启用 `--debug` 查看工具调用）
- 将复杂任务分解为更小的步骤

### 触发模型回退

当主模型失败时，Docker Agent 自动切换到回退模型。查找日志消息如 `"Switching to fallback model"`。

- **429 错误：** 速率限制——冷却期间继续使用回退
- **5xx 错误：** 服务器问题——首先使用指数退避重试，然后回退
- **4xx 错误：** 客户端错误——直接跳到下一个模型

在 Agent 配置中配置回退行为：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    fallback:
      models: [openai/gpt-5-mini, openai/gpt-4o-mini]
      retries: 2 # 对 5xx 错误每个模型重试次数
      cooldown: 1m # 429 后坚持使用回退多长时间
```

## 缺少凭据或模型错误

当 Docker Agent 在启动时找不到可用模型时，它会快速失败并给出可操作的错误。消息指明确切的下一步。`docker agent doctor` 是查看完整情况的最快方法——哪些提供商有凭据、Docker Model Runner 是否可达，以及 `auto` 会选择哪个模型。

### 未设置必需的环境变量

Agent（或它使用的工具）依赖于未配置的环境变量：

```text
The following environment variables must be set:
 - ANTHROPIC_API_KEY

Provide them using any of these sources:
 - Shell environment:      export ANTHROPIC_API_KEY=<value>
 - Env file:               docker agent run --env-from-file <file> ...
 - Docker Agent env file:  docker agent setup (stores the key in ~/.config/cagent/.env)

See https://docs.docker.com/ai/docker-agent/guides/secrets/ for details.
```

通过任何列出的[密钥来源](/ai/docker-agent/guides/secrets/)设置变量。当缺少的变量是模型提供商 API 密钥时，错误还建议运行不需要 API 密钥的本地模型（`docker agent run --model dmr/ai/qwen3 ...`），并链接到[设置模型](/ai/docker-agent/getting-started/set-up-a-model/)教程。

### 没有可用模型（`auto` 选择失败）

`auto` 模型选择器没有找到配置的云提供商和没有可用的 Docker Model Runner 模型：

```text
No model is currently available.

To fix this, you can:
  - Pull a Docker Model Runner model, e.g. `docker model pull ai/qwen3`
  - Install Docker Model Runner: https://docs.docker.com/ai/model-runner/get-started/
  - Configure an API key for a cloud provider:
    - anthropic: ANTHROPIC_API_KEY
    - openai: OPENAI_API_KEY
    ...
```

要么配置云提供商 API 密钥（请参阅下面的 [API 密钥未设置](#api-密钥未设置)），要么拉取本地模型。[设置模型](/ai/docker-agent/getting-started/set-up-a-model/)教程详细介绍了两种路径。运行 `docker agent doctor` 查看哪些提供商有凭据以及 Docker Model Runner 是否可达。

### Docker Model Runner 模型未拉取

请求了 `dmr/...` 模型但本地不可用：

```text
model ai/qwen3 is not pulled in Docker Model Runner

To resolve this, you can:
  - Pull it first: docker model pull ai/qwen3
  - Or choose a model that is already available (see `docker model ls`).
```

如果您看到的是 `cannot query Docker Model Runner at <url>`，则 Docker Model Runner 未安装或未运行——请参阅 [Model Runner 入门指南](/ai/model-runner/get-started)。

> [!TIP]
> **运行前诊断**
>
> 运行 `docker agent doctor`（或 `docker agent doctor ./agent.yaml` 以包含文件的要求）来一次性检查所有三个问题。当有东西会阻止运行时它以非零退出，使其可用作 CI 预检。请参阅 [CLI 参考](/ai/docker-agent/features/cli/#docker-agent-doctor)。

## 调试模式

任何问题的第一步是启用调试日志记录。这提供了关于 Docker Agent 内部正在做什么的详细信息。

```bash
# 启用调试日志记录（写入 ~/.cagent/cagent.debug.log）
$ docker agent run config.yaml --debug

# 将调试日志写入自定义文件
$ docker agent run config.yaml --debug --log-file ./debug.log

# 启用 OpenTelemetry 跟踪以进行更深入的分析
$ docker agent run config.yaml --otel
```

> [!TIP]
> 报告问题时始终启用 `--debug`。日志文件包含 API 调用、工具执行和 Agent 交互的详细跟踪。

## Agent 无响应

### API 密钥未设置

检查您的提供商凭据是否对运行 Docker Agent 的进程可用。例如，OpenAI 使用 `OPENAI_API_KEY`，Anthropic 使用 `ANTHROPIC_API_KEY`。其他提供商使用不同的变量、帐户登录或凭据链；本地模型可能不需要密钥。请参阅[提供商凭据](/ai/docker-agent/providers/overview/#provider-credentials)获取完整映射。

```bash
# 验证您的密钥已设置
$ env | grep API_KEY
```

### 不正确的模型名称

模型名称必须与提供商的命名完全匹配。常见错误：

- 使用弃用的模型名称（例如 `gpt-4` 而不是 `gpt-5-mini` 或 `gpt-4o`）
- 模型引用区分大小写：`openai/gpt-5-mini` ≠ `openai/GPT-5-mini`

### 网络连接

如果 Agent 挂起或超时，检查您是否可以访问提供商的 API 端点。防火墙、VPN 或代理设置可能会阻止请求。Docker Agent 不直接评估 PAC 文件或 URL。当 Docker Desktop 运行时，符合条件的请求在环境代理设置之前使用其 PAC 适配器；`NO_PROXY` 不会绕过该选择。设置 `DOCKER_AGENT_DISABLE_DESKTOP_PROXY=1`（或 `true`、`yes` 或 `on`）以恢复每请求的 `HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY` 和 `NO_PROXY` 路由；请参阅 [Docker Desktop 代理](/ai/docker-agent/tools/fetch/#docker-desktop-proxy)了解范围和 SSRF 行为。

## 工具执行失败

### MCP 工具未找到或失败

- 确保 MCP 工具命令已安装并在您的 `PATH` 上
- 检查文件权限——工具需要可执行
- 在与 Docker Agent 集成之前独立测试 MCP 工具
- 对于基于 Docker 的 MCP 工具（`ref: docker:*`），确保 Docker Desktop 正在运行

### 文件系统/shell 工具错误

- 验证 Agent 配置了正确的工具集（`type: filesystem`、`type: shell`）
- 检查工作目录是否存在且可访问
- 在 macOS 上，确保终端具有必要的权限（例如，完全磁盘访问）

### 工具生命周期问题

MCP 和 LSP 工具集由在它们崩溃或断开会话时自动重启的监督器管理。TUI 通过两个斜杠命令暴露该监督器：

- `/tools` — 统一工具对话框。其顶部部分列出每个工具集及其当前状态（`Stopped`、`Starting`、`Ready`、`Degraded`、`Restarting`、`Failed`）、重启计数和最后错误；底部部分列出 Agent 可以调用的每个工具。当工具似乎丢失或卡住时从这里开始。
- `/toolset-restart <name>` — 强制监督器驱动的命名工具集重新连接。在完成 OAuth 后、远程 MCP 服务器重新部署后或像 `gopls` 这样的语言服务器无响应时有用。

返回 `401 invalid_token` 的远程 MCP 服务器（例如，因为存储的 OAuth 令牌被撤销或轮换）现在是自愈的：Docker Agent 在可能时静默地将刷新令牌交换为新令牌，或者在刷新不可能时在下一条消息上显示 OAuth 重新认证提示。不再有需要进程重启的卡住工具集——但如果您想立即触发重新认证，`/toolset-restart <name>` 会立即强制它。

使用 stdio 传输的 MCP 工具必须在可用之前完成初始化握手。如果工具静默失败：

1. 运行 `/tools` 查看工具集是否为 `Failed` 或卡在 `Restarting`，以及最后的错误是什么。
2. 启用 `--debug` 并在日志中查找 MCP 协议消息
3. 检查 MCP 服务器进程是否启动并响应 `initialize`
4. 验证工具所需的环境变量是否已设置（检查工具集配置中的 `env` 和 `env_file`）

> [!NOTE]
> **启动工具列表超时**
>
> 在启动时，Docker Agent 查询每个工具集以获取其工具列表。如果工具集在 10 秒内没有响应（例如，从不回答 `tools/list` 的楔入 MCP stdio 服务器），该工具集将被跳过并发出警告，其余工具集正常加载。侧边栏解析显示已加载的工具——没有无限转圈。启用 `--debug` 查看警告消息，并在服务器变得响应后使用 `/toolset-restart <name>`。

如果工具集在紧密循环中不断崩溃，调整工具集上的 [`lifecycle`](/ai/docker-agent/configuration/tools/#toolset-lifecycle) 块（例如，提高 `backoff.initial`、降低 `max_restarts` 或切换到 `best-effort` 配置文件），以便不稳定的依赖项不会放大为重启风暴。

如果 **RAG 知识库**因嵌入提供商正在限制请求（HTTP 429）而无法索引，Docker Agent 自动退避并重试——请参阅[索引失败、重试和退避](/ai/docker-agent/tools/rag/#indexing-failures-retries-and-backoff)了解重试计划和控制生成多少并发负载的 `max_indexing_concurrency` / `max_embedding_concurrency` 旋钮。

## 配置错误

### YAML 语法问题

Docker Agent 在启动时验证配置并报告带有行号的错误。常见问题：

- 不正确的缩进（YAML 对空白敏感）
- 包含特殊字符（`:`、`#`、`{`、`}`）的值周围缺少引号
- 使用制表符而不是空格

### 缺少引用

- `sub_agents` 中的本地 Agent 必须在 `agents` 部分定义（像 `myorg/agent:tag` 这样的外部 OCI 引用自动从注册表解析）
- 命名的模型引用必须存在于 `models` 部分（或使用像 `openai/gpt-5` 这样的内联格式）
- Agent 引用的 RAG 源名称必须在 `rag` 部分定义

### 工具集验证

- `path` 字段对 `memory` 和 `tasks` 工具集以及 Agent 级 `cache` 块有效
- MCP 工具集需要 `command`（stdio）、`remote`（Streamable HTTP/SSE）或 `ref`（Docker）
- 提供商名称必须是以下之一：`openai`、`anthropic`、`google`、`amazon-bedrock`、`dmr` 等。

> [!NOTE]
> **Schema 验证**
>
> 在编辑器中使用 [JSON schema](https://github.com/docker/docker-agent/blob/main/agent-schema.json) 进行实时配置验证和自动完成。

## 会话和连接问题

### 降级因较新数据库错误而失败

如果较旧的 Docker Agent 二进制文件在升级后无法打开会话数据库，该数据库可能包含较旧二进制文件不知道的 schema 迁移。恢复由较旧版本创建的数据库，或使用包含该迁移的二进制文件。

### 端口冲突

当将 Docker Agent 作为 API 服务器或 MCP 服务器运行时，确保端口未被使用：

```bash
# 检查端口 8080 是否被使用
$ lsof -i :8080

# 使用不同的端口
$ docker agent serve api config.yaml --listen :9090 --auth-token "$AGENT_TOKEN"
```

### MCP 端点可访问性

对于远程 MCP 服务器，验证端点是否可达：

```bash
# 测试 streamable HTTP 端点
$ curl -v https://mcp-server.example.com/mcp
```

### 会话隔离

API 服务器将每个对话作为不同的会话存储在 SQLite 数据库中（默认为 `session.db`）。每个会话由其 UUID 标识，只有在重用相同会话 ID 时才会混合消息。如果对话似乎相互渗透：

- 确保每个客户端通过 `POST /api/sessions` 创建新会话（不要跨用户重用会话 ID）。
- 确认 `--session-db` 指向您期望的路径——来自另一次运行的陈旧数据库可能会重新出现旧会话。
- 使用 `GET /api/sessions/:id` 检查实际存储的内容，使用 `DELETE /api/sessions/:id` 清除您不想要的会话。

### HTTP 413：请求正文太大

三种进程以 `413 Request Entity Too Large` 拒绝过大的请求正文：`docker agent serve api`、`docker agent serve chat` 和交互式运行的控制平面（[`docker agent run --listen`](/ai/docker-agent/features/api-server/#listen)）。它们的配置方式不同：`serve api` 和 `serve chat` 各自暴露自己的 `--max-request-size` 标志（1 MiB 默认）。`--listen` 控制平面没有这样的标志——它强制执行固定的、不可配置的 1 MiB 限制——也没有 `--auth-token`。按顺序处理这些层：

1. **确定涉及哪个服务器。** `serve api`、`serve chat` 和附加运行的 `--listen` 控制平面是三种不同类型的进程。`serve api` 和 `serve chat` 各有自己的 `--max-request-size` 标志和 1 MiB 默认值——检查返回 413 的进程实际启动时使用的标志。`--listen` 控制平面没有 `--max-request-size` 标志：其 1 MiB 上限是固定的。
2. **测量序列化的请求正文，而不是源文件的大小。** JSON 字符串转义以及任何 base64 编码的二进制内容的 ~33% 扩展都会使传输大小远超原始文件大小——刚好在限制以下的文件仍然可以将编码请求推到超出。
3. **排除中介。** 如果反向代理、网关或负载均衡器位于 Docker Agent 前面，它通常强制执行自己的、独立的正文大小限制——通常带有不同格式的错误——并可以在 Docker Agent 看到之前拒绝请求。
4. **确认谁实际返回了错误。** 一旦请求到达模型提供商，413（或上下文长度错误）也可能来自模型提供商本身；这是与 `--max-request-size` 无关的单独限制——请参阅上面的[上下文窗口超出](#上下文窗口超出)。
5. **解决它。** 一旦您确认 Docker Agent 自己的服务器拒绝了请求，发送更少的内容——将其分散到多个轮次。在 `serve api` 或 `serve chat` 上，您还可以使用故意选择的更大 `--max-request-size` 重启服务器（请参阅 [API 服务器](/ai/docker-agent/features/api-server/#cli-flags)或[聊天服务器](/ai/docker-agent/features/chat-server/#cli-flags)）。`--listen` 控制平面没有 `--max-request-size` 标志可以提高——发送更少的内容是唯一的修复。

一些让人困惑的事情：

- `--max-request-size` 在进程启动时设置一次，适用于该服务器处理的每个请求——它不是每请求或每客户端的。只有 `serve api` 和 `serve chat` 有它；`--listen` 控制平面的 1 MiB 上限无法更改。
- `0` 或负值回退到 1 MiB 默认值；它不意味着"无限制"。
- 对同一服务器重试相同的过大正文不会成功——限制不会在请求之间改变。
- 在所有三个上，正文大小检查在请求认证之前运行，所以即使没有有效凭据，过大的请求也可能返回 413。
- 将 stdin 管道到**本地**运行（`docker agent run agent.yaml -`）永远不会跨越 Docker Agent 自己的入站 HTTP 边界——Docker Agent 仍可能通过 HTTP 将该内容转发给模型/提供商，但没有请求到达 Docker Agent 自己的服务器来针对 `--max-request-size` 上限测量。然而，将 stdin 管道到 `docker agent run --remote ... -` 确实跨越该边界：CLI 将该 stdin 文本序列化为原生 API 运行请求，并发送到 `--remote` 地址指向的任何 Docker Agent 服务器——`serve api` 进程或另一个运行的 `--listen` 控制平面，永远不是 `serve chat`，它使用不同的协议——因此它像任何其他请求一样针对该服务器自己的限制测量（`serve api` 的可配置 `--max-request-size`，或 `--listen` 控制平面的固定 1 MiB 上限）。该*初始*请求仅携带消息文本——转换目前删除第一条消息的任何本地解析附件（`@path`、`/attach`、`--attach`），所以它单独不会是 413 的原因。但 `--remote` 运行在其整个生命周期内不保持仅文本：在 Agent 仍然忙碌时添加到*后续*消息的本地解析附件——通过默认转向行为或显式后续（Alt+Enter）——作为该原生 API 请求的一部分转发，计入相同的限制，可以像任何其他过大请求一样触发 413。

> [!WARNING]
> 提高 `--max-request-size` 会增加未认证或恶意客户端每请求可以强制服务器缓冲多少内存。在选择值时考虑您的部署暴露，并将任何非回环监听器与 `--auth-token`（API 服务器）或 `--api-key`/`--api-key-env`（聊天服务器）配对。`--listen` 控制平面没有这两个标志——将其监听器保持在回环或本地套接字上（非回环 TCP 被拒绝）；身份验证反向代理可以连接到该本地监听器。

### 委托任务在第一个响应之前似乎停滞

当子模型流在发送任何响应有效负载之前保持沉默时，直接 `transfer_task` 委托自动重试一次。它发出现有的警告事件，重试立即进行并对完整的子运行应用一次，包括后续轮次和回退模型。每个嵌套的原生 `transfer_task` 启动一个具有自己新鲜重试配额的新子运行。部分输出后、`background_agents` 或取消或运行预算阻止时，重试不适用。

使用 `--debug` 运行并查找 `Delegated model stream idle before response; retrying immediately`。如果子项仍然失败，检查提供商连接、回退配置、取消和运行预算事件；当上下文被取消或运行预算耗尽时，Docker Agent 不重试。

## 性能问题

### 高内存使用

- 大型上下文窗口（64K+ token）消耗大量内存——考虑减少 `max_tokens`
- 在 Agent 配置中使用 `num_history_items` 限制对话历史
- 对于 DMR（本地模型），为您的硬件调整 `runtime_flags`（例如，`--ngl` 用于 GPU 层）

### 响应缓慢

- 检查 MCP 工具是否增加了延迟（在调试日志中可见）
- 在 TUI 中使用 `/cost` 命令查看 token 使用情况并识别昂贵的交互
- 对于 DMR，考虑启用[推测解码](/ai/docker-agent/providers/dmr/)以加快推理

### 工具资源泄漏

监控未正确清理的工具——检查调试日志中的 MCP 服务器启动/停止生命周期事件。孤立的工具进程可能消耗系统资源。

## Agent 存储问题

### 拉取/推送失败

```bash
# 测试注册表连接
$ docker pull docker.io/username/agent:latest

# 验证拉取的 Agent 内容
$ docker agent share pull docker.io/username/agent:latest
```

### Agent 内容问题

- 确保推送的 YAML 有效——在推送前本地运行 `docker agent run`
- 检查引用的资源（MCP 工具、文件）在目标机器上可用
- 对于自动刷新（`--pull-interval`），验证注册表可从服务器访问

## 日志分析

审查调试日志时，搜索这些关键模式：

| 日志模式                 | 它指示什么                                                                                |
| --------------------------- | ------------------------------------------------------------------------------------------------ |
| `"Starting runtime stream"` | Agent 执行开始                                                                        |
| `"Tool call"`               | 正在执行工具                                                                         |
| `"Tool call result"`        | 工具执行完成                                                                         |
| `"Stream stopped"`          | Agent 完成处理                                                                        |
| `HTTP 429`                  | 速率限制——考虑添加[回退模型](/ai/docker-agent/configuration/agents/) |
| `context canceled`          | 操作被中断（超时或用户取消）                                               |
| `[RAG Manager]`             | RAG 检索操作                                                                         |
| `[Reranker]`                | 重排序操作                                                                             |

> [!WARNING]
> **仍然卡住？**
>
> 如果这些步骤没有解决您的问题，请在 [GitHub 问题跟踪器](https://github.com/docker/docker-agent/issues)上提交 bug 并附上您的调试日志，或在 [Slack](https://dockercommunity.slack.com/archives/C09DASHHRU4) 上询问。
