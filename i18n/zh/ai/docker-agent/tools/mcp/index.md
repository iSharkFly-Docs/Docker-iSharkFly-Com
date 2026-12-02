---
title: MCP 工具
description: 通过模型上下文协议用外部工具扩展智能体。
---

# MCP 工具

_通过模型上下文协议（MCP）用外部工具扩展智能体。_

## 概述

`mcp` 工具集将您的智能体连接到任何 MCP 服务器——通过[模型上下文协议](https://modelcontextprotocol.io/)暴露工具、资源和提示的进程或远程服务。支持三种方式：

| 方式 | 传输 | 最适合 |
| --- | --- | --- |
| **Docker MCP** | 通过 [MCP 网关](https://github.com/docker/mcp-gateway)的容器 | 来自 [Docker MCP 目录](https://hub.docker.com/u/mcp)的精选沙盒服务器 |
| **本地 stdio** | 通过 stdin/stdout 的子进程 | 从二进制文件或 `npx`/`pip` 包运行的自定义或社区 MCP 服务器 |
| **远程** | Streamable HTTP 或 SSE | 具有托管 MCP 端点的云服务（Linear、Notion、Atlassian……） |

> [!NOTE]
> **什么是 MCP？**
>
> [模型上下文协议](https://modelcontextprotocol.io/)是连接 AI 工具的开放标准。Docker Agent 既可以_使用_ MCP 服务器（本页），也可以_将_智能体作为 MCP 服务器暴露——请参阅 [MCP 模式](/ai/docker-agent/features/mcp-mode/)。

## Docker MCP（推荐）

通过 MCP 网关以安全的 Docker 容器运行 MCP 服务器。`ref: docker:<name>` 语法从 Docker MCP 目录拉取精选定义：

```yaml
toolsets:
  - type: mcp
    ref: docker:duckduckgo        # 网络搜索
  - type: mcp
    ref: docker:github-official   # GitHub 集成
    tools: ["list_issues", "create_issue"]
```

在 [Docker MCP 目录](https://hub.docker.com/u/mcp)浏览可用服务器。

| 属性      | 类型   | 描述                                                      |
| ------------- | ------ | ---------------------------------------------------------------- |
| `ref`         | string | Docker MCP 引用（`docker:name`）或来自可重用 [`mcps:`](/ai/docker-agent/configuration/overview/#reusable-mcp-servers-mcps) 块的名称。 |
| `tools`       | array  | 可选白名单——仅向模型暴露这些工具。       |
| `instruction` | string | 注入智能体上下文的自定义指令。           |
| `config`      | any    | 初始化期间传递的 MCP 服务器特定配置。  |
| `working_dir` | string | MCP 网关子进程的工作目录。仅当目录条目作为本地进程运行时适用（非远程）。相对路径相对于智能体的工作目录解析。支持 `${env.VAR}`（规范）以及 `~` 和 shell 风格的 `$VAR`/`${VAR}` 展开（[详情](/ai/docker-agent/configuration/overview/#variable-expansion-in-config-fields)）。 |

## 本地 MCP (stdio)

以通过 stdin/stdout 通信的本地进程运行 MCP 服务器：

```yaml
toolsets:
  - type: mcp
    command: python
    args: ["-m", "mcp_server"]
    tools: ["search", "fetch"]
    env:
      API_KEY: value
```

| 属性      | 类型   | 描述 |
| ------------- | ------ | ----------- |
| `command`     | string | 执行 MCP 服务器的命令。 |
| `args`        | array  | 命令参数。 |
| `tools`       | array  | 可选白名单——仅暴露这些工具。 |
| `env`         | object | 环境变量（键值对）。 |
| `working_dir` | string | MCP 服务器进程的工作目录。相对路径相对于智能体的工作目录解析。省略时默认为智能体的工作目录。支持 `${env.VAR}`（规范）以及 `~` 和 shell 风格的 `$VAR`/`${VAR}` 展开（[详情](/ai/docker-agent/configuration/overview/#variable-expansion-in-config-fields)）。 |
| `instruction` | string | 注入智能体上下文的自定义指令。 |
| `version`     | string | 用于[自动安装](/ai/docker-agent/configuration/tools/#auto-installing-tools)命令二进制文件的包引用。 |

> [!TIP]
> **自动安装**
>
> 如果 `command` 不在您的 `PATH` 中，Docker Agent 会在 [aqua 注册表](https://github.com/aquaproj/aqua-registry)中查找并为您安装。使用 `version: "false"` 退出，或全局设置 `DOCKER_AGENT_AUTO_INSTALL=false`。请参阅[自动安装工具](/ai/docker-agent/configuration/tools/#auto-installing-tools)。

## 远程 MCP (Streamable HTTP / SSE)

通过网络连接到 MCP 服务器。OAuth 流程（包括[动态客户端注册](https://datatracker.ietf.org/doc/html/rfc7591)）自动处理——需要认证时 Docker Agent 打开您的浏览器，并为后续会话缓存令牌。令牌在过期或被服务器端撤销时静默刷新；如果无法静默刷新，OAuth 提示在下一条消息时重新出现。

```yaml
toolsets:
  - type: mcp
    remote:
      url: "https://mcp.linear.app/mcp"
      transport_type: "streamable"               # 或 "sse" 用于旧版服务器
      headers:
        Authorization: "Bearer ${env.LINEAR_TOKEN}"
    # 可选：允许 OAuth 辅助请求访问私有/内部 IP。
    allow_private_ips: false
    tools: ["search_issues", "create_issue"]
```

| 属性                | 类型    | 描述 |
| ----------------------- | ------- | ----------- |
| `remote.url`            | string  | MCP 服务器的 URL。接受 `https://`、`http://` 和 `unix://`（Unix 域套接字）协议。 |
| `remote.transport_type` | string  | `streamable` 或 `sse`。 |
| `remote.headers`        | object  | 每个请求发送的 HTTP 头。值支持 `${env.VAR}` 和 `${headers.NAME}` 占位符，按请求解析。请参阅[远程 MCP 服务器](/ai/docker-agent/features/remote-mcp/#configuration)了解详情。 |
| `remote.oauth`          | object  | 对于不支持 DCR 的服务器的显式 OAuth 客户端凭据。请参阅[远程 MCP 服务器](/ai/docker-agent/features/remote-mcp/#oauth-for-servers-without-dynamic-client-registration)。 |
| `allow_private_ips`     | boolean | 允许远程 MCP OAuth 辅助请求访问非公共 IP 地址。仅用于受信任的内部服务器。 |

有关公共远程 MCP 端点（Linear、GitHub、Vercel、Notion……）的精选列表和完整的 OAuth 配置详情，请参阅[远程 MCP 服务器](/ai/docker-agent/features/remote-mcp/)。

当 Docker Desktop 运行时，符合条件的 MCP OAuth 发现、令牌和辅助请求在环境代理设置之前使用其 PAC 适配器，但远程 MCP Streamable HTTP/SSE 传输不会。设置 `DOCKER_AGENT_DISABLE_DESKTOP_PROXY=1`（或 `true`、`yes` 或 `on`）可恢复标准的 `HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY` 和 `NO_PROXY` 路由；`NO_PROXY` 不会绕过 Docker Desktop PAC 选择。Docker Agent 不直接评估 PAC 文件或 URL——请参阅 [Docker Desktop 代理](/ai/docker-agent/tools/fetch/#docker-desktop-proxy)。

## MCP 提示

MCP 服务器可以暴露**提示**——服务器通过 `/prompts` 端点提供的命名参数化模板。Docker Agent 在工具集启动时发现这些，并将它们注册为 TUI 中的**斜杠命令**，因此您可以直接从输入框调用它们。

```text
# 输入 / 查看可用提示和内置命令
/review         # 调用名为 "review" 的 MCP 提示
/summarize My text here   # 调用并填写第一个参数
```

**工作原理：**

- 每个 MCP 提示出现在命令面板（通过 <kbd>Ctrl</kbd>+<kbd>K</kbd> 访问）的 **MCP Prompts** 类别下。
- 在输入框中输入 `/<prompt-name>` 立即调用提示。
- 如果提示声明了参数，您在斜杠命令后提供的文本将映射到第一个声明的参数。
- 如果缺少必需参数，Docker Agent 在运行提示之前打开参数输入对话框。
- 当不需要参数或所有必需参数都已提供时，提示立即运行。

> [!NOTE]
> MCP 提示发现需要 YAML 声明的 `mcp` 工具集。通过 [Docker MCP 目录](/ai/docker-agent/tools/mcp-catalog/)（`ref: docker:<name>`）激活的服务器的提示目前不会显示。

## 嵌入式资源

MCP 工具结果可以包含嵌入式资源——直接在工具响应中返回的图像、PDF 和文本文件。Docker Agent 将这些作为附件保留，并作为原生内容块转发给模型：

- **Anthropic**——图像变成 `tool_result` 中的 `image` 块；PDF 和其他文档变成 `document` 块。
- **OpenAI**——图像作为工具结果内容中的 `input_image` 数据 URI 转发；PDF 作为 `input_file` 数据 URI。
- **OpenAI Chat Completions**（`api_type: openai_chatcompletions`，默认，以及 OpenAI 兼容提供商）——工具消息仅接受文本，因此图像（包括图像文档）作为其数据 URI 或 URL 在工具消息中以文本形式发送。PDF 和其他文档附加在标记为"Attached content from tool result:"的后续用户消息中。
- **Bedrock** 和 **Gemini**——接收等效的提供商原生表示。

不需要配置。当 MCP 服务器在其文本输出旁边返回嵌入式资源时，该资源会自动附加并在下一回合发送给模型。这对于生成图表、导出 PDF 或返回二进制数据作为响应一部分的 MCP 服务器很有用。

## 可重用定义 (`mcps:`)

重复的 MCP 服务器配置可以提升到顶级 `mcps:` 部分，并通过 `{type: mcp, ref: <name>}` 按名称引用：

```yaml
mcps:
  github:
    remote:
      url: https://api.githubcopilot.com/mcp
      transport_type: sse
  playwright:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-playwright"]

agents:
  root:
    model: openai/gpt-5
    toolsets:
      - type: mcp
        ref: github
      - type: mcp
        ref: playwright
```

请参阅[可重用 MCP 服务器](/ai/docker-agent/configuration/overview/#reusable-mcp-servers-mcps)获取完整参考。

## 通用选项

这些属性适用于任何方式的 MCP 工具集：

### 工具过滤

使用 `tools:` 仅暴露智能体需要的操作。请参阅[工具过滤](/ai/docker-agent/configuration/tools/#tool-filtering)获取语法和示例。

### 延迟加载

使用 `defer: true` 或工具名称列表按需加载工具。请参阅[延迟工具加载](/ai/docker-agent/configuration/tools/#deferred-tool-loading)了解启动和发现行为。

### 自定义指令

使用 `instruction:` 替换或扩展工具集的指导。请参阅[工具指令](/ai/docker-agent/configuration/tools/#tool-instructions)，包括 `{ORIGINAL_INSTRUCTIONS}` 占位符。

### TOON 编码输出

使用 `toon:` 以紧凑格式重新编码匹配工具的 JSON 对象输出。请参阅 [TOON 编码工具输出](/ai/docker-agent/configuration/tools/#toon-encoded-tool-outputs)获取模式语法以及哪些输出不变通过，或 [GitHub TOON 示例](https://github.com/docker/docker-agent/blob/main/examples/github-toon.yaml)。

### 每工具集模型路由

使用 `model:` 在一个回合内使用不同的模型处理工具结果。请参阅[每工具集模型路由](/ai/docker-agent/configuration/tools/#per-toolset-model-routing)获取示例以及如何解决竞争覆盖。

### 生命周期（自动重启、配置文件）

本地 stdio 和远程 MCP 服务器是受监督的：崩溃的服务器以指数退避自动重新连接。**远程** MCP 服务器（Streamable HTTP / SSE）在空闲/干净连接关闭后也会重新连接——像 Notion 和 Linear 这样的服务周期性地关闭空闲连接，Docker Agent 透明地重新连接。使用 `lifecycle` 块调整策略：

```yaml
toolsets:
  - type: mcp
    ref: docker:duckduckgo
    lifecycle:
      profile: resilient   # 默认；以退避自动重启
  - type: mcp
    command: docker
    args: ["mcp", "gateway"]
    lifecycle:
      profile: strict      # 快速失败：必需，无重试
```

请参阅[工具集生命周期](/ai/docker-agent/configuration/tools/#toolset-lifecycle)获取所有配置文件和调整选项，以及 [`/toolset-restart`](/ai/docker-agent/features/tui/) 从 TUI 强制重新连接。

**启动失败行为：**本地 MCP 失败（缺少二进制文件、连接被拒绝、错误认证）快速失败——每个回合立即重试，没有人为延迟。响应固定的可重试 HTTP 状态集——429 请求过多、408 请求超时、500/502/503/504 或 529（Anthropic 风格的"过载"）——的远程 MCP 服务器（Streamable HTTP / SSE）由与 RAG 嵌入调用使用的相同[有界指数退避门控](/ai/docker-agent/tools/rag/#indexing-failures-retries-and-backoff)控制，因此暂时过载的远程 MCP 服务器不会在每个智能体回合触发新的连接尝试。这是一个固定的枚举，不是完整的 5xx 范围：不常见的代码如 501、505 或 Cloudflare 520-527 系列不会触发门控。MCP 在此集合上控制每次连接尝试；RAG 自己的触发集略有不同——429 在第一次失败时就触发门控，而 408/5xx 仅在索引运行中的每个文件都命中这些可重试状态且没有成功索引时才触发（请参阅 [RAG 的重试策略表](/ai/docker-agent/tools/rag/#what-triggers-backoff)）。当工具集包装在[代码模式](/ai/docker-agent/features/code-mode/#limits--security-notes)中时，此控制也适用：降级子集中的可重试失败以相同方式控制该子集的重试，而组合的健康工具保持可用。

## 组合示例

```yaml
mcps:
  github:
    remote:
      url: https://api.githubcopilot.com/mcp
      transport_type: sse

agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 功能齐全的开发者助手
    instruction: 你是一名专家开发者。
    toolsets:
      # Docker MCP 目录条目
      - type: mcp
        ref: docker:duckduckgo

      # 来自顶级 mcps: 块的可重用定义
      - type: mcp
        ref: github
        tools: ["list_issues", "create_issue"]
        toon: "list_.*"

      # 带自动安装的本地 stdio 服务器
      - type: mcp
        command: gopls
        version: "golang/tools@v0.21.0"
        args: ["mcp"]

      # 带 OAuth 的远程 MCP（自动处理）
      - type: mcp
        remote:
          url: "https://mcp.linear.app/mcp"
          transport_type: "streamable"
        instruction: 使用 Linear 进行问题跟踪。
```

> [!WARNING]
> **工具集顺序很重要**
>
> 如果多个工具集提供同名工具，第一个获胜：来自后面工具集的重复项被忽略，警告标识两个工具集。有意地排序您的工具集。要使两个工具都可调用，给 MCP 工具集一个唯一的 `name:`（其工具然后作为 `<name>_<tool>` 暴露）或使用其 `tools:` 过滤器限制重叠的工具集。

## 另请参阅

- [工具配置](/ai/docker-agent/configuration/tools/)——每种工具集类型的完整参考，以及共享选项（生命周期、TOON、模型路由……）。
- [可重用 MCP 服务器](/ai/docker-agent/configuration/overview/#reusable-mcp-servers-mcps)——顶级 `mcps:` 块。
- [远程 MCP 服务器](/ai/docker-agent/features/remote-mcp/)——公共远程 MCP 端点目录 + OAuth 配方。
- [MCP 模式](/ai/docker-agent/features/mcp-mode/)——将您自己的智能体作为 MCP 工具暴露给 Claude Desktop、Claude Code 等。
- [自动安装工具](/ai/docker-agent/configuration/tools/#auto-installing-tools)——MCP 服务器二进制文件的自动安装。
