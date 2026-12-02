---
title: 沙箱环境文件
description: 使用声明式 sbxenv.yaml 文件来描述和共享您的沙箱配置。
---

# 沙箱环境文件

沙箱环境文件在 `sbxenv.yaml` 文件中捕获本地或云沙箱的设置。与项目贡献者共享该文件，以便他们使用相同的代理、工具、资源和凭据，而无需复制 CLI 标志和设置步骤。

套件打包软件并声明其运行所需的内容。环境文件选择这些套件并配置使用它们的沙箱，包括其工作区、资源、凭据和生命周期命令。您可以更改或共享该配置而无需重新打包工具。请参阅[套件](/ai/sandboxes/customize/)了解套件如何提供代理、工具及其运行时要求。

> [!NOTE]
> `sbx env` 是实验性的。命令接口和文件格式可能会更改。

本页上的示例使用本地沙箱，除非另有说明。有关云配置和生命周期差异，请参阅[使用云环境](#使用云环境)。

## 启动环境

将环境文件保存在挂载到沙箱的目录之外。这包括主工作区和每个 `additionalWorkspaces` 挂载。例如，将其放在项目旁边：

```text
web-app-env/
├── sbxenv.yaml
└── web-app/
```

创建 `web-app-env/sbxenv.yaml`。此示例为代理提供共享环境变量和 Playwright 浏览器测试工具。它还发布应用程序的开发端口：

```yaml
schemaVersion: "1"
name: web-app
agent: claude
workspace: ./web-app

kits:
  - docker.io/sbx/playwright:1.61.1

env:
  NODE_ENV: test

ports:
  - sandbox: 3000
    host: 3000
```

从 `web-app-env` 运行环境：

```console
$ sbx env run
```

`sbx` 显示环境计划并要求您批准它。如果您批准计划，`web-app` 目录成为工作区，而 `sbxenv.yaml` 保留在沙箱外部。如果环境不存在，`sbx` 创建名为 `web-app` 的沙箱，安装 Playwright 和 Chromium，并在主机上发布沙箱端口 `3000`。然后它连接到代理。后续运行连接到现有沙箱。



### 保护环境文件

环境文件可以声明在主机上运行的生命周期、密钥和 MCP 命令。将它们保存在可写沙箱挂载之外，以便代理无法更改后续调用运行的内容。这适用于主工作区和 `additionalWorkspaces`。

如果您需要将环境文件保存在直接挂载的工作区中，请将其直接放在工作区根目录中。`sbx` 默认以只读方式挂载该文件，但子目录中的文件仍然可以通过重命名其父目录来替换。

对于您打算让代理编辑文件的本地环境，请设置 `sandboxOptions.writableEnvFiles: true`。计划报告该文件是可写的。仅当您信任代理更改未来调用在主机上运行的命令时才使用此选项。

## 命令

| 命令                                                                       | 描述                                                                          |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `sbx env plan [PATH...]`                                                       | 显示应用环境将更改的内容，而不更改或批准它    |
| [`sbx env run`](/reference/cli/sbx/env/run) `[PATH...] [-- ARG...]`          | 应用批准的计划，如果需要创建环境，然后连接            |
| [`sbx env create`](/reference/cli/sbx/env/create) `[PATH...]`                | 应用批准的计划并创建环境而不连接              |
| [`sbx env exec`](/reference/cli/sbx/env/exec) `[PATH...] -- COMMAND [ARG...]` | 在环境中运行命令，提供交互式创建缺失沙箱的选项 |
| [`sbx env rm`](/reference/cli/sbx/env/rm) `[PATH...]`                        | 显示销毁计划，然后删除计划中命名的沙箱和资源        |

要使用环境文件，请将其路径传递给 `sbx env`。如果您传递目录，`sbx` 会在其中查找 `sbxenv.yaml`。如果您不传递路径，`sbx` 会在您运行命令的目录中查找并加载您的[用户默认值](#设置用户默认值)（如果存在）。

每个 `sbx env` 子命令都接受 `--name`。此标志为该命令设置沙箱名称，覆盖文件中的 `name` 字段或自动生成的名称：

```console
$ sbx env create --name web-app-test
$ sbx env exec --name web-app-test -- npm test
$ sbx env rm --name web-app-test
```

对每个命令使用相同的文件路径。如果您设置 `--name`，请对管理沙箱的每个命令使用相同的名称。

### 创建环境沙箱

创建沙箱而不连接：

```console
$ sbx env create
```

要创建沙箱并连接到代理，请改用 `sbx env run`：

```console
$ sbx env run
```

两个命令都遵循[计划批准流程](#查看环境计划)并运行 `initialize` [生命周期命令](#生命周期)。创建沙箱后，它们在返回或连接之前运行 `postCreate` 命令。

要在沙箱中运行命令，请使用 `sbx env exec`。如果沙箱缺失，当 stdin 是交互式时，`exec` 会提供创建它的选项。创建遵循相同的批准和生命周期流程，然后运行您的命令。对于现有沙箱，`exec` 跳过生命周期命令。使用非交互式 stdin 或 `--no-input` 时，请先使用 `sbx env create` 创建沙箱。请参阅[在自动化中重用环境](#在自动化中重用环境)。

### 设置用户默认值

创建 `~/.sbxenv.yaml` 以在项目之间共享设置。例如，此文件选择 Claude 作为代理并挂载您运行 `sbx env` 的目录：

```yaml
schemaVersion: "1"
agent: claude
workspace: ${{ env.projectDir }}
```

将此文件保存在主目录中后，运行：

```console
$ cd /projects/web-app
$ sbx env run
```

沙箱将 `/projects/web-app` 挂载为其工作区。从 `/projects/api` 运行相同的命令，它会改为挂载 `/projects/api`。两个项目都不需要单独的 `sbxenv.yaml`。

如果项目有 `sbxenv.yaml`，`sbx` 会将其与您的用户默认值组合。项目设置覆盖各个默认值。列表组合两个文件的条目，匹配的端口、MCP 服务器名称和其他工作区目标使用项目条目。请参阅[合并规则](#组合团队默认值和个人设置)了解详细信息。如果您向命令传递文件或目录路径，`sbx` 会跳过 `~/.sbxenv.yaml`。

在 `~/.sbxenv.yaml` 中，您可以将 `workspace` 设置为 `${{ env.projectDir }}` 或子目录如 `${{ env.projectDir }}/src`。此文件不接受其他工作区路径。

用户默认值文件不能设置 `name`。在项目环境文件中或使用 `--name` 设置沙箱名称。

### 引用目录

您可以在环境文件中使用 `${{ env.projectDir }}` 和 `${{ env.fileDir }}` 插入绝对目录路径。它们指的是主机上的目录。

#### 项目目录

`${{ env.projectDir }}` 是项目目录的绝对路径。`sbx` 从您运行的命令中选择此目录：

- `sbx env run`：您运行命令的目录。
- `sbx env run /projects/web-app`：`/projects/web-app`。
- `sbx env run /projects/web-app/custom.yaml`：`/projects/web-app`，包含文件的目录。

如果您传递多个路径，第一个设置项目目录。该命令加载的每个文件对 `env.projectDir` 使用相同的值。

在需要指向每个项目文件的共享设置中使用此引用。例如，`workspace: ${{ env.projectDir }}/src` 挂载您选择的任何项目的 `src` 目录。

#### 文件目录

`${{ env.fileDir }}` 是包含您编写引用的环境文件的目录的绝对路径。例如，在 `/shared/environment.yaml` 内部，其值为 `/shared`。

当环境文件需要定位与其一起存储的文件时使用此引用。例如，假设您的设置脚本是 `/shared/scripts/setup.sh`。将此[生命周期命令](#生命周期)添加到 `/shared/environment.yaml` 以从 `/shared` 运行脚本：

```yaml
lifecycle:
  initialize:
    - command: ./scripts/setup.sh
      workdir: ${{ env.fileDir }}
```

命令从 `/shared` 运行，即使您将此环境文件与另一个目录中的项目一起使用。

相对工作区路径已经使用包含环境文件的目录。例如，`/shared/environment.yaml` 中的 `workspace: ./src` 挂载 `/shared/src`。

两个目录引用都可以出现在 YAML 值中，但不能出现在字段名或 `args` 块内部。

### 参数化环境

当值需要在同一环境文件的不同使用之间变化时，在顶级 `args` 块中声明输入。每个参数必须恰好有 `default` 或 `required: true` 之一：

```yaml
schemaVersion: "1"
name: web-app
agent: claude

args:
  channel:
    default: stable
    description: 发布渠道
    enum:
      - stable
      - beta
  endpoint:
    required: true
    description: API 端点
  cpus:
    default: "4"
    pattern: "[1-9][0-9]*"

env:
  RELEASE_CHANNEL: ${{ env.args.channel }}
  API_ENDPOINT: ${{ env.args.endpoint }}

sandboxOptions:
  cpus: ${{ env.args.cpus }}
```

在任何可以出现 YAML 值的地方将声明的参数引用为 `${{ env.args.NAME }}`。引用不能用于字段名或 `args` 块内。未引号的引用在替换后被解释为 YAML 值，因此此示例中的 `cpus` 值变为整数。引用引用以将其保留为字符串。

所有 `sbx env` 命令都接受可重复的 `--env-arg NAME=VALUE` 标志。使用标志提供的值替换环境文件中的默认值：

```console
$ sbx env run --env-arg endpoint=https://api.example.com --env-arg channel=beta
```

使用 `--env-args-file` 从文件加载值。每个非空、非注释行必须具有 `NAME=VALUE` 形式：

```text
# production.args
channel=beta
endpoint=https://api.example.com
```

```console
$ sbx env run --env-args-file production.args
```

您可以传递多个参数文件。后面的文件优先于前面的文件，`--env-arg` 标志优先于每个参数文件。值可以包含 `=`，参数文件中的值按字面读取而不是由 shell 扩展。

参数引用和两个目录引用是环境文件中扩展的唯一变量表达式。Shell 风格的表达式如 `${VAR}` 不会从主机环境扩展。其他美元符号保持字面值，因此像 `$PATH:/opt/bin` 这样的值保持不变传递。使用 `$${{ env.args.NAME }}` 生成字面文本 `${{ env.args.NAME }}`。替换的值不会进行第二次扩展。

## 常见工作流程

以下示例将环境文件字段组合成您可以为项目调整的配置。

### 添加 v3 套件

要向内置代理添加混入，请在 `kits` 中列出混入并在 `agent` 中使用内置名称。

例如，将其保存为 `web-app-env/v3.sbxenv.yaml` 以使用带有 Playwright 混入的 Claude Code 工作负载：

```yaml
schemaVersion: "1"
name: web-app-v3
agent: claude
workspace: ./web-app

kits:
  - docker.io/sbx/playwright:1.61.1
```

从 `web-app-env` 运行：

```console
$ sbx env run v3.sbxenv.yaml
```

`agent` 值选择内置的 Claude Code 工作负载。`web-app-v3` 名称创建一个单独的沙箱。有关其他代理，请参阅[已发布的 v3 工作负载](/ai/sandboxes/customize/use-kits#published-v3-workloads)。

### 设置启动命令

设置 `entrypoint` 和 `cmd` 以选择 `sbx env run` 在沙箱内执行的内容。例如，将这些字段添加到您的环境文件以打印两个参数：

```yaml
entrypoint: [/usr/bin/printf, '%s\n']
cmd: [default, 'two words']
```

```console
$ sbx env run
default
two words
```

每个字段是字符串列表。`sbx` 将 `cmd` 附加到 `entrypoint`，将每个项目保留为一个参数，包括空格和空字符串。参数不会被解释为 shell 表达式。要运行 shell 表达式，请显式使用 shell，如 `entrypoint: [/bin/sh, -c]`。

`--` 后的参数为该次运行替换 `cmd` 并保留 `entrypoint`：

```console
$ sbx env run -- 'replacement argument'
replacement argument
```

省略字段或将其设置为 `null` 以从早期环境文件继承其值，或者如果没有文件设置它，则从代理的默认值继承。将字段设置为 `[]` 以清除它。组合命令仍必须以非空可执行文件开头。当您组合文件时，后面的 `entrypoint` 和 `cmd` 列表替换前面的列表而不是添加到它们。

这些设置仅适用于 `sbx env run`。它们不会更改已发布的套件、其保存的启动器、`sbx env exec` 或沙箱的 PID 1。使用 `--detach` 时，`run` 仅启动沙箱而不执行启动命令。您不能将 `--detach` 与 `--` 后的参数组合使用。

### 组合团队默认值和个人设置

将共享配置保存在挂载工作区外的版本控制环境目录中。将机器特定设置放在从版本控制中排除的文件中。例如，在 `web-app` 目录旁边提交 `base.sbxenv.yaml`：

```yaml
schemaVersion: "1"
name: web-app
agent: claude
workspace: ./web-app

env:
  NODE_ENV: development

sandboxOptions:
  cpus: 4
  memory: 8g
```

将 `local.sbxenv.yaml` 添加到 `.gitignore`，然后用于个人设置：

```yaml
env:
  LOG_LEVEL: debug

sandboxOptions:
  memory: 12g
```

按合并顺序传递两个文件：

```console
$ sbx env run base.sbxenv.yaml local.sbxenv.yaml
```

在此示例中，沙箱有四个 CPU、12 GB 内存和两个环境变量。每个相对工作区路径从声明它的文件的目录解析。

#### 合并规则

文件按您传递的顺序合并。后面的标量值覆盖前面的值，而嵌套映射按键组合。大多数列表附加每个文件的条目。例外是：

- `ports`、`mcp.servers` 和 `additionalWorkspaces`：匹配条目使用最后一个条目，如[覆盖列表条目](#覆盖列表条目)中所述。
- `kits`：具有相同来源的条目按键合并其参数。后面的参数值优先；其他参数保留。
- `entrypoint` 和 `cmd`：后面的列表替换前面的列表。请参阅[设置启动命令](#设置启动命令)了解继承和清除。

#### 覆盖列表条目

要覆盖端口、MCP 服务器或其他工作区，请在文件后面或后面的文件中声明匹配条目。最后一个条目替换整个前面的条目并保持其在列表中的第一个位置。不匹配的条目作为单独条目保留。

例如，在您的个人设置中更改沙箱端口 `8080` 的主机端口：

```yaml
# base.sbxenv.yaml
ports:
  - sandbox: 8080
    host: 3000
```

```yaml
# local.sbxenv.yaml
ports:
  - sandbox: 8080
    host: 4000
```

首先加载 `base.sbxenv.yaml`，结果是一个在主机端口 `4000` 上发布沙箱端口 `8080` 的端口条目。

在替换中包含您要保留的每个字段。省略的字段使用其默认值：在此示例中省略 `host` 会选择临时主机端口。类似地，从替换工作区省略 `readOnly` 使其可写。

`sbx` 使用这些字段来决定条目是否匹配：

| 列表 | 匹配字段 |
| --- | --- |
| `ports` | 沙箱端口和有效协议 |
| `mcp.servers` | 精确服务器名称 |
| `additionalWorkspaces` | 容器目标：显式 `target`，或省略 `target` 时解析的主机路径 |

端口协议名称不区分大小写。省略的协议使用 `tcp4`，或对于 IPv6 `hostIP` 使用 `tcp6`。不同的协议，如 `tcp` 和 `tcp4`，保持分开。

在 macOS 上，隐式工作区目标在可用时使用存储的主机路径大小写。显式目标保持区分大小写。

每个源文件在合并之前必须包含有效的字段和值。后面的覆盖不能修复前面文件中的无效值。这也适用于从 `~/.sbxenv.yaml` 加载的[用户默认值](#设置用户默认值)。

### 跨多个仓库工作

当代理需要协调更改或查阅共享代码和文档时，将相关仓库挂载到主项目旁边：

```yaml
# 位于仓库上方目录中的 sbxenv.yaml
schemaVersion: "1"
name: web-platform
agent: codex

workspace: ./web-app

additionalWorkspaces:
  - path: ./shared-components
  - path: ./architecture-docs
    readOnly: true
```

代理在 `web-app` 中启动，可以修改 `shared-components`，可以读取 `architecture-docs` 而不更改它。环境文件保留在所有三个工作区之外。相对路径从声明它们的环境文件的目录解析。即使主工作区使用克隆模式，其他工作区也直接挂载。

### 在自动化中重用环境

对交互式开发和自动化任务使用相同的提交环境。开发人员使用 `run` 连接到代理：

```console
$ sbx env run
```

自动化可以创建沙箱而不连接，在其中运行命令，然后删除它：

```console
$ sbx env create --force
$ sbx env exec -- npm test
$ sbx env rm --force
```

对于 `create` 和 `run`，`--force` 批准该调用的计划而不记录对后续调用的同意。对每次无人值守的 `create` 或 `run` 使用该标志。对于 `rm`，`--force` 批准销毁计划并删除沙箱，即使它正在使用中。

`secrets` 下的命令和保管库引用在主机上解析，因此自动化运行器必须提供引用的工具和身份验证。密钥值保留在环境文件之外。

## 使用云环境

使用 `sbx --cloud env` 从环境文件在 Docker 管理的基础设施上创建沙箱。云沙箱不挂载或同步本地项目文件，本地凭据对它们不可用。您将文件复制到沙箱中或在那里克隆仓库，然后在删除之前检索您的工作。

有关演练、支持的设置和生命周期差异，请参阅[在云中使用环境文件](/ai/sandboxes/cloud/environment-files)。

## 查看环境计划

`sbx env create`、`sbx env run` 和 `sbx env rm` 显示环境在其沙箱外部进行的更改，并在应用之前请求批准。计划包括主机命令、凭据、绑定、MCP 注册、目录、套件、发布的端口、沙箱选项和环境变量。

运行 `sbx env plan` 以检查应用计划而不更改、批准或记录任何内容：

```console
$ sbx env plan
```

计划将环境文件与环境的上次应用状态和主机上的资源进行比较。它省略未更改且已批准的资源。字面密钥值显示为 SHA-256 摘要。密钥引用、主机命令、环境变量、端口、路径和绑定域保持可见，以便您可以查看它们。

更改显示在与环境文件相同的键和嵌套下。例如，此计划将 `GOFLAGS` 从 `-mod=mod` 更改为 `-mod=readonly`：

```text
   env:
~    GOFLAGS: -mod=mod -> -mod=readonly
```

在批准计划之前阅读每个条目旁边的符号：

| 符号 | 应用条目的效果 |
| ------ | ---------------------------- |
| `+` | 添加资源 |
| `~` | 更改资源 |
| `-` | 销毁资源 |
| `>` | 再次运行主机命令 |
| `!` | 停止跟踪不再声明的资源，而不删除它 |

交互式批准记录在 `sbx` 状态目录下的环境中。没有主机命令的计划在后续调用时静默应用，直到环境更改或资源缺失。使用 `--force` 提供的批准仅适用于该调用。

### 批准或跳过主机命令

默认情况下，包含生命周期命令、凭据 `command` 来源或本地 MCP 命令的计划需要每次调用的批准，即使命令文本未更改。使用 `--force` 批准一次调用，使用 `--skip-host-commands` 跳过生命周期和 MCP 命令，或打开 [`env.rememberHostCommands`](/ai/sandboxes/configuration/settings#envrememberhostcommands) 以记住批准直到这些命令更改：

```console
$ sbx settings set env.rememberHostCommands true
```

要在没有生命周期或本地 MCP 命令的情况下运行环境，请使用：

```console
$ sbx env run --skip-host-commands
```

该标志还在要求您批准计划之前禁用先前批准的 MCP 命令。即使您取消计划或重启守护进程，它们也保持禁用状态。要再次启用它们，请在没有该标志的情况下运行 `sbx env run` 并批准计划。凭据 `command` 来源在需要其密钥时仍然运行。

## 丢失环境状态后恢复

如果 `sbx env run` 报告本地沙箱"与此环境声明的所有内容一致"但"什么都没做"，沙箱仍然存在，但 `sbx` 无法验证它属于此环境。这可能在升级或状态重置丢失环境记录后发生。

要继续使用该沙箱而不删除和重新创建它，请在交互式终端中使用相同的环境文件路径和沙箱名称运行 `sbx env run`。命令询问是否采用沙箱。仅当这是您希望环境管理的沙箱时才确认，然后查看并批准环境计划。后续运行识别该沙箱，`sbx env rm` 可以删除它。

对于使用此错误失败的自动化运行，请在重试自动化之前以交互方式完成此恢复。`--force` 批准计划但不确认采用。只有 `sbx env run` 提供采用，并且仅当沙箱匹配环境的声明时。

## 更新环境

对于现有沙箱，`sbx env run` 将更新的 `env` 值应用于新的代理会话并协调声明的 MCP 服务器。对工作区、套件主机挂载、套件、端口、密钥、绑定和 `sandboxOptions` 的更改仅在下次创建沙箱时生效。使用 `sbx env rm` 删除环境，然后再次创建它以应用这些更改。

对 `entrypoint` 和 `cmd` 的更改在每次 `sbx env run` 时生效，而无需重新创建沙箱。如果您还更改 `agent`，请在使用从该代理继承默认值的部分启动覆盖之前重新创建环境。等效的代理名称和别名不需要重新创建。

## 删除环境

密钥和镜像仓库凭据是沙箱范围的。凭据绑定和远程 MCP 服务器注册是主机全局的，可以由多个沙箱共享。由环境声明的本地 MCP 命令属于该环境和沙箱。

对于本地环境，在运行 `sbx env rm` 之前使用 `sbx stop <SANDBOX_NAME>` 停止其沙箱。如果沙箱正在运行，在计划批准或清理之前拒绝删除。要在运行时删除它并跳过批准，请使用 `sbx env rm --force`。

`sbx env rm` 从主机上的资源构建销毁计划。计划包括在沙箱范围存储的所有凭据，包括环境文件不再声明的凭据。批准后，`sbx` 仅删除计划中命名的资源。

除非您传递 `--prune-bindings`，否则全局凭据绑定保留。远程 MCP 注册仍可用于其他沙箱。删除本地环境会撤销并删除它注册的 MCP 命令。

### 在创建失败后清理

密钥配置、绑定更新和 MCP 服务器注册在创建沙箱之前发生。如果沙箱创建失败，范围密钥保留，绑定和 MCP 注册也可能保留。使用相同的路径运行 `sbx env rm` 以删除范围密钥。如果您还想删除声明的全局绑定，请传递 `--prune-bindings`。远程 MCP 注册在清理后保留。如果无法删除环境 MCP 命令注册，请按照[恢复冲突的 MCP 注册](#恢复冲突的-mcp-注册)。

## 文件参考

### 顶级字段

| 字段                  | 类型             | 必需 | 默认                        | 描述                                                                     |
| ---------------------- | ---------------- | -------- | ------------------------------ | ------------------------------------------------------------------------------- |
| `schemaVersion`        | 字符串           | 是      | 无                           | 架构版本。支持的值为 `"1"`                                   |
| `name`                 | 字符串           | 否       | `<agent>-<workspace-basename>` | 沙箱名称，由 `--name` 覆盖                                                                    |
| `agent`                | 字符串           | 是      | 无                           | 内置代理或代理套件的名称                                      |
| `entrypoint` | 字符串列表 | 否 | 代理默认 | `run` 的启动可执行文件和固定参数。请参阅[设置启动命令](#设置启动命令) |
| `cmd` | 字符串列表 | 否 | 代理默认 | 附加到 `entrypoint` 的默认参数；`--` 后的参数替换此列表 |
| `args`                 | 映射              | 否       | 无                           | 环境参数。请参阅 [`args`](#args)                                      |
| `kits`                 | 列表             | 否       | 无                           | 创建时安装的套件。请参阅 [`kits`](#kits)                                 |
| `workspace`            | 字符串或对象 | 否       | 无主机挂载                  | 主工作区。请参阅 [`workspace`](#workspace)                                |
| `additionalWorkspaces` | 列表             | 否       | 无                           | 要挂载的额外目录。请参阅 [`additionalWorkspaces`](#additionalworkspaces) |
| `mounts` | 字符串映射 | 否 | 无 | 套件声明挂载的主机目录。请参阅 [`mounts`](#mounts) |
| `env`                  | 字符串映射   | 否       | 无                           | 沙箱的环境变量                                           |
| `sandboxOptions`       | 对象           | 否       | 无                           | 创建选项。请参阅 [`sandboxOptions`](#sandboxoptions)                        |
| `secrets`              | 映射              | 否       | 无                           | 服务凭据。请参阅 [`secrets`](#secrets)                                  |
| `bindings`             | 映射              | 否       | 无                           | 凭据注入批准。请参阅 [`bindings`](#bindings)                     |
| `registries`           | 映射              | 否       | 无                           | 镜像仓库拉取凭据。请参阅 [`registries`](#registries)                      |
| `mcp`                  | 对象           | 否       | 无                           | MCP 服务器。请参阅 [`mcp`](#mcp)                                                  |
| `ports`                | 列表             | 否       | 无                           | 端口映射。请参阅 [`ports`](#ports)                                            |
| `lifecycle`            | 对象           | 否       | 无                           | 主机命令。请参阅 [`lifecycle`](#生命周期)                                    |

### `args`

`args` 将参数名称映射到其声明。名称必须以字母或下划线开头，可以包含字母、数字、下划线和连字符。每个声明必须恰好设置 `default` 或 `required: true` 之一。

| 字段         | 类型            | 默认 | 描述                                                       |
| ------------- | --------------- | ------- | ----------------------------------------------------------------- |
| `default`     | 字符串          | 无    | 命令不提供参数时使用的值           |
| `required`    | 布尔值         | `false` | 要求命令提供参数                         |
| `description` | 字符串          | 无    | 命令输出中显示的说明                               |
| `enum`        | 字符串列表 | 无    | 参数接受的值                                  |
| `pattern`     | 字符串          | 无    | 与完整参数值匹配的 Go（`RE2`）表达式 |

`enum` 和 `pattern` 不能一起使用。

### `kits`

`kits` 接受本地目录、ZIP 存档、OCI 镜像仓库引用和以 `git+https://` 或 `git+ssh://` 为前缀的 Git URL。套件可以安装工具、配置沙箱，并为代理提供项目特定的说明。要向内置代理添加混入，请参阅[添加 v3 套件](#添加-v3-套件)。

环境文件选择套件并配置沙箱的主机资源。套件描述符定义套件本身。环境文件的 `schemaVersion` 独立于套件描述符中的架构版本。

显式相对路径从声明它们的环境文件的目录解析。这些包括 `.`、`..`、以 `./` 或 `../` 开头的路径，以及以 `.zip` 结尾的相对路径。像 `organization/kit` 这样的裸引用保持镜像仓库引用。

使用对象条目向套件传递参数。将 `source` 设置为套件引用，并在 `args` 下将套件的参数名称映射到值：

```yaml
kits:
  - source: ./kits/tool
    args:
      version: ${{ env.args.channel }}
```

远程套件来源必须匹配 [`kit.allowedSources`](/ai/sandboxes/configuration/settings#kitallowedsources) 设置。默认允许 Docker Hub。要使用来自 `docker/sbx-kits-contrib` 的 Git 套件，请添加其来源：

```console
$ sbx settings set kit.allowedSources '["docker.io/","github.com/docker/"]'
```

该设置替换整个允许列表，因此包含您要保留的任何现有来源。为了可重现的设置，使用 `ref` URL 参数固定 Git 套件，使用不可变标签或摘要固定 OCI 套件。

### `workspace`

指定为字符串时，`workspace` 是路径。对于克隆模式，使用对象形式。省略 `workspace` 以创建没有主机绑定挂载的沙箱。设置 `workspace: .` 以挂载包含声明它的环境文件的目录。

对于本地沙箱，工作区路径必须满足[主机挂载限制](/ai/sandboxes/configuration/settings#mountsallowsensitivestate)和任何[组织文件系统策略](/ai/governance/organization/policies/filesystem)。策略可以根据其主机路径以及是否需要读或写访问权限来阻止挂载。这些检查也适用于 `additionalWorkspaces`，包括只读挂载和显式套件 `mounts` 绑定。

有关环境文件放置和写保护，请参阅[保护环境文件](#保护环境文件)。

| 字段   | 类型    | 必需 | 默认 | 描述                                                     |
| ------- | ------- | -------- | ------- | --------------------------------------------------------------- |
| `path`  | 字符串  | 是      | 无    | 工作区目录。相对路径从声明文件的目录解析 |
| `clone` | 布尔值 | 否       | `false` | 使用私有克隆，相当于 `sbx create --clone`          |

您可以在一次 `create` 或 `run` 调用时使用 `--clone` 或 `--clone=false` 覆盖 `workspace.clone`。

### `additionalWorkspaces`

每个额外工作区在主工作区之后挂载。相对路径从声明它们的环境文件的目录解析。

| 字段      | 类型    | 必需 | 默认                      | 描述                            |
| ---------- | ------- | -------- | ---------------------------- | -------------------------------------- |
| `path`     | 字符串  | 是      | 无                         | 要挂载的目录                     |
| `target`   | 字符串  | 否       | 沙箱内的主机路径 | 沙箱内的绝对 POSIX 路径 |
| `readOnly` | 布尔值 | 否       | `false`                      | 以只读方式挂载目录          |

例如，在选定路径以只读方式挂载共享库目录：

```yaml
workspace: .
additionalWorkspaces:
  - path: ../shared-libs
    target: /workspace/libs
    readOnly: true
```

省略 `target` 以在沙箱内使用主机路径。与 `sbx create` 和 `sbx run` 相同的[目标限制](/ai/sandboxes/usage#multiple-workspaces)适用。

### `mounts`

`mounts` 为本地沙箱中[套件声明的主机挂载](/ai/sandboxes/customize/use-kits#choose-directories-for-kit-host-mounts)选择主机目录。将每个套件声明的沙箱路径映射到现有的主机目录。相对主机路径从声明它们的环境文件解析：

```yaml
mounts:
  /home/agent/history: ./history
```

目标必须匹配所选套件之一声明的 `host-mount@1` 路径。绑定在创建沙箱时生效。

### `sandboxOptions`

| 字段         | 类型            | 默认  | 描述                                           |
| ------------- | --------------- | -------- | ----------------------------------------------------- |
| `template`    | 字符串          | 无     | 自定义沙箱模板镜像                         |
| `memory`      | 字符串          | 无     | 内存限制，如 `8g` 或 `512m`                   |
| `cpus`        | 整数         | `0`      | CPU 数量。`0` 选择主机默认值            |
| `pullPolicy`  | 字符串          | `always` | 镜像拉取策略：`always`、`missing` 或 `never`     |
| `profile`     | 字符串          | 无     | 治理配置文件名称                               |
| `skills`      | 字符串          | 守护进程默认 | 共享代理技能存储访问：`off`、`readonly` 或 `readwrite` |
| `display`     | 布尔值         | `false`  | 为图形应用程序配置显示套接字 |
| `fuse`        | 布尔值         | `sandbox.fuse` 设置 | 挂载 FUSE 文件系统；仅限本地 |
| `gpu`         | 布尔值         | `false`  | 将主机 GPU 透传到沙箱               |
| `usb`         | 字符串列表 | 无     | 透传到沙箱的 USB 设备选择器   |
| `writableEnvFiles` | 布尔值     | `false`  | 让沙箱写入共享环境文件；仅限本地 |

对于本地沙箱，`cpus: 0` 分配所有主机 CPU，但在 Linux arm64 主机上，默认值上限为 16。设置 `cpus` 为显式计数以请求更大的分配，最多可达可用主机 CPU 的数量。使用 `sbx create` 或 `sbx run` 直接创建沙箱时，使用 `--cpus` 进行相同的覆盖。云资源限制必须匹配[云大小](/ai/sandboxes/cloud/usage#choose-resources-and-platform)。

`skills` 控制对共享[代理技能](/ai/sandboxes/workflows/agent-skills)存储的访问。将其设置为 `off` 以省略挂载，`readonly` 以只读方式挂载存储，或 `readwrite` 以让沙箱修改其他沙箱使用的共享技能。如果省略，它使用守护进程的默认值，除非您的组织覆盖它，否则为 `readonly`。

设置 `fuse` 为 `false` 以禁用此沙箱的 FUSE 访问。请参阅 [`sandbox.fuse` 设置](/ai/sandboxes/configuration/settings#sandboxfuse)了解默认值以及更改何时生效。

### `lifecycle`

`lifecycle` 块声明以您的用户权限在主机上运行的命令。对于必须在沙箱外部进行的工作使用生命周期命令，例如创建工作区、播种固定装置或归档状态。

```yaml
lifecycle:
  initialize:
    - name: 准备工作区
      command: test -d web-app || git clone https://github.com/example/web-app
      timeout: 5m
  postCreate:
    - command: ./scripts/seed-fixtures.sh
      workdir: web-app
  preRemove:
    - command: ./scripts/archive-state.sh
```

生命周期阶段在以下时点运行：

| 阶段        | 时机                                                                                                           |
| ------------ | ---------------------------------------------------------------------------------------------------------------- |
| `initialize` | 在其他创建或运行操作之前。对每次 `create` 和 `run` 运行                                             |
| `postCreate` | 创建新沙箱后。对于 `run`，在连接之前。连接到现有沙箱时不运行   |
| `preRemove`  | 批准删除后且在 `sbx` 删除资源之前。失败产生警告，删除继续  |

有关 `sbx env exec` 的生命周期行为，请参阅[创建环境沙箱](#创建环境沙箱)。

阶段内的命令按顺序运行，并在第一次失败时停止。使 `initialize` 命令安全地运行多次。

`preRemove` 命令完成后，`sbx` 再次生成销毁计划。如果命令引入了未包含在批准计划中的更改，删除停止。

每个命令需要 `command` 并接受以下字段：

| 字段     | 类型   | 默认           | 描述                                                                    |
| --------- | ------ | ----------------- | ------------------------------------------------------------------------------ |
| `name`    | 字符串 | 命令文本      | 进度和计划输出中显示的标签                                        |
| `command` | 字符串 | 无              | 传递给用户 shell 的命令                                             |
| `workdir` | 字符串 | 项目目录 | 主机工作目录。相对路径从第一个文件的目录解析 |
| `timeout` | 字符串 | 无              | 最大运行时间，如 `90s` 或 `5m`                                         |

命令继承 `sbx` 进程的环境并接收以下变量：

| 变量 | 值 |
| -------- | ----- |
| `SBX_LIFECYCLE_PHASE` | 运行命令的阶段：`initialize`、`postCreate` 或 `preRemove` |
| `SBX_ENV_FILE` | 合并顺序中最后一个环境文件的绝对路径 |
| `SBX_ENV_FILES` | 合并顺序中所有环境文件的绝对路径，在 macOS 和 Linux 上用 `:` 分隔，在 Windows 上用 `;` 分隔 |
| `SBX_ENV_DIR` | [项目目录](#项目目录)，用作默认主机工作目录 |
| `SBX_SANDBOX_NAME` | 解析的沙箱名称，包括任何 `--name` 覆盖 |
| `SBX_AGENT` | 解析的代理名称 |
| `SBX_WORKSPACE` | 主机上的主工作区路径。当没有声明工作区时为空，包括云环境 |

对于云环境，生命周期命令运行的 `sbx` 命令继承云模式和选定的端点。例如，生命周期命令中的 `sbx cp` 即使没有 `--cloud` 也针对云。

环境文件的 `env` 值和解析的密钥不会传递给主机命令。

### `secrets`

`secrets` 将服务名称映射到密钥来源。每个条目必须恰好设置 `value`、`ref` 或 `command` 之一。创建环境时，密钥存储在沙箱范围。

| 字段      | 类型    | 默认 | 描述                                                                  |
| ---------- | ------- | ------- | ---------------------------------------------------------------------------- |
| `value`    | 字符串  | 无    | 字面密钥值                                                         |
| `ref`      | 字符串  | 无    | 保管库 URI，如 `op://Vault/Item/field`                                    |
| `command`  | 字符串  | 无    | 其标准输出成为密钥的主机 shell 命令                   |
| `snapshot` | 布尔值 | `false` | 在主机上解析 `ref` 或 `command` 一次并将结果存储为字面值 |
| `refresh`  | 字符串  | 无    | `ref` 或 `command` 的解析策略，如 `on-demand` 或 `55m`        |
| `backend`  | 字符串  | 自动 | `ref` 的解析器：`sdk` 或 `cli`                                          |
| `noVerify` | 布尔值 | `false` | 在配置期间跳过验证 `ref` 或 `command` 是否解析          |

> [!WARNING]
> 字面 `value` 对任何有文件读取权限的人可见。使用带有 `ref` 的保管库 URI 或在运行时使用 `command` 获取值。

```yaml
secrets:
  anthropic:
    ref: op://Private/Anthropic/api-key
    refresh: 55m
  github:
    command: gh auth token
```

密钥命令从主机上的全新临时目录执行。相对帮助程序路径从该目录解析。将帮助程序及其依赖项保存在可写沙箱挂载之外。使用绝对路径、绝对主机 `PATH` 条目或显式更改到帮助程序的私有目录。请参阅[动态密钥来源](/ai/sandboxes/configuration/credentials#use-a-dynamic-secret-source)。

内置的 1Password 和 AWS Secrets Manager 引用也从临时目录运行，需要绝对主机 `PATH` 目录中的提供程序工具。请参阅[动态密钥来源](/ai/sandboxes/configuration/credentials#use-a-dynamic-secret-source)了解提供程序配置要求。

对于云环境，在 `ref` 或 `command` 来源上设置 `snapshot: true`：

```yaml
secrets:
  github:
    command: gh auth token
    snapshot: true
```

命令在计划批准后在主机上运行。解析的值存储为字面密钥，不会刷新。重新创建环境以轮换它。快照也适用于本地环境。快照不能设置 `refresh` 或 `noVerify`。云快照对保管库引用使用 CLI 解析器，不支持 `backend: sdk`。

### `bindings`

`bindings` 批准每个服务的凭据注入域。环境将这些批准合并到用户的全局 `credentials.yaml` 中。每个服务可以包含 `apiKey` 块、`oauth` 块或两者。每个块包含 `domains` 列表：

```yaml
bindings:
  github:
    apiKey:
      domains:
        - api.github.com
```

`sbx env rm` 默认保留全局绑定。传递 `--prune-bindings` 以删除环境文件声明的每个服务绑定。

> [!WARNING]
> `--prune-bindings` 删除环境文件中声明的每个服务的完整全局绑定条目。这可能影响共享这些服务绑定的其他沙箱。

### `registries`

`registries` 将镜像仓库主机名映射到拉取凭据。每个条目需要 `secret` 并接受可选的 `username`。两个字段都接受恰好有 `value`、`ref` 或 `command` 之一的密钥来源。

当省略 `username` 时，`sbx` 存储仅令牌凭据。GHCR 和 GitLab 等镜像仓库接受仅令牌凭据。

```yaml
registries:
  ghcr.io:
    secret:
      command: gh auth token
```

### `mcp`

`mcp.servers` 列表向内置 [MCP 网关](/ai/sandboxes/mcp-gateway)注册服务器并将它们添加到沙箱。使用 `url` 注册的远程服务器保持主机全局并在 `sbx env rm` 后存活。在本地环境中，使用 `command` 注册的服务器属于环境，只能为其沙箱运行。

| 字段     | 类型            | 必需 | 默认 | 描述                                                     |
| --------- | --------------- | -------- | ------- | --------------------------------------------------------------- |
| `name`    | 字符串          | 是      | 无    | 服务器名称                                                     |
| `url`     | 字符串          | 否       | 无    | 远程服务器 URL、镜像仓库引用或 OCI 引用          |
| `command` | 字符串          | 否       | 无    | 本地 stdio 服务器的命令                                 |
| `args`    | 字符串列表 | 否       | 无    | 传递给 `command` 的参数                                   |

每个服务器必须恰好设置 `url` 或 `command` 之一。

要重用已在主机上注册的服务器，请参阅[创建环境时加载已注册服务器](/ai/sandboxes/mcp-gateway#load-registered-servers-when-creating-an-environment)的 `postCreate` 生命周期示例。

#### 批准本地 MCP 命令

每当沙箱的 MCP 网关启动时（包括重启后），`command` 服务器以您的权限在主机上运行。环境计划在注册前显示解析的可执行文件和参数。批准固定可执行文件路径，而不是可执行文件、脚本或它们加载的包的内容。将这些文件保存在可写沙箱挂载之外。

如果 `initialize` 命令创建可执行文件或更改其解析路径，`sbx` 会在初始化后要求您批准解析的 MCP 命令。拒绝该批准会保留已完成的初始化工作，但不会注册命令。`--force` 批准该调用的两个阶段。

从文件中删除命令并应用环境会撤销其注册。`sbx env rm` 删除环境的命令注册。

#### 恢复冲突的 MCP 注册

环境无法接管手动注册或由另一个环境注册的命令，即使其可执行文件和参数匹配。在应用文件之前选择不同的服务器名称或删除冲突的注册。

对于遗留或损坏的注册，在仅删除其保存的注册之前停止守护进程：

```console
$ sbx daemon stop
$ sbx mcp rm --registration-only -- <SERVER_NAME>
```

当名称由多个沙箱拥有的注册共享时，使用 `--sandbox` 选择拥有的沙箱：

```console
$ sbx daemon stop
$ sbx mcp rm --registration-only --sandbox <SANDBOX_NAME> -- <SERVER_NAME>
```

这仅删除所选沙箱的注册，包括损坏的沙箱范围记录，并保留其他所有者的注册。沙箱选择需要有效、可读的所有权元数据用于非范围记录；`--sandbox` 无法恢复损坏的非范围记录。

停止守护进程会中断其沙箱网关。仅注册删除不会删除保存的凭据或停止已经运行的 MCP 进程。再次应用环境以为其沙箱注册和批准命令。

### `ports`

`ports` 在创建环境时发布沙箱端口。套件公开但从此列表省略的端口接收临时主机端口。

| 字段      | 类型    | 必需 | 默认                              | 描述                                     |
| ---------- | ------- | -------- | ------------------------------------ | ----------------------------------------------- |
| `sandbox`  | 整数 | 是      | 无                                 | 1 到 65535 的沙箱端口               |
| `host`     | 整数 | 否       | 临时                            | 1 到 65535 的主机端口                  |
| `protocol` | 字符串  | 否       | `tcp4`，或对于 IPv6 `hostIP` 为 `tcp6` | `tcp`、`tcp4`、`tcp6`、`udp`、`udp4` 或 `udp6` |
| `hostIP`   | 字符串  | 否       | 回环                             | 要绑定的主机接口                          |

设置 `protocol: tcp` 以同时绑定 IPv4 和 IPv6。对于双栈绑定，不设置 `hostIP`，因为显式地址仅绑定其自己的 IP 系列。

如果无法发布端口，沙箱创建失败并删除新沙箱。
