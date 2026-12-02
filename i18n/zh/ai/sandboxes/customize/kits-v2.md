---
title: Kits v2
description: v2 套件参考，包括使用方法、模式字段、维护示例、签名和迁移到 v3。
---

# Kits v2

> **可用性：** 早期访问

V2 套件仍然受支持，并未弃用。内置代理名称如 `claude` 和 `codex` 选择 v3 套件，无法使用 v2 混入。本页介绍 v2 套件的使用和规范。对于新套件，Docker 推荐使用 [v3](/ai/sandboxes/customize/)。V1 也仍然受支持。

## 使用现有套件

v2 套件包含带有 `schemaVersion: "2"` 的 `spec.yaml` 和可选的 `files/` 目录树。沙箱套件定义代理环境。混入向其添加工具或配置。在代理名称位置传递沙箱套件，并使用 `--kit` 添加混入：

```console
$ sbx run ./my-agent --name my-project --kit ./team-config
```

`sbx run` 使用当前目录作为工作区。追加项目路径以使用另一个目录。要创建而不启动代理，请使用 `sbx create`；包含工作区路径或 `.` 以挂载目录。引用可以是本地目录、ZIP 文件、OCI 制品或 Git URL。相对路径以 `./` 或 `../` 开头。对于 Docker Hub 套件，可以省略 `docker.io/` 并使用 `<NAMESPACE>/<KIT>:<TAG>`。在 Git URL 中，`ref` 选择修订版本，`dir` 选择套件目录。对包含 `&` 的 URL 使用引号：

```console
$ sbx run "git+https://github.com/<ORG>/<REPOSITORY>.git#ref=<COMMIT>&dir=my-agent"
```

`git+ssh://` URL 与您本地的 SSH 代理和 Git 凭据一起工作。对于私有注册表，请参阅[注册表凭据](/ai/sandboxes/configuration/credentials#registry-credentials)。

使用 `--kit` 的套件选择在创建时应用。重新创建沙箱以更改其套件集，除了 [`sbx kit add`](#执行顺序) 支持的有限更新。该命令在保留包、镜像、卷和代理历史记录的同时重新启动沙箱。无法从正在运行的沙箱中删除套件。

### 限制套件来源

请参阅[限制套件来源](/ai/sandboxes/customize/use-kits#restrict-kit-sources)了解来源策略。`kit.allowLocalKits` 也适用于 v2 ZIP 文件。

## 内置代理的镜像覆盖

使用 `--template` 替换内置代理的镜像，同时保留其配置和启动命令。替换镜像必须支持相同的代理。例如，与 `claude` 一起使用的镜像必须安装 Claude Code。

要定义具有自己的启动命令和沙箱设置的环境，请参阅[构建代理工作负载](/ai/sandboxes/customize/author/build-an-agent)了解 v3 工作流。

### 选择模板

Docker 将代理镜像发布为 `docker/sandbox-templates:<variant>`。选择与您的代理匹配的变体。有关可用变体，请参阅[基础镜像](/ai/sandboxes/customize/author/base-images)。

带有 `-docker` 后缀的变体，如 `claude-code-docker`，包含 Docker Engine 用于在沙箱内构建和运行容器。当您不指定自定义模板时，内置代理默认使用这些变体。

如果您不需要沙箱内的 Docker，请选择不带后缀的变体。它使用更少的资源，不需要特权模式：

```console
$ sbx run claude --template docker.io/docker/sandbox-templates:claude-code
```

在 `--template` 镜像引用中包含注册表域名。与套件引用不同，模板引用不会自动扩展以包含 `docker.io`。

### 构建自定义模板

构建自定义模板需要 [Docker Desktop](/desktop/)。

扩展您计划运行的代理的 Docker 提供的镜像。例如，此 Dockerfile 向 Claude Code 镜像添加 Rust 和协议缓冲区工具：

```dockerfile
FROM docker/sandbox-templates:claude-code
USER root
RUN apt-get update && apt-get install -y protobuf-compiler
USER agent
RUN curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
```

以 `root` 身份安装系统包，然后在代理的主目录中安装工具之前切换回 `agent`。

构建镜像并推送到注册表。将 `<NAMESPACE>` 替换为您可以推送的 Docker Hub 命名空间：

```console
$ docker build -t docker.io/<NAMESPACE>/my-template:v1 --push .
```

有关注册表凭据和加载本地构建的镜像，请参阅[加载模板](/ai/sandboxes/usage#load-a-template)。

使用您的镜像运行沙箱：

```console
$ sbx run claude --template docker.io/<NAMESPACE>/my-template:v1
```

因为此镜像扩展了 `claude-code`，请与 `claude` 一起使用。对于基于 `codex` 的镜像，请使用 `codex`。对于基于 `shell` 的镜像，请使用 `shell` 打开不带代理的 Bash。

如果您添加的工具需要网络访问，请在沙箱的网络策略中允许它们使用的域名，除非您使用 `allow-all` 策略：

```console
$ sbx policy allow network "*.example.com:443,example.com:443"
```

## 套件类型

### `kind: mixin`

混入将功能叠加到现有沙箱上。它不能声明 `sandbox:` 块、`extends:` 或 `mixins:`。混入可以声明 `requires:` 来固定它设计用于的基础代理：

```yaml
schemaVersion: "2"
kind: mixin
name: github-tools
requires:
  agent: claude
```

`requires.agent` 接受一个基础代理名称。它作为套件名称进行验证，并在组合期间强制执行。

### `kind: sandbox`

沙箱套件定义完整的代理。根沙箱必须声明 `sandbox:` 块。使用 `extends:` 的沙箱可以继承父镜像并省略自己的 `sandbox:` 块：

```yaml
schemaVersion: "2"
kind: sandbox
name: claude-safe
extends: claude
```

`extends:` 仅限沙箱使用。父级必须解析为沙箱套件。`mixins:` 也仅限沙箱使用，解析器接受，但运行时组合支持待定。

## 顶级字段

有关规范语法，请参阅 [v2 规范](https://github.com/docker/sbx-kits-contrib/blob/main/spec/SPEC-v2.md)。

| 字段 | 必需 | 描述 |
| --------------- | -------- | ----------------------------------------------------------------------------------------------- |
| `schemaVersion` | 是 | 规范模式版本。对于此语法使用 `"2"`。 |
| `kind` | 是 | `mixin` 用于扩展代理的套件；`sandbox` 用于定义代理的套件。 |
| `name` | 是 | 唯一标识符。小写字母数字加连字符，1 到 64 个字符。 |
| `version` | 否 | 套件版本。 |
| `displayName` | 否 | 人类可读名称。 |
| `description` | 否 | 简短描述。 |
| `sourceURL` | 否 | 源仓库或文档 URL。 |
| `licenses` | 否 | SPDX 许可证标识符。 |
| `locked` | 否 | 子套件不能覆盖的点分路径。 |
| `security` | 否 | 容器安全设置。`security.privileged: true` 以特权模式运行容器。 |
| `args` | 否 | 加载套件时提供的参数。仅限模式 v2。 |

套件还声明行为块，如 `agentInstructions`、`permissions`、`ports`、`credentials`、`environment`、`setup` 和 `volumes`。

## 参数

模式 v2 套件可以声明参数，并在 `spec.yaml` 或 `files/` 下的任何位置将它们引用为 `${{ kit.args.<name> }}`。替换发生在解码规范之前。

```yaml
args:
  version:
    default: latest
    description: Tool version to install
    pattern: '^(latest|[0-9]+\.[0-9]+\.[0-9]+)$'
  channel:
    default: stable
    enum: [stable, beta, nightly]
  target:
    required: true
    description: Build target

environment:
  variables:
    TOOL_VERSION: "${{ kit.args.version }}"
```

不要将套件参数用于 API 令牌、密码或其他密钥。使用[凭据](/ai/sandboxes/configuration/credentials)向沙箱提供敏感值。

| 字段 | 描述 |
| ------------- | ------------------------------------------------------------------------------------------------------------ |
| 参数名称 | 以字母或下划线开头，只包含字母、数字、下划线和连字符。 |
| `default` | 调用者不提供值时使用的字符串。与 `required: true` 互斥。 |
| `required` | 当调用者必须提供值时设置为 `true`。与 `default` 互斥。 |
| `description` | 当缺少必需值时显示的可选帮助文本。 |
| `enum` | 接受值的可选列表。与 `pattern` 互斥。 |
| `pattern` | 与完整值匹配的可选 Go RE2 正则表达式。与 `enum` 互斥。 |

每个参数必须声明 `default`（包括空字符串默认值）或 `required: true`。

参数值是字符串，但替换发生在 YAML 解码之前。在字符串值字段中引用占位符，这样像 `1.20` 这样的值不会被解码为数字。

### 向套件传递参数

对于声明该参数的每个套件，使用 `--kit-arg name=value`，或使用套件的 `name` 作为前缀以定向到一个套件。作用域值覆盖共享值：

```console
$ sbx run ./my-agent --kit ./my-mixin --kit-arg channel=stable \
    --kit-arg my-mixin.channel=beta
```

`--kit-args-file <FILE>` 读取 `name=value` 条目，忽略空行和 `#` 注释。后面的文件覆盖前面的文件；`--kit-arg` 覆盖文件。对于重复的 CLI 键，最后一个值获胜。缺少必需值、未知参数、未声明的占位符和无效值会在创建前失败。需要时将相同的标志传递给 `sbx kit validate` 或 `sbx kit inspect`。参数值可能保留在 shell 历史记录中，并以未加密方式存储在参数文件中。

## 沙箱块

```yaml
sandbox:
  image: <image-ref>
  build:
    context: .
    dockerfile: Dockerfile
    args:
      AGENT_VERSION: "1.0.0"
    target: runtime
    platforms:
      - linux/amd64
  entrypoint: [my-agent, "--flag"]
  command:
    default: ["--task-mode"]
    interactive: []
  resources:
    cpu: 2
    memory: 4g
    gpu: "1"
```

| 字段 | 必需 | 描述 |
| -------------------- | -------- | --------------------------------------------------------------------------------------------------------------- |
| `sandbox.image` | 当省略 `extends:` 时 | Docker 镜像引用。 |
| `sandbox.build` | 否 | 构建配置。运行时支持待定，因此带有 `build:` 的套件也必须设置 `image:`。 |
| `sandbox.entrypoint` | 否 | 固定的进程前缀，作为字符串数组。第一个元素是代理二进制文件。 |
| `sandbox.command` | 否 | 特定模式的参数尾部。对 `default` 使用列表简写，或使用带有 `default` 和 `interactive` 的映射。 |
| `sandbox.resources` | 否 | 可选的 CPU、内存和 GPU 约束。内存使用字节大小字符串，如 `4096m` 或 `4g`。 |

有效命令是非交互式启动的 `entrypoint` 加 `command.default`，以及 TTY 会话的 `entrypoint` 加 `command.interactive`。如果省略 `interactive`，则回退到 `default`。

对于使用 `extends:` 的套件，`sandbox.command` 替换完整的继承参数尾部，包括父级 `sandbox.entrypoint` 中二进制文件后面的标志。它不追加到该尾部。定义子级需要的每个参数。例如，添加 `--settings` 的 `claude` 子级也必须包含 `--dangerously-skip-permissions` 以保留该行为。

代理的容器镜像必须提供：

- UID 1000 的非 root `agent` 用户，具有无密码 sudo。
- 由 `agent` 拥有的 `/home/agent/` 主目录。
- 在 sudo 下保留的 HTTP 代理环境变量（`HTTP_PROXY`、`HTTPS_PROXY`、`NO_PROXY`）。
- 代理二进制文件，内置或使用 [`setup.install`](#设置) 安装。

在 `docker.io/sbx/shell-docker-image:latest` 之上构建以获得这些基本要求。

## 代理说明

在 `agentInstructions` 下声明这些字段：

| 字段 | 描述 |
| ---------- | --------------------------------------------------------------------------------------------------- |
| `filename` | AI 配置文件名称。对 `kind: sandbox` 有意义；对 `kind: mixin` 忽略并发出警告。 |
| `content` | Markdown 说明。对于沙箱，内联到配置文件中。对于混入，写入套件内存。 |

对于混入，引擎将 `content` 写入 `<dir-of-AI-file>/kits-memory/<kit-name>.md`，并向基础 AI 文件添加 `## Kits` 指针部分。这将每个混入的说明保存在单独的文件中。

生成的配置文件位于沙箱内挂载工作区的父目录中。它位于挂载之外，不会替换项目中的说明文件。沙箱套件的内联说明直接进入该配置文件。

## 凭据

套件声明它需要的凭据以及代理如何将它们注入到出站请求中。它不声明主机发现来源。用户通过密钥存储或首次运行提示提供值，[凭据绑定](/ai/sandboxes/configuration/credentials)授权其使用。套件无法读取任意主机环境变量或文件。

`credentials` 是一个列表；每个条目命名一个 `service` 并配置一个或多个身份验证机制。

| 字段 | 描述 |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `service` | 凭据标识符，与使用 `sbx secret set` 存储的值匹配。小写短横线分隔。 |
| `description` | 可选。在批准[绑定](/ai/sandboxes/configuration/credentials#credential-bindings)时向用户显示。 |
| `required` | 将凭据标记为代理必需。如果它没有绑定，`sbx` 会警告并在凭据被扣留的情况下启动。默认 `false`。 |
| `provider` | 保留用于提供者注册表。接受并发出警告，没有运行时效果。 |
| `apiKey` | API 密钥注入（参见 [apiKey](#apikey)）。 |
| `oauth` | OAuth 拦截（参见 [oauth](#oauth)）。 |

每个服务必须声明 `apiKey`、`oauth` 或两者。当两者在运行时都解析时，API 密钥优先，OAuth 作为后备。

### `apiKey`

| 字段 | 描述 |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name` | 凭据的环境变量名称（例如 `ANTHROPIC_API_KEY`）。 |
| `proxyManaged` | 如果为 `true`，`sbx` 在容器内将 `name` 设置为 `proxy-managed` 哨兵值。默认 `false`。 |
| `inject[].domain` | 要注入凭据的域名。也必须在 [`permissions.network`](#网络) 中允许。 |
| `inject[].header` | 代理设置的 HTTP 头（例如 `x-api-key`、`Authorization`）。 |
| `inject[].format` | 头值格式，带有一个 `%s` 占位符（例如 `"%s"` 或 `"Bearer %s"`）。与 `scheme` 互斥。 |
| `inject[].scheme` | 常见身份验证方案的简写。`bearer` 扩展为 `Authorization: Bearer %s`；`basic` 需要 `username`。与 `format` 互斥。 |
| `inject[].username` | HTTP Basic 身份验证的用户名，例如 Git over HTTPS 的 `x-access-token`。 |

### `oauth`

对于使用 OAuth 进行身份验证的代理（例如 Claude Code），代理拦截令牌响应并用哨兵替换真实令牌，然后在出站请求中换回真实令牌。默认情况下，令牌永远不会进入沙箱。设置 `passthrough: true` 选择退出哨兵掩码，并将真实令牌响应发送到沙箱中。

| 字段 | 描述 |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `tokenEndpoint.host` / `path` | 代理拦截的 OAuth 令牌端点。 |
| `sentinels.accessToken` / `refreshToken` | 写入容器代替真实令牌的哨兵值。 |
| `credentialFile.path` | 在容器内写入凭据文件的位置（`~` 扩展）。 |
| `credentialFile.structure` | 声明式 JSON 形状。支持 `{{.AccessToken}}`、`{{.RefreshToken}}`、`{{.ExpiresAt}}` 和 `{{.Scopes}}`。 |
| `credentialFile.template` | Go 模板。支持 `{{.AccessToken}}`、`{{.RefreshToken}}`、`{{.ExpiresAt}}`、`{{.Scopes}}` 和 `{{.ScopesJSON}}`。 |
| `resourceHosts` | 代理在出站请求中附加令牌的 API 主机，与令牌端点主机不同。 |
| `skipIfEnv` | 为兼容性接受，但对于模式 v2 忽略。v2 绑定是权威的，而不是主机环境变量。 |
| `responseFields` | 覆盖代理从令牌响应中读取的默认字段名称。 |
| `passthrough` | 如果为 `true`，代理将令牌响应原样传递，而不是用哨兵替换令牌。 |

`credentialFile.structure` 提供 `credentialFile.template` 的声明式替代方案。引擎将其渲染为格式良好的 JSON。如果设置了两个字段，`structure` 优先。

## 网络

网络出口在 `permissions.network` 下声明。凭据不再携带自己的域名映射 — 代理仅将凭据注入其 [`apiKey.inject`](#apikey) 列出的域名，沙箱到达的每个域名都必须在此处允许。

| 字段 | 描述 |
| --------------------------- | --------------------------------------------------------------------------------------------------------------- |
| `permissions.network.allow` | 沙箱可以到达的域名。 |
| `permissions.network.deny` | 沙箱被阻止到达的域名。拒绝优先于允许，包括跨组合套件。 |

允许和拒绝模式：

| 模式 | 示例 | 状态 |
| --------------------- | ------------------------ | --------------------------- |
| 精确主机 | `api.example.com` | 已强制执行 |
| 精确主机和端口 | `api.example.com:8080` | 已强制执行 |
| 单标签通配符 | `*.example.com` | 已强制执行 |
| 多标签通配符 | `**.example.com` | 已解析；强制执行待定 |
| 端口范围 | `api.example.com:80-443` | 已解析；强制执行待定 |
| 端口通配符 | `api.example.com:*` | 已解析；强制执行待定 |
| CIDR | `10.0.0.0/8` | 已解析；强制执行待定 |

在 v1 中这是 `network:` 块（`allowedDomains` / `deniedDomains`，加上 `serviceDomains` / `serviceAuth`）。在 v2 中，这些字段是解码错误。

## 端口

将 `ports` 声明为条目列表，以将沙箱服务暴露给主机：

| 字段 | 描述 |
| ----------- | ------------------------------------------------------------------- |
| `container` | 容器端口，1 到 65535。 |
| `protocol` | `tcp` 或 `udp`。空值发布一种协议族；见下文。 |
| `name` | 可选标签，由列出已发布端口绑定的工具显示。 |

主机端口临时分配。除非服务在 IPv6 上监听，否则将 `protocol` 留空：空值仅发布 IPv4（`127.0.0.1`），这是绑定到 `0.0.0.0` 的服务所需的，而 `tcp` 发布 `127.0.0.1` 和 `::1` — 通过 `::1` 到达的客户端被接受，然后如果沙箱中没有任何东西在那里监听则重置。用户可以使用 `sbx port publish <SANDBOX> <HOST_PORT>:<SANDBOX_PORT>` 固定主机端口。

## 环境

| 字段 | 描述 |
| ----------- | ---------------------------------------------- |
| `environment.variables` | 直接在容器中设置的键值对。 |

不要设置 `DASH_`、`SBX_` 或 `DOCKER_` 变量，避免覆盖 `HOME`、`USER`、`SHELL`、`PATH`、`LD_PRELOAD` 和 `LD_LIBRARY_PATH`。运行时保留这些名称并可能覆盖它们。

## 设置

`setup.install`、`setup.startup` 和 `setup.files` 是命令或文件列表，具有此处描述的字段。

### 执行顺序

创建沙箱时，套件内容按以下顺序应用：

1. 网络权限和环境变量。
2. `files/home/` 下的静态文件。
3. `setup.install` 命令，按声明顺序。
4. `setup.files` 条目。
5. `setup.startup` 命令为每次沙箱启动注册。
6. `files/workspace/` 下的静态文件，在工作区准备好后。对于 `--clone`，这意味着在克隆仓库之后。

对于堆叠套件，每个阶段的条目按 `--kit` 顺序应用。安装命令可以使用 `files/home/` 中的捆绑文件，但不能使用 `files/workspace/` 或 `setup.files` 中的文件，因为这些文件稍后才会到达。

`sbx kit add` 重新创建沙箱而不是就地修改它。它支持限于 `environment.variables`、`setup.install`、`setup.startup` 和 `permissions.network.allow` 的混入套件，它们遵循与沙箱创建相同的顺序。启动命令在添加套件后运行，并在每次后续沙箱启动时运行。该命令拒绝声明静态文件或 `setup.files` 的套件。要使用这些字段，请在创建沙箱时包含该套件。

### install

在应用套件时同步运行，无论是在沙箱创建期间还是通过 `sbx kit add`。Shell 字符串传递给 `sh -c`。

套件安装命令从模板镜像配置的 `WORKDIR` 开始。Docker 提供的模板使用 `/home/agent/workspace`，这不一定是直接挂载或克隆模式沙箱中的主工作区。不要依赖当前目录定位工作区文件。对来自 `files/home/` 的捆绑资产使用绝对路径。

| 字段 | 默认 | 描述 |
| ------------- | ------- | ----------------------------- |
| `command` | — | Shell 命令字符串。 |
| `user` | `"0"` | 以该用户运行。`"0"` = root。 |
| `description` | — | 人类可读描述。 |

### startup

在每次沙箱启动时运行。字符串数组，不由 shell 解释。数组中的 `$WORKSPACE_DIR` 引用原样传递。要扩展它，请通过 shell 运行命令，例如 `["sh", "-c", "..."]`。

| 字段 | 默认 | 描述 |
| ------------- | -------- | ----------------------------------- |
| `command` | — | 命令和参数，作为字符串数组。 |
| `user` | `"1000"` | 以该用户运行。`"1000"` = agent。 |
| `background` | `false` | 阻止后续启动命令直到此命令完成。设置为 `true` 让后续命令无需等待即可运行。 |
| `description` | — | 人类可读描述。 |

启动命令是非交互式的。它们在代理连接之前运行，没有终端连接，因此无法提示用户（例如，交互式 `aws login` 将挂起或失败）。它们也不会门控代理的入口点：一旦启动命令被调度，代理就会启动，无论 `background` 如何。`false` 值在启动调度程序内等待，然后再运行下一个命令；它不会延迟代理入口点。对可以与代理一起运行的工作使用启动命令。对需要在代理运行之前落到磁盘上的任何值使用 `setup.files`。

启动命令必须是幂等的。它们在每次沙箱启动时运行，并在容器重新启动时重放，因此在第二次调用时失败或行为不当的命令会破坏重新启动路径。使用存在性检查保护工作，使用 upsert 而不是 insert，并优先使用收敛到相同最终状态的命令，无论运行多少次。

### files

在沙箱启动时写入的文件，具有运行时替换。

| 字段 | 默认 | 描述 |
| --------------- | -------- | --------------------------------------------------------- |
| `path` | — | 绝对容器路径。 |
| `content` | — | 文件内容。写入 `${WORKDIR}` 作为工作区路径。 |
| `mode` | `"0644"` | 八进制文件权限。 |
| `onlyIfMissing` | `false` | 如果文件已存在则跳过。 |

运行时以 UID 1000 的 agent 用户身份写入这些文件。目标路径必须对该用户可写。要写入 root 拥有的路径（如 `/etc`），请使用 `install` 命令，默认以 root 运行。如果 agent 以后需要修改文件，请在 install 命令中设置所有权。

在 `content` 中写入 `${WORKDIR}`，在命令中写入 `$WORKSPACE_DIR`。三个名称看起来相似，但含义不同：

| 名称 | 是什么 | 适用位置 |
| --------------- | ------------------------------------------------------------- | ------------------------------------------------ |
| `${WORKDIR}` | 工作区路径的占位符 | 仅 `setup.files[].content` |
| `WORKSPACE_DIR` | 运行时设置为工作区路径的环境变量 | Shell 命令和代理 |
| `WORKDIR` | 模板镜像的 Dockerfile 工作目录 | 命令启动位置，参见 [install](#install) |

运行时仅在创建沙箱时，在 `content` 内替换 `${WORKDIR}`，从不在 `path` 或命令中。`WORKSPACE_DIR` 是环境变量，因此 `$WORKSPACE_DIR` 引用仅在 shell 运行命令时扩展。`install` 字符串通过 `sh -c` 运行。`startup` 数组不通过 shell 运行。Dockerfile `WORKDIR` 不定义环境变量。

### Shell 初始化和服务日志

使用 Docker 模板时，在 install 命令中将 shell 初始化追加到 `/etc/sandbox-persistent.sh`。保留现有内容并省略补全脚本：交互式和非交互式 Bash 命令都会源此文件。对于后台服务，将启动输出重定向到文件并使用 `sbx exec` 读取。使用 `background: true` 而不是尾随的 `&`。

## 静态文件

```text
my-kit/files/
├── home/       → /home/agent/
└── workspace/  → 主工作区路径
```

| 套件路径 | 容器目的地 |
| ------------------ | --------------------------------------- |
| `files/home/` | `/home/agent/`（配置文件、dotfiles） |
| `files/workspace/` | 主工作区路径 |

父目录自动创建。现有文件被覆盖。绝对路径和路径遍历序列（`../../`）被拒绝。

静态文件可以提供代码检查器设置、辅助脚本或代理技能。例如，Claude Code 项目技能属于 `files/workspace/.claude/skills/<NAME>/SKILL.md`。

## 卷

将 `volumes` 声明为具有这些字段的挂载列表：

| 字段 | 描述 |
| ------ | ------------------------------------------------------------------- |
| `path` | 必需的绝对容器路径。 |
| `type` | 空值表示块支持卷，`tmpfs` 表示 RAM 支持存储。 |
| `size` | 可选的字节大小字符串。 |
| `mode` | 可选的八进制权限。 |

卷仅在创建沙箱时应用。`sbx kit add` 无法将卷附加到正在运行的容器。

## 分叉现有代理

此示例需要带有内置 v2 代理的较旧 `sbx` 版本。内置名称使用最新 `sbx` 为沙箱创建选择 v3 套件。有关 v3 自定义，请参阅[组合套件集](/ai/sandboxes/customize/author/kit-sets)。

沙箱套件（`kind: sandbox`）从头定义完整代理。最常见的变体是内置代理的分叉。使用 `extends:` 继承父级的完整配置，仅声明要更改的字段。此示例替换内置 `claude` 入口点，使 Claude Code 使用手动权限模式而不是绕过批准提示：

```yaml [claude-safe/spec.yaml]
schemaVersion: "2"
kind: sandbox
name: claude-safe
displayName: Claude Code (with approval prompts)
description: Claude Code in manual permission mode

extends: claude

sandbox:
  entrypoint: [claude, "--permission-mode", "manual"]
```

子级继承内置镜像、凭据、网络权限、持久卷、设置、MCP 集成、代理说明、设置条目和环境变量。其 `sandbox.entrypoint` 替换继承的入口点。

通过在内置代理名称位置传递沙箱套件来启动：

```console
$ sbx run ./claude-safe
```

## 安装内部 CA 证书

将每个 PEM 编码的根证书放在带有 `.crt` 扩展名的 `files/home/` 下。对于 `files/home/internal-ca.crt`，使用：

```yaml [internal-ca/spec.yaml]
schemaVersion: "2"
kind: mixin
name: internal-ca
setup:
  install:
    - command: "install -m 0644 /home/agent/internal-ca.crt /usr/local/share/ca-certificates/internal-ca.crt && update-ca-certificates"
      user: "0"
```

这会更新系统信任存储。对于多个 CA，在运行 `update-ca-certificates` 之前安装每个证书。

## 沙箱管理的代理配置

内置代理套件为沙箱设置保留以下路径。将这些路径视为沙箱管理的，即使文件仅用于特定功能。不要用静态文件、`setup.files` 或 install 命令定向它们。后续设置可能会替换您的内容或依赖于您的文件删除的设置。在此表中，`~` 是 `/home/agent`。

| 内置代理套件 | 管理的配置路径 |
| ------------------ | --------------------------- |
| `claude` | `~/.claude.json`、`~/.claude/settings.json`、`~/.claude/.config.json` |
| `codex` | `~/.codex/config.toml` |
| `copilot` | `~/.copilot/config.json` |
| `cursor` | `~/.cursor/cli-config.json` |
| `devin` | `~/.config/devin/config.json`、`~/.config/devin/mcp_config.json` |
| `kiro` | `~/.kiro/settings/mcp.json` |
| `opencode` | `~/.config/opencode/opencode.json` |

在支持时使用单独的设置文件：Claude Code 接受 `--settings`，OpenCode 读取 `OPENCODE_CONFIG`。不要对代理在初始化期间必须读取的设置使用 `setup.startup`；启动命令不会门控入口点。

## 验证和检查套件

在共享套件之前使用这些命令检查它：

- `sbx kit validate <path>` — 检查套件目录或 ZIP 是否格式良好。
- `sbx kit inspect <path>` — 显示套件详情。添加 `--json` 获取机器可读输出。

添加 `--offline` 以验证或检查本地目录或 ZIP，而无需启动守护程序或登录。离线检查跳过套件来源和签名策略；它们不会确定套件是否被允许加载。

## 打包和分发

- `sbx kit pack <path> -o <file.zip>` — 将目录打包为 ZIP 文件以共享。
- `sbx kit push <path> <ref>` — 发布到 OCI 注册表（例如 `ghcr.io/myorg/my-kit:1.0`）。
- `sbx kit pull <ref>` — 下载套件到工作目录，模式 v1 为 `.zip`，模式 v2 为 `.tar.gz`。使用 `--output <FILE>` 选择输出路径。

对于 Docker Hub，`sbx kit pull` 和 `sbx kit push` 使用来自 `sbx login` 的会话。对于其他注册表，它们优先使用通过 [`sbx secret set --registry`](/ai/sandboxes/configuration/credentials#registry-credentials) 存储的凭据。两个命令都回退到 Docker 凭据存储，因此来自 `docker login` 的凭据也可用。

## 签名和验证套件

使用兼容 cosign 的 Sigstore 签名来验证谁批准了套件以及其签名内容未更改。默认情况下签名是无密钥的。使用证书身份和 OpenID Connect (OIDC) 发行者验证无密钥签名：

```console
$ sbx kit sign ./my-kit/
$ sbx kit verify \
    --certificate-identity user@example.com \
    --certificate-oidc-issuer https://accounts.google.com \
    ./my-kit/
```

对于基于密钥的签名，使用 ECDSA P-256 密钥对：

```console
$ sbx kit sign --key cosign.key ./my-kit/
$ sbx kit verify --key cosign.pub ./my-kit/
```

对于本地目录，`sbx kit sign` 在 `spec.yaml` 旁边写入 `kit.sig.bundle` 文件。提交此文件，以便消费者可以验证从 Git 仓库加载的套件。

Git 换行转换和清理过滤器可能会使源签名失效。如果 `sbx kit sign` 警告这些转换，请确保 Git 在共享 Git 引用之前保持签名文件不变。

对于 OCI 套件，签名存储为 OCI referrer。您可以在推送后签名 OCI 套件，或一步推送并签名：

```console
$ sbx kit push ./my-kit/ ghcr.io/myorg/my-kit:1.0 --sign
```

ZIP 套件无法携带可验证的签名。

### 检查来源

推送套件还会附加来源证明，记录其内容摘要、声明的沙箱镜像，以及从工作树推送时的源 Git 提交。检查它以查看已发布套件的来源：

```console
$ sbx kit provenance ghcr.io/myorg/my-kit:1.0
```

默认情况下来源未签名。使用 `sbx kit push --sign` 在发布时签名套件清单及其来源。

### 要求签名套件

在要求签名之前，将 [`kit.trustedSigners`](/ai/sandboxes/configuration/settings#kittrustedsigners) 设置为您信任的身份或密钥。否则，`sbx` 使用默认策略，信任由 Google 的 OpenID Connect 发行者证明的 Docker 员工身份。无密钥策略必须同时指定证书身份及其 OpenID Connect 发行者：

```console
$ sbx settings set kit.trustedSigners \
    '[{"identity":"release-bot@example.com","issuer":"https://accounts.google.com"}]'
$ sbx settings set kit.requireSignature true
```

要信任基于密钥的签名，请将策略设置为公钥路径：

```console
$ sbx settings set kit.trustedSigners '[{"key":"/path/to/cosign.pub"}]'
$ sbx settings set kit.requireSignature true
```

当 `kit.requireSignature` 为 `true` 时，`sbx` 拒绝未签名的套件、与 `kit.trustedSigners` 不匹配的签名以及 ZIP 套件。当从本地目录、Git 仓库或 OCI 注册表加载套件时，此策略适用。

签名覆盖 `spec.yaml` 和套件的 `files/` 内容，但不覆盖可变依赖项，如镜像标签或 install 和 startup 命令下载的内容。当这些依赖项必须保持不可变时，按摘要或校验和固定它们。

## 模式版本

从 Docker Sandboxes 0.36 版本开始支持模式 v2。对于此页面上的语法使用 `schemaVersion: "2"`。版本 `"1"` 也仍然接受。V3 是专门为完全使用 v3 工作负载和混入构建的环境设计的单独格式。V3 套件无法与 v1 或 v2 套件组合。有关该工作流，请参阅 [Kits v3](/ai/sandboxes/customize/)。

迁移到 `schemaVersion: "2"` 时，将 v1 字段替换为其 v2 等效项：

| v1 | v2 |
| ------------------------------------------- | ---------------------------------------- |
| `credentials.sources.<id>` | 带有 `service` 的 `credentials:` 列表条目 |
| `network.allowedDomains` / `deniedDomains` | `permissions.network.allow` / `deny` |
| `network.serviceDomains` / `serviceAuth` | `credentials[].apiKey.inject` |
| `network.publishedPorts` / `publishedPorts` | 顶级 `ports` |
| 独立 `oauth:` 块 | `credentials[].oauth` |
| `oauth.skipIfEnv` | 接受但忽略 |
| `environment.proxyManaged` | `credentials[].apiKey.proxyManaged` |
| `memory` / `agentContext` | `agentInstructions.content` |
| `kind: agent` / `agent:` 块 | `kind: sandbox` / `sandbox:` 块 |
| `sandbox.aiFilename` | `agentInstructions.filename` |
| `sandbox.entrypoint.run` | `sandbox.entrypoint` |
| `sandbox.entrypoint.args` | `sandbox.command.default` |
| `sandbox.entrypoint.ttyArgs` | `sandbox.command.interactive` |
| `tmpfs:` | 带有 `type: tmpfs` 的 `volumes:` 条目 |
| `volumes:`（映射形式） | `volumes:` 序列（`- path: <path>`） |
| `commands:` / `commands.initFiles` | `setup:` / `setup.files` |
| `settings:` / `kitDir` / `persistence` | 已移除 |

凭据发现也在 v2 中移出了套件：套件声明它需要哪些凭据以及如何注入它们，但每个值的来源由用户通过[凭据绑定](/ai/sandboxes/configuration/credentials#credential-bindings)控制。

> [!NOTE]
> `mixins` 和 `sandbox.build` 被解析器接受，但运行时支持待定。设置 `sandbox.build` 的套件也必须设置 `sandbox.image`。

## 将环境迁移到 v3

选择 [v3 工作负载](/ai/sandboxes/customize/use-kits#published-v3-workloads)，转换或替换其混入，并创建单独的沙箱。每个选定的套件都必须使用 v3。运行现有沙箱会保留其记录的套件配置。

对于环境文件，请参阅[添加 v3 套件](/ai/sandboxes/configuration/environment-files#add-v3-kits)。保持其 `schemaVersion: "1"`：环境文件版本独立于套件描述符版本。

仅更改 `schemaVersion` 不会转换套件。将可重用镜像内容与沙箱初始化分开，并声明运行时功能：

| V2 表面 | V3 等效项 |
| --- | --- |
| `kind: sandbox` | 带有 Dockerfile 配方的 `kind: workload` |
| `sandbox.image` | Dockerfile `FROM` |
| `sandbox.entrypoint`、`sandbox.command`、`environment.variables` | Dockerfile `ENTRYPOINT`、`CMD` 和 `ENV` |
| `extends` | 用于组合的混入，或带有自己描述符的派生工作负载镜像 |
| `setup.install` | 用于可重用内容的 Dockerfile `RUN`；用于沙箱初始化的生命周期 `install` |
| `setup.startup` 和 `setup.files` | 生命周期功能 `startup` 和 `files` |
| `setup.files[].onlyIfMissing: true` | 生命周期 `files[].overwrite: false` |
| 自动 `files/home/` 和 `files/workspace/` 注入 | Dockerfile `COPY`，对运行时挂载提供的目的地使用生命周期钩子 |
| `permissions.network` 和 `credentials` | 网络策略和凭据功能 |
| `agentInstructions` | 代理上下文功能 |
| `setup.files[].content` 中的 `${WORKDIR}` | 生命周期 [`files` 内容](/ai/sandboxes/customize/author/#generated-files)中的 `${{ kit.env.WORKSPACE_DIR }}` |

转换运行时设置和功能声明时，请遵循 [v3 创作指南](/ai/sandboxes/customize/author/)。使用[套件集](/ai/sandboxes/customize/author/kit-sets)将已发布的 v3 组件与您的设置组合。要从基础镜像重建代理环境，请遵循[构建代理工作负载](/ai/sandboxes/customize/author/build-an-agent)。
