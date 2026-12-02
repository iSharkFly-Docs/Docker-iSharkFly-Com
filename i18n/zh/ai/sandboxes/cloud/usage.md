---
title: 使用云沙箱
description: 使用 sbx CLI 创建和管理 Docker 云沙箱，包括文件传输、命令、端口、存储和生命周期控制。
---

# 使用云沙箱

在支持的 `sbx` 命令中使用 `--cloud` 标志来创建和管理 Docker 托管基础设施上的沙箱。云操作使用云 ID、名称、资源和生命周期控制，而不是本地沙箱守护进程。

## 创建沙箱

云沙箱默认在一小时后过期。过期时，服务会停止可恢复的沙箱并删除其余的。在创建之前，请参阅[配置过期时间](#configure-expiration)选择超时和操作。

为本地沙箱保存的凭据在云沙箱中不可用。在启动代理之前[配置云凭据](/ai/sandboxes/cloud/credentials)。

创建沙箱并附加到其代理：

```console
$ sbx --cloud run --new claude --name cloud-project
```

烘焙 kit 模板的启动也会创建全新的沙箱。

要创建沙箱而不打开代理会话，使用 `create`：

```console
$ sbx --cloud create --name cloud-project claude
```

该命令打印云沙箱 ID。

云沙箱名称必须是 2-63 个字符长，仅包含 ASCII 字母、数字和连字符，并以字母或数字开头和结尾。名称 `default` 是保留的。本地沙箱名称中接受的句点在云中不被接受。

云创建不接受工作区路径。例如，`sbx --cloud run claude .` 会返回错误，因为 `.` 指的是本地文件系统。

### 选择资源和平台

如果没有资源标志，云沙箱以 2 个 CPU 和 4 GiB 内存启动。使用 `--cpus` 和 `--memory` 选择以下配置之一：

| 大小 | CPU | 内存 |
| --- | --- | --- |
| micro | 1 | 2 GiB |
| small | 2 | 4 GiB |
| medium | 4 | 8 GiB |
| large | 8 | 16 GiB |
| xl | 16 | 32 GiB |

例如：

```console
$ sbx --cloud create --name cloud-project --cpus 4 --memory 8g claude
```

如果您只指定 CPU 或内存，CLI 会为另一个资源选择匹配的值。不支持的组合会被拒绝。

使用 `--platform linux/amd64` 或 `--platform linux/arm64` 选择您账户支持的架构。当您计划[将沙箱移动到您的机器](/ai/sandboxes/cloud/move)时，这很重要：架构必须匹配。

## 重用沙箱

通过 ID 或名称附加到现有沙箱：

```console
$ sbx --cloud attach cloud-project
```

使用 `--name` 运行代理以重用现有沙箱。如果沙箱不存在，命令会创建它：

```console
$ sbx --cloud run claude --name cloud-project
```

如果没有 `--name`，交互式运行会为该代理提供现有沙箱和创建另一个的选项。

重用沙箱会保留其创建设置。恢复时会拒绝 `--cpus`、`--memory`、`--platform`、`--ttl`、`--env` 和 `--allow-network` 等标志。使用 `--new` 创建具有不同设置的沙箱。如果您同时传递 `--name`，请选择未使用的名称以避免名称冲突。

## 不附加运行

对于没有交互式输入的脚本或终端，启动沙箱而不打开代理会话：

```console
$ sbx --cloud run --detach claude --name cloud-task
```

带有 `--name` 的分离运行会重用命名的沙箱，如果停止则启动它。如果沙箱不存在或您省略 `--name`，它会创建一个沙箱。使用 `sbx --cloud exec` 运行命令，使用 `sbx --cloud rm --force` 进行无人值守清理。交互式代理会话需要从终端运行 `run` 或 `attach`。

要在保持代理运行的同时从交互式 `run` 或 `attach` 会话分离，按 `Ctrl+\`。使用 `sbx --cloud attach <sandbox-name>` 重新连接。重新连接会加入现有的代理会话。使用 `--detach-keys` 与 `run` 或 `attach` 一起更改分离手势，例如 `--detach-keys ctrl-x,ctrl-d`。

## 列出和检查沙箱

单独列出云沙箱和本地沙箱：

```console
$ sbx --cloud ls
```

大多数云命令接受输出中显示的沙箱名称或 `sbx_` 前缀的 ID。

检查沙箱的状态、模板、资源、超时设置和已发布端口 URL：

```console
$ sbx --cloud inspect cloud-project
```

使用 `--format json` 或 `--format yaml` 获取结构化输出。例如，在脚本中检索已发布端口 URL：

```console
$ sbx --cloud inspect cloud-project --format json | jq -r '.ports[]? | .url // empty'
```

## 运行命令

在云沙箱内运行命令：

```console
$ sbx --cloud exec cloud-project pwd
```

## 使用 SSH 连接

配置云 SSH 访问并使用您的 SSH 客户端连接：

```console
$ sbx --cloud setup ssh
$ ssh sbx_01abc123@sbx_cloud
```

将示例替换为 `ssh <sandbox-id>@sbx_cloud`，使用 `sbx --cloud ls` 中的 `sbx_` 前缀 ID。

升级 CLI 后，重新运行 `sbx --cloud setup ssh` 以刷新生成的云 SSH 配置。

云 SSH 遵守您主机配置的上游代理。如果代理拒绝 SSH 连接，请参阅[云 SSH 代理配置](/ai/sandboxes/configuration/upstream-proxy#cloud-ssh)。

## 传输文件

使用 `sbx --cloud cp` 在客户端机器和云沙箱之间复制文件或目录。使用绝对沙箱路径：

```console
$ sbx --cloud cp ./src cloud-project:/home/agent/workspace/src
$ sbx --cloud cp cloud-project:/home/agent/workspace/result.json ./result.json
```

云复制不保留权限或时间戳。下载程序后设置可执行权限。

云复制不保留空目录或符号链接本身。符号链接的处理方式因传输而异：

- 将符号链接作为源上传会自动复制其目标。
- 上传目录会跳过其中的符号链接，除非您传递 `-L` (`--follow-link`) 以复制其目标。
- 下载指向文件的符号链接需要 `-L` 以复制其目标。
- 下载目录会跳过符号链接，即使使用 `-L`。

复制创建时间点传输。它不会挂载或同步本地路径。对于源代码控制工作流程，您也可以从沙箱内克隆远程仓库并将更改推送到远程。在创建需要访问私有仓库的沙箱之前配置[云凭据](/ai/sandboxes/cloud/credentials)。[云演练](/ai/sandboxes/cloud/#get-started)展示了一个公共仓库示例。

## 暴露端口

通过指定其沙箱端口来暴露 TCP 服务：

```console
$ sbx --cloud port publish cloud-project 8080
```

该命令返回由云控制平面分配的公共 HTTPS URL。云模式接受带有可选 `/tcp` 后缀的沙箱端口号，如 `8080/tcp`。主机 IP 地址、主机端口绑定和其他协议会被拒绝。

列出或删除暴露的端口：

```console
$ sbx --cloud port ls cloud-project
$ sbx --cloud port unpublish cloud-project 8080
```

将暴露的 URL 视为公共端点。在服务中应用身份验证，并在不再需要时删除暴露。

## 配置过期时间

在创建时设置生存时间和到期时的操作：

```console
$ sbx --cloud create --name cloud-project --ttl 2h --on-timeout delete claude
```

默认生存时间是一小时。如果您省略 `--on-timeout`，服务器会停止可恢复的沙箱并删除其余的。当您需要特定结果时，明确选择操作：

- `stop` 保留沙箱以便可以再次启动。这需要支持停止沙箱。
- `restart` 停止并立即启动沙箱。如果您同时指定 `--ttl`，它必须至少是一小时。
- `delete` 删除沙箱。

卷支持的沙箱需要 `delete` 操作。省略 `--ttl` 使用服务器默认值。设置 `--ttl 0` 是错误的，不是禁用过期的方式。

检查或延长过期时间。延长不能将过期移动到创建后超过 24 小时：

```console
$ sbx --cloud ttl cloud-project
$ sbx --cloud ttl +30m cloud-project
```

停止的沙箱没有运行的生存时间，因此 `sbx --cloud ttl` 报告它已停止而不是显示过期时间。当沙箱恢复时，其生存时间再次开始。在 `--json` 输出中，`stopped` 和 `ttl_paused` 为 `true`，过期字段仍然保留先前的截止时间。当沙箱正在恢复时，只有 `ttl_paused` 为 `true`。

## 停止或删除沙箱

停止云沙箱同时保留其内存和文件系统：

```console
$ sbx --cloud stop cloud-project
```

命令在停止请求被接受时返回。检查 `sbx --cloud ls` 确认沙箱已停止。停止时不计费计算。

要恢复沙箱并连接到其代理：

```console
$ sbx --cloud attach cloud-project
```

您也可以使用 `sbx --cloud run claude --name cloud-project`，或在没有 `--name` 的情况下运行代理并在提示时选择沙箱。添加 `--detach` 到命名的运行以恢复而不附加。

恢复保留沙箱 ID 和状态，并开始新的生存时间周期。恢复后使用 `sbx --cloud ttl cloud-project` 检查其过期时间。

如果停止或恢复报告未找到现有沙箱，该操作可能已为您的账户禁用。

卷支持的沙箱无法停止。删除卷支持的沙箱以结束它并保存卷快照。

不再需要其状态时删除沙箱：

```console
$ sbx --cloud rm cloud-project
```

删除会要求确认，删除云沙箱，且无法撤销。在脚本中使用 `--force` 跳过提示。

### 代理退出时删除沙箱

向交互式 `run` 传递 `--rm` 以在代理会话结束时删除沙箱：

```console
$ sbx --cloud run --rm claude
```

该会话的分离手势被关闭，您不能将 `--rm` 与 `--detach` 组合使用。如果会话在未完成的情况下结束，例如因为连接断开，沙箱会被保留，CLI 会打印删除它的命令。

## 使用持久卷

云卷是实验性的，独立于沙箱保存数据。每个沙箱支持一个卷，每个卷一次只能附加到一个沙箱。

创建卷，然后在创建沙箱时附加它：

```console
$ sbx --cloud volume create dependency-cache
$ sbx --cloud create --name cloud-project \
    --volume dependency-cache:/workspace/cache claude
```

使用不带 `..` 组件或尾部斜杠的绝对挂载路径，如 `/workspace/cache`。

新创建卷的根目录由 `root` 拥有。附加后更改其所有权以便代理可以写入：

```console
$ sbx --cloud exec cloud-project \
    sudo chown agent:agent /workspace/cache
```

卷数据在沙箱退出时保存为快照，而不是持续保存。删除沙箱以结束它并保存快照。

## 自定义云沙箱

### 保存和重用模板

将运行中的云沙箱保存为模板以重用其配置的文件系统。在保存之前，删除写入沙箱文件系统的凭据：快照包含这些文件。托管云密钥保留在密钥存储中。请参阅[云代理身份验证](/ai/sandboxes/cloud/credentials)。

```console
$ sbx --cloud template save cloud-project cloud-template
$ sbx --cloud create --name cloud-copy --template cloud-template
```

默认情况下，保存模板会捕获磁盘状态，从它创建的沙箱会从该文件系统冷启动。要改为从运行中沙箱的状态恢复，请在 `template save` 中添加 `--capture-mode all`。这会捕获内存、磁盘和 microVM 检查点，加载时间更长。

模板提供其 CPU 和内存配置。不要将 `--template` 与代理名称、`--cpus` 或 `--memory` 组合使用。要直接启动 OCI 镜像，请使用 `--image-ref` 和显式的 CPU 和内存值。

### 导入本地模板

云模板有单独的存储。要在云中使用本地模板，请使用在您账户中唯一的名称上传其 tar 文件：

```console
$ sbx --cloud template load my-template.tar cloud-template \
  --cpus 2 --memory-mib 4096
```

两个资源标志都是必需的，必须匹配[云大小](#choose-resources-and-platform)。与 `template save` 一样，`template load` 默认使用磁盘捕获，接受 `--capture-mode all` 以捕获内存和检查点状态。上传或保存大型模板可能需要几分钟。

### 使用 kits 自定义

云沙箱还支持沙箱 kits 和 `--kit` 混入。有关自定义，请参阅 [Kits](/ai/sandboxes/customize/)，有关依赖主机的功能，请参阅[本地和云的差异](/ai/sandboxes/cloud/local-vs-cloud)。在调整本地 kit 之前配置[云凭据](/ai/sandboxes/cloud/credentials)。

使用 `--kit-arg` 或 `--kit-args-file` 与 `sbx --cloud create` 一起向使用 `--kit` 提供的 kits 传递参数。例如，配置声明 `version` 参数的混入：

```console
$ sbx --cloud create --name cloud-tools claude \
    --kit docker.io/<NAMESPACE>/company-cli:1.0.0 \
    --kit-arg company-cli.version=1.2
```

将 kit 引用和参数替换为您 kit 文档中的内容。`company-cli` 前缀按其仓库名称定位 kit。

要从文件加载参数，传递 `--kit-args-file <FILE>`，每行一个 `name=value` 条目，如 `company-cli.version=1.2`。使用 `--kit-arg` 传递的值会覆盖文件中的值。

要在文件中声明可重用的云配置，请参阅[在云中使用环境文件](/ai/sandboxes/cloud/environment-files)。

## 加载 MCP 服务器

在将 MCP 服务器加载到云沙箱之前，先[在 Docker 代理平台中连接 MCP 服务器](/agentic-platform/mcp)。使用与 `sbx` 相同的 Docker 账户。

使用控制台中的名称将连接的服务器加载到运行中的云沙箱：

```console
$ sbx --cloud mcp load <server-name> --sandbox cloud-project
```

服务器名称由与您的 Docker 代理平台账户关联的 MCP 网关解析。云沙箱不使用通过 `sbx mcp add` 在本地 MCP 存储中注册的服务器。

列出现有云沙箱网关报告的服务器，或检查一个沙箱的网关：

```console
$ sbx --cloud mcp ls
$ sbx --cloud mcp ls cloud-project
```

账户列表显示网关报告的服务器及使用它们的沙箱。它省略未使用的服务器配置和网关跳过的服务器。沙箱视图包括跳过的服务器。

## 诊断云访问

检查 CLI、Docker 登录、云 API 连接和账户访问：

```console
$ sbx --cloud diagnose
```

这些检查不需要本地沙箱守护进程。有关本地诊断，请参阅[故障排除](/ai/sandboxes/troubleshooting)。

## 已知限制

### Docker exec 和健康检查

在云沙箱内运行 Docker 时，`docker exec` 可能会访问沙箱 VM 文件系统而不是目标容器的文件系统。这也影响 `docker compose exec` 和 Docker 健康检查，它们使用相同的执行路径。

命令可能因为找不到应用程序文件、二进制文件或挂载的数据而失败。它们也可能在读取或写入错误文件的情况下成功。成功的退出状态不能确认命令使用了目标容器的文件系统。

健康检查可能报告不正确的结果。依赖 `condition: service_healthy` 的 Compose 服务可能保持阻塞，即使它们需要的服务正在运行。

容器的主进程（由 `docker run` 启动）使用正确的文件系统。在您的工作流程支持的情况下，将设置或就绪检查作为容器的主命令运行。这避免了该命令受影响的 exec 路径，但不会恢复 exec 行为或持续的健康监控。
