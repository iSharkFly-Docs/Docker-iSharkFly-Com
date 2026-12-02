---
title: Docker Sandboxes 设置
description: 使用 sbx settings 配置 Docker Sandboxes。查看有效值、管理持久覆盖，以及为支持的设置使用环境变量。
---

# Docker Sandboxes 设置

使用 `sbx settings` 在您的主机上配置 Docker Sandboxes，包括剪贴板访问、套件来源和沙箱创建的默认值。设置适用于您的本地沙箱。对于项目特定的配置，请使用[环境文件](/ai/sandboxes/configuration/environment-files)。

这些命令通过本地守护进程读取和写入设置，如果需要会启动它。覆盖在 CLI 调用和守护进程重启之间持久存在。

## 查看设置

列出设置及其有效值、类型、来源和描述：

```console
$ sbx settings ls
```

长值和描述在表格中被截断。使用 `sbx settings ls --no-trunc` 获取完整文本，或 `sbx settings ls --json` 获取 JSON 输出。JSON 记录还包括默认值和环境变量名称（如果可用）。

要检查一个设置：

```console
$ sbx settings get clipboard.imagePaste
false
$ sbx settings get clipboard.imagePaste --json
```

默认情况下，`get` 仅打印有效值。使用 `--json` 或 `--format yaml` 获取完整的设置记录，包括来源和默认值。

## 更改设置

通过传递设置键和所需类型的值来设置覆盖。例如，允许沙箱代理从您的主机剪贴板读取图像：

```console
$ sbx settings set clipboard.imagePaste true
```

对于 JSON 值，引用参数以便您的 shell 完整传递它。此示例允许来自 Docker Hub 和您组织的 GitHub 仓库的套件：

```console
$ sbx settings set kit.allowedSources '["docker.io/","github.com/myorg/"]'
```

JSON 数组和对象替换整个值。包含您要保留的任何条目。

使用 `unset` 删除覆盖：

```console
$ sbx settings unset clipboard.imagePaste
```

设置回退到其环境变量（如果设置）或其默认值。将值设置为等于其内置默认值也会删除存储的覆盖。

### 值优先级

对于每个设置，第一个可用的值获胜：

1. 设置的环境变量（如果有）
2. 使用 `sbx settings set` 写入的用户覆盖
3. 内置默认值

`sbx settings ls` 中的 `SOURCE` 列将选定的来源标识为 `envvar`、`override` 或 `default`。如果环境变量优先，`set` 仍然更新存储的覆盖并报告为什么有效值没有更改。`unset` 仅删除存储的覆盖，不删除环境变量。

### 更改何时生效

大多数更改在大约五秒内生效。`RESTART` 列中标记为 `yes` 的设置需要守护进程重启才能让现有守护进程端使用者生效：

```console
$ sbx daemon restart
```

`set` 和 `unset` 命令在需要时打印重启提醒。某些设置仅在创建沙箱时应用：更改模板默认值或磁盘大小不会更新现有沙箱。代理设置对于 CLI 请求、守护进程流量和沙箱流量有单独的时机。请参阅[代理更改何时生效](/ai/sandboxes/configuration/upstream-proxy#when-changes-take-effect)。

## 环境变量

某些设置有环境变量等效项，列在下面的参考条目中。这些变量在主机上配置 Docker Sandboxes。它们不设置沙箱内的环境变量。

守护进程在启动时继承环境变量。在第一个 `sbx` 命令之前导出变量，或者从您设置它的 shell 重启现有守护进程。例如：

```console
$ export DOCKER_SANDBOXES_TLS_ALLOW_NEGATIVE_SERIAL=true
$ sbx daemon restart
$ sbx settings get tls.allowNegativeSerial
true
```

更改您的 shell 环境不会更改正在运行的守护进程的环境，即使对于通常无需重启即可生效的设置也是如此。要返回存储的覆盖或默认值，请删除变量并重启：

```console
$ unset DOCKER_SANDBOXES_TLS_ALLOW_NEGATIVE_SERIAL
$ sbx daemon restart
```

在本地读取设置的 CLI 操作在每次调用时使用它们自己的环境。使用这些变量时，保持 CLI 和守护进程环境一致。使用 `sbx settings set` 进行持久覆盖可以避免需要在每个 shell 中导出变量。

### 迁移已弃用的环境覆盖

Docker Sandboxes v0.55 忽略下表中的环境覆盖。在升级之前，使用 `sbx settings set` 保存您需要的任何值。例如，在变量仍然设置的 Bash 或 Zsh shell 中：

```console
$ sbx settings set clipboard.imagePaste "$DOCKER_SANDBOXES_CLIPBOARD_IMAGE_PASTE"
```

引用值以将 JSON 数组和对象保留为一个参数。保存其值后，从 shell 启动文件或服务配置中删除已弃用的导出。

| 已弃用的环境变量 | 设置键 |
| --- | --- |
| `DOCKER_SANDBOXES_CLIPBOARD_IMAGE_PASTE` | `clipboard.imagePaste` |
| `DOCKER_SANDBOXES_KIT_ALLOWED_SOURCES` | `kit.allowedSources` |
| `DOCKER_SANDBOXES_KIT_ALLOW_LOCAL` | `kit.allowLocalKits` |
| `DOCKER_SANDBOXES_KIT_IGNORE_TLOG` | `kit.ignoreTransparencyLog` |
| `DOCKER_SANDBOXES_KIT_REQUIRE_SIGNATURE` | `kit.requireSignature` |
| `DOCKER_SANDBOXES_KIT_TRUSTED_SIGNERS` | `kit.trustedSigners` |
| `DOCKER_SANDBOXES_MODEL_PROVIDERS` | `model.providers` |
| `DOCKER_SANDBOXES_SSH_AUTO_CREATE` | `ssh.autoCreate` |
| `DOCKER_SANDBOXES_SSH_DEFAULT_AGENT` | `ssh.defaultAgent` |
| `DOCKER_SANDBOXES_SSH_DEFAULT_TEMPLATE` | `ssh.defaultTemplate` |
| `DOCKER_SANDBOXES_SSH_WORKSPACE_ROOT` | `ssh.workspaceRoot` |
{aria-label="已弃用的环境变量和替换设置键"}

在升级之前保留任何套件来源限制、受信任签名者和签名要求。没有保存的设置或管理员策略，本地套件是允许的，签名是可选的。管理员约束仍然有效。

使用 `sbx daemon restart` 更改 SSH 设置后重启守护进程。其他支持的环境绑定保持不变。

## 设置参考

每个条目列出其内置默认值（覆盖之前）。环境变量仅在设置有直接等效项时出现。使用 `sbx settings ls` 检查您安装版本支持的值。

### 代理和主机访问

#### browser.enabled {.wrap-anywhere}

- 类型：布尔值
- 默认值：true

将此设置为 `false` 以防止沙箱进程在您的主机浏览器中打开 URL：

```console
$ sbx settings set browser.enabled false
```

这也会阻止重定向到 localhost 的沙箱内 OAuth 登录。

#### clipboard.imagePaste {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

打开此设置以使用 `Ctrl+V` 将截图和其他主机剪贴板图像粘贴到 Claude Code 和 Codex 等代理中。文本粘贴不需要此设置。

```console
$ sbx settings set clipboard.imagePaste true
```

这授予沙箱进程访问主机剪贴板图像的权限。更改适用于正在运行的沙箱，无需重新创建它们。将其设置为 `false` 以撤销该访问。请参阅[图像粘贴](/ai/sandboxes/faq#can-i-paste-images-into-an-agent)了解支持的行为。

#### claude.chrome {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

打开此设置以让沙箱 Claude Code 通过 Claude in Chrome 访问主机浏览器标签：

```console
$ sbx settings set claude.chrome true
```

更改适用于从正在运行的沙箱的新浏览器连接。将其设置为 `false` 以阻止进一步的连接；已建立的连接保持活动状态，直到您结束 Claude 浏览器会话。请参阅 [Claude in Chrome](/ai/sandboxes/agents/claude-code#claude-in-chrome) 了解身份验证要求和设置。

#### claude.remoteControl {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

在沙箱内使用 Claude Code 的 `/remote-control` 命令之前打开此设置：

```console
$ sbx settings set claude.remoteControl true
```

Docker Sandboxes 在主机上保留 Remote Control 环境和会话凭据。沙箱接收占位符，代理仅在此设置启用时为它们所属的环境或会话提供真实凭据。远程提供的环境变量和 MCP 配置不会传递到沙箱中。

将此设置为 `false` 以停止代理提供 Remote Control 凭据。更改适用于来自正在运行的沙箱的请求。请参阅 [Claude Code remote control](/ai/sandboxes/agents/claude-code#remote-control)。

#### env.rememberHostCommands {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

当您反复运行受信任的环境文件并希望批准其主机命令一次（直到这些命令更改）时使用此设置：

```console
$ sbx settings set env.rememberHostCommands true
```

首次批准仍然是必需的。命令以您的权限在主机上运行，在沙箱外部。将设置保留为 `false` 以在每次调用时要求批准，或使用 `--force` 仅批准一次调用。请参阅[环境生命周期命令](/ai/sandboxes/configuration/environment-files#lifecycle)。

#### mounts.allowSensitiveState {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

本地沙箱拒绝其解析路径与 Docker Sandboxes 配置、状态或文件系统凭据目录重叠的主机挂载。这包括只读挂载和广泛的工作区，例如包含受保护目录的主目录。选择较窄的主机源以避免暴露此数据。

如果您打算授予该访问权限，请在创建沙箱、添加挂载或通过套件更改引入受保护挂载之前启用该设置：

```console
$ sbx settings set mounts.allowSensitiveState true
```

[组织文件系统策略](/ai/governance/organization/policies/filesystem)仍然适用，即使启用此设置也可以阻止挂载。启用此设置可能会向沙箱进程暴露敏感的主机数据。

将其设置为 `false` 以阻止与受保护目录重叠的进一步挂载：

```console
$ sbx settings set mounts.allowSensitiveState false
```

禁用该设置不会撤销通过已允许挂载的访问。删除这些挂载或删除沙箱以撤销该访问。使用受保护挂载创建或重新创建沙箱需要再次启用该设置。

#### sandbox.fuse {.wrap-anywhere}

- 类型：布尔值
- 默认值：true

暴露 `/dev/fuse` 并授予 `SYS_ADMIN` 能力，以便进程可以在本地沙箱中挂载 FUSE 文件系统。将此设置为 `false` 以禁用您创建的沙箱的 FUSE 访问：

```console
$ sbx settings set sandbox.fuse false
```

更改仅适用于新创建的沙箱。现有沙箱保留其 FUSE 配置，包括重启后。要为一个沙箱禁用访问，请在其环境文件中将 [`sandboxOptions.fuse`](/ai/sandboxes/configuration/environment-files#sandboxoptions) 设置为 `false`。当此设置为 `false` 时，环境文件无法启用 FUSE 访问。云沙箱不支持 FUSE。

#### ssh.agentForwardingEnabled {.wrap-anywhere}

- 类型：布尔值
- 默认值：true

当沙箱不应该能够从您的主机 SSH 代理请求签名时（包括用于 Git 身份验证和提交签名），将此设置为 `false`：

```console
$ sbx settings set ssh.agentForwardingEnabled false
$ sbx daemon restart
```

重启守护进程将更改应用于现有转发器。启用转发时，私钥保留在主机上，但沙箱进程可以要求代理使用它们。请参阅 [SSH 代理凭据](/ai/sandboxes/configuration/credentials#ssh-agent)。

#### ssh.agentSocketPath {.wrap-anywhere}

- 类型：字符串
- 默认值：空字符串

当每个沙箱都应该使用相同的主机 SSH 代理（例如密码管理器的代理）时使用固定路径，无论哪个 shell 启动沙箱：

```console
$ sbx settings set ssh.agentSocketPath "$SSH_AUTH_SOCK"
$ sbx daemon restart
```

从 `SSH_AUTH_SOCK` 指向预期代理的 shell 运行此命令。该命令存储该路径，而不是对变量的引用。

当此设置为空时，Docker Sandboxes 使用每个客户端提供的 `SSH_AUTH_SOCK` 值。在 Windows 上，如果 `SSH_AUTH_SOCK` 也未设置，它使用 `\\.\pipe\openssh-ssh-agent` 命名管道。这适用于 Windows OpenSSH 以及当 1Password 的 SSH 代理提供该管道时。主机代理必须正在运行。设置 `SSH_AUTH_SOCK` 或配置 `ssh.agentSocketPath` 以使用不同的代理。

使用 `sbx settings unset ssh.agentSocketPath` 删除固定路径并重启守护进程以更新现有转发器。

### 克隆模式 Git 远程

#### clone.originFromSource {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

在主机上将此设置为 `true` 以将本地克隆模式沙箱中的 `origin` 指向 `/run/sandbox/source` 的只读主机仓库：

```console
$ sbx settings set clone.originFromSource true
```

默认情况下，沙箱继承主机的 `origin` URL。此设置仅更改 `origin`；其他传播的远程保持不变。在沙箱内，`git fetch origin` 检索已提交的主机更改供您合并或变基。沙箱无法推送到只读主机仓库。

更改在下次沙箱启动时应用。将此设置为 `false` 并重启沙箱以恢复继承的主机 `origin` URL。此设置没有环境变量覆盖。

#### clone.legacyTcpRemote {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

仅当 Git 客户端忽略远程的 `uploadpack` 设置且无法使用默认守护进程套接字传输时，才将此设置为 `true`：

```console
$ sbx settings set clone.legacyTcpRemote true
```

更改在下次沙箱启动时生效。此设置没有环境变量覆盖，并且从 `sbx settings ls` 中排除。使用 `sbx settings get clone.legacyTcpRemote` 检查其值。

TCP 兼容模式通过未经身份验证的 localhost Git 端口暴露仓库及其历史记录，主机上的其他本地帐户可以访问。将此保留为 `false` 以使用守护进程套接字。请参阅[沙箱远程行为](/ai/sandboxes/workflows/git#sandbox-remote-behavior)。

### 镜像和存储

#### platform.images.registryMirror {.wrap-anywhere}

- 类型：字符串
- 默认值：空字符串

当您的组织通过镜像仓库镜像路由 Docker Hub 拉取时使用此设置。指定主机，可选地带有端口和路径前缀，不带 URL 方案：

```console
$ sbx settings set platform.images.registryMirror registry.example.com/docker-remote
```

镜像适用于解析到 Docker Hub 的模板和套件引用。对其他镜像仓库的引用保持不变。空值禁用镜像。

裸的非回环主机还可以配置更改后创建的沙箱内的 Docker 拉取。带路径前缀的镜像不配置这些拉取。请参阅[镜像仓库镜像](/ai/sandboxes/configuration/registry-mirror)了解身份验证、证书要求以及如何将更改应用于现有沙箱。

#### platform.images.useDHI {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

打开此设置以在使用默认代理模板创建沙箱时使用 Docker Hardened Image 变体：

```console
$ sbx settings set platform.images.useDHI true
```

例如，默认模板 `docker/sandbox-templates:claude-code-docker` 变为 `dhi/sbx-templates:claude-code-docker`。镜像标签保持不变。显式 `--template` 或自定义套件镜像优先。

现有沙箱保留其模板。在更改设置后创建沙箱以使用选定的镜像变体。

#### sandbox.disk.dockerVolume {.wrap-anywhere}

- 类型：字符串
- 默认值：10g

如果沙箱需要更多空间用于 `/var/lib/docker` 下的 Docker 镜像、容器和卷，请增加此默认值。最小值为 512 MiB：

```console
$ sbx settings set sandbox.disk.dockerVolume 20g
```

大小在创建沙箱时应用。它不会调整现有卷的大小或增加沙箱工作区的大小。

要在不更改默认值的情况下为一个沙箱选择大小：

```console
$ DOCKER_SANDBOXES_DOCKER_SIZE=30g sbx create claude ~/my-project
```

此变量适用于该创建命令。它不会更改 `sbx settings get sandbox.disk.dockerVolume` 报告的值。

### 套件

#### kit.allowedSources {.wrap-anywhere}

- 类型：JSON
- 默认值：["docker.io/"]

在从远程镜像仓库或 Git 仓库安装其套件之前，在此处添加发布者。该值替换整个允许列表，因此保留您仍然需要的任何来源：

```console
$ sbx settings set kit.allowedSources '["docker.io/","github.com/myorg/"]'
```

前缀在路径段边界上匹配：`github.com/myorg/` 允许该组织的仓库，但不允许 `github.com/myorg-other/`。值 `["*"]` 允许任何远程来源。本地目录和 ZIP 文件由 [kit.allowLocalKits](#kitallowlocalkits) 控制。

请参阅[限制套件来源](/ai/sandboxes/customize/use-kits#restrict-kit-sources)了解来源格式和示例。

#### kit.allowLocalKits {.wrap-anywhere}

- 类型：布尔值
- 默认值：true

将此设置为 `false` 以要求套件来自远程来源而不是本地目录或 ZIP 文件：

```console
$ sbx settings set kit.allowLocalKits false
```

远程来源仍必须满足 [kit.allowedSources](#kitallowedsources)。在本地开发套件时保持此设置启用。允许本地套件不会在启用 [kit.requireSignature](#kitrequiresignature) 时免除它们的签名要求。

#### kit.requireSignature {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

打开此设置以拒绝未签名的套件和签名与您的受信任签名者不匹配的套件。首先配置 [kit.trustedSigners](#kittrustedsigners)，然后要求签名：

```console
$ sbx settings set kit.requireSignature true
```

检查在从本地目录、Git 或 OCI 镜像仓库安装套件时应用。ZIP 套件无法携带可验证的签名，会被拒绝。

签名覆盖套件的 `spec.yaml` 和 `files/` 内容。它不固定镜像标签或验证套件命令执行的下载。请参阅[签名和验证套件](/ai/sandboxes/customize/kits-v2#sign-and-verify-kits)。

#### kit.trustedSigners {.wrap-anywhere}

- 类型：JSON
- 默认值：Docker 员工身份

设置您信任其套件签名的身份或公钥。该值是 JSON 数组。每个条目描述无密钥签名者或公钥，签名可以匹配任何条目。

对于无密钥签名者，同时指定身份及其 OpenID Connect 发行者：

```console
$ sbx settings set kit.trustedSigners \
    '[{"identity":"release-bot@example.com","issuer":"https://accounts.google.com"}]'
```

对于公钥：

```console
$ sbx settings set kit.trustedSigners '[{"key":"/path/to/cosign.pub"}]'
```

每个命令替换整个列表。要信任两者，请在一个数组中包含两个对象。默认策略信任以 `@docker.com` 结尾的 Docker 员工身份，由 Google 的发行者证明。仅设置受信任签名者不要求签名：还要启用 [kit.requireSignature](#kitrequiresignature)。

#### kit.ignoreTransparencyLog {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

当私有套件的无密钥签名使用 `--tlog-upload=false` 创建时使用此设置，以便验证不需要公共 Rekor 透明度日志条目：

```console
$ sbx settings set kit.ignoreTransparencyLog true
```

签名和签名者验证仍然适用。这些签名必须提供来自时间戳机构的时间戳而不是透明度日志时间戳。当您的签名工作流程使用公共透明度日志时，将此保留为 `false`。它对使用公钥验证的签名没有影响。

### 自定义密钥

#### secret.custom.defaultHeaders {.wrap-anywhere}

- 类型：JSON
- 默认值：["Authorization","X-Api-Key","Api-Key","X-Auth-Token","Private-Token","X-Goog-Api-Key","DD-API-KEY"]

选择代理在其中替换没有显式头绑定存储的本地自定义密钥的请求头。该值是 HTTP 头名称的 JSON 数组。例如，将这些密钥限制为 `Authorization`：

```console
$ sbx settings set secret.custom.defaultHeaders '["Authorization"]'
```

数组替换整个列表。将其设置为 `[]` 以要求显式 `sbx secret set-custom --header` 绑定：遵循默认值的密钥不会替换到任何头中。显式绑定和云自定义密钥不受影响。请参阅[选择请求头](/ai/sandboxes/configuration/credentials#choose-request-headers)了解绑定命令和代理拒绝的头。

更改适用于现有本地沙箱，无需重启。如果设置无法读取或包含无效列表，依赖它的密钥在可以再次读取有效设置之前不会被替换。

### 模型服务器

#### model.server.enabled {.wrap-anywhere}

- 类型：布尔值
- 默认值：true

将此设置为 `false` 以关闭捆绑的模型服务并跳过其运行时下载。更改需要守护进程重启。此设置没有环境变量覆盖。

请参阅[禁用捆绑服务](/ai/sandboxes/configuration/models#disable-the-bundled-service)了解命令以及这如何影响您的模型选择。

### MCP 网关

#### mcp.forceLocalGateway {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

当您的帐户本来会使用 SaaS 网关时，将此设置为 `true` 以使用本地 MCP 网关：

```console
$ sbx settings set mcp.forceLocalGateway true
$ sbx daemon restart
```

守护进程缓存其网关选择，因此更改此设置后需要重启。它不会覆盖组织治理选择的网关。将其设置回 `false` 并重启以返回自动选择。请参阅 [MCP 网关](/ai/sandboxes/mcp-gateway)了解服务器注册和代理设置。

### 守护进程日志记录

这些设置控制 `daemon.log` 的轮换，而不是 CLI 或沙箱内进程写入的日志。更改在 `sbx daemon restart` 后生效。备份计数和年龄限制一起应用：当轮换的日志超过任一限制时，它会被删除。

#### daemon.log.maxSizeMB {.wrap-anywhere}

- 类型：整数
- 默认值：50

设置守护进程日志轮换的大小（MB）。最小值为 `1`：

```console
$ sbx settings set daemon.log.maxSizeMB 100
$ sbx daemon restart
```

#### daemon.log.maxBackups {.wrap-anywhere}

- 类型：整数
- 默认值：3

设置要保留的轮换守护进程日志的最大数量。该值必须为零或更大。值 `0` 删除计数限制，但年龄限制仍然适用：

```console
$ sbx settings set daemon.log.maxBackups 5
$ sbx daemon restart
```

#### daemon.log.maxAgeDays {.wrap-anywhere}

- 类型：整数
- 默认值：0

设置保留轮换守护进程日志的天数，从 `0` 到 `3650`。值 `0` 删除年龄限制，但备份计数限制仍然适用：

```console
$ sbx settings set daemon.log.maxAgeDays 30
$ sbx daemon restart
```

### 遥测

#### telemetry.disabled {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

将此设置为 `true` 以持久禁用本地 CLI 和守护进程的遥测：

```console
$ sbx settings set telemetry.disabled true
$ sbx daemon restart
```

下一次 CLI 调用使用保存的首选项。正在运行的守护进程保持其以前的遥测设置，直到您重启它。

`SBX_NO_TELEMETRY` 是单独的退出选项，而不是此设置的环境变量等效项。值 `1` 禁用遥测，无论保存的首选项如何。其他值，包括 `0`，不会覆盖保存的退出选项。请参阅[遥测收集](/ai/sandboxes/faq#does-the-cli-collect-telemetry)了解 CLI 收集的内容。

### 诊断

#### diagnostics.autoUpload {.wrap-anywhere}

- 类型：字符串
- 默认值：空字符串

选择 Docker Sandboxes 是否可以在符合条件的守护进程错误后自动上传诊断包：

- `yes`：同意自动上传。
- `no`：拒绝自动上传并抑制进一步的同意提示。
- 空字符串：没有记录的决定。Docker Sandboxes 可能会提示同意，但在没有同意的情况下不会自动上传。

例如，拒绝自动上传：

```console
$ sbx settings set diagnostics.autoUpload no
```

使用 `sbx settings unset diagnostics.autoUpload` 清除决定。在选择加入之前阅读[自动诊断上传](/ai/sandboxes/troubleshooting#enable-automatic-diagnostics-uploads)了解包包含的内容。这控制自动上传，而不是显式的 `sbx diagnose --upload` 请求。

#### diagnostics.autoUploadErrorCooldownInDays {.wrap-anywhere}

- 类型：整数
- 默认值：1

增加此值以减少自动诊断包上传的频率。例如，每七天最多允许一次自动上传：

```console
$ sbx settings set diagnostics.autoUploadErrorCooldownInDays 7
```

冷却时间适用于所有符合条件的错误，而不是分别适用于每种错误类型。小于一的值被视为一天。此设置不授予上传同意：[diagnostics.autoUpload](#diagnosticsautoupload) 必须为 `yes`。

### 出站连接

#### egress.stalledConnectionTimeoutSeconds {.wrap-anywhere}

- 类型：整数
- 默认值：30

设置来自本地沙箱的出站 TCP 连接在远程端确认数据之前可以等待多少秒，然后连接关闭。这限制了被主机网络更改（如 VPN 连接）搁浅的连接可以挂起的时间。

使用 `0` 到 `3600` 之间的值。设置 `0` 以禁用超时。例如，增加超时以容忍更长的网络中断：

```console
$ sbx settings set egress.stalledConnectionTimeoutSeconds 90
$ sbx daemon restart
```

更改适用于更改后创建的沙箱。对于现有沙箱，重启守护进程以使用更新的值重建其网络代理。

超过超时的网络中断可以关闭长连接，包括流和上传。在 Linux 上，如果远程端停止读取数据超过超时时间，超时也会关闭连接。如果您需要连接在这些暂停中存活，请增加该值或禁用超时。

### 上游代理和 TLS

上游代理支持是实验性的。使用这些设置控制出站流量如何到达网络。请参阅[上游代理](/ai/sandboxes/configuration/upstream-proxy)了解设置和[更改何时生效](/ai/sandboxes/configuration/upstream-proxy#when-changes-take-effect)。

标准 `HTTP_PROXY`、`HTTPS_PROXY` 和 `NO_PROXY` 变量及其小写形式是代理选择的后备，不是 `proxy` 和 `no_proxy` 设置的直接覆盖。

#### proxy {.wrap-anywhere}

- 类型：字符串
- 默认值：空字符串

当沙箱流量和主机端 Docker Sandboxes 流量都应该通过时，设置共享上游代理：

```console
$ sbx settings set proxy http://proxy.corp:3128
$ sbx daemon restart
```

该值可以是 HTTP、HTTPS 或 SOCKS5 代理 URL、PAC 来源、`system` 以使用操作系统的代理，或 `direct` 以绕过上游代理。空值回退到标准代理环境变量，然后是操作系统的代理设置。

下面的范围特定设置优先于此共享值。请参阅[代理值格式](/ai/sandboxes/configuration/upstream-proxy#set-a-proxy-manually)和[代理优先级](/ai/sandboxes/configuration/upstream-proxy#precedence)。

#### proxy.sandbox {.wrap-anywhere}

- 类型：字符串
- 默认值：空字符串
- 环境变量：`DOCKER_SANDBOXES_PROXY`

当沙箱内的流量需要与守护进程和 CLI 不同的路由时使用此设置。例如，通过 SOCKS5 代理发送沙箱流量：

```console
$ sbx settings set proxy.sandbox socks5h://proxy.corp:1080
$ sbx daemon restart
```

使用 `socks5h://`，代理解析目标名称。使用 `direct` 为沙箱流量绕过共享代理，或取消设置此设置以继承 `proxy`。它不影响守护进程流量。更改后创建的沙箱使用更新的值；现有沙箱代理需要守护进程重启。

#### proxy.daemon {.wrap-anywhere}

- 类型：字符串
- 默认值：空字符串

使用此设置将守护进程的请求（如镜像拉取）与沙箱流量分开路由。主机 CLI 连接（包括与云沙箱的连接）也使用此范围。请参阅[流量范围](/ai/sandboxes/configuration/upstream-proxy)。

例如，为沙箱流量保留共享代理，同时让守护进程直接连接：

```console
$ sbx settings set proxy.daemon direct
$ sbx daemon restart
```

取消设置此设置以继承 `proxy`。支持的 CLI 请求在下次调用时使用更改；守护进程自己的请求需要重启。

#### proxy.sshDirect {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

将此设置为 `true` 以绕过云 SSH 连接的上游代理。其他主机 CLI 请求继续使用配置的代理。更改在下次 SSH 连接时应用，无需守护进程重启。有关设置，请参阅[云 SSH](/ai/sandboxes/configuration/upstream-proxy#cloud-ssh)。

#### no_proxy {.wrap-anywhere}

- 类型：字符串
- 默认值：空字符串

列出应绕过选定上游代理的目的地。使用以逗号分隔的主机、域后缀、IP 地址或 CIDR 范围字符串：

```console
$ sbx settings set no_proxy "registry.internal,10.0.0.0/8"
$ sbx daemon restart
```

此共享列表适用于沙箱和守护进程流量，除非范围特定列表替换它。值 `*` 为所有目的地绕过上游代理。代理排除不授予网络访问权限：沙箱请求仍必须通过网络策略。有关如何设置网络策略，请参阅[沙箱治理](/ai/governance/)。

#### no_proxy.sandbox {.wrap-anywhere}

- 类型：字符串
- 默认值：空字符串
- 环境变量：`DOCKER_SANDBOXES_NO_PROXY`

当只有沙箱流量应该为一组目的地绕过上游代理时使用此设置。例如，直接连接到集群服务：

```console
$ sbx settings set no_proxy.sandbox "*.svc.cluster.local"
$ sbx daemon restart
```

非空值为沙箱流量替换共享 `no_proxy` 列表；它不追加到它。包含沙箱仍然需要的任何共享排除。取消设置它以再次继承 `no_proxy`。现有沙箱代理需要守护进程重启。

#### no_proxy.daemon {.wrap-anywhere}

- 类型：字符串
- 默认值：空字符串

当守护进程和支持的 CLI 请求需要与沙箱流量不同的代理排除时使用此设置。例如，直接从内部镜像仓库拉取镜像：

```console
$ sbx settings set no_proxy.daemon "registry.internal"
$ sbx daemon restart
```

非空值为此范围替换共享 `no_proxy` 列表。它不更改沙箱排除。取消设置它以再次继承 `no_proxy`。支持的 CLI 请求在下次调用时使用更改；守护进程请求需要重启。

#### proxy.integratedAuth {.wrap-anywhere}

- 类型：布尔值
- 默认值：false

当企业代理需要使用您的 Windows 登录身份进行 NTLM 或 Kerberos 身份验证时打开此设置：

```console
$ sbx settings set proxy.integratedAuth true
$ sbx daemon restart
```

它适用于沙箱和守护进程代理流量。身份验证发生在主机上，因此 Windows 凭据不会进入沙箱。它在 macOS 或 Linux 上没有效果。有关使用代理 URL 中凭据的跨平台身份验证，请参阅[代理身份验证](/ai/sandboxes/configuration/upstream-proxy#authentication)。

#### tls.allowNegativeSerial {.wrap-anywhere}

- 类型：布尔值
- 默认值：false
- 环境变量：`DOCKER_SANDBOXES_TLS_ALLOW_NEGATIVE_SERIAL`

当 HTTPS 请求因 `x509: negative serial number` 失败时使用此兼容性设置，因为 TLS 检查代理颁发具有负序列号的证书：

```console
$ sbx settings set tls.allowNegativeSerial true
$ sbx daemon restart
```

它放宽证书验证以接受这些序列号。它不会使不受信任的证书颁发机构受信任或解决其他证书错误。对于不受信任的内部 CA，请参阅[证书故障排除](/ai/sandboxes/troubleshooting#api-calls-fail-with-a-certificate-error)。

#### tls.postQuantumKeyExchange {.wrap-anywhere}

- 类型：布尔值
- 默认值：true

如果防火墙或 TLS 检查代理因无法处理后量子密钥交换而丢弃或停滞 Docker Sandboxes HTTPS 连接，请将此设置为 `false`：

```console
$ sbx settings set tls.postQuantumKeyExchange false
$ sbx daemon restart
```

这会禁用主机 CLI 和守护进程进行的 TLS 连接的后量子密钥交换。更改在下次 CLI 调用时应用，需要守护进程重启。将其设置回 `true` 并重启守护进程以恢复默认值。

### 共享代理技能

共享代理技能是实验性的。

#### skills.defaultMode {.wrap-anywhere}

- 类型：字符串
- 默认值：readonly

选择省略 `--skills` 时未来沙箱如何使用共享代理技能存储：

- `readonly`：代理可以读取共享技能但不能更改存储。
- `readwrite`：代理可以读取和修改其他沙箱使用的技能。
- `off`：不挂载共享存储。

例如，默认省略共享存储：

```console
$ sbx settings set skills.defaultMode off
```

显式 `--skills` 值或环境文件 `skills` 值覆盖此默认值。现有沙箱保留其挂载：重新创建它们以更改其访问模式。请参阅[共享代理技能](/ai/sandboxes/workflows/agent-skills)了解设置和共享可写存储的后果。

## 命令参考

### sbx settings ls

列出设置。别名：`sbx settings list`。

使用 `--json` 以 JSON 形式获取完整记录，或 `--no-trunc` 获取完整文本。这些选项是互斥的。

### sbx settings get \<KEY\>

打印一个有效值。

使用 `--json` 获取完整的设置记录。

### sbx settings set \<KEY\> \<VALUE\>

写入用户覆盖。

值根据设置的类型解析为 `bool`、`int`、`float`、`string` 或 `json`。

### sbx settings unset \<KEY\>

删除用户覆盖。

使用 `sbx settings <COMMAND> --help` 获取命令帮助。
