---
title: 使用套件
description: 运行已发布的 v3 套件集和工作负载，添加兼容的混入，并配置套件参数和运行时访问。
---

# 使用套件

> **可用性：** 早期访问

如果您运行过 `sbx run claude` 或 `sbx run codex`，那么您已经使用过套件了。内置代理是打包了环境、工具和运行时设置的套件。您可以用同样的方式运行自己构建或从其他发布者获取的套件：给 `sbx` 一个引用，Docker Sandboxes 就会准备环境并应用套件的设置。

内置代理引用如 `claude` 和 `codex` 使用 v3 套件。V2 对现有套件仍然支持。

## 运行套件

内置名称如 `claude` 和 `codex` 解析为 Docker Hub 上发布的套件，位于 `docker.io/sbx/<NAME>:latest`。例如，`codex` 解析为 `docker.io/sbx/codex:latest`。这些引用与下面列出的版本化 v3 工作负载不同。

要运行另一个套件，请将代理名称替换为该套件的引用。例如，运行 Docker 发布的 v3 Codex 工作负载：

```console
$ sbx run docker.io/sbx/codex:0.155.1 --name codex-v3-kit
```

### 已发布的 v3 工作负载

内置快捷方式接受使用 `sbx run` 或 `sbx create` 的 v3 混入。您也可以选择这些版本化工作负载之一来固定代理版本。

工作负载的代理名称来自其仓库名称的最后一部分。例如，`sbx/claude` 注册为 `claude`。更改沙箱的 `--name` 不会更改代理名称。

| 内置代理 | V3 工作负载 OCI 引用 |
| --- | --- |
| `claude` | `docker.io/sbx/claude:2.1.267` |
| `codex` | `docker.io/sbx/codex:0.155.1` |
| `copilot` | `docker.io/sbx/copilot:1.0.86` |
| `cursor` | `docker.io/sbx/cursor:2026.09.18-9a7762b` |
| `devin` | `docker.io/sbx/devin:3000.10.31` |
| `docker-agent` | `docker.io/sbx/docker-agent:1.141.0` |
| `droid` | `docker.io/sbx/droid:0.223.0` |
| `kiro` | `docker.io/sbx/kiro:1.0.0` |
| `opencode` | `docker.io/sbx/opencode:1.18.31` |
| `shell` | `docker.io/sbx/shell:1.0.0` |

对于[沙箱环境文件](/ai/sandboxes/configuration/environment-files)，在 `kits` 下列出工作负载引用，并将 `agent` 设置为其仓库名称，如 `claude`。

已发布的 `sbx/*` 混入，如 `sbx/playwright` 和 `sbx/codex-mixin`，可以与这些工作负载组合。它们的源代码在 [docker/sbx-kits-contrib 的 v3 分支](https://github.com/docker/sbx-kits-contrib/tree/v3)上。更多源代码示例，请参阅 [sandbox-kit-spec](https://github.com/docker/sandbox-kit-spec/tree/main/examples)。

使用版本标签选择套件版本，或使用摘要标识确切内容。`latest` 标签可能会移动到需要更新版本 `sbx` 的套件。V3 格式支持从 v0.45 开始，但套件的功能可能需要更新版本或本地沙箱。在选择套件之前，请检查[套件功能支持](/ai/sandboxes/customize/author/capabilities)和发布者的要求。

### 选择套件来源

在 Docker Hub 上浏览[来自经过验证发布者的沙箱套件](https://hub.docker.com/search?type=sbx_kit&badges=verified_publisher)，获取已发布的工作负载和混入。

前面的示例使用了 Docker Hub 上发布的镜像。您也可以从本地目录或 Git 仓库运行套件。同样的来源类型也适用于使用 `--kit` 添加的混入：

| 来源 | 示例引用 |
| --- | --- |
| 已发布镜像 | `docker.io/my-org/agent-kit:1.0.0` |
| 本地目录 | `./my-agent` |
| Git 仓库 | `git+https://github.com/<ORG>/<REPOSITORY>.git#ref=<COMMIT>&dir=my-agent` |

对于 Git 来源，`ref` 选择修订版本，`dir` 选择套件的子目录。在 shell 命令中引用 Git URL，因为它们可能包含 `&`：

```console
$ sbx run "git+https://github.com/<ORG>/<REPOSITORY>.git#ref=<COMMIT>&dir=my-agent"
```

`sbx` 在创建沙箱时拉取已发布的镜像并构建本地或 Git 来源。具有未更改源内容和提供的套件参数的构建在缓存可用时会重用缓存结果。

未使用的源套件构建镜像在七天无引用后有资格被自动清理。被现有沙箱或保存的模板引用的镜像会被保留。在以后使用时，即使其源和参数未更改，收集的构建可能也需要恢复或重建。

默认情况下，远程套件来源仅限于 Docker Hub。要使用 Git 来源或其他注册表，请参阅[限制套件来源](#限制套件来源)。对于私有镜像，请参阅[注册表凭据](/ai/sandboxes/configuration/credentials#registry-credentials)。

## 重用沙箱

沙箱保留创建时的套件配置。要返回到前面示例中的沙箱，请指定其名称：

```console
$ sbx run --name codex-v3-kit
```

您无需再次指定套件引用。要尝试不同的工作负载、混入组合或参数值，请创建具有不同名称的沙箱或重新创建现有的沙箱。要向现有沙箱添加混入，请参阅[添加混入](#添加混入)。

## 运行时访问和说明

套件可以请求访问其需要的服务。例如，Codex 工作负载需要访问 OpenAI 并进行身份验证。如果您使用 API 密钥，请将其存储在主机上并批准套件的使用请求。这是两个独立的步骤：存储密钥并不授予第三方套件使用它的权限。请参阅[凭据绑定](/ai/sandboxes/configuration/credentials#credential-bindings)准备无人值守运行。

检查套件的文档，了解它联系的服务、需要的凭据以及启动时运行的命令。对于代理管理的凭据，套件的凭据绑定告诉代理将哪个凭据添加到对服务的请求中。一旦您批准绑定，代理就会将凭据添加到传出请求中。凭据值保留在您的主机上，不会暴露在沙箱内部。

网络请求还必须满足您沙箱的网络策略。套件允许规则无法授予超出您组织策略的访问权限。如果连接失败，请检查[策略日志](#调试套件)以查看哪条规则阻止了它。

套件还可以为代理提供使用其工具的说明。这些说明存储在沙箱内的上下文文件中。与套件打包的文件位于 `/usr/share/sandbox/kit/` 下，例如 `/usr/share/sandbox/kit/git-signing/git-signing-context.md`。Docker Sandboxes 将套件列表及其上下文文件路径添加到代理的说明中，如 `AGENTS.md` 或 `CLAUDE.md`，以便代理在需要时读取每个文件。这使套件指南与项目的说明分开。

## 添加混入

混入向工作负载添加工具和配置。使用 `--kit` 在创建沙箱时添加混入。

例如，内部 CLI 混入可以打包您公司的可执行文件以及其 API 的网络规则和凭据请求：

```console
$ sbx run codex --name codex-tools \
    --kit docker.io/<NAMESPACE>/company-cli:1.0.0
```

将混入引用替换为您组织已发布的引用。要构建您自己的混入，请参阅[构建工具混入](/ai/sandboxes/customize/author/tool-mixins)。将混入请求的凭据存储在主机上，并在提示时批准访问。

Codex 启动时 `company-cli` 可供使用。Docker Sandboxes 应用工作负载和混入的文件和设置。

### 组合多个混入

重复使用 `--kit` 添加更多混入。您还可以向已发布的工作负载集添加兼容的混入，或使用 `--kit` 传递仅包含混入的集。

避免添加已在集中的套件。如果两个套件提供相同的功能，Docker Sandboxes 可能会拒绝组合。

要将您的组合发布为一个引用，请参阅[组合套件集](/ai/sandboxes/customize/author/kit-sets)。要将套件在共享沙箱配置中保持分开，请在[沙箱环境文件](/ai/sandboxes/configuration/environment-files)中列出它们。给每个已发布的套件自己的镜像仓库名称。同一仓库的不同标签具有相同的套件名称，Docker Sandboxes 会拒绝组合中的重复名称。

### 更改沙箱的混入

对于 v3 套件，您在创建沙箱时选择混入。要使用不同的组合，请创建另一个具有不同名称的沙箱。指定工作负载和您要包含的所有混入。

`sbx kit add` 命令无法向现有的 v3 沙箱添加混入。

新沙箱不会继承以前沙箱的更改或套件卷数据。

## 组合套件

某些混入需要另一个套件提供的工具。例如，脚本调用 `gojq` 的混入可以声明该依赖项：

```yaml
requires: [gojq]
```

[gojq 混入示例](/ai/sandboxes/customize/author/patterns#leave-build-tools-out-of-the-mixin)声明它提供的功能：

```yaml
provides: ["gojq@0.12.17"]
```

创建沙箱时包含这两个混入。Docker Sandboxes 会在需要它的混入之前应用 gojq 混入，无论您的 `--kit` 标志的顺序如何。如果您省略 gojq，沙箱创建将失败。

`requires` 条目告诉 Docker Sandboxes 套件需要什么。您仍然选择并包含提供它的套件。Docker Sandboxes 不会根据此条目自动为您下载套件。套件还可以要求最低功能版本或排除不兼容的套件。

使用 `--kit` 时，Docker Sandboxes 在创建沙箱时检查并组合套件。对于集，这发生在发布者构建它时。已发布的套件包含使用的确切组件的记录，由它们的镜像摘要标识。

要在您自己的套件中声明这些关系，请参阅[组合字段](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/SPEC-v3.md#5-provides-requires-integrates-conflicts)。

## 向套件传递参数

套件可以公开参数用于设置，如代码检查器的模式。检查套件的文档了解参数名称、默认值和接受的值。使用 `--kit-arg name=value` 设置参数：

```console
$ sbx run docker.io/<NAMESPACE>/codex-tools:1.0.0 \
    --name codex-tools-fix --kit-arg lint_mode=fix
```

此示例使用公开 `lint_mode` 参数的工作负载集。将镜像引用替换为您的集的已发布引用。要在您自己的集中公开参数，请参阅[配置组件参数](/ai/sandboxes/customize/author/kit-sets#configure-component-arguments)。

参数值是纯文本，可能会记录在 shell 历史和沙箱状态中。对于密钥，请使用[存储的凭据](/ai/sandboxes/configuration/credentials)。

### 定向到特定套件

没有套件前缀的参数适用于声明它的每个选定套件。要定向到一个套件，请使用 `--kit-arg <HANDLE>.<ARGUMENT>=<VALUE>`：

```console
$ sbx run docker.io/<NAMESPACE>/codex-tools:1.0.0 \
    --name codex-tools-fix --kit-arg codex-tools.lint_mode=fix
```

句柄标识套件，来自其引用：

| 套件来源 | 句柄 |
| --- | --- |
| 已发布镜像 | 仓库名称的最后一部分，如 `codex-tools` |
| 本地目录 | 目录名称 |
| Git 仓库 | 选定的子目录名称，如果未选择子目录则为仓库名称 |

定向到一个套件的值会覆盖提供给所有套件的值。

### 从文件加载参数

使用 `--kit-args-file <FILE>` 从可重用文件加载参数。每行写一个 `name=value` 条目。您可以像 `--kit-arg` 一样用套件句柄作为名称前缀。

使用 `--kit-arg` 传递的值会覆盖文件中的值。

### 您可以更改哪些设置？

对于套件集，您只能更改作者公开的参数。其他组件参数在集发布时固定。

在镜像构建期间选择的设置，如工具的版本，需要重建镜像。

## 套件数据和主机目录

套件可以为工具设置、历史记录和其他数据提供存储。套件选择使用哪些目录以及它们的内容是持久的、临时的还是与其他沙箱共享的。在依赖它保存您的工作之前，请检查套件的文档。

### 为套件主机挂载选择目录

某些套件与您的主机共享目录。在本地沙箱中，Docker Sandboxes 默认管理此目录。其内容在沙箱删除后仍然存在，并在使用相同套件来源和挂载路径的沙箱之间共享。

您可以选择自己的主机目录。检查套件的文档获取沙箱路径，然后在使用 `sbx create` 或 `sbx run` 创建沙箱时传递 `--mount HOST:SANDBOX_PATH`。例如，如果已发布的套件使用 `/home/agent/history`：

```console
$ mkdir -p ./history
$ sbx run docker.io/<NAMESPACE>/my-agent:1.0.0 --name my-agent \
    --mount ./history:/home/agent/history
```

主机目录必须存在，沙箱路径必须与套件声明的主机挂载完全匹配。您无法通过这种方式添加其他挂载路径。对其他声明的路径重复使用 `--mount`。这些选择在创建沙箱时固定。使用 `sbx inspect <SANDBOX>` 查看主机目录。

对于环境文件，请使用 [`mounts`](/ai/sandboxes/configuration/environment-files#mounts)。主机目录绑定仅适用于本地沙箱。

### 重新创建沙箱时保留套件数据

本地沙箱中的持久套件卷在套件更新和沙箱删除后仍然存在。要重用其数据，请使用相同的名称和套件来源重新创建沙箱。您可以更改已发布套件的标签或摘要，只要套件仍使用相同的存储路径。不同的沙箱名称或套件来源会获得单独的存储。

这仅适用于持久套件卷。在删除沙箱之前，保存您需要的容器文件系统中的任何工作。临时套件存储在沙箱停止时丢弃。

有关更改套件时如何保留存储，请参阅[配置卷](/ai/sandboxes/customize/author/patterns#configure-the-volume)。

### 保留 Claude Code 和 Codex 对话

对于本地沙箱，添加会话混入以在删除和重新创建沙箱后保留对话，包括使用 `--rm` 时。选择与您的代理匹配的混入：

<Tabs :tabs="[{label:'Claude Code',value:'Claude Code'},{label:'Codex',value:'Codex'}]">

<TabItem value="Claude Code">

```console
$ sbx run --rm claude --kit sbx/claude-sessions:1.0.0
```

</TabItem>

<TabItem value="Codex">

```console
$ sbx run --rm codex --kit sbx/codex-sessions:1.0.0
```

</TabItem>

</Tabs>

开始对话，然后输入 `/exit`。从同一项目目录再次运行相同命令，并在代理中输入 `/resume` 以选择保存的对话。

混入使用 Docker Sandboxes 管理的主机目录存储会话状态。它们不会与直接在主机上运行的 Claude Code 或 Codex 共享对话。每次重新创建沙箱时都要包含会话混入。

要选择主机目录，请参阅[为套件主机挂载选择目录](#为套件主机挂载选择目录)。沙箱挂载路径是 Claude Code 的 `/home/agent/claude-history` 和 Codex 的 `/home/agent/codex-history`。

## 限制套件来源

[`kit.allowedSources`](/ai/sandboxes/configuration/settings#kitallowedsources) 控制允许的远程套件来源。其默认值允许 Docker Hub。要包含 Git 发布者，请设置您要允许的前缀的完整列表：

```console
$ sbx settings set kit.allowedSources '["docker.io/","github.com/docker/"]'
```

前缀在路径段边界处匹配。本地源目录由 `kit.allowLocalKits` 单独控制，默认为 `true`：

```console
$ sbx settings set kit.allowLocalKits false
```

有关默认值，请参阅[套件设置参考](/ai/sandboxes/configuration/settings#kits)。

## 验证套件签名

要根据其作者的签名身份验证已发布的套件：

```console
$ sbx kit verify docker.io/<NAMESPACE>/my-kit:1.0.0 \
    --certificate-identity <SIGNER_IDENTITY> \
    --certificate-oidc-issuer <ISSUER_URL>
```

对于基于密钥的签名，请使用 `--key cosign.pub` 代替证书身份和发行者选项。从发布者获取预期的身份或公钥。

要在加载套件时要求可信签名，请配置可信签名者策略，然后打开要求：

```console
$ sbx settings set kit.trustedSigners \
    '[{"identity":"release-bot@example.com","issuer":"https://accounts.google.com"}]'
$ sbx settings set kit.requireSignature true
```

V3 源目录和 Git 来源不支持源签名工作流。当需要签名时，请使用已签名的 OCI 镜像。

## 调试套件

当工具缺失或请求失败时，检查正在运行的沙箱：

```console
$ sbx exec <SANDBOX> -- which <TOOL>
$ sbx exec <SANDBOX> -- cat /home/agent/.config/<TOOL>/settings.json
$ sbx policy log
```

策略日志显示出站请求及其匹配的规则。使用它查找被阻止的包注册表或 API 主机。如果在添加请求凭据的套件后下载失败，请要求其作者检查凭据注入是否仅针对需要它的服务主机。

要尝试更新的 v3 套件，请创建具有不同名称的沙箱。重用现有沙箱会保留其记录的套件配置。
