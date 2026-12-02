---
title: 远程 MCP 服务器
description: 通过具有内置 OAuth 身份验证的远程 MCP 服务器将 Docker Agent 连接到云服务。
---

# 远程 MCP 服务器

_通过具有内置 OAuth 身份验证的远程 MCP 服务器将 Docker Agent 连接到云服务。_

## 概述

Docker Agent 支持通过 **Streamable HTTP**、**SSE**（服务器发送事件）和 **Unix 域套接字**连接到远程 MCP 服务器。Streamable HTTP 是大多数托管 MCP 服务器当前推荐的传输方式。许多流行服务提供带 OAuth 的 MCP 端点——Docker Agent 自动处理身份验证流程。

```yaml
toolsets:
  - type: mcp
    remote:
      url: "https://mcp.linear.app/mcp"
      transport_type: "streamable"
```

## Unix 域套接字

使用 `unix://` URL 连接到监听本地 Unix 套接字的 MCP 服务器。当在容器内运行 Docker Agent 并通过绑定挂载的套接字从主机暴露 MCP 服务器时，这很有用：

```yaml
toolsets:
  - type: mcp
    remote:
      url: "unix:///tmp/mcp-notify.sock"
      transport_type: "streamable"
```

`unix://` 后面的路径是套接字文件的绝对路径。配置的 `headers` 通过套接字连接转发。Unix 套接字 URL 不支持 OAuth 发现。

> [!TIP]
> **OAuth 流程**
>
> 当您连接到需要 OAuth 的远程 MCP 服务器时，Docker Agent 会自动打开您的浏览器进行身份验证。令牌被缓存以供后续会话使用。

> [!TIP]
> **取消授权对话框**
>
> 如果您关闭 OAuth 授权对话框，请求将被干净地取消——不会出现重复提示。代理将报告授权被拒绝。要重试，只需重新启用服务器或重复触发流程的请求。

## 配置

```yaml
toolsets:
  - type: mcp
    remote:
      url: "https://mcp.example.com/mcp"
      transport_type: "streamable" # 或 "sse" 用于遗留服务器
      headers:
        Authorization: "Bearer ${env.MY_TOKEN}" # 每个请求解析
    # 可选：仅用于受信任的内部/私有 MCP 或 OAuth 端点。
    allow_private_ips: true
```

有关完整配置详情，请参阅[工具配置](/ai/docker-agent/configuration/tools/)页面。

仅当 MCP 服务器或其 OAuth 注册/令牌端点有意解析为私有、回环或链路本地地址时，才在远程 MCP 工具集上设置 `allow_private_ips: true`。默认情况下阻止这些 OAuth 辅助请求以降低 SSRF 风险。

当 Docker Desktop 运行时，符合条件的 OAuth 发现、注册、令牌交换、刷新和辅助请求在环境代理设置之前使用其 PAC 适配器。它不适用于远程 MCP Streamable HTTP/SSE 传输。设置 `DOCKER_AGENT_DISABLE_DESKTOP_PROXY=1`（或 `true`、`yes` 或 `on`）以恢复标准 `HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY` 和 `NO_PROXY` 路由；`NO_PROXY` 不会绕过 Desktop PAC 选择。Docker Agent 不直接评估 PAC 文件或 URL——请参阅 [Docker Desktop 代理](/ai/docker-agent/tools/fetch/#docker-desktop-proxy)。

> [!NOTE]
> **OAuth 发现期间转发的头**
>
> 配置的 `headers` 转发到指向 MCP 服务器自己主机的 OAuth 受保护资源元数据发现请求——不转发到第三方授权服务器。这允许像 Grafana Cloud 这样在发现请求上需要路由头（例如 `X-Grafana-URL`）的服务正确确定 OAuth 流程的范围。头永远不会发送到与 `remote.url` 中不同的主机。

> [!NOTE]
> **每请求头模板扩展**
>
> `remote.headers` 中的头值支持 `${env.VAR}` 和 `${headers.NAME}` 占位符。两者都在每个出站 HTTP 请求上解析（不仅仅是在初始化时一次），因此短期凭据和转发的调用者头始终反映最新值：
>
> - `${env.VAR}` — 读取命名的环境变量。对于存储在进程内旋转它们的秘密管理器中的凭据很有用。
> - `${headers.NAME}` — 从调用者的传入 HTTP 请求转发命名的头。仅当 Docker Agent 作为 API 服务器（`docker agent serve api`）运行且客户端传递上游 MCP 服务器也接受的身份验证头时才有意义。

> [!NOTE]
> **空闲超时后的自动重新连接**
>
> 远程 MCP 连接（Streamable HTTP / SSE）在服务器关闭空闲连接后自动重新连接——无需配置。像 Notion 和 Linear 这样的服务会定期关闭空闲连接；Docker Agent 检测到干净关闭并使用指数退避重新连接。要调整重新连接行为或完全禁用重新连接，请使用 [`lifecycle` 块](/ai/docker-agent/configuration/tools/#toolset-lifecycle)。

> [!NOTE]
> **从撤销或旋转的 OAuth 令牌自动恢复**
>
> 如果远程 MCP 服务器拒绝带有 `401 invalid_token` 错误的缓存令牌（例如，因为令牌被服务器端撤销或旋转），Docker Agent 自动处理失败：
>
> - **静默刷新：** 当刷新令牌可用时，Docker Agent 静默地将其交换为新的访问令牌并重放请求——不需要用户交互。
> - **重新身份验证提示：** 当刷新令牌不存在或也已过期时，工具集转换为"需要重新身份验证"状态，并在您的下一条消息上显示 OAuth 提示（与首次流程完全相同）。
>
> 无论哪种方式，代理都不会在身份验证失败上消耗 5 次重新连接尝试——它快速失败并静默刷新或推迟到交互式重新身份验证。如果您想立即触发重新身份验证而不等待下一条消息，请从 TUI 运行 `/toolset-restart <name>`。

### 不支持动态客户端注册的服务器的 OAuth

大多数需要 OAuth 的远程 MCP 服务器支持[动态客户端注册 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)——无需配置，Docker Agent 为您处理流程。

对于**不**支持 DCR 的服务器，Docker Agent 自动回退：

1. **交互式凭据提示**：Docker Agent 显示一个对话框，要求您的 `client_id`（必需）和可选的 `client_secret`。这涵盖了需要预注册应用凭据但不通过 DCR 公布它们的服务器。
2. **明确的 `oauth:` 块**（当您预先知道凭据时推荐）：添加下面描述的块以跳过交互式提示并直接在配置中提供凭据。

```yaml
toolsets:
  - type: mcp
    remote:
      url: "https://mcp.example.com/mcp"
      transport_type: "streamable"
      oauth:
        clientId: "my-app-client-id"
        clientSecret: "my-app-client-secret" # 可选（公共客户端可以省略）
        callbackPort: 8765                   # 可选；否则选择一个空闲端口
        scopes:                              # 可选；服务器特定
          - read
          - write
```

| 字段                  | 类型          | 必需 | 描述                                                                                               |
| --------------------- | ------------- | ---- | -------------------------------------------------------------------------------------------------- |
| `clientId`            | string        | ✗    | 在远程 MCP 服务器注册的 OAuth 客户端 ID。省略时，Docker Agent 使用动态客户端注册或交互式提示。     |
| `clientSecret`        | string        | ✗    | OAuth 客户端密钥。需要 `clientId`。对于使用 PKCE 的公共客户端省略。                                |
| `callbackPort`        | integer       | ✗    | 接收 OAuth 重定向的本地端口。如果省略，Docker Agent 选择一个随机空闲端口。                         |
| `scopes`              | array[string] | ✗    | 在授权步骤期间请求的范围。值是服务器特定的。                                                       |
| `callbackRedirectURL` | string        | ✗    | 自定义 OAuth 重定向 URI。当身份验证服务器需要 HTTPS 或预注册 URL 时有用。字面占位符 `${callbackPort}` 被实际本地回调端口替换。请参阅下文。 |

秘密应该存储在凭据助手或环境变量中，而不是提交——请参阅[秘密](/ai/docker-agent/guides/secrets/)了解插值模式。

> [!TIP]
> `oauth:` 块也可以**不带** `clientId` 使用。使用它来固定回调端口、请求特定范围或设置自定义重定向 URL，同时仍然让 Docker Agent 通过动态客户端注册（或交互式提示）获取客户端 ID。

### 自定义重定向 URI (`callbackRedirectURL`)

某些授权服务器要求 OAuth `redirect_uri` 为 HTTPS 或匹配应用创建期间预注册的 URL——这两者都不适合本地绑定的回环地址，如 `http://127.0.0.1:8765/callback`。

要解决此问题，将 `callbackRedirectURL` 设置为重定向回本地回调服务器的公共 URL。字面占位符 `${callbackPort}` 被本地回调服务器正在监听的实际端口替换（设置时为 `callbackPort`，否则为随机分配的端口）。

```yaml
toolsets:
  - type: mcp
    remote:
      url: "https://mcp.example.com/mcp"
      transport_type: "streamable"
      oauth:
        clientId: "my-app-client-id"
        callbackPort: 8765
        # 向授权服务器公布此 URL。redirect.example.com 的外部
        # 服务应该 302 重定向浏览器到 http://127.0.0.1:8765/callback
        # 保留查询字符串（code、state 等）。
        callbackRedirectURL: "https://redirect.example.com/cb?port=${callbackPort}"
```

本地回调服务器仍然在 `callbackPort` 上的回环接口上监听；只有向授权服务器公布的 `redirect_uri` 改变了。

**验证规则：**

- 一旦 `${callbackPort}` 被替换，URL 必须是绝对的（方案 + 主机）。
- 只接受 `http` 和 `https` 方案。
- `http` 仅当主机是回环地址（`127.0.0.1`、`::1`、`localhost`）时才允许；任何其他主机必须使用 `https` 以避免在传输中暴露授权 `code`（RFC 8252 §7.3）。

### 非托管 OAuth 流程（服务器模式）

当运行 `docker agent serve api`（无本地浏览器，无回调服务器）时，运行时通过 MCP 诱导将 OAuth 舞蹈委托给连接的客户端。有两个子行为，由 `--mcp-oauth-redirect-uri` 标志选择：

- **设置了 `--mcp-oauth-redirect-uri=<URL>`**（推荐用于像 Docker Desktop 这样的主机）：运行时在进程内生成 `state` + PKCE +（可选）动态客户端注册，构建完整的授权 URL，并发出一个诱导，其 `Meta` 包括：

  | 键                           | 值                                                             |
  | ---------------------------- | -------------------------------------------------------------- |
  | `docker-agent/type`          | `"oauth_flow"`                                                 |
  | `docker-agent/server_url`    | MCP 服务器 URL（用于显示/图标）                                |
  | `docker-agent/authorize_url` | 客户端应该在用户浏览器中打开的完整 URL                         |
  | `docker-agent/state`         | 客户端回复时必须回显的 `state` 值                              |
  | `auth_server`                | 授权服务器的发行者                                             |
  | `auth_server_metadata`       | RFC 8414 授权服务器元数据文档                                  |
  | `resource_metadata`          | RFC 9728 受保护资源元数据文档                                  |

  客户端在 `docker-agent/authorize_url` 元字段中提供的 URL 打开浏览器，在配置的 `redirect_uri` 解析到的任何端点（通常是主机控制的跳转器，302 进入深链接）接收 OAuth 回调，并用 `accept` 和 `Content = {"code": "...", "state": "..."}` 回复诱导。运行时验证 `state`，在令牌端点交换 `code`（使用相同的 `redirect_uri` 进行 RFC 6749 §4.1.3 绑定），存储令牌，并用 `Authorization: Bearer ...` 重放原始 MCP 请求。

- **未设置标志**（客户端驱动）：运行时发出下面的诱导元，并期望客户端自己驱动 OAuth 流程（PKCE、DCR、令牌交换）并用 `Content = {"access_token": "...", "refresh_token": "...", ...}` 回复：

  | 键                           | 值                                                             |
  | ---------------------------- | -------------------------------------------------------------- |
  | `docker-agent/type`          | `"oauth_flow"`                                                 |
  | `docker-agent/server_url`    | MCP 服务器 URL（用于显示/图标）                                |
  | `auth_server`                | 授权服务器的发行者                                             |
  | `auth_server_metadata`       | RFC 8414 授权服务器元数据文档                                  |
  | `resource_metadata`          | RFC 9728 受保护资源元数据文档                                  |

客户端驱动的 `{access_token, ...}` 回复形状在 `--mcp-oauth-redirect-uri` 路径上也被接受：一个喜欢自己进行交换的客户端可以忽略 `docker-agent/authorize_url`/`docker-agent/state` 键。

每个工具集的 `callbackRedirectURL`（在 YAML 中）覆盖该工具集的运行时范围的 `--mcp-oauth-redirect-uri`。

> [!WARNING]
> **安全说明**
>
> 当 `--auth-token` 未设置时，`POST /api/mcp-oauth/callback` 路由默认是开放的（不需要身份验证）。状态值是 128 位不透明令牌，因此暴力破解是不可行的，但泄露的状态值（例如，通过调试日志或受损主机）可能被攻击者利用来注入代码。非回环 TCP 监听器需要 `--auth-token`。即使未设置 bearer 身份验证，浏览器跨源发布也被拒绝。设置时，`--auth-token` 在所有 API 路由上强制执行 Bearer 令牌身份验证，包括此回调端点。

## 项目管理和协作

| 服务       | URL                                   | 传输       | 描述                           |
| ---------- | ------------------------------------- | ---------- | ------------------------------ |
| Asana      | `https://mcp.asana.com/sse`           | sse        | 任务和项目管理                 |
| Atlassian  | `https://mcp.atlassian.com/v1/mcp/authv2` | streamable | Jira、Confluence 集成          |
| Linear     | `https://mcp.linear.app/mcp`          | streamable | 问题跟踪和项目管理             |
| Monday.com | `https://mcp.monday.com/sse`          | sse        | 工作管理平台                   |
| Intercom   | `https://mcp.intercom.com/sse`        | sse        | 客户沟通平台                   |

## 开发和基础设施

| 服务                     | URL                                            | 传输       | 描述                       |
| ------------------------ | ---------------------------------------------- | ---------- | -------------------------- |
| GitHub                   | `https://api.githubcopilot.com/mcp`            | sse        | 版本控制和协作             |
| Buildkite                | `https://mcp.buildkite.com/mcp`                | streamable | CI/CD 平台                 |
| Netlify                  | `https://netlify-mcp.netlify.app/mcp`          | streamable | Web 托管和部署             |
| Vercel                   | `https://mcp.vercel.com/`                      | sse        | Web 部署平台               |
| Cloudflare Bindings      | `https://bindings.mcp.cloudflare.com/sse`      | sse        | 边缘计算资源               |
| Cloudflare Observability | `https://observability.mcp.cloudflare.com/sse` | sse        | 监控和分析                 |
| Grafbase                 | `https://api.grafbase.com/mcp`                 | streamable | GraphQL 后端平台           |
| Neon                     | `https://mcp.neon.tech/sse`                    | sse        | 无服务器 Postgres 数据库   |
| Prisma                   | `https://mcp.prisma.io/mcp`                    | streamable | 数据库 ORM 和工具包        |
| Sentry                   | `https://mcp.sentry.dev/sse`                   | sse        | 错误跟踪和监控             |

## 内容和媒体

| 服务       | URL                                               | 传输       | 描述                                                                                                                      |
| ---------- | ------------------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------- |
| Canva      | `https://mcp.canva.com/mcp`                       | streamable | 设计和图形平台                                                                                                            |
| Miro       | `https://mcp.miro.com/`                           | streamable | 协作白板平台（需要企业计划；请参阅[官方文档](https://developers.miro.com/docs/miro-mcp)）                                  |
| Cloudinary | `https://asset-management.mcp.cloudinary.com/sse` | sse        | 媒体管理和优化                                                                                                            |
| InVideo    | `https://mcp.invideo.io/sse`                      | sse        | 视频创作平台                                                                                                              |
| Webflow    | `https://mcp.webflow.com/sse`                     | sse        | 网站构建器和 CMS                                                                                                          |
| Wix        | `https://mcp.wix.com/sse`                         | sse        | 网站构建器平台                                                                                                            |
| Notion     | `https://mcp.notion.com/mcp`                      | streamable | 文档和知识库                                                                                                              |

## 通信和语音

| 服务        | URL                                 | 传输       | 描述                 |
| ----------- | ----------------------------------- | ---------- | -------------------- |
| Fireflies   | `https://api.fireflies.ai/mcp`      | streamable | 会议转录             |
| Listenetic  | `https://mcp.listenetic.com/v1/mcp` | streamable | 音频智能平台         |
| Carbonvoice | `https://mcp.carbonvoice.app`       | sse        | 语音通信工具         |
| Telnyx      | `https://api.telnyx.com/v2/mcp`     | streamable | 通信平台             |
| Dialer      | `https://getdialer.app/sse`         | sse        | 电话通信工具         |

## 存储和文件管理

| 服务    | URL                                 | 传输 | 描述               |
| ------- | ----------------------------------- | ---- | ------------------ |
| Box     | `https://mcp.box.com`               | sse  | 云内容管理         |
| Egnyte  | `https://mcp-server.egnyte.com/sse` | sse  | 企业文件共享       |

## 商业和金融

| 服务          | URL                                       | 传输       | 描述                 |
| ------------- | ----------------------------------------- | ---------- | -------------------- |
| PayPal        | `https://mcp.paypal.com/sse`              | sse        | 支付处理             |
| Plaid         | `https://api.dashboard.plaid.com/mcp/sse` | sse        | 金融数据集成         |
| Square        | `https://mcp.squareup.com/sse`            | sse        | 支付处理             |
| Close         | `https://mcp.close.com/mcp`               | streamable | CRM 平台             |
| Dodo Payments | `https://mcp.dodopayments.com/sse`        | sse        | 支付处理             |

## 分析和数据

| 服务        | URL                                     | 传输       | 描述                     |
| ----------- | --------------------------------------- | ---------- | ------------------------ |
| ThoughtSpot | `https://agent.thoughtspot.app/mcp`     | streamable | 分析和 BI 平台           |
| Meta Ads    | `https://mcp.pipeboard.co/meta-ads-mcp` | streamable | Facebook 广告分析        |

## 实用程序和工具

| 服务          | URL                                | 传输       | 描述                     |
| ------------- | ---------------------------------- | ---------- | ------------------------ |
| Apify         | `https://mcp.apify.com`            | sse        | 网页抓取和自动化         |
| SimpleScraper | `https://mcp.simplescraper.io/mcp` | streamable | 网页抓取工具             |
| GlobalPing    | `https://mcp.globalping.dev/sse`   | sse        | 网络诊断                 |
| Jam           | `https://mcp.jam.dev/mcp`          | streamable | Bug 报告和协作           |

## 示例：多服务代理

在单个代理中组合多个远程 MCP 服务器：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    instruction: |
      You help manage projects and deployments.
    toolsets:
      - type: mcp
        remote:
          url: "https://mcp.linear.app/mcp"
          transport_type: "streamable"
        instruction: Use Linear for issue tracking.
      - type: mcp
        remote:
          url: "https://api.githubcopilot.com/mcp"
          transport_type: "sse"
        instruction: Use GitHub for code and PRs.
      - type: mcp
        remote:
          url: "https://mcp.vercel.com/"
          transport_type: "sse"
        instruction: Use Vercel for deployments.
```

> [!NOTE]
> **不断增长的列表**
>
> 随着更多服务添加 MCP 支持，此列表会更新。如果您使用的服务未列出，请查看其文档——许多提供商正在定期添加 MCP 端点。
