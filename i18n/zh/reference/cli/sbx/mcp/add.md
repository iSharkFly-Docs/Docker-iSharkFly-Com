---
title: sbx mcp add
description: 注册 MCP 服务器
---

# sbx mcp add

**描述：** 注册 MCP 服务器

**用法：** `sbx mcp add NAME (--url URL | --command COMMAND) [flags]`

## 描述

注册 MCP 服务器以与 sbx create/run --static-mcp 一起使用。
要将已注册的服务器附加到运行中的沙箱，请使用 sbx mcp load。

使用 --url 表示远程 MCP 端点、社区注册表或服务器清单 URL，或 Docker 强化镜像引用。不支持其他镜像引用。
使用 --command 表示本地 stdio 服务器。本地服务器使用您的完整权限在主机上运行；仅使用受信任的可执行文件。

OAuth 元数据会自动为远程端点发现。对于预注册的客户端使用 --client-id，或者当服务器未发布发现元数据时使用 --oauth-authorization-server。机密客户端需要存储为 mcp:NAME:client_secret 的密钥；使用不带 -t 的 sbx secret set 从 stdin 读取。

对远程端点使用 --header 添加自定义头。头值可以引用存储的密钥；请参阅下面的示例。头密钥来自此主机的密钥存储，需要本地连接的服务器。

有关注册和授权工作流程，请参阅：
https://docs.docker.com/ai/sandboxes/mcp-gateway/

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--args` |  | 命令的命令行参数 |
| `--callback-port` | `0` | 在添加时授权期间绑定 OAuth 回调监听器的本地端口（默认：操作系统分配的临时端口）。当端口必须在 OAuth 应用的允许重定向 URI 中预注册时很有用。适用于 --url 远程 OAuth 服务器；如果服务器不需要 OAuth，则忽略并发出警告。 |
| `--client-id` |  | 预注册客户端的 OAuth 客户端 ID（与 --url 一起使用；可以与或不与 --oauth-authorization-server 一起使用）。机密客户端的密钥来自 'sbx secret set mcp:&lt;server>:client_secret' |
| `--command` |  | 为本地 stdio 服务器运行的可执行文件 |
| `--dir` |  | --command 主机服务器的工作目录 (cwd) |
| `--disable-http2` |  | 不为此远程服务器协商 HTTP/2，保留 HTTP/1.1。适用于 --url 服务器。 |
| `--header` |  | 发送到远程 --url 端点的自定义 HTTP 头，使用 curl 格式 'Name: value'（可重复）。值中的 ${placeholder} 在连接时从 'sbx secret set mcp:&lt;server>:&lt;placeholder>' 替换 |
| `--local` |  | 通过 docker run 在本地运行注册表 OCI 服务器 |
| `--no-scope` |  | 在添加时授权期间不请求任何范围，以便授权服务器应用其自己的默认授权。抑制必需的和 OIDC 回退范围；不能与 --scope 组合。适用于 --url 远程 OAuth 服务器。 |
| `--oauth-authorization-server` |  | RFC 8414 oauth-authorization-server 元数据 JSON 文档的路径或 http(s) URL |
| `--resource` |  | OAuth 期间发送的 RFC 8707 资源指示符：一个绝对 URI（方案和主机，无片段），命名令牌所针对的服务器。覆盖服务器在其 RFC 9728 元数据中发布的值以及从 --url 派生的值；仅当派生值错误时才设置它。尚未被托管网关为普通远程服务器所采用。适用于 --url 远程 OAuth 服务器。 |
| `--scope` |  | 在同意时请求的默认 OAuth 范围（可重复；服务器宣传的元数据不识别的范围会打印警告但仍会被请求，因为宣传范围从未承诺服务器会授予它）。没有 --scope 时，请求资源本身所需的范围集；两者都没有时，请求宣传的 openid、email、profile 和 offline_access 中的任何一个；其他宣传的范围从此回退中排除。适用于 --url 远程 OAuth 服务器。 |
| `--skip-auth` |  | 注册 OAuth 服务器而不启动托管的 OAuth 流程 |
| `--skip-ssrf-check` |  | 跳过此添加的 SSRF 检查，包括 OAuth 授权服务器元数据和重定向（操作员断言提供者是受信任的） |
| `--url` |  | MCP 服务器清单 URL、远程端点 URL 或 dhi.io 镜像引用 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 远程 MCP 端点（自动检测 OAuth）
sbx mcp add notion --url https://mcp.notion.com/mcp
sbx mcp add linear --url https://mcp.linear.app/mcp

# MCP 社区注册表 URL
sbx mcp add fetch --url https://registry.modelcontextprotocol.io/v0/servers/fetch-mcp/versions/latest

# 普通服务器清单 URL（server.json / server.yaml）
sbx mcp add opine --url https://example.com/mcp/opine/server.yaml

# Docker 强化镜像（从镜像证明中提取清单）
sbx mcp add fetch --url dhi.io/fetch-mcp:latest

# 注册表 URL，本地模式（通过 docker run 在主机上运行；仅限 stdio 包）
sbx mcp add fetch --local --url https://registry.modelcontextprotocol.io/v0/servers/fetch-mcp/versions/latest

# 私有网络端点（主机解析为私有地址）— 选择退出 SSRF 保护
sbx mcp add internal --url https://private.example.com/mcp --skip-ssrf-check

# 带有手动提供的 OAuth 覆盖的远程端点（服务器未发布众所周知的 OAuth 元数据）：
# --oauth-authorization-server 是 RFC 8414 元数据文档的路径或 http(s) URL，--client-id 是 OAuth 客户端 ID
sbx mcp add acme --url https://mcp.acme.com/mcp --oauth-authorization-server ./acme-as.json --client-id my-client

# 在没有注册端点的可发现服务器上的预注册客户端
# — 不需要 --oauth-authorization-server（元数据是自动发现的）
sbx mcp add slack --url https://slack.example.com/mcp --client-id my-preregistered-client

# 机密客户端 — 首先存储密钥（提示输入，从不在 argv 或 shell 历史中），
# 然后注册；密钥从密钥存储中读取
sbx secret set mcp:slack:client_secret
sbx mcp add slack --url https://slack.example.com/mcp --client-id my-preregistered-client

# 记录在同意时请求的默认 OAuth 范围（服务器的授权元数据不宣传的
# 范围会警告但仍会被请求；对每个范围重复 --scope）
sbx mcp add acme --url https://mcp.acme.com/mcp --scope read --scope write

# URN 和 URL 形式的范围值是普通范围，不需要引号
sbx mcp add fastmail --url https://api.fastmail.com/mcp --scope https://www.fastmail.com/dev/mcp --scope offline_access

# 当派生的 RFC 8707 'resource' 指示符错误时更正它
#（其发布的标识符不是其端点 URL 的服务器）
sbx mcp add acme --url https://mcp.acme.com/mcp --resource https://api.acme.com/mcp

# 带有自定义头的远程端点（curl 约定；可重复）。
# ${api-key} 值在沙箱连接时从密钥存储中读取
sbx mcp add acme --url https://mcp.acme.com/mcp --header 'Authorization: Bearer ${api-key}' --header 'Accept: application/json, text/event-stream'
sbx secret set mcp:acme:api-key

# 本地 stdio 命令（在主机上运行 — 仅限开发）
sbx mcp add github --command npx --args @modelcontextprotocol/server-github
sbx mcp add postgres --command docker --args "run,-i,--rm,mcp/postgres"

# 带有主机进程工作目录 (cwd) 的本地 stdio 命令
sbx mcp add local-fs --command node --args server.js --dir /srv/data
```
