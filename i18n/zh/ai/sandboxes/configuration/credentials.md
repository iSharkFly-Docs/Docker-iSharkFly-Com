---
title: 管理凭据
description: Docker Sandboxes 如何处理沙箱代理的 API 密钥和身份验证凭据。
---

# 管理凭据

这些凭据存储和身份验证流程适用于本地沙箱。云凭据需要单独设置：请参阅[验证云代理](/ai/sandboxes/cloud/credentials)。

大多数代理需要其模型提供商的 API 密钥。主机上的 HTTP/HTTPS 代理会拦截来自沙箱的出站请求，在主机上查找匹配的凭据，并在转发之前覆盖 HTTPS 请求的身份验证头。当代理管理处于活动状态时，真实凭据保留在主机上；沙箱只看到一个哨兵值。请参阅[信任边界](/ai/sandboxes/security/#trust-boundaries)了解凭据隔离如何融入更广泛的沙箱安全模型。

## 凭据注入工作原理

当沙箱发出出站请求时，主机端代理会决定三件事：请求是否**匹配**套件（或内置代理）声明的服务、要写入什么**头部**，以及要注入什么**值**。套件声明匹配规则和头部；您在主机上提供值。对于代理管理的凭据，真实值永远不会进入沙箱——代理只看到像 `proxy-managed` 这样的哨兵值。

对于依赖主机凭据注入的外部端点，请使用 HTTPS，包括 API 密钥、OAuth 令牌、镜像仓库凭据和自定义密钥。普通 HTTP 请求仍然遵循网络策略，但代理会在不替换主机凭据的情况下转发它们。客户端直接提供的凭据不会从这些请求中剥离。

托管 OAuth 令牌交换也需要 HTTPS。代理会在转发之前用 HTTP 403 拒绝明文令牌交换，包括初始登录和令牌刷新。如果您的端点使用 HTTP，请将其 URL 切换为 HTTPS。

套件可以设置 OAuth `passthrough: true` 以选择退出哨兵掩码。这会将真实令牌响应发送到沙箱中并降低凭据隔离。请参阅 [`oauth` 套件字段](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/credential@1.md)。

有几种方法可以提供该值。当多个来源对同一服务有值时，存储的密钥优先。

| 形式                                                                        | 它是什么                                                   | 使用场景                                                                                                      |
| --------------------------------------------------------------------------- | ------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| [存储的密钥](#存储的密钥)（`sbx secret set`）                        | OS 钥匙串中的值或动态来源，按服务键入 | 任何内置或套件声明服务的默认选项                                                          |
| [自定义密钥](#自定义密钥)（`sbx secret set-custom`）                 | 按域和环境变量键入的值           | 服务模型不适用，或代理验证变量的格式 |
| OAuth                                                                       | 主机端登录流程；令牌永远不会进入沙箱 | 代理支持它，如 Claude Code、Codex、Cursor 或 Droid                                              |
| [镜像仓库凭据](#镜像仓库凭据)（`sbx secret set --registry`） | 拉取镜像和套件的身份验证                   | 从私有镜像仓库拉取模板或套件                                                                |

提供值和批准使用是分开的步骤。[凭据绑定](#凭据绑定)记录您授权套件使用的机制和域。它们不存储凭据值。

对于多提供商代理（OpenCode、Docker Agent），代理根据正在调用的 API 端点选择凭据。请参阅各个[代理页面](/ai/sandboxes/agents/)了解特定于提供商的详细信息。

## 存储的密钥

`sbx secret set` 在您的 OS 钥匙串中存储凭据值或动态密钥来源，按服务标识符键入。内置代理声明一组固定的服务。自定义套件可以声明自己的服务。相同的 `sbx secret set` 流程适用于两者。

名称以 `mcp:` 开头的密钥保留给主机的 [MCP 网关](/ai/sandboxes/mcp-gateway)。请参阅 [MCP 密钥](#mcp-密钥)了解这些与代理和提供商凭据的区别。

### 密钥存储位置

支持 `sbx secret set` 的存储取决于您的操作系统：

- macOS：系统钥匙串。
- Windows：Windows 凭据管理器。
- Linux：桌面钥匙环公开的 Secret Service，如 GNOME Keyring 或 KDE Wallet。

Ubuntu 软件包推荐 GNOME Keyring 并默认安装它。在没有桌面钥匙环的主机上安装软件包时，可以省略 GNOME Keyring。

在没有运行 Secret Service 的 Linux 主机上——无头服务器和一些 WSL 设置——`sbx` 回退到用户配置目录 `$XDG_CONFIG_HOME/com.docker.sandboxes` 下的文件，当 `$XDG_CONFIG_HOME` 未设置时默认为 `~/.config/com.docker.sandboxes`。回退是自动的，不需要配置。以 root 身份运行时，`sbx` 忽略 `XDG_CONFIG_HOME` 并使用 root 注册主目录下的 `~/.config/com.docker.sandboxes`。请参阅[以 root 身份运行时的存储路径](/ai/sandboxes/faq#which-storage-paths-are-used-when-running-as-root)。

当您以这种方式存储密钥时，`sbx` 会打印一条通知：

```text
No keychain detected - this secret will be stored on disk, protected by file permissions rather than a password
```

`sbx` 将文件存储在具有 `0700` 权限的目录中，与 `~/.docker/config.json` 使用的文件权限模型相同。任何可以读取该文件的用户或进程都可以检索存储的凭据，因此将该目录视为敏感目录。在可用的情况下，优先使用钥匙串，它按应用程序调解访问。

如果稍后在主机上启动 Secret Service，`sbx` 会再次将新密钥存储在钥匙串中。有关在没有桌面钥匙环的情况下运行沙箱的更多信息，请参阅[我可以在无头 Linux 上使用 Docker Sandboxes 吗？](/ai/sandboxes/faq#can-i-use-docker-sandboxes-on-headless-linux)

### 存储密钥

```console
$ sbx secret set anthropic
```

这会以交互方式提示您输入密钥值。服务密钥默认是全局的，因此该密钥可用于所有沙箱。要将密钥限定到特定沙箱：

```console
$ sbx secret set openai --sandbox my-sandbox
```

添加、更新或删除服务密钥会在现有本地沙箱中生效而无需重启，包括使用 `--command` 或 `--ref` 配置的密钥。沙箱范围的密钥优先于全局密钥。

### MCP 密钥

MCP 网关使用相同的主机凭据存储来存储 OAuth 客户端密钥和自定义请求头密钥。这些记录的名称以 `mcp:` 开头，并出现在 `sbx secret ls` 中。它们保留在主机上，不会注入到沙箱中。网关使用它们代表沙箱代理验证与 MCP 服务器的连接。

有关设置说明，请参阅 [OAuth 客户端密钥](/ai/sandboxes/mcp-gateway#use-a-pre-registered-oauth-client)和[自定义请求头](/ai/sandboxes/mcp-gateway#custom-request-headers)。头部密钥使用全局范围，并有自己的[重启要求](/ai/sandboxes/mcp-gateway#manage-header-secrets)。

### 使用动态密钥来源

动态密钥来源让 `sbx` 在代理需要时从经过身份验证的主机工具检索凭据。密钥存储包含引用或命令而不是凭据值。解析和缓存发生在主机上，沙箱仍然只接收代理管理的占位符。

使用 `--ref` 和 1Password 密钥引用或 AWS Secrets Manager ARN：

```console
$ sbx secret set anthropic --ref 'op://Work/Anthropic/credential'
$ sbx secret set openai \
    --ref 'arn:aws:secretsmanager:us-west-2:123456789012:secret:openai-api-key'
```

相应的 `op` 或 `aws` CLI 必须在主机上安装并经过身份验证，其安装目录作为绝对路径列在主机的 `PATH` 中。内置引用提供程序忽略空的和相对的 `PATH` 条目。

每次引用解析都在主机上的全新临时目录中运行提供程序 CLI，位于项目目录之外。对您指定的任何提供程序配置文件使用绝对路径。如果您使用版本管理器如 asdf 或 mise，请全局配置提供程序版本，而不是依赖仅限项目的选择。将提供程序工具、它们的依赖项和主机的临时目录保持在可写沙箱挂载之外。

> [!NOTE]
> 要使用特定的 1Password 帐户或 AWS 配置文件解析引用，请在运行 `sbx secret set` 时设置 `OP_ACCOUNT` 或 `AWS_PROFILE`。`sbx` 在每次解析密钥时使用该帐户或配置文件。如果两个变量都未设置，提供程序 CLI 使用其默认值。

使用 `--command` 用于将密钥打印到标准输出的另一个主机工具：

```console
$ sbx secret set github --command 'gh auth token'
```

`sbx` 通过主机 shell 运行命令并修剪其输出。命令文本被存储并由守护进程重放。不要直接在命令中嵌入密钥，因为文本可能出现在 shell 历史记录和进程列表中。

密钥命令在验证和刷新期间从主机上的全新临时目录运行。相对路径如 `./credential-helper` 从该临时目录解析。这适用于 `sbx secret set --command` 和 `sbx secret set-custom --command`。

将帮助程序及其加载的任何代码或配置存储在可写沙箱挂载之外。通过主机 `PATH` 上绝对目录中的名称运行帮助程序，使用其绝对路径，或在命令中显式更改到其私有目录。同样将主机的临时目录保持在可写沙箱挂载之外。

默认情况下，`sbx` 在您注册时验证来源，并在不暴露解析器标准错误的情况下报告错误。使用 `--no-verify` 存储在注册期间无法解析的来源。要排查初始验证失败，请使用 `--show-error`。提供程序错误输出可能包含敏感信息。您不能将 `--show-error` 与 `--no-verify` 组合使用。

解析的服务密钥默认缓存 55 分钟。要更改缓存持续时间，请使用 `--refresh <duration>`。要在每次使用凭据时解析来源而不是缓存它，请传递 `--refresh on-demand`：

```console
$ sbx secret set anthropic \
    --ref 'op://Work/Anthropic/credential' \
    --refresh 30m
$ sbx secret set github --command 'gh auth token' --refresh on-demand
```

`--ref` 和 `--command` 是互斥的。它们不能与 `--token`、`--oauth` 或 `--registry` 组合使用。

### 从环境变量导入

如果您的 shell 中已经设置了 API 密钥，`sbx secret import` 会读取它们并将它们存储在钥匙串中，而无需手动输入每个值：

```console
$ sbx secret import
```

这会扫描您当前会话中下面[内置服务表](#内置服务)中的环境变量，并在写入之前提示您确认每个变量。要导入单个服务：

```console
$ sbx secret import openai
```

传递 `--all` 以在不提示的情况下导入所有内容（仅新条目；现有条目保持不变），或 `--force` 以覆盖现有条目：

```console
$ sbx secret import --all
$ sbx secret import openai --force
```

传递 `--dry-run` 以预览将导入的内容而不写入任何内容。之后运行 `sbx secret ls` 以确认存储的内容。有关在 CI 中设置凭据，请参阅 [CI 和无头使用](/ai/sandboxes/workflows/automation)。

### 内置服务

每个内置服务名称映射到 `sbx secret import` 读取的环境变量和代理注入凭据的 API 域：

| 服务      | 环境变量              | API 域                                                                                                                   |
| ------------ | ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `anthropic`  | `ANTHROPIC_API_KEY`                | `api.anthropic.com`, `console.anthropic.com`, `claude.ai`, `mcp-proxy.anthropic.com`                                          |
| `cursor`     | `CURSOR_API_KEY`                   | `api2.cursor.sh`, `api3.cursor.sh`, `repo42.cursor.sh`, `cursor.com`                                                          |
| `droid`      | `FACTORY_API_KEY`                  | `api.factory.ai`, `app.factory.ai`, `relay.factory.ai`                                                                        |
| `github`     | `GH_TOKEN`, `GITHUB_TOKEN`         | `api.github.com`, `github.com`, `raw.githubusercontent.com`, `gist.github.com`, `copilot.github.com`, `api.githubcopilot.com` |
| `google`     | `GOOGLE_API_KEY`                   | `generativelanguage.googleapis.com`, `oauth2.googleapis.com`, `aiplatform.googleapis.com`, `vertexai.googleapis.com`          |
| `groq`       | `GROQ_API_KEY`                     | `api.groq.com`                                                                                                                |
| `mistral`    | `MISTRAL_API_KEY`                  | `api.mistral.ai`                                                                                                              |
| `nebius`     | `NEBIUS_API_KEY`                   | `api.studio.nebius.com`, `api.tokenfactory.nebius.com`                                                                        |
| `openai`     | `OPENAI_API_KEY`                   | `api.openai.com`, `openai.com`, `chatgpt.com`, `www.chatgpt.com`                                                              |
| `openrouter` | `OPENROUTER_API_KEY`               | `openrouter.ai`                                                                                                               |
| `xai`        | `XAI_API_KEY`                      | `api.x.ai`                                                                                                                    |

当您使用 `sbx secret set <service>` 存储密钥时，代理会将其注入到列出的 API 域的请求中。

### 套件声明的服务

存储其凭据时使用套件文档中的服务标识符。对于声明 `my-service` 的套件，运行：

```console
$ sbx secret set my-service
```

没有单独的注册步骤。存储的值和套件的请求使用相同的标识符。在提示时批准套件的凭据请求。请参阅[凭据绑定](#凭据绑定)。

编写套件时，声明它如何使用该服务。V3 使用凭据能力，v2 使用顶级 `credentials` 列表。两个示例都声明服务并允许访问其 API 主机：

<Tabs :tabs="[{label:'v3',value:'v3'},{label:'v2',value:'v2'}]">

<TabItem value="v3">

```yaml
capabilities:
  - type: com.docker.sandbox/network-policy@1
    config:
      runtime:
        allow: [api.my-service.com]
  - type: com.docker.sandbox/credential@1
    config:
      service: my-service
      phase: runtime
      apiKey:
        name: MY_SERVICE_TOKEN
        proxyManaged: true
        inject:
          - domain: api.my-service.com
            header: Authorization
            format: "Bearer %s"
```

对于 API 密钥，请指定 HTTP 头部及其值格式，如本示例所示。`sbx` 在 v3 套件中不使用 `apiKey.inject[].scheme`。

对于 OAuth，请使用 JSON 凭据文件和在 `refresh_token` 中返回刷新令牌的提供程序。`sbx` 不支持 TOML 凭据文件或不同的刷新令牌字段。

为安装阶段声明的凭据在安装钩子期间可用。将接收这些凭据的域添加到网络策略的 `install.allow` 列表中。仅在 `runtime.allow` 中的条目不会在安装期间授予访问权限。如果钩子读取凭据环境变量，请在其 `env` 列表中包含该名称。

在 `sbx` 中，代理在代理启动之前停止向仅安装域注入凭据。如果任何运行时凭据针对某个域，即使在不同的服务名称下，该域仍可用于凭据注入。如果您为两个阶段声明相同的服务，`sbx` 在两个阶段都使用运行时声明的凭据设置。

</TabItem>

<TabItem value="v2">

```yaml
credentials:
  - service: my-service
    apiKey:
      name: MY_SERVICE_TOKEN
      proxyManaged: true
      inject:
        - domain: api.my-service.com
          scheme: bearer

permissions:
  network:
    allow: [api.my-service.com]
```

</TabItem>

</Tabs>

每个服务声明 `apiKey`、`oauth` 或两者。当两者在运行时都解析时，API 密钥优先，OAuth 作为后备。有关完整的套件端配置，请参阅 [V3 凭据定义](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/credential@1.md)或 [V2 凭据](/ai/sandboxes/customize/kits-v2#credentials)。

### 列出和删除密钥

列出所有存储的密钥：

```console
$ sbx secret ls
SCOPE      SERVICE   SECRET
(global)   github    gho_GCaw4o****...****43qy
```

删除密钥：

```console
$ sbx secret rm github
```

要删除沙箱范围的密钥，请传递 `--sandbox`：

```console
$ sbx secret rm github --sandbox my-sandbox
```

删除沙箱范围的密钥会恢复该服务的全局密钥（如果可用）。

> [!NOTE]
> 运行 `sbx reset` 会删除所有存储的密钥以及所有沙箱状态。重置后您需要重新添加密钥。

### GitHub 令牌

`github` 服务使代理可以访问沙箱内的 `gh` CLI。在主机上解析您现有的 GitHub CLI 令牌：

```console
$ sbx secret set github --command 'gh auth token'
```

守护进程在默认缓存期后从主机命令刷新令牌。这对于代表您创建拉取请求、打开问题或与 GitHub API 交互的代理很有用。

### SSH 代理

SSH 代理转发默认启用。V3 套件还必须为需要它的阶段请求 [`ssh-agent@1`](/ai/sandboxes/customize/author/capabilities#support-by-capability)。没有该请求，不会将代理套接字转发到 v3 沙箱。

当设置了 `SSH_AUTH_SOCK` 时，Docker Sandboxes 使用创建、启动或加入每个沙箱的客户端的值。它将该代理转发到沙箱中并在那里设置 `SSH_AUTH_SOCK`。

如果您的代理公开稳定的套接字路径，例如 1Password SSH 代理，请为每个沙箱配置该路径：

```console
$ sbx settings set ssh.agentSocketPath "$SSH_AUTH_SOCK"
```

空的 [`ssh.agentSocketPath`](/ai/sandboxes/configuration/settings#sshagentsocketpath)（默认值）使用每个客户端提供的代理。使用 [`ssh.agentForwardingEnabled`](/ai/sandboxes/configuration/settings#sshagentforwardingenabled) 打开或关闭转发。

更改转发或套接字选择后，重启守护进程以便现有沙箱使用新配置：

```console
$ sbx daemon restart
```

私钥保留在您的主机上。沙箱内的进程可以从转发的代理请求签名，但它们无法读取或复制私钥。

使用 SSH 代理转发进行通过 SSH 的 Git 操作和基于 SSH 的提交签名。签名密钥必须加载到主机 SSH 代理中，沙箱提交签名才能工作。出站 SSH 连接仍受沙箱网络策略约束。有关详细信息，请参阅[提交签名](/ai/sandboxes/workflows/git#commit-signing)。

## 自定义密钥

> [!IMPORTANT]
> 自定义密钥是实验性的。行为、标志和占位符格式可能会在没有通知的情况下更改。

对于不适合服务标识符模型的凭据——例如，当代理在启动时验证环境变量格式——使用 `sbx secret set-custom`。密钥按一个或多个目标域、环境变量名称和可选的占位符字符串键入，而不是服务标识符。

如果可能，优先使用[基于服务的流程](#存储的密钥)——套件处理连接；您只需提供值。

### 设置自定义密钥

自定义密钥默认是全局的。传递 `--sandbox` 将其限定到特定沙箱。值必须至少有八个字符，包括动态来源返回的值。现有较短的值不会被替换，必须用较长的值替换。

要从标准输入读取值，请在主机环境中设置 `API_KEY` 并使用 `--value-stdin` 管道传输它：

```console
$ printf '%s' "$API_KEY" | sbx secret set-custom \
    --host api.example.com \
    --env API_KEY \
    --header X-Api-Key \
    --value-stdin
```

这将值保留在 `sbx` 命令参数之外。省略 `--value-stdin` 以在提示时输入值。`--value-stdin` 不能与 `--value`、`--token`、`--ref` 或 `--command` 组合使用。

> [!WARNING]
> 使用 `--value` 或 `--token` 传递文字密钥会将其记录在 shell 历史记录中并在进程参数中暴露它。使用 `--value "$API_KEY"` 扩展环境变量仍然会在进程参数中暴露该值。请改用提示或标准输入。

在沙箱内，`API_KEY` 设置为生成的占位符（例如 `sbx-cs-<rand>`）。当沙箱进程通过 HTTPS 向任何配置的主机发送请求，并且占位符出现在为该密钥配置的请求头中时，代理会用真实值替换它。替换仅适用于那些请求头，不适用于请求体。

### 选择请求头

使用 `--header` 命名您的服务读取的头。重复该标志以将密钥绑定到多个头。在其他头中，占位符保持不变发送。

如果没有 `--header`，本地自定义密钥（包括没有头绑定的现有密钥）使用 [`secret.custom.defaultHeaders`](/ai/sandboxes/configuration/settings#secretcustomdefaultheaders) 中列出的头。如果您的服务使用另一个头，请显式绑定它。

云自定义密钥默认使用 `Authorization`；请参阅[云凭据](/ai/sandboxes/cloud/credentials)。

要更改密钥的头绑定，请使用 `sbx secret ls` 找到其占位符，然后只更新其头：

```console
$ sbx secret set-custom --placeholder <PLACEHOLDER> --header X-Custom-Key
```

对于沙箱范围的密钥，包括 `--sandbox <SANDBOX_NAME>`。这保持值、主机、环境变量和动态来源不变。在没有 `--header` 的情况下再次设置密钥会保留其现有的头绑定。或者，更改所有后续密钥的默认头设置。

头名称不区分大小写。CLI 拒绝无效名称和代理控制的头，如 `Host` 和 `Content-Length`。

### 当服务返回密钥时

服务可能在其响应中包含密钥，例如在重复请求头的错误消息中。当代理将自定义密钥插入请求时，它会检查响应头和正文，并在将响应返回到沙箱之前掩盖匹配的密钥值。它识别原始值以及 JSON 转义、百分比编码和 base64 形式。

此过滤不能保证密钥保持隐藏。它不检查 WebSocket 消息或识别服务可能转换密钥的每种方式，例如将其拆分到单独的字段中。过滤仅在代理将自定义密钥插入请求时适用。

掩盖密钥可能会更改响应格式并使客户端无法读取它。

对于这些请求，代理返回 `502 Bad Gateway` 而不是转发部分响应（`206`）或具有不支持的内容编码的响应。

如果凭据批准阻止套件声明路由上的身份验证，代理会删除身份验证头，如 `Authorization` 和 `x-api-key`。这也会删除放在这些头中的自定义密钥。其他头中的自定义密钥不受影响。请参阅[凭据绑定](#凭据绑定)。

### 列出自定义密钥

要按主机查找存储的自定义密钥，请使用 `--host`：

```console
$ sbx secret ls --host api.example.com
```

要按环境变量名称过滤，请使用 `--env-name`：

```console
$ sbx secret ls --env-name API_KEY
```

添加 `--sandbox` 以仅列出为特定沙箱存储的匹配密钥：

```console
$ sbx secret ls --host api.example.com --sandbox my-sandbox
```

头列显示显式绑定或 `(default)` 表示遵循默认头设置的密钥。

### 针对多个主机

重复 `--host` 以使用相同的密钥覆盖多个域——当 API 分布在相关主机名上或两个不相关的端点共享凭据时很有用：

```console
$ sbx secret set-custom \
    --host api.example.com \
    --host uploads.example.com \
    --env API_KEY \
    --value <secret>
```

`--host` 值也可以使用通配符，语法与[网络规则主机名模式](/ai/governance/reference/network-rules#hostname-patterns)相同：`*` 匹配单个标签（`*.example.com` 覆盖 `api.example.com`），`**` 匹配任意数量（`**.example.com` 覆盖 `api.example.com` 和 `v2.api.example.com`）。

### 动态解析自定义密钥

自定义密钥也接受[动态密钥来源](#使用动态密钥来源)。将 `--value` 替换为 `--ref` 或 `--command`：

```console
$ sbx secret set-custom \
    --host api.example.com \
    --env API_KEY \
    --ref 'op://Work/Example/credential'
```

动态自定义密钥默认按需解析。传递 `--refresh` 和持续时间以缓存解析的值。验证和错误输出标志与服务密钥的工作方式相同。`--ref` 和 `--command` 不能与 `--value` 或 `--token` 组合使用。

### 从 GitHub Packages 安装 npm 包

内置的 `github` 服务不会将凭据注入到 `npm.pkg.github.com` 的请求中。要从 GitHub Packages 安装私有 npm 包，请为该主机添加自定义密钥。

在主机上，使用可以读取包的令牌验证 GitHub CLI。GitHub 文档记录了至少具有 `read:packages` 范围的个人访问令牌（经典）用于此用途。请参阅[验证到 GitHub Packages](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-npm-registry#authenticating-to-github-packages)。然后注册令牌来源，将 `my-sandbox` 替换为您的沙箱名称：

```console
$ sbx secret set-custom \
    --sandbox my-sandbox \
    --host npm.pkg.github.com \
    --env NODE_AUTH_TOKEN \
    --command 'gh auth token'
```

命令打印生成的占位符。对于现有沙箱，使用 `sbx run -e` 为代理会话设置 `NODE_AUTH_TOKEN` 为该占位符，或使用 `/etc/sandbox-persistent.sh` 为将来的会话设置。请参阅[设置环境变量](/ai/sandboxes/usage#set-environment-variables)。使用占位符，而不是实际的 GitHub 令牌。

在沙箱内，将以下条目添加到项目的 `.npmrc`，将 `@my-org` 替换为包的范围。保持 `${NODE_AUTH_TOKEN}` 为字面值，以便 npm 读取环境变量：

```ini
@my-org:registry=https://npm.pkg.github.com
//npm.pkg.github.com/:_authToken=${NODE_AUTH_TOKEN}
```

在沙箱内安装包：

```console
$ npm install @my-org/my-package
```

将 `@my-org/my-package` 替换为您的包名。npm 将占位符发送到 `npm.pkg.github.com`，代理用主机上 `gh auth token` 检索的令牌替换它。

## 凭据绑定

与 `sbx` 一起提供的套件不需要单独的凭据批准。其他套件要求您批准它们请求的凭据以及可以接收它们的域。`sbx` 将这些批准保存在 `credentials.yaml` 中，位于 `~/.config/sbx/credentials.yaml`，或在 Windows 上位于 `%APPDATA%\sbx\credentials.yaml`。您也可以手动编写条目。

`bindings` 下的每个条目按[服务标识符](#内置服务)键入。每个服务分别为 API 密钥和 OAuth 列出其批准的域：

- `apiKey.domains` 控制代理可以在哪里发送存储的 API 密钥。
- `oauth.domains` 控制代理可以在哪里发送 OAuth 令牌，包括通过 OAuth 获取的 API 密钥。

在一个列表下的批准不会授予另一个列表下的批准。如果套件请求其他域，`sbx` 会要求您批准它们。

```yaml
bindings:
  anthropic:
    apiKey:
      domains: [api.anthropic.com]
  github:
    apiKey:
      domains: [api.github.com, github.com]
```

该文件存储您的批准，而不是您的密钥。两个域列表都为空的条目不授予访问权限，被视为缺失。拒绝凭据根本不写入条目。

### 首次运行批准

当套件需要没有绑定的凭据时，`sbx` 会引导您完成批准。对于 API 密钥，您可以使用密钥存储中已有的值或在提示时输入一个。对于 OAuth，您批准登录流程。在两种情况下，您都批准套件声明的域。`sbx` 将条目写入 `credentials.yaml`。

在非交互式上下文（CI 或 `--detach`）中，没有人来回答提示。在 `sbx` 中，当不存在绑定或绑定没有为任一机制列出域时，沙箱以凭据被保留的方式启动。对于必需的凭据，`sbx` 打印警告而不是使沙箱创建失败。这是 `sbx` 强制执行的限制：套件作者不应仅仅因为沙箱启动就依赖必需的凭据可用。

通过交互式运行一次套件或在无人值守运行之前直接编写 `credentials.yaml` 来预先创建绑定。

套件的凭据注入规则和网络权限仍然约束哪些请求可以携带凭据。

### 需要绑定的套件

无论架构版本如何，都需要批准。如果套件扩展内置代理，您必须批准其对继承凭据的使用。您还必须批准自己请求相同服务的套件。

## 镜像仓库凭据

镜像仓库凭据在拉取[模板](/ai/sandboxes/usage#load-a-template)或[套件](/ai/sandboxes/customize/)时验证到私有 OCI 镜像仓库，还可以让代理通过主机端代理从沙箱内部拉取和推送镜像。使用 `sbx secret set --registry <host>` 存储它们。对于 Docker Hub，`sbx` 重用您的 `sbx login` 会话——不需要镜像仓库密钥。对于其他镜像仓库（GitHub Container Registry、ECR、ACR、自托管 Nexus 等），请使用 `sbx secret set --registry` 存储凭据。

通过添加 `--all-sandboxes`、添加 `--sandbox SANDBOX` 或两者都不传递来选择范围：

```text
sbx secret set [--all-sandboxes | --sandbox SANDBOX] --registry HOST
```

- **仅主机**（无范围标志）：`sbx` 在创建沙箱时使用它来拉取模板和套件。凭据保留在主机上，永远不会在沙箱内可用。
- **所有沙箱**（`--all-sandboxes`）：与仅主机相同，加上代理验证来自沙箱的镜像仓库登录请求。凭据保留在主机上，永远不会写入沙箱文件系统。当代理构建和发布容器镜像时使用它。
- **沙箱范围**（`--sandbox SANDBOX`）：与 `--all-sandboxes` 相同的代理行为，但仅适用于命名的沙箱。当只有一个沙箱需要镜像仓库访问时使用它。

### 存储镜像仓库凭据

从 stdin 管道传输令牌并指定镜像仓库主机名：

```console
$ gh auth token | sbx secret set --registry ghcr.io --password-stdin
```

对于需要用户名的镜像仓库（例如，具有管理员帐户的 ACR），添加 `--username`：

```console
$ echo "$ACR_PASSWORD" | sbx secret set \
    --registry myregistry.azurecr.io \
    --username myuser \
    --password-stdin
```

添加 `--all-sandboxes` 以使凭据对每个新沙箱可用：

```console
$ gh auth token | sbx secret set --all-sandboxes --registry ghcr.io --password-stdin
$ sbx run claude
```

在创建沙箱之前存储所有沙箱镜像仓库凭据。现有沙箱不会获取稍后添加的所有沙箱镜像仓库凭据。要向现有沙箱添加镜像仓库访问权限，请改用沙箱范围的凭据。

要将凭据限定到单个沙箱，请在该沙箱的名称下存储它：

```console
$ gh auth token | sbx secret set --sandbox my-app --registry ghcr.io --password-stdin
```

对于 Docker Hub 上的 v2 套件，`sbx kit pull` 和 `sbx kit push` 使用来自 `sbx login` 的会话。对于其他镜像仓库，两个命令都使用这些凭据。两个命令都回退到 Docker 凭据存储，因此来自 `docker login` 的凭据也有效。V3 套件[使用 Docker Buildx 发布](/ai/sandboxes/customize/author/distribute#publish-an-image)，它使用来自 `docker login` 的凭据。

### 信任私有镜像仓库身份验证端点

当自托管镜像仓库通过单独的主机验证沙箱请求时，将 `--registry-auth-endpoint` 与 `--registry` 一起使用。例如，位于 `registry.example.com` 的自托管 GitLab 镜像仓库可能在其 Registry v2 `WWW-Authenticate: Bearer` 挑战中宣告 `https://gitlab.example.com/jwt/auth` 作为 `realm`。

存储凭据并信任特定沙箱的该端点：

```console
$ echo "$GITLAB_PAT" | sbx secret set --sandbox my-app \
    --registry registry.example.com \
    --username "$GITLAB_USER" \
    --registry-auth-endpoint https://gitlab.example.com/jwt/auth \
    --password-stdin
```

将示例主机替换为您的镜像仓库和身份验证主机，并将 `GITLAB_USER` 和 `GITLAB_PAT` 设置为您的 GitLab 用户名和个人访问令牌。

这授权代理将存储的镜像仓库凭据发送到 `https://gitlab.example.com/jwt/auth` 以交换镜像仓库令牌。宣告的 realm 必须使用 HTTPS 并完全匹配配置的主机和路径。该主机上的其他路径，包括 `/jwt/auth/`，不会被覆盖。端点 URL 不能包含嵌入的凭据、查询字符串或片段。令牌请求仍然可以包含协议参数，如 `service` 和 `scope`。

如果没有此标志，代理接受镜像仓库自己主机上的身份验证端点和内置镜像仓库关系，如 Docker Hub 的身份验证主机。其他身份验证主机需要显式配置。

### 删除镜像仓库凭据

删除镜像仓库的仅主机和所有沙箱条目：

```console
$ sbx secret rm --registry ghcr.io -f
```

要仅删除所有沙箱条目并保留仅主机凭据，请传递 `--all-sandboxes`：

```console
$ sbx secret rm --all-sandboxes --registry ghcr.io -f
```

要删除沙箱范围的凭据，请传递沙箱名称：

```console
$ sbx secret rm --sandbox my-sandbox --registry ghcr.io -f
```

## 最佳实践

- 使用[存储的密钥](#存储的密钥)提供凭据。OS 钥匙串在静止时保护它们；在没有钥匙串的 Linux 主机上，它们保存在权限保护的文件中。请参阅[密钥存储位置](#密钥存储位置)。
- 不要在沙箱内手动设置 API 密钥。沙箱代理预配置为使用代理管理的凭据。
- 镜像仓库凭据保留在主机上，当沙箱验证到镜像仓库时由代理注入。将它们保留给需要镜像仓库访问的沙箱，并优先使用沙箱范围而不是 `--all-sandboxes` 以限制暴露。
- 几个代理支持 OAuth 作为另一个安全选项：流程在主机上运行，因此令牌永远不会在沙箱内暴露。如果您没有存储凭据，代理会提示您进行身份验证——Codex 从 `sbx run codex` 在主机上提示，而 Claude Code、Cursor 和 Droid 在沙箱内交互式提示。要提前身份验证，对 Codex 运行 `sbx secret set openai --oauth`，或在 Claude Code 内使用 `/login`；Cursor 和 Droid 没有提前选项，因此它们的登录提示在代理启动时出现。请参阅各个[代理页面](/ai/sandboxes/agents/)了解每个代理的流程。
- 如果您在 1Password 或 AWS Secrets Manager 中存储凭据，请参阅[从 1Password 获取凭据](/ai/sandboxes/workflows/authentication#source-credentials-from-1password)和[从 AWS Secrets Manager 获取凭据](/ai/sandboxes/workflows/authentication#source-credentials-from-aws-secrets-manager)。

## 自定义模板和占位符值

在构建自定义模板或在 shell 沙箱中手动安装代理时，某些代理需要在启动之前设置环境变量如 `OPENAI_API_KEY`。如果需要，将这些设置为占位符值（例如 `proxy-managed`）。无论环境变量值如何，代理都会注入实际凭据。
