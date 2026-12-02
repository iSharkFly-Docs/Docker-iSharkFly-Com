---
title: MCP 网关
description: 注册 MCP 服务器，授权 OAuth 支持的服务器，并将 MCP 工具连接到 Docker 沙盒。
---

# MCP 网关

本页描述本地 MCP 网关。云沙盒使用在 Docker 代理平台中配置的 MCP 服务器：请参阅[加载 MCP 服务器](/ai/sandboxes/cloud/usage#load-an-mcp-server)。

Docker 沙盒包含一个 MCP 网关，用于将代理连接到模型上下文协议服务器。网关为沙盒内的代理提供一个 MCP 端点，而 `sbx` 在主机上管理已注册的服务器、OAuth 凭证和沙盒生命周期。

这与直接在 Claude Code 等代理中配置 MCP 服务器不同。直接 MCP 设置配置的是该代理自己的 MCP 客户端。使用 Docker 沙盒，您在主机上注册一次 MCP 服务器，沙盒网关将它们暴露给隔离沙盒内的支持代理。该主机管理的网关为凭证、显式服务器加载、实时更新和组织治理提供单一路径。

> [!NOTE]
> Docker 沙盒 MCP 网关与 Docker Desktop MCP Toolkit 是分开的。您不需要 Docker Desktop MCP Toolkit 来使用 `sbx mcp`，MCP Toolkit 服务器设置也不与 Docker 沙盒共享。

## 前提条件

- 使用 `sbx login` 登录。
- 使用在启动时配置 MCP 的代理集成：Claude Code、Codex、Devin、Kiro 或 OpenCode。
- 对于需要 OAuth 但不支持动态客户端注册的远程服务器，请向服务器提供商注册 OAuth 客户端。
- 对于解析为 OCI 包的 `--local --url` 注册，使用已安装并运行 Docker 的主机。显式 `--command docker ...` 注册也需要 Docker。

## 快速开始

首先在主机上注册一个 MCP 服务器：

```console
$ sbx mcp add notion --url https://mcp.notion.com/mcp
```

如果服务器需要 OAuth，`sbx` 会在存储注册之前打开授权流程。注册后，验证服务器是否已注册：

```console
$ sbx mcp ls
```

列表显示每个服务器的传输、状态、网关和详细信息。

然后启动沙盒并暴露已注册的服务器：

```console
$ sbx run claude --name mcp-demo --static-mcp notion
```

沙盒启动时带有 MCP 网关并预加载 `notion` 服务器。注册保留在主机上，可被其他沙盒重用。

## 注册 MCP 服务器

`sbx mcp add` 按名称注册 MCP 服务器。注册将服务器定义记录在主机上。它本身不会将服务器附加到沙盒。要将已注册的服务器暴露给沙盒，请在创建沙盒时使用 [`--static-mcp`](#use-static-mode) 传递它，或对已运行的沙盒使用 [`sbx mcp load`](#add-a-server-to-a-running-sandbox)。

服务器名称可以包含字母、数字、点、连字符和下划线。名称 `none` 保留用于[启动不带 MCP 服务器的沙盒](#start-without-mcp-servers)。

`--url` 标志可以指向不同类型的输入。执行位置取决于您注册的内容：

- 远程端点 URL 标识正在运行的 MCP 服务器。服务器远程运行，沙盒网关连接到它。
- 带 `--local` 的元数据 URL 返回描述 OCI 打包的 stdio 服务器的注册表条目、`server.json` 或 `server.yaml`。`sbx` 解析镜像并使用 Docker 在主机上运行它。
- 显式命令作为 stdio MCP 服务器在主机上运行。

本地 stdio 服务器在主机上运行，而不是在沙盒内。沙盒内的代理仅连接到 MCP 网关。

如果 `--url` 主机名解析为私有、回环、链路本地或云元数据地址，`sbx` 会注册服务器但警告您解析的地址。仅注册您信任的 URL。从不受信任的 URL 获取清单可能会暴露内部服务或云元数据，DNS 重绑定可以在检查后将主机名重定向。

OAuth 元数据发现在遇到这些地址时也会警告并继续，包括重定向目的地。对于受信任的内部服务器，传递 `--skip-ssrf-check` 以跳过 MCP URL 检查和 OAuth 元数据发现检查并抑制其警告。仅当您信任 MCP 主机、OAuth 提供商和所有元数据重定向目的地时才使用该标志。

### 远程端点 URL

对于远程 MCP 端点，传递服务器 URL：

```console
$ sbx mcp add notion --url https://mcp.notion.com/mcp
$ sbx mcp add linear --url https://mcp.linear.app/mcp
```

如果到远程服务器的请求停滞，请参阅 [MCP 服务器流停滞](/ai/sandboxes/troubleshooting#mcp-server-streams-stall)。

#### 自定义请求标头

使用 `--header 'Name: value'` 向远程 MCP 端点发送自定义 HTTP 标头，例如使用 API 密钥进行身份验证。对每个标头重复该标志，每个标头名称使用一次：

```console
$ sbx mcp add acme --url https://mcp.acme.com/mcp \
  --header 'Authorization: Bearer ${api-key}' \
  --header 'Accept: application/json, text/event-stream'
$ sbx secret set mcp:acme:api-key
```

将示例 URL 替换为您的 MCP 端点。`sbx secret set` 命令提示输入 API 密钥并将其存储在[主机凭证存储](/ai/sandboxes/configuration/credentials#where-secrets-are-stored)中。`${api-key}` 占位符保留在注册中。当沙盒连接时，网关读取密钥并在标头中替换其值。在标头值周围使用单引号，以便 shell 保留占位符。占位符命名存储的密钥，而不是环境变量：`${api-key}` 读取 `mcp:acme:api-key`，无论您的 shell 环境如何。

使用 `sbx secret set mcp:<server>:<placeholder>` 存储每个占位符。如 `Authorization` 等凭证标头必须使用密钥占位符。显式 `Authorization` 标头优先于 OAuth 访问令牌。

存储密钥后，将服务器暴露给沙盒：

```console
$ sbx run claude --name acme-demo --static-mcp acme
```

自定义标头需要远程 HTTP 端点，不能与 `--command` 或 `--local` 一起使用。它们还需要主机连接到服务器。除非您提供 `--oauth-authorization-server`（将连接路由通过主机），托管网关会拒绝这些注册。

#### 管理标头密钥

标头密钥在主机上使用全局范围。使用 `sbx secret set mcp:<server>:<placeholder>`（不带 `--sandbox`）设置它们。标头密钥需要存储的值，不支持 `--ref` 或 `--command` 动态源。要检查标头模板及其密钥是否已设置，运行 `sbx mcp inspect acme`。该命令不显示解析的密钥值。

密钥存储还包含一个自动管理的 `:endpoint` 记录，如 `mcp:acme:api-key:endpoint`。此元数据将密钥绑定到已注册服务器的 URL，以便网关可以在发送密钥之前检测端点更改。您不需要自己设置此记录。如果更改服务器的端点，请按照 CLI 指南为该端点再次设置密钥。

要轮换标头密钥，请使用相同名称运行 `sbx secret set`。在设置、更改或删除标头密钥后，停止并重启沙盒或重启 `sandboxd` 以将更改应用于现有网关。现有连接保持其先前的值，因为缺少密钥而跳过的服务器不会自动重试。

使用 `sbx mcp rm` 删除注册会保留其标头密钥并打印删除它们的命令。要删除示例密钥：

```console
$ sbx secret rm mcp:acme:api-key
```

### 本地 stdio 服务器

一些 MCP 服务器通过 stdio 通信而不是暴露远程 HTTP 端点。当 `sbx` 应该在主机上启动 MCP 服务器时，使用本地 stdio 服务器。您可以提供元数据 URL 或显式命令。

#### 从注册表或清单元数据

当您有 MCP 社区注册表 URL 或返回 `server.json` 或 `server.yaml` 文档的 URL 时，使用 `--local --url`。注册表条目或清单必须描述使用 stdio 传输的 OCI 包。`sbx` 不会从元数据启动非 OCI 包类型，如 `npm`。要使用这些服务器，请注册显式命令。

此路径从元数据解析镜像并使用 Docker 在主机上启动它，因此 Docker 必须在主机上安装并运行。

```console
$ sbx mcp add fetch --local \
  --url https://registry.modelcontextprotocol.io/v0/servers/fetch-mcp/versions/latest
```

如果条目未发布 OCI stdio 包，`sbx` 会拒绝注册而不是在本地启动它。

服务器清单描述 MCP 服务器包及其启动方式。它可以托管在 GitHub raw URL、内部 HTTP 服务器或 CDN 上。

```console
$ sbx mcp add opine --local --url https://example.com/mcp/opine/server.yaml
```

#### 从显式命令

当您已经知道可执行文件和参数，或需要自定义 Docker 标志时，使用 `--command`。命令可以是包运行器如 `npx` 或 Docker 容器命令：

```console
$ sbx mcp add playwright --command npx --args @playwright/mcp@latest
$ sbx mcp add local-image-server --command docker \
  --args "run,-i,--rm,your/image"
```

要为主机进程设置工作目录，传递 `--dir`。此标志仅对 `--command` 有效：

```console
$ sbx mcp add local-fs --command node --args server.js --dir /srv/data
```

当您有已发布的服务器定义且不需要自定义 `docker run` 时，使用注册表或清单元数据。对于本地开发、私有服务器或自定义容器标志，使用 `--command`。

> [!WARNING]
> 本地 stdio 服务器在主机上运行，在沙盒隔离之外。如果命令启动 Docker 容器，该容器使用主机 Docker 隔离，而不是沙盒隔离。进程或容器可以访问主机文件、主机网络资源和提供给它的凭证。使用受信任的命令和镜像，除非服务器需要，否则避免挂载主机路径或传递凭证。

### Docker 加固镜像

对于打包为 Docker 加固镜像的 MCP 服务器，传递其 `dhi.io` 引用而不是注册表或清单 URL：

```console
$ sbx mcp add fetch --url dhi.io/fetch-mcp:latest
```

使用标签或摘要：`dhi.io/<IMAGE>:<TAG>` 或 `dhi.io/<IMAGE>@sha256:<DIGEST>`。对于来自其他注册表的镜像，使用服务器清单 URL 或[显式命令](#from-an-explicit-command)。

## 授权 OAuth 支持的服务器

如果已注册的远程服务器需要 OAuth，`sbx mcp add` 默认启动授权流程：

```console
$ sbx mcp add notion --url https://mcp.notion.com/mcp
```

OAuth 凭证保留在主机上。在本地网关模式下，`sbx` 将令牌存储在主机操作系统的凭证存储中。

要注册 OAuth 支持的服务器但不授权它，传递 `--skip-auth`：

```console
$ sbx mcp add notion --url https://mcp.notion.com/mcp --skip-auth
```

### 使用预注册的 OAuth 客户端

在本地网关模式下，您可以注册不支持动态客户端注册的远程 OAuth 服务器。如果服务器发布 OAuth 元数据，传递您向服务器提供商注册的客户端 ID：

```console
$ sbx mcp add slack --url https://slack.example.com/mcp \
  --client-id <CLIENT_ID>
```

如果服务器不发布 OAuth 元数据，使用客户端 ID 传递 `--oauth-authorization-server`。该标志接受本地文件路径或指向 RFC 8414 授权服务器元数据文档的 HTTP 或 HTTPS URL。文档必须定义 `authorization_endpoint` 和 `token_endpoint`：

```console
$ sbx mcp add serverx --url https://mcp.serverx.example/mcp \
  --oauth-authorization-server ./serverx-authorization-server.json \
  --client-id <CLIENT_ID>
```

这些标志仅对 `--url` 有效。

对于机密 OAuth 客户端，在注册服务器之前存储客户端密钥。没有 `--client-secret` 标志：

```console
$ sbx secret set mcp:slack:client_secret
$ sbx mcp add slack --url https://slack.example.com/mcp \
  --client-id <CLIENT_ID>
```

客户端密钥保留在主机凭证存储中，不会写入 MCP 注册。如果服务器需要机密客户端但没有存储密钥，注册成功但跳过授权。存储密钥，然后运行 `sbx mcp auth <server>`。

#### 更改 OAuth 客户端

如果您使用不同的客户端 ID、发行者或令牌端点重新注册服务器名称，`sbx` 拒绝使用绑定到先前客户端的密钥。在验证注册指向预期的客户端和提供商后，存储该客户端的密钥，清除旧绑定并授权：

```console
$ sbx secret set mcp:slack:client_secret
$ sbx secret rm mcp:slack:client_secret:identity
$ sbx mcp auth slack
```

仅设置密钥不会清除旧绑定。`:identity` 记录是将存储的密钥绑定到其 OAuth 客户端的元数据。授权为新客户端记录绑定。

对于以旧名称 `mcp:<server>.client_secret` 存储的密钥，请使用 `mcp:<server>:client_secret` 再次设置密钥。

### 设置 OAuth 范围

使用可重复的 `--scope` 标志记录授权期间请求的默认范围：

```console
$ sbx mcp add serverx --url https://mcp.serverx.example/mcp \
  --scope read --scope write
```

`sbx mcp auth` 命令接受 `--scope` 以覆盖一次授权的记录默认值：

```console
$ sbx mcp auth serverx --scope read
```

除非您传递 `--no-scope`，`sbx` 按以下顺序请求第一个可用的范围集：

1. 传递给 `sbx mcp auth --scope` 的范围
2. 由 `sbx mcp add --scope` 记录的默认范围
3. 受保护资源表示需要的范围
4. 授权服务器公告的 `openid`、`email`、`profile` 和 `offline_access` 中的任何一个

如果这些都没有提供范围集，`sbx` 省略 OAuth `scope` 参数，以便授权服务器应用其默认授权。其他公告的范围不包括在回退中。

当 `sbx` 使用记录的默认值或资源要求的范围时，如果授权服务器公告了 `offline_access`，它也会请求。服务器然后可以颁发刷新令牌，这样当访问令牌过期时您不必再次授权。传递给 `sbx mcp auth --scope` 的范围完全按给定请求，不带 `offline_access`。没有刷新令牌颁发的现有凭证不会升级；再次运行 `sbx mcp auth` 以请求新授权。

传递 `--no-scope` 以抑制一次授权的记录默认值、资源要求的范围和公告的范围回退，而不更改存储的默认值：

```console
$ sbx mcp auth serverx --no-scope
```

您不能将 `--no-scope` 与 `--scope` 结合使用。您选择的范围会与授权服务器公告的范围和资源要求的范围进行检查。如果任一来源发布范围，则两者都不存在的范围会产生警告但仍然被请求。授权服务器仍然可以拒绝特定客户端的公告范围。对于请求范围的本地授权流程，`sbx` 列出请求的、公告的和被拒绝的范围并建议重试命令。如果服务器识别被拒绝的范围，命令会删除它们。否则，它使用 `--no-scope`。`sbx` 从不自动重试。

对于暴露给沙盒的每个 OAuth 支持的远程服务器，网关暴露一个名为 `<server>-authorize` 的辅助工具，如 `notion-authorize`。代理可以调用该工具来授权或重新授权服务器。如果服务器未授权，辅助程序是为该服务器暴露的唯一工具。

您可以从主机管理 OAuth 凭证：

```console
$ sbx mcp auth status notion
$ sbx mcp auth notion
$ sbx mcp auth rm notion
```

使用 `--all` 将 `auth`、`auth status` 或 `auth rm` 应用于所有已注册的 OAuth 支持的服务器。`auth status` 输出报告授权服务器授予的范围、使用 `sbx mcp add --scope` 记录的默认值以及服务器支持的范围。它折叠重复的范围名称并突出显示未请求或不再在支持集中的已授予范围。使用 `--json` 获取机器可读输出：

```console
$ sbx mcp auth status notion --json
```

### 覆盖 OAuth 资源指示符

当您的 OAuth 提供商需要的令牌受众与 `sbx` 发现的资源标识符不同时，使用 `--resource`。默认情况下，`sbx` 使用服务器的受保护资源元数据，或在元数据不存在时使用端点 URL。在设置覆盖之前，使用 `sbx mcp inspect <SERVER>` 检查值：

```console
$ sbx mcp add serverx --url https://mcp.serverx.example/mcp \
  --resource https://api.serverx.example/mcp
```

使用提供商提供的资源 URI。它必须有方案和主机，没有片段。要更改现有注册的值，删除注册并重新添加。

此覆盖需要主机上的 OAuth 授权。除非您还提供 `--oauth-authorization-server` 或 `--client-id` 以通过主机路由授权，托管网关不会使用它。如果没有这些标志，`sbx mcp add` 警告托管网关不会使用覆盖。

## 选择 MCP 模式

每个沙盒启动一个 MCP 网关。当沙盒启动时，支持的代理集成读取网关 URL 并将其注册到代理。

您在创建沙盒时是否传递 `--static-mcp` 决定其 MCP 模式：

- 静态模式仅加载您指定的服务器，或者如果您指定 `none` 则不带服务器启动。它不向代理暴露动态发现工具。
- 动态模式不预加载服务器，让代理查找和附加已注册的服务器。

此选择在沙盒重启后持续存在，除非您[从命名静态集中卸载所有服务器](#remove-a-server-from-a-running-sandbox)。使用 `--static-mcp none` 创建的沙盒保持静态。

要检查本地沙盒的 MCP 模式和连接的服务器，运行：

```console
$ sbx inspect <SANDBOX>
```

`MCP mode` 字段报告 `static` 或 `dynamic`。`MCP servers` 字段列出连接的服务器，或在没有服务器连接时为 `none`。破折号（`-`）表示信息不可用。这些字段描述沙盒的网关；使用 [`sbx mcp ls`](#manage-registrations) 列出主机注册。

### 使用静态模式

传递 `--static-mcp` 以预加载已注册的 MCP 服务器：

```console
$ sbx mcp add notion --url https://mcp.notion.com/mcp
$ sbx mcp add linear --url https://mcp.linear.app/mcp
$ sbx run claude --name my-session --static-mcp notion,linear
```

您可以将 `--static-mcp` 作为逗号分隔的列表传递或重复该标志：

```console
$ sbx run claude --name my-session \
  --static-mcp notion --static-mcp linear
```

静态集中的每个名称必须已使用 `sbx mcp add` 注册。网关不向代理暴露 `mcp-find`、`mcp-add` 或 `mcp-config-set`。

您不能在重新连接到现有沙盒时通过传递 `--static-mcp` 来替换初始集。要从主机附加另一个服务器，使用 [`sbx mcp load`](#add-a-server-to-a-running-sandbox)。

### 不带 MCP 服务器启动

将 `--static-mcp none` 传递给 `sbx create` 或 `sbx run` 以启动不带 MCP 服务器和动态发现工具的本地沙盒：

```console
$ sbx run claude --name mcp-empty --static-mcp none
```

`none` 不区分大小写，不能与服务器名称组合。云沙盒不支持此值。您可以稍后使用 [`sbx mcp load`](#add-a-server-to-a-running-sandbox) 加载已注册的服务器。沙盒在加载或卸载服务器后和重启后保持静态模式。

### 使用动态模式

省略 `--static-mcp` 以使用动态模式。网关不预加载服务器，向代理暴露 `mcp-find`、`mcp-add` 和 `mcp-config-set`。代理可以搜索已注册的服务器目录并在会话期间附加服务器。

如果您在动态沙盒启动后运行 `sbx mcp add`，其网关刷新可搜索的目录。代理然后可以查找并附加新注册，而无需重启。`sbx mcp add` 命令本身不附加服务器。

## 向运行中的沙盒添加服务器

要将已注册的服务器附加到运行中的沙盒，使用 `sbx mcp load`。这在静态和动态模式下都有效：

```console
$ sbx mcp add linear --url https://mcp.linear.app/mcp
$ sbx mcp load linear --sandbox my-session
```

连接的代理会话收到工具列表更新，因此添加的工具无需重新连接即可可见。加载的服务器在沙盒重启后保持附加。

### 在创建环境时加载已注册的服务器

要在[环境文件](/ai/sandboxes/configuration/environment-files)中重用主机 MCP 注册，添加 `postCreate` 生命周期命令。这会在您创建沙盒时附加服务器，而无需在文件中重复其注册详细信息。

首先在主机上注册和授权服务器。使用 `sbx mcp ls` 检查它们的名称，然后将此块添加到您的环境文件，用您的注册替换示例名称：

```yaml
lifecycle:
  postCreate:
    - name: Connect host MCP registrations
      command: |
        set -eu
        for server in grafana notion slack-keychain; do
          sbx mcp load "$server" --sandbox "$SBX_SANDBOX_NAME"
        done
      timeout: 3m
```

该命令在沙盒创建后和 `sbx env run` 附加到代理之前在主机上运行。`SBX_SANDBOX_NAME` 包含沙盒名称，包括任何 `--name` 覆盖。重新连接到现有沙盒会跳过 `postCreate`；加载的服务器在重启后保持附加。

当贡献者在共享名称下管理自己的主机注册时，使用此模式。要在环境文件中定义服务器注册，请使用 [`mcp.servers`](/ai/sandboxes/configuration/environment-files#mcp)。有关主机命令批准和其他生命周期选项，请参阅[生命周期命令](/ai/sandboxes/configuration/environment-files#lifecycle)。

## 从运行中的沙盒移除服务器

在 Docker 沙盒 v0.48.0 及更高版本中，使用 `sbx mcp unload` 从运行中沙盒的本地 MCP 网关分离服务器。这在静态和动态模式下都有效。云沙盒和托管 MCP 网关不支持卸载服务器。

```console
$ sbx mcp unload linear --sandbox my-session
```

连接的代理会话收到工具列表更新，因此服务器的工具被移除而无需重启代理。该命令还移除保存的附件，以便服务器在沙盒或守护进程重启时不会恢复。服务器的主机注册和凭证保持可用，已加载该服务器的其他沙盒不受影响。

要再次附加服务器：

```console
$ sbx mcp load linear --sandbox my-session
```

在动态模式下，代理也可以再次查找并附加已注册的服务器。卸载服务器不会阻止代理重新加载它。

如果您从使用命名静态集创建的沙盒卸载所有服务器，它在当前会话中保持静态模式。重启 Docker 沙盒守护进程并重新连接后，代理可以查找并附加已注册的服务器。使用 `--static-mcp none` 创建的沙盒在卸载最后一个服务器并重启后保持禁用动态发现。

## 内置网关工具

本地 MCP 网关暴露一小组内置工具。这些工具属于网关本身，而不是已注册的 MCP 服务器。代理可以在与服务器工具相同的 MCP 连接上看到并调用它们，因此它们可以出现在代理工具列表、日志、策略决策、审计日志或批准提示中。

您不需要为正常设置直接调用这些工具。使用 `sbx mcp` 命令从主机注册服务器和管理凭证。这些工具很重要，因为代理可以在会话期间调用它们，管理员可以将它们与已注册 MCP 服务器提供的工具分开治理。

| 工具 | 描述 |
| --- | --- |
| `mcp-exec` | 通过网关按名称执行工具。|
| `code-mode` | 创建一个可以通过 MCP 网关调用选定工具的临时 JavaScript 工具。|
| `mcp-find` | 搜索已注册的服务器目录而不更改沙盒状态。仅动态模式。|
| `mcp-add` | 将已注册的服务器附加到沙盒。仅动态模式。|
| `mcp-config-set` | 为附加的服务器设置每会话配置覆盖。仅动态模式。|
| `<server>-authorize` | 为暴露的 OAuth 支持的远程服务器启动或重启 OAuth 授权。|

使用 `mcp-add` 附加的服务器在沙盒重启后保持附加。网关为 OAuth 支持的远程服务器暴露 `<server>-authorize`，即使它们已有有效令牌。本地 stdio 服务器不暴露此辅助程序。如果 `code-mode` 创建了生成的工具，该工具由连接到沙盒网关的客户端共享，并在网关被替换或停止时消失。

在 MCP 访问策略中，内置网关工具是 `MCP::Primordial` 资源并使用 `invokePrimordial` 操作。来自已注册 MCP 服务器的工具是 `MCP::Tool` 资源并使用 `invokeTool` 操作。有关详细信息，请参阅 [MCP 策略参考](/ai/governance/reference/mcp-policy)。

## 管理注册

列出已注册的服务器：

```console
$ sbx mcp ls
```

检查已注册的服务器：

```console
$ sbx mcp inspect notion
```

当多个注册共享名称时，检查需要 `--sandbox` 以选择拥有的沙盒：

```console
$ sbx mcp inspect filesystem --sandbox my-sandbox
```

对于环境拥有的注册，检查在文本、JSON 和 YAML 输出中显示拥有的沙盒和环境。如果只有一个注册具有该名称，您可以不带 `--sandbox` 检查它。

移除已注册的服务器：

```console
$ sbx mcp rm notion
```

移除注册不会从已加载它的沙盒分离服务器。在移除注册之前，对每个沙盒使用 [`sbx mcp unload`](#remove-a-server-from-a-running-sandbox)。

对于 OAuth 支持的服务器，`sbx mcp rm` 在移除服务器注册之前移除 OAuth 访问令牌。预注册 OAuth 客户端的客户端密钥及其身份绑定保留在主机凭证存储中，以便您在重新添加相同客户端时可以重用它们。该命令打印 `sbx secret rm` 命令用于移除它们。要仅移除 OAuth 访问令牌，使用 `sbx mcp auth rm`。

## 治理

拥有 AI 治理的组织可以使用[组织 MCP 访问策略](/ai/governance/organization/policies/mcp)来控制 MCP 服务器注册、工具调用、网关元工具、资源、提示和批准要求。MCP 访问策略是用 Cedar 编写的组织策略。
