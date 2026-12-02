---
title: ACP (代理客户端协议)
description: 通过代理客户端协议暴露 Docker Agent 代理，以便与 VS Code、IDE 和其他开发者工具等 ACP 兼容主机集成。
---

# ACP (代理客户端协议)

_通过代理客户端协议暴露 Docker Agent 代理，以便与 VS Code、IDE 和其他开发者工具等 ACP 兼容主机集成。_

## 概述

`docker agent serve acp` 命令启动一个通过 **stdio**（标准输入/输出）通信的 ACP 服务器。这使其非常适合与编辑器、IDE 和其他生成代理进程的工具集成——主机将 JSON-RPC 消息发送到 Docker Agent 的 stdin，并从 stdout 读取响应。

ACP 建立在 [ACP Go SDK](https://github.com/coder/acp-go-sdk) 之上，为客户端应用程序提供了与 AI 代理交互的标准化方式。

> [!NOTE]
> **ACP vs A2A vs MCP**
>
> **ACP** 通过 stdio 将代理连接到*主机应用程序*（IDE、CLI 工具）。**A2A** 通过 HTTP 将*代理连接到其他代理*。**MCP** 将代理作为*工具*暴露给其他 MCP 客户端。根据您的集成目标进行选择。

## 使用方法

```bash
# 在 stdio 上启动 ACP 服务器
$ docker agent serve acp ./agent.yaml

# 使用多代理团队配置
$ docker agent serve acp ./team.yaml

# 从 OCI 注册表
$ docker agent serve acp myorg/agent:tag

# 使用自定义会话数据库
$ docker agent serve acp ./agent.yaml --session-db ./my-sessions.db
```

## 工作原理

1. 主机应用程序将 `docker agent serve acp agent.yaml` 作为子进程生成
2. 通信通过使用 ACP 协议的 **stdin/stdout** 进行
3. 主机发送用户消息，Docker Agent 通过代理处理它们
4. 代理响应、工具调用和事件流回主机
5. 会话持久化在 SQLite 数据库中以保持连续性

```bash
# 概念流程：
Host Application
  └── spawns: docker agent serve acp agent.yaml
        ├── stdin  ← 来自主机的 JSON-RPC 请求
        └── stdout → 到主机的 JSON-RPC 响应
```

## 功能特性

- **Stdio 传输** — 无需网络端口；非常适合子进程集成
- **会话持久化** — SQLite 支持的会话在进程重启后仍然存在
- **代理运行时支持** — 支持配置的工具、多代理委托和模型回退。支持客户端提供的 stdio、Streamable HTTP 和 SSE MCP 服务器；接受音频提示块（模型/提供商支持各异）；`session/load` 重放持久化历史，而 `session/resume` 在不重放的情况下重新连接。
- **多代理配置** — 带有子代理的团队配置透明工作
- **文件系统操作** — 每个会话有自己的工具集；shell、文件系统和 Git 工具从该会话的工作目录解析相对路径
- **工具权限** — "始终允许此会话的此工具"仅记住该工具的批准；它不为其他工具启用自主模式。

## 能力矩阵

稳定的 ACP v1 表面由传输和行为测试覆盖。`initialize` 公布以下代理能力；客户端能力矩阵演练了文件系统读/写、终端支持和表单/URL 诱导的所有 32 种组合。

| 表面 | 公布/实现的行为 | 回归覆盖 |
| --- | --- | --- |
| 会话 | 新建、带重放加载、恢复、列出、关闭、删除、附加目录 | `TestACPCapabilityMatrix`、会话生命周期/加载/删除套件 |
| 身份验证 | `host-credentials` 采用和连接本地注销 | 身份验证传输/生命周期套件 |
| 提示内容 | 文本、资源链接、嵌入资源、图像、音频 | 内容/音频套件；模型/API 限制仍然适用 |
| 客户端 MCP | Stdio、Streamable HTTP、遗留 SSE | 客户端 MCP 和会话远程套件 |
| 文件系统 | 读取工具需要读取能力；写入需要写入；编辑需要两者 | `TestACPCapabilityMatrix`、文件系统能力套件 |
| Shell 终端 | 仅在协商时使用客户端支持的 shell；否则使用原生 shell | `TestACPCapabilityMatrix`、终端套件；客户端失败后无回退 |
| 诱导 | 仅在明确协商时使用受限的表单/URL 模式 | `TestACPCapabilityMatrix`、诱导套件；缺失/null/空能力不启用模式 |
| 配置 | 公布的选择选项和遗留模式 | 会话配置套件 |
| 消息/工具元数据 | 持久化的消息 ID、有界重放、编程工具名称 | 消息 ID/工具名称套件 |
| 追踪 | 请求范围的 W3C 追踪上下文；无追踪握手 | ACP 追踪套件和 MCP 回调所有权测试 |

会话分叉、编辑器提供商配置、文档同步、MCP-over-ACP 和下一步编辑建议未公布或实现。不支持的请求返回 method-not-found；不支持的通知没有响应。终端身份验证和实验性环境变量身份验证仍未公布。此矩阵不声称支持 ACP 草案/v2 或通用模型模态支持。

## 追踪传播

使用 `docker agent serve acp agent.yaml --otel` 和 [OpenTelemetry 配置](/ai/docker-agent/configuration/opentelemetry/)启用导出。ACP 元数据传播本身不需要能力协商或导出器。

在**请求/通知 `params._meta`** 中发送 W3C 上下文，而不是在 JSON-RPC 信封根：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "session/prompt",
  "params": {
    "sessionId": "your-session-id",
    "prompt": [{"type": "text", "text": "Explain this project"}],
    "_meta": {
      "traceparent": "00-11111111111111111111111111111111-2222222222222222-01",
      "tracestate": "vendor=value"
    }
  }
}
```

每个实现的代理请求/通知都启动一个 `acp.<method>` SERVER span，链接到有效的传入上下文并封闭其处理程序。

## 会话配置

新建/加载/恢复响应包括稳定的基于选择的 `configOptions` 和遗留 `modes`。`session/set_config_option` 接受精确公布的字符串 ID 并返回完整的更新选项列表。

| 选项 ID | 范围和值 |
| --- | --- |
| `mode` | Docker Agent 调度器安全性：`default`、`strict`、`balanced`、`restricted`、`autonomous`。 |
| `model` | 所选代理配置的命名模型（`model:<name>`）加上 `default` 以恢复其配置的提供商。 |
| `thought_level` | 识别的单个非路由模型支持的显式推理级别；`default` 恢复所选模型配置的预算。 |

## 斜杠命令

ACP 在创建或恢复会话时、回合开始时以及代理信息更改时公布支持的命令。

| 命令 | 行为 |
| --- | --- |
| `/compact [instructions]` | 使用现有运行时钩子和持久化运行根会话的手动压缩。报告已应用、已跳过或失败，而不是启动普通模型回合。 |
| `/usage` | 报告当前上下文令牌计数和会话成本快照，而不添加历史或调用模型。 |

## 客户端提供的 MCP 服务器

在 `session/new`、`session/resume` 或 `session/load` 的 `mcpServers` 中传递 stdio、Streamable HTTP（`type: "http"`）或遗留 SSE（`type: "sse"`）MCP 服务器：

```json
{
  "cwd": "/home/user/project",
  "mcpServers": [
    {
      "name": "project-tools",
      "command": "/usr/local/bin/project-mcp",
      "args": ["--stdio", "--project", "/home/user/project"],
      "env": [{"name": "PROJECT_MODE", "value": "development"}]
    }
  ]
}
```

可执行文件路径必须是绝对路径。这些是**本地子进程**，使用代理的 OS 权限和会话的工作目录运行。

## 诱导

ACP 客户端可以通过显式的非空 `clientCapabilities.elicitation.form` 和 `.url` 对象独立协商表单和 URL 诱导。缺失的能力、`{}` 或 null 模式不公布支持。

## 会话工作区

新会话和重建运行时的恢复再次加载代理配置，并创建独立的团队和工具集。配置更改影响后续加载，而不是已经为会话服务的团队。

会话的 `cwd` 是执行目录，独立于启动 ACP 子进程的位置。ACP `session/new` 和 `session/resume` 传输请求需要 `cwd`；SDK 拒绝省略的值。

## 加载会话历史

`session/load` 重新连接到保存的会话，并在返回加载响应之前将其持久化对话作为 `session/update` 通知发送。与 `session/resume` 不同，它重放历史。

## 列出会话

`session/list` 返回最多**每页 50 个会话**，按创建时间排序（最新优先），然后按会话 ID 升序打破平局。

## 关闭会话

成功的 `session/close` 响应意味着前台回合已耗尽，运行时已加入其后台代理，并且会话工具集关闭已通过现有工具集生命周期完成。

## 删除会话

`session/delete` 永久删除根对话的存储历史、后代会话和存储的生成媒体记录/blob。它不会从工作区删除文件。

## CLI 标志

```bash
docker agent serve acp <agent-file>|<registry-ref> [flags]
```

有关所有标志、默认值和共享运行时选项，请参阅 [CLI 参考](/ai/docker-agent/features/cli/#docker-agent-serve-acp)。

## 集成示例

主机应用程序将 Docker Agent 作为子进程生成，并通过 ACP 协议通信：

```javascript
// 伪代码：request() 发送换行分隔的 JSON-RPC 和唯一 ID，
// 关联响应，并处理传入的客户端请求/通知。
const client = spawnACP(["docker", "agent", "serve", "acp", "./agent.yaml"]);

await client.request("initialize", {
  protocolVersion: 1,
  clientCapabilities: {},
});
const session = await client.request("session/new", {
  cwd: process.cwd(),
  mcpServers: [],
});
await client.request("session/prompt", {
  sessionId: session.sessionId,
  prompt: [{ type: "text", text: "Explain this code" }],
});
```

> [!TIP]
> **何时使用 ACP**
>
> 在构建 **IDE 集成**、**编辑器插件**或任何想要将 Docker Agent 代理嵌入为子进程的工具时使用 ACP。对于基于 HTTP 的集成，请改用 [API 服务器](/ai/docker-agent/features/api-server/)。

> [!NOTE]
> **另请参阅**
>
> 对于基于 HTTP 的代理访问，请参阅 [API 服务器](/ai/docker-agent/features/api-server/)。对于代理到代理通信，请参阅 [A2A 协议](/ai/docker-agent/features/a2a/)。对于将代理作为 MCP 工具暴露，请参阅 [MCP 模式](/ai/docker-agent/features/mcp-mode/)。
