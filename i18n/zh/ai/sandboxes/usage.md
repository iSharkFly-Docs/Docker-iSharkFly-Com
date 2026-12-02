---
title: 使用指南
description: 创建、管理和连接 Docker 沙盒的基本 sbx 命令。
---

# 使用指南

本页描述本地沙盒。有关云命令、文件传输、端口和过期，请参阅[使用云沙盒](/ai/sandboxes/cloud/usage)。

将本页作为日常 `sbx` 操作的面向命令的指南。有关基于场景的建议，请参阅[工作流程模式](/ai/sandboxes/workflows/)。有关脚本输出和 v0.48.0 CLI 迁移，请参阅 [CI 和无头使用](/ai/sandboxes/workflows/automation#update-scripts-for-v0480)。

## 登录

从终端登录：

```console
$ sbx login
```

对于没有浏览器的脚本或 CI 运行器，请参阅 [CI 和无头使用](/ai/sandboxes/workflows/automation)。

## 启动、停止和删除

基本工作流程是 [`run`](/reference/cli/sbx/run) 启动、[`ls`](/reference/cli/sbx/ls) 检查状态、[`stop`](/reference/cli/sbx/stop) 暂停和 [`rm`](/reference/cli/sbx/rm) 清理：

```console
$ sbx run claude                    # 在当前目录启动代理
$ sbx ls                            # 查看正在运行的内容
$ sbx stop my-sandbox               # 暂停它
$ sbx rm my-sandbox                 # 完全删除它
```

`sbx rm` 要求确认并需要沙盒已停止。首先使用 `sbx stop`，或使用 `--force` 跳过确认并删除运行中的沙盒。

### 重新创建沙盒

如果您需要全新开始，删除沙盒并重新运行它：

```console
$ sbx stop my-sandbox
$ sbx rm my-sandbox
$ sbx run claude
```

### 删除多个沙盒

要删除所有已停止的本地沙盒，使用 `sbx prune`。正在运行的沙盒永远不会被删除。预览将被删除的沙盒，或过滤掉在上周内停止的沙盒：

```console
$ sbx prune --dry-run
$ sbx prune --filter until=168h
```

`until` 过滤器使用沙盒停止的时间。它接受持续时间（如 `168h`）、RFC 3339 时间戳或 Unix 时间戳。旧的 `since=<duration>` 过滤器仍然支持。

不带标志运行 `sbx prune` 以确认并删除所有已停止的沙盒。

要删除所有本地沙盒，包括正在运行的，并跳过确认：

```console
$ sbx rm --all --force
```

### 代理退出时删除沙盒

将 `--rm` 传递给 `sbx run` 以进行一次性会话。代理退出时沙盒被删除，不会有确认提示：

```console
$ sbx run --rm claude
```

无论代理如何退出，沙盒都会被删除，`sbx run` 以代理的退出状态退出。如果 `sbx run` 创建了沙盒但代理启动失败，沙盒也会被删除。如果您使用 `--rm` 重新附加到现有沙盒，该沙盒仅在其代理会话结束后被删除。

`--rm` 需要附加的代理会话来知道何时删除沙盒，因此您不能将它与 `--detach` 或 `--detach-keys` 结合使用。

## 向代理传递参数

将代理标志、提示和子命令放在 `--` 之后。`--` 之前的选项配置沙盒；之后的参数传递给代理：

```console
$ sbx run claude -- "explain this project"
$ sbx run claude -- --model sonnet
$ sbx run --name my-project -- --model sonnet
```

如果没有转发的参数，代理使用其默认启动命令。如果第一个转发的参数是标志（以 `-` 开头），启动器保留默认值并添加您的参数。要在传递提示时保留默认权限标志，请先放置标志：

```console
$ sbx run codex -- --dangerously-bypass-approvals-and-sandbox "fix the build"
```

如果您以提示或子命令开始，它会替换默认命令参数（`CMD`），但保留镜像的入口点参数（`ENTRYPOINT`）。如果入口点包含子命令，请在不重复该子命令的情况下传递提示。

要运行不带代理启动默认值的不同子命令，请在运行中的沙盒中直接使用 `sbx exec` 运行代理。例如：

```console
$ sbx exec -it <sandbox-name> <agent> <subcommand>
```

有关启动命令和代理特定选项，请参阅[代理页面](/ai/sandboxes/agents/)。

## 选择工作空间

当您不传递工作空间路径时，`sbx run` 挂载当前目录。传递路径以挂载其他目录：

```console
$ sbx run claude
$ sbx run claude ~/my-project
```

第一个工作空间路径是主工作空间。代理从那里开始，`sbx exec` 将其用作默认工作目录。主机目录以沙盒内相同的绝对路径挂载。当您不传递路径给 `sbx run` 时，当前目录是主工作空间。

从 `sbx` 0.42.0 版本开始，`sbx create` 的工作空间路径是可选的。省略它们以创建没有主机工作空间绑定挂载的无挂载沙盒，然后按名称附加到沙盒：

```console
$ sbx create --name scratch claude
$ sbx run --name scratch
```

在无挂载沙盒中，代理在模板镜像的工作目录中启动。Docker 提供的模板使用 `/home/agent/workspace`。那里的文件在停止和重启后持久化，但在删除沙盒时被删除。给沙盒分配一个名称以便您可以重新连接到它，并使用 [`sbx cp`](#copy-files-between-host-and-sandbox) 在沙盒和主机之间传输文件。

## 重新连接和命名沙盒

沙盒在代理退出后持续存在。再次运行相同的工作空间路径会重新连接到现有沙盒而不是创建另一个沙盒：

```console
$ sbx run claude ~/my-project  # 创建沙盒
$ sbx run claude ~/my-project  # 重新连接到同一个沙盒
```

使用 `--name` 给沙盒一个明确的身份：

```console
$ sbx run --name my-project claude
```

一旦命名的沙盒存在，使用 `sbx run --name` 从任何工作目录重新附加。重新附加时可以省略代理名称：

```console
$ sbx run --name my-project        # 从任何地方重新附加
$ sbx run claude --name my-project # 相同，确认代理
```

要对同一工作空间运行多个沙盒，给每个沙盒一个不同的名称：

```console
$ sbx run claude --name feature ~/my-project
$ sbx run claude --name spike ~/my-project
```

## 创建但不附加

[`sbx run`](/reference/cli/sbx/run) 创建沙盒并将您附加到代理。要创建挂载当前目录的沙盒但不附加到它：

```console
$ sbx create --name my-project claude .
```

省略路径以创建无挂载沙盒。稍后使用 `sbx run --name` 附加：

```console
$ sbx create --name scratch claude
$ sbx run --name scratch
```

`sbx create` 完成后，当没有会话保持运行时，本地沙盒会自动停止。其文件和配置持久化。运行 `sbx run --name <sandbox-name>` 再次启动它并将您附加到代理。

### 在后台保持沙盒运行

要在每个会话结束后保持沙盒运行，例如在[已发布的端口](#publish-ports)上服务应用程序，请使用 `sbx run --detach`（`-d`）启动它。该命令启动沙盒，打印其 ID，并在不打开代理会话的情况下返回：

```console
$ sbx run -d --name my-project claude .
```

分离的沙盒会持续运行直到您使用 `sbx stop` 停止它或使用 `sbx rm` 删除它。您可以使用 `sbx run --name` 附加到它或使用 `sbx exec` 运行命令，它在这些会话结束后继续运行。

对现有沙盒（如使用 `sbx create` 创建的沙盒）运行 `sbx run -d --name <sandbox-name>` 会永久将其切换到分离模式。要恢复默认行为，删除沙盒并重新创建它。

## 设置环境变量

> [!NOTE]
> `-e`/`--env` 和 `--env-file` 标志需要 `sbx` 0.39.0 或更高版本。

将 `-e` 或 `--env` 传递给 `sbx run` 或 `sbx create` 以在沙盒中设置环境变量：

```console
$ sbx run -e LOG_LEVEL=debug claude
```

指定不带值的变量名以从主机环境复制其值：

```console
$ export API_URL=https://api.example.com
$ sbx run -e API_URL claude
```

要加载多个变量，传递一个或多个环境文件：

```console
$ sbx create --name my-project --env-file .env.sandbox claude .
```

这些标志遵循 `docker run` 优先级规则。使用 `-e` 传递的值会覆盖环境文件中的值。当您传递多个环境文件时，后面文件中的值会覆盖前面文件中的相同变量。

当任一命令创建沙盒时，变量与沙盒一起存储。它们也可用于 `sbx run` 启动的代理会话。当 `sbx run` 重新附加到现有沙盒时，变量应用于该代理会话而不更改沙盒的存储环境。要为一个命令设置变量，请使用 `sbx exec -e` 或 `sbx exec --env-file`。

要在现有沙盒的未来会话中持久化变量，请将导出追加到 `/etc/sandbox-persistent.sh`：

```console
$ sbx exec <sandbox-name> bash -c "echo 'export INTERNAL_API_URL=https://api.example.com' >> /etc/sandbox-persistent.sh"
```

`bash -c` 包装器确保 `>>` 重定向在沙盒内而不是在主机上运行。当 Bash 在沙盒内启动时会 source 该文件，包括交互式会话和使用 `sbx run` 启动的代理。直接传递给 `sbx exec` 的命令不会启动 shell。如果该命令需要持久环境文件中的变量，请将该命令包装在 `bash -c` 中。

添加到文件的变量仅对之后启动的会话和代理生效。重启正在运行的代理，或停止并启动沙盒，以获取新值。

环境变量可被沙盒内的进程读取。对于 API 密钥和其他凭证，使用 [`sbx secret set`](/ai/sandboxes/configuration/credentials#store-a-secret) 用于支持的服务，或使用实验性的 [`sbx secret set-custom`](/ai/sandboxes/configuration/credentials#custom-secrets) 用于发送到已知主机的凭证。主机端代理然后可以注入实际值而不将其暴露给代理。

## 在沙盒内运行命令

要在运行中的沙盒内获取 shell，使用 [`sbx exec`](/reference/cli/sbx/exec)：

```console
$ sbx exec -it <sandbox-name> bash
```

如果没有 `--workdir`，命令在沙盒的主工作空间中启动。在无挂载沙盒中，它在容器镜像的工作目录中启动。

`sbx exec` 在前台运行命令。不支持分离执行（`-d` 或 `--detach`）。本地和云 `sbx exec` 以及 `sbx env exec` 都拒绝 `--detach-keys`。对于 exec 会话省略此标志。

## 交互模式

不带子命令运行 `sbx` 打开交互式终端仪表板：

```console
$ sbx
```

仪表板将所有沙盒显示为带有实时状态、CPU 和内存使用情况的卡片。从这里您可以：

- **创建**沙盒（`c`）。
- **启动或停止**沙盒（`s`）。
- **附加**到代理会话（`Enter`），与 `sbx run` 相同。
- **打开 shell** 在沙盒内（`x`），与 `sbx exec` 相同。
- **删除**沙盒（`r`）。

仪表板还包括一个网络治理面板，您可以在其中监控沙盒的出站连接并管理网络规则。使用 `tab` 在沙盒面板和网络面板之间切换。

从网络面板，您可以浏览连接日志、允许或阻止特定主机，以及添加自定义网络规则。按 `?` 查看所有键盘快捷键。

在选择和文本提示时，Enter 接受默认值。Ctrl-D 取消提示。拒绝必需的确认会返回非零退出状态。

## Git 工作空间模式

当您的主工作空间是 Git 仓库时，选择沙盒在创建沙盒时如何接收它：

- 直接模式是 `sbx run` 的默认设置。当您将工作空间路径传递给 `sbx create` 时也适用。代理对您的工作树具有读写访问权限，更改会立即出现在您的主机上。
- [克隆模式](#clone-mode)使用 `--clone`。代理在沙盒内的单独 Git 克隆中编辑。它的更改保留在那里直到您获取它们或代理推送它们。您的主机仓库也可在 `/run/sandbox/source` 获得，但只有读取权限。

有关分支策略、从沙盒获取工作和并行代理工作流程的指南，请参阅 [Git 工作流程](/ai/sandboxes/workflows/git)。有关每种模式背后的安全模型，请参阅[工作空间隔离](/ai/sandboxes/security/isolation#workspace-isolation)。

### 克隆模式

要创建克隆模式沙盒，在运行或创建时传递 `--clone`：

```console
$ sbx run --clone claude .
```

您也可以在后台创建沙盒并稍后附加：

```console
$ sbx create --clone --name my-sandbox claude .
$ sbx run --name my-sandbox
```

克隆模式有一些创建时的约束：

- 克隆模式在创建时固定。要将现有沙盒切换到克隆模式，删除它并使用 `sbx create --clone` 重新创建它。
- 克隆遵循创建时主机仓库检出的任何 ref。不会自动创建分支。
- 主工作空间必须是 Git 仓库。对于非 Git 工作空间省略 `--clone`。
- 从主工作树以外的 Git 工作树中拒绝克隆模式。只读绑定挂载无法解析工作树的 `.git` 指针文件。请从主仓库检出运行 `sbx create --clone <agent> .`。
- 删除克隆模式沙盒会删除沙盒内的克隆。在删除之前获取或推送任何您想保留的提交。

## 多个工作空间

您可以在主工作空间旁边将额外目录挂载到沙盒中。第一个路径是主工作空间——代理从这里开始，如果您使用 `--clone`，沙盒的容器内 Git 克隆从此目录填充。额外的工作空间始终直接挂载。

默认情况下，每个直接挂载的工作空间以与主机上相同的绝对路径出现。追加 `:ro` 以只读方式挂载额外工作空间——对于代理不应修改的参考资料或共享库很有用：

```console
$ sbx run claude ~/project-a ~/shared-libs:ro ~/docs:ro
```

要为附加工作空间选择沙盒路径，使用 `PATH:TARGET[:ro]` 配合 `sbx run` 或 `sbx create`：

```console
$ sbx run claude ~/project-a ~/shared-libs:/workspace/libs:ro
```

这会将 `~/shared-libs` 以只读方式挂载到沙盒内的 `/workspace/libs`。主工作空间不接受目标。

目标必须是 `/` 以外的绝对 POSIX 路径，不含冒号或 NUL 字节。为每个附加工作空间选择不同的目标。目标不能与主工作空间路径或保留的技能路径匹配。在克隆模式下，它们还必须保持在克隆目录之外，不能匹配 `/run/sandbox/source`。

您也可以并排运行单独的项目。完成后删除未使用的沙盒以回收磁盘空间：

```console
$ sbx run claude ~/project-a
$ sbx run claude ~/project-b
$ sbx rm <sandbox-name>       # 完成后
```

## 在主机和沙盒之间复制文件

使用 [`sbx cp`](/reference/cli/sbx/cp) 在主机和沙盒之间复制文件或目录。这对于不属于挂载工作空间的一次性文件（如生成的输出、日志或设置文件）很有用。沙盒路径必须是绝对路径。`sbx cp` 不会将相对路径（如 `.`）解析为沙盒的默认工作目录。

例如，从 Docker 提供的代理模板使用的默认工作目录复制文件或复制到其中：

```console
$ sbx cp ./config.json my-sandbox:/home/agent/workspace/
$ sbx cp my-sandbox:/home/agent/workspace/output.log ./
$ sbx cp ./src/ my-sandbox:/home/agent/workspace/src
```

复制的一端必须使用 `SANDBOX:PATH`。不支持直接在两个沙盒之间复制。

## 发布端口

沙盒是[网络隔离](/ai/sandboxes/security/isolation)的——默认情况下，您的浏览器或本地工具无法访问沙盒内运行的服务器。端口映射 `8080:3000` 将沙盒端口 3000 发布到主机端口 8080。

如果您知道需要哪些端口，请在创建沙盒时发布它们：

```console
$ sbx run --publish 8080:3000 --name my-sandbox claude
```

对于现有沙盒，保持运行服务的代理或 `sbx exec` 会话打开，然后从另一个终端使用 `sbx port publish` 转发来自主机的流量：

```console
$ sbx port publish my-sandbox 8080:3000
$ open http://localhost:8080
```

发布端口会保存映射但不会保持沙盒运行。如果您在已停止的本地沙盒上发布，该命令会启动它并应用映射。除非沙盒已分离或另一个会话附加，否则它会在命令退出后不久再次停止。

端口映射在停止和重启后持续存在。转发在沙盒停止时停止，在它再次启动时恢复，无需再次发布。您在沙盒内的服务器也必须正在运行。要在代理和 exec 会话结束后保持服务可访问，请[在后台保持沙盒运行](#keep-a-sandbox-running-in-the-background)。

有关操作系统分配的主机端口和重启后的端口映射，请参阅[本地服务](/ai/sandboxes/workflows/development#accessing-services-in-the-sandbox)。

`sbx ls` 在每个沙盒旁边显示活动的端口映射：

```console
$ sbx ls
SANDBOX      AGENT    STATUS      PORTS                       WORKSPACE         CREATED
my-sandbox   claude   ● running   127.0.0.1:8080->3000/tcp4    /home/user/proj    2m
```

要停止转发端口：

```console
$ sbx port unpublish my-sandbox 8080:3000
```

当 `sbx run` 重新附加到现有沙盒时，它会忽略 `--publish`。使用 `sbx port publish` 在该沙盒上发布端口。

## 持久化内容

当沙盒存在时，已安装的软件包、Docker 镜像、配置更改、命令历史和无挂载工作空间文件都会在停止和重启后持久化。删除沙盒会删除其容器文件系统。主机工作空间文件（包括用作克隆源的仓库）和[共享代理技能存储](/ai/sandboxes/workflows/agent-skills)保留在主机上。本地沙盒中的持久工具包卷也能在删除后保留。请参阅[重新创建沙盒时保留工具包数据](/ai/sandboxes/customize/use-kits#keep-kit-data-when-recreating-a-sandbox)了解如何重新附加它们。

要捕获容器文件系统中的更改，[保存模板](#saving-a-sandbox-as-a-template)。对于在源代码中定义的可重现环境，[编写工具包](/ai/sandboxes/customize/author/)。

## 将沙盒保存为模板

在交互式设置工具或配置后，将沙盒的容器文件系统保存为可重用的模板镜像。模板包含镜像内容；代理工具包仍然提供运行时设置，如凭证和网络规则。这里的示例重用带有内置代理的模板。

保存的模板不是整个沙盒的备份。挂载的文件系统，包括主机工作空间和 `/var/lib/docker` 上的 Docker 存储，不包括在内。单独保存这些挂载中的任何数据。

> [!WARNING]
> 保存沙盒会捕获其容器文件系统中的文件，包括存储在那里的任何密钥。如果您手动将 API 密钥、令牌或其他凭证添加到沙盒，它们会嵌入保存的模板中，并与您分发它的任何人共享。为了将凭证保持在模板之外，请使用 `sbx secret set` 管理它们——代理在运行时注入它们，因此它们永远不会写入文件系统。有关更多信息，请参阅[管理凭证](/ai/sandboxes/configuration/credentials)。

### 保存和重用

停止沙盒（或让 CLI 提示您），然后使用名称和标签保存它：

```console
$ sbx template save my-sandbox my-template:v1
```

镜像存储在沙盒运行时的本地镜像存储中。使用 `-t` 标志从它创建新沙盒：

```console
$ sbx run -t my-template:v1 claude
```

### 列出和删除模板

列出沙盒运行时本地镜像存储中的标记模板镜像：

```console
$ sbx template ls
```

删除您不再需要的模板：

```console
$ sbx template rm my-template:v1
```

如果您要删除的本地镜像未出现在默认列表中，它可能没有标签。包括没有标签的镜像并显示它们的摘要：

```console
$ sbx template ls --all --digests
```

使用列表中的镜像 ID 或仓库摘要删除镜像：

```console
$ sbx template rm <IMAGE_ID>
```

```console
$ sbx template rm <REPOSITORY>@sha256:<DIGEST>
```

您可以使用镜像 ID 的前缀，只要它唯一标识模板。`--all` 和 `--digests` 标志仅适用于本地模板。有关所有列出选项，请参阅 [`sbx template ls` 参考](/reference/cli/sbx/template/ls)。

### 导出和导入

要共享保存的模板或将其移动到另一台机器，将其导出为 tar 文件：

```console
$ sbx template save my-sandbox my-template:v1 --output my-template.tar
```

在另一台机器上，加载 tar 文件并使用它：

```console
$ sbx template load my-template.tar
$ sbx run -t my-template:v1 claude
```

### 限制

代理配置文件在创建沙盒时总是重新创建。用户级代理配置文件（如 `/home/agent/.claude/settings.json` 和 `/home/agent/.claude.json`）的更改不会在保存的模板中持久化。

如果保存的模板是为与您在 `sbx run` 中指定的代理不同的代理构建的，CLI 会在 stderr 打印警告并提供建议的命令。例如，保存 Claude 沙盒并使用 `codex` 运行它会建议 `sbx run -t my-template:v1 claude`。

## 加载模板

要从注册表中的模板镜像创建沙盒，将其完整镜像引用传递给 `--template`。使用镜像准备的代理：

```console
$ sbx run --template docker.io/my-org/my-template:v1 claude
```

与 Docker 命令不同，`sbx` 不会自动将 Docker Hub 域（`docker.io`）添加到镜像引用。有关可用镜像和内置代理工作流程，请参阅[基础镜像](/ai/sandboxes/customize/author/base-images)。

> [!NOTE]
> Docker 沙盒使用的 Docker 守护进程直接从注册表拉取模板；它不与主机上的本地 Docker 守护进程共享镜像存储。要将 Docker Hub 镜像拉取路由通过您组织的注册表基础设施，配置[注册表镜像](/ai/sandboxes/configuration/registry-mirror)。

> [!IMPORTANT]
> 对于 Docker Hub，`sbx` 重用您的 `sbx login` 会话来拉取私有镜像。对于其他注册表（GitHub Container Registry、ECR、ACR、自托管 Nexus 等），在运行沙盒之前使用 [`sbx secret set --registry`](/ai/sandboxes/configuration/credentials#registry-credentials) 存储拉取凭证：
>
> ```console
> $ gh auth token | sbx secret set --registry ghcr.io --password-stdin
> ```
>
> 没有存储的凭证，从非 Docker Hub 注册表的拉取是匿名的，私有镜像无法拉取。

对于本地构建的镜像，将镜像保存到 tar 并直接加载到沙盒运行时，而不是从注册表拉取：

```console
$ docker image save my-org/my-template:v1 -o my-template.tar
$ sbx template load my-template.tar
$ sbx run --template my-org/my-template:v1 claude
```

`sbx template load` 将 tar 导入沙盒运行时的镜像存储，因此在创建沙盒时镜像不需要从注册表可达。

### 模板缓存

创建沙盒时，`sbx` 默认检查注册表中的模板镜像并下载缺失或更新的层。如果拉取失败而镜像在本地缓存，它可以使用缓存的镜像。缓存的镜像在沙盒创建和删除后持续存在，在运行 `sbx reset` 时清除。

### 更新代理

代理模板包含代理版本，这可能与代理的最新版本不同。更新 `sbx` CLI 或拉取更新的模板不会更新现有沙盒内的代理。

要更新已安装的代理，请在沙盒内运行其文档化的更新命令，可以从沙盒 shell 或使用 `sbx exec`。重启代理会话以使用更新的版本。更新在沙盒停止和启动后持续存在，但在删除沙盒时被删除。要在其他沙盒中重用更新的代理，[保存模板](#saving-a-sandbox-as-a-template)。
