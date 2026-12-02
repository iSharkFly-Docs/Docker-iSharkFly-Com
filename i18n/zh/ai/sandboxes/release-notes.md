---
title: Docker 沙盒发布说明
description: Docker 沙盒的新功能、错误修复和变更
outline:
  - 2
  - 2
---

# Docker 沙盒发布说明

本页列出 Docker 沙盒最近稳定版本的变更。有关完整的发布历史，包括预发布版本和下载，请参阅 [GitHub 上的 Docker 沙盒发布](https://github.com/docker/sbx-releases/releases)。

<!-- BEGIN GENERATED RELEASES -->

## 0.55.0

*2026-11-30*

[GitHub 发布](https://github.com/docker/sbx-releases/releases/tag/v0.55.0)

### 亮点

Docker 沙盒 v0.55.0 允许您预览和清理未使用的本地镜像，从主机获取提交到克隆模式沙盒，以及流式传输守护进程日志。此版本还加强了凭证和工作空间保护，改进了 arm64 Linux 上的 GPU 和访客页面大小支持，并支持映射 SMB 驱动器上的其他 Windows 工作空间。云网络策略通过 Docker 治理进行管理。

### 破坏性变更和升级操作

#### 保存之前通过环境变量设置的设置

0.55 版本停止读取下面列出的环境变量。在升级之前，使用 `sbx settings set <key> <value>` 保存您依赖的每个覆盖。

| 旧环境变量 | `sbx settings` 键 |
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

更改 SSH 设置后运行 `sbx daemon restart`。

例如，如果您使用环境变量要求签名的工具包，请在升级前运行 `sbx settings set kit.requireSignature true`。如果没有保存的设置或管理员策略，签名是可选的，本地工具包是允许的。

沙盒代理和代理排除的环境变量仍然有效。模型提供商也可以继续通过 `apiKeyEnv` 读取 API 密钥。

#### 自定义密钥标头和最小长度

本地自定义密钥仅替换到显式绑定的请求标头或 `secret.custom.defaultHeaders` 中的标头。没有标头绑定的现有密钥遵循该设置，其默认值包括常见的身份验证标头，如 `Authorization` 和 `X-Api-Key`。

如果服务使用其他标头，请将现有密钥绑定到它：

```console
$ sbx secret set-custom --placeholder <PLACEHOLDER> --header X-Custom-Key
```

使用 `sbx secret ls` 查找占位符。对于沙盒范围的密钥，包括 `--sandbox <SANDBOX_NAME>`。此命令保留密钥的值、主机和来源。或者，将标头添加到 `secret.custom.defaultHeaders` 以用于所有遵循默认值的本地密钥。

自定义密钥必须包含至少八个字符，包括来自动态源的值。现有的较短密钥将停止替换，必须用较长的值替换。内置提供商密钥免除。在使用没有显式标头绑定的密钥之前，重启任何 API 0.53.0 之前的守护进程。

#### 主机凭证的 HTTPS

本地沙盒使用的外部端点必须使用 HTTPS 才能接收主机管理的 API 密钥、OAuth 令牌、注册表凭证或自定义密钥。普通 HTTP 请求仍然遵循网络策略，但不会接收主机凭证替换。通过 HTTP 进行的托管 OAuth 令牌交换会被拒绝并返回 HTTP 403。将受影响的端点 URL 更新为 HTTPS。对守护进程管理的内部服务和本地模型服务器的身份验证保持不变。

#### 敏感主机目录

本地沙盒拒绝与沙盒配置、状态、工具包存储或文件系统凭证目录重叠的新工作空间和主机挂载路径，包括只读访问。宽泛的工作空间（如您的主目录）可能会触发此限制。

选择更窄的项目目录。如果您打算授予对敏感主机数据的访问权限，请在创建或重新创建沙盒之前将 `mounts.allowSensitiveState` 设置为 `true`。组织文件系统策略仍然适用。关闭该设置不会撤销已经允许的访问权限。

#### 移除运行中的沙盒

`sbx rm` 和 `sbx env rm` 拒绝移除运行中的本地沙盒，即使没有会话附加。首先使用 `sbx stop` 停止它，或使用 `--force` 在运行时移除它。`--force` 也会跳过确认。

#### 重叠的已发布端口

沙盒拒绝与同一主机端口、传输和地址族上的现有绑定重叠的端口映射。例如，通配符 `0.0.0.0:7070` 绑定与端口 7070 上的默认回环绑定冲突。

在 macOS 上，以前保存的重叠 TCP 映射可能会阻止沙盒启动。交互式 `sbx run` 提供另一个主机端口；非交互式启动返回标识冲突的错误。

#### 环境采用和旧版沙盒

`sbx env exec` 要求本地沙盒在运行命令或转发环境变量之前属于该环境。如果只有名称匹配，请使用交互式 `sbx env run` 采用现有沙盒。

在 v0.42 之前创建的沙盒再次共享 Claude、Codex、Cursor、Droid 和 OpenCode 的主机 OAuth 登录。如果您在 v0.51 或更高版本上登录了这些沙盒之一，请再次登录以恢复使用共享登录。

### 新功能

#### 本地镜像清理

运行 `sbx template prune --dry-run` 预览可以移除的未使用镜像。默认选择包括未使用的无标签和仅摘要镜像。使用年龄过滤器缩小选择范围。添加 `--all` 包括未使用的标记镜像和保存的模板，因此在确认之前预览该选择。正在使用的镜像受到保护。在独立 Docker Next 上，清理停止的沙盒也会移除它们未使用的镜像。`sbx df` 现在显示本地工具包注册表缓存使用情况，并估计清理可以回收多少空间。

#### 在克隆模式沙盒中获取主机提交

要使用主机检出作为沙盒的 Git 源，请在主机上运行 `sbx settings set clone.originFromSource true` 并启动沙盒。在主机上提交更改后，在沙盒内运行 `git fetch origin`，然后在准备好时合并或变基。主机挂载是只读的。默认情况下，沙盒继承主机仓库的源 URL。

#### 更安静的脚本

使用 `sbx exec --no-progress` 进行本地命令或 `sbx run --no-progress` 抑制沙盒启动消息。命令输出和错误仍然可用。恢复命名沙盒时，云运行也遵循 `--no-progress`。

#### 访客内存页面大小

`sbx create` 和 `sbx run` 接受 `--page-size 4k`、`16k` 或 `64k`，取决于平台支持。具有 64 KB 页面的 Linux arm64 主机（包括 NVIDIA DGX Spark）默认启动匹配的访客。当构建工具需要 4 KB 页面时，使用 `--page-size 4k`。

页面大小在重启后持续存在。重新连接时传递该标志不会更改现有沙盒。macOS 在 arm64 上支持 4 KB 和 16 KB 访客；Windows 和 x86_64 仅支持 4 KB。

如果主机无法启动请求的访客内核，`sbx create` 现在会解释原因。在支持的 Linux GPU 主机上，沙盒包含 `docker run --gpus all` 所需的 NVIDIA 钩子。GPU 启动错误会识别诸如缺少 VFIO 内核模块或 GPU 已在使用中等问题。

#### 守护进程日志

使用 `sbx daemon logs` 显示最后 100 行日志，使用 `--tail <N>` 更改计数，或使用 `--follow` 在重现问题时流式传输日志。

#### Windows 工作空间

其他工作空间支持映射的 SMB 驱动器，同时保留挂载目标、只读访问和文件系统策略。重启沙盒时保持保存的驱动器映射可用。

#### Docker 治理中的云网络策略

云网络策略使用 Docker 治理。账户级别 `sbx --cloud policy` 命令编辑您的 Docker 治理策略，该策略也适用于本地沙盒。在创建时使用 `--allow-network` 和 `--deny-network` 设置沙盒特定规则。CLI 自动迁移旧策略并报告需要解决的冲突。

### 错误修复和改进

#### 安全和凭证

- 修复了 CVE-2026-136998，其中修改的第三方工具包可以重用以前批准的服务绑定，将存储的提供商凭证发送到攻击者控制的主机。利用此漏洞需要用户以前批准过该服务并随后启动修改的工具包。凭证注入现在强制执行 API 密钥和 OAuth 令牌的批准目的地。没有批准目的地的绑定被视为缺失。
- 代理在凭证替换后掩盖响应标头和正文中回显的自定义密钥。过滤是尽力而为的，不涵盖 WebSocket 消息或服务可能应用的所有转换。掩盖可能会更改响应格式；部分响应和不支持的内容编码返回 HTTP 502。
- 沙盒网络在安装其出口策略之前保持阻塞状态，包括守护进程重启后。
- 内部沙盒命令和 SSH 中继诊断具有有界输出捕获，以防止过度的守护进程内存使用。
- 对相同主机、环境变量和范围重复 `sbx secret set-custom` 会保留占位符。批量密钥导入和设置默认保留现有动态密钥。在 Windows 上，冲突的凭据管理器条目会产生错误并保留现有密钥。
- 密钥命令在更改全局凭证之前拒绝显式空的沙盒选择器。失败的凭证存储写入会报告错误。MCP 标头验证错误和云恢复命令不再打印凭证值。
- OpenAI OAuth 登录在启动浏览器之前打开回调侦听器，并在凭证保存和同步后报告成功。登录后取消或切换到 API 密钥不再跳过守护进程凭证和策略更新。Codex 登录和刷新再次通过凭证代理工作。

#### 端口和网络

- `sbx port ls` 将停止的沙盒保留的映射显示为非活动。重新发布保留的映射成功而不是报告冲突，双栈绑定以一致的顺序出现。
- 在停止的沙盒上发布端口不再间歇性失败或留下无法访问的绑定。如果发布端口的沙盒没有分离，`sbx port publish` 启动的非分离沙盒会在命令退出后不久停止，除非另一个会话保持其运行。保存的映射在后续启动时仍然可用。
- 通过 `sbx ssh proxy` 的 TCP 转发在沙盒内的服务器关闭连接时结束。
- 修复了对于没有 `/usr/local/share/ca-certificates` 的镜像通过沙盒代理的 HTTPS 证书验证。
- 自动启动的守护进程应用存储的 `tls.allowNegativeSerial` 和 `tls.postQuantumKeyExchange` 设置。
- 使用注入凭证的请求保留客户端的 HTTP 版本。这修复了 HTTP/1.1 端点的失败，并允许 gRPC 和其他仅 HTTP/2 的客户端使用拦截的主机。
- `sbx create --deny-network` 和 `sbx run --deny-network` 在启动流量到达被阻止的主机之前应用拒绝规则。治理拒绝包括服务器的原因，策略命令在全新安装时指向 `sbx policy init`。

#### 云沙盒和工具包

- 超出范围的云创建错误显示支持的 TTL 范围。结构化的云沙盒列表标识 TTL 已暂停的沙盒。
- 云启动可以直接使用 v3 工具包。捆绑的 v3 工具包在升级后的第一次云启动时烘焙新模板。上传模板上的工具包跳过该步骤。
- 计划更新拒绝会丢弃保存的进程用户的更改。能力配置读取 `kit.env` 的工具包可以直接使用 `sbx --cloud run` 启动，但无法计划。
- 云 MCP 列表区分具有相同非限定名称的沙盒。从 UTF-8 主机区域设置启动的云会话使用 `C.UTF-8`。
- 工具包混入可以在 `agent-context@2` 上使用 `delivery: inline` 将指导直接放入本地代理配置文件。云继续在每工具包文件中提供混入指导。
- 源工具包构建和缓存重用在同一主机上运行多个应用程序时使用选定的守护进程。失败的工具包交换保留不相关的容器。使用无效标签保存模板会使沙盒保持运行。

#### CLI、身份验证和诊断

- 当多个沙盒匹配代理和工作目录时，交互式 `sbx run` 询问使用哪个。使用 `--name <SANDBOX_NAME>` 选择一个而不提示。
- 拦截代理从 Docker 登录端点的响应不再使您注销。真正的 Docker 登录拒绝会提示您再次登录。
- 策略配置文件列表和沙盒配置文件选择排除个人策略配置文件并显示企业治理配置文件。
- 仅当存储的 OAuth 客户端密钥更改时，MCP 注册检查不再失败。
- CLI 错误显示服务的解释，没有多余的客户端前缀或协议状态代码。由防火墙或 TLS 检查代理引起的连接错误标识受影响的主机并建议诊断步骤。
- `sbx version` 包括 CI 构建二进制文件的构建 ID。发布客户端检测到来自不同构建的守护进程（即使其版本匹配）并需要重启。
- 如果守护进程的沙盒后端启动失败，守护进程会以错误退出。`sbx diagnose` 报告活动的全局网络策略预设。
- 终端在从睡眠唤醒后调整大小以匹配主机。建议的命令保留包含制表符的路径和包含撇号的 PowerShell 路径。
- 启动状态区分仍在启动其后端的守护进程和已停止的守护进程。在 macOS 上，从 Finder 或 Launchpad 打开 Docker 沙盒会打开带有 CLI 帮助和交互式 shell 的终端。已退役的 `sbx gui` 命令已被移除。
- 待处理的策略批准在 JSON 和 YAML 中可用。策略设置消息、工具包构建器诊断和来自守护进程重启和密钥导入的警告不再与命令结果混合。
- `sbx skills update --help` 警告更新技能会替换本地编辑。工具包启动和安装消息标识在沙盒内查找日志的位置。

## 0.54.1

*2026-11-24*

[GitHub 发布](https://github.com/docker/sbx-releases/releases/tag/v0.54.1)

### 新功能

- 在 macOS 上，升级前保存的密钥可以在不手动删除其钥匙串条目的情况下移除。

## 0.54.0

*2026-11-16*

[GitHub 发布](https://github.com/docker/sbx-releases/releases/tag/v0.54.0)

### 0.54.0

#### 亮点

Docker 沙盒 v0.54.0 添加了专用端口管理命令和用于阻止后量子密钥交换的网络的 TLS 兼容性设置。它还加强了生成的 SSH 配置和克隆模式 Git 访问，改进了云沙盒创建，并使 CLI 错误和输出更加一致。

#### 破坏性变更和升级操作

##### 刷新生成的 SSH 配置

生成的 SSH 配置防止精心设计的主机或用户名使用较旧的 OpenSSH 客户端执行 shell 命令。升级后，重新运行 `sbx setup ssh` 进行本地连接，`sbx --cloud setup ssh` 进行云连接以更新现有配置。

##### 以 root 身份运行时的存储路径

在 Unix 上，以 root 身份运行 `sbx` 使用 root 注册的主目录和默认存储、凭证和守护进程端点位置。继承的覆盖，包括 `HOME`、`XDG_CONFIG_HOME`、`XDG_STATE_HOME`、`XDG_CACHE_HOME`、`SANDBOXES_STORAGE_ROOT` 和 `DOCKER_SANDBOXES_API`，将被忽略。普通用户保留其现有路径和环境覆盖。

在升级之前，停止任何使用自定义存储的旧版 root 守护进程。自定义存储数据保持不变。

##### 克隆模式 Git 远程传输

从克隆模式沙盒的 `sandbox-<name>` Git 远程获取现在使用守护进程套接字（限于您的主机用户），而不是未经身份验证的 localhost TCP 端口。启动沙盒会刷新其远程配置。获取需要沙盒正在运行。

对于忽略远程 `uploadpack` 设置的 Git 客户端，使用 `sbx settings set clone.legacyTcpRemote true` 启用 TCP 兼容性。这在沙盒下次启动时生效，并将仓库及其历史暴露给主机上的其他本地账户。保持设置禁用以使用守护进程套接字。使用默认传输的克隆模式沙盒拒绝发布沙盒 TCP 端口 9418。

#### 新功能

##### 端口管理

使用专用子命令管理本地和云沙盒上的端口：

- `sbx port ls <SANDBOX>` 列出已发布的端口。
- `sbx port publish <SANDBOX> <HOST_PORT>:<SANDBOX_PORT>` 发布端口。省略主机端口以自动分配一个。
- `sbx port unpublish <SANDBOX> <SANDBOX_PORT>` 移除该沙盒端口的所有主机映射。指定 `<HOST_PORT>:<SANDBOX_PORT>` 移除单个映射。

旧的 `sbx ports` 命令仍然有效但已弃用。

##### 网络和策略

- 如果防火墙或 TLS 检查代理因无法处理后量子密钥交换而丢弃或停止沙盒 HTTPS 连接，请将 `tls.postQuantumKeyExchange` 设置为 `false`。运行 `sbx settings set tls.postQuantumKeyExchange false`，然后 `sbx daemon restart`。该设置默认为 `true`；恢复它并重启守护进程以重新启用后量子密钥交换。
- `sbx policy check network` 命名允许目标的规则。策略检查解释何时需要进一步评估以及如何检查特定 HTTP 请求。
- `sbx policy --help` 解释当允许和拒绝的主机共享 IP 地址时主机名阻止的限制。
- SSH 反向端口转发在其输入套接字半关闭后不再消耗 CPU 核心。

##### 沙盒生命周期、工具包和代理

- `sbx run` 在早期启动失败后不再因"网络已存在"而失败。
- 当保存的挂载源解析到不同的目录时，启动拒绝挂载。使用 `sbx umount` 移除它，然后再次挂载预期的目录。
- 工具包安装失败保留命令诊断并报告安装期间观察到的网络拒绝。
- 镜像清理保留由保存的工具包锁定或容器引用的组装镜像。
- 工具包验证检查继承的配置并报告继承的警告。
- 现有工具包权限可能在升级后需要再次确认，因为权限检查使用更强的服务摘要。
- 重新附加到 Kiro 或 Cursor 沙盒使用其已发布工具包使用的命令重新启动代理。

##### 身份验证和 MCP

- 当 `sbx login` 在浏览器登录后无法到达 Docker 登录服务时，它会报告失败并提供诊断步骤。设置错误在管理员设置不可用时建议登录。
- OAuth 密钥登录遵循 `--no-input` 而不是打开浏览器授权。
- 拒绝密钥替换或环境移除会取消命令并返回非零退出状态。
- `sbx inspect` 显示本地沙盒的静态或动态 MCP 模式和连接的服务器。这些描述沙盒网关；使用 `sbx mcp ls` 列出主机注册。
- 将 MCP 服务器加载到云沙盒会打印成功确认。

##### 云沙盒

- 创建沙盒在将已发布的工具包与本地构建的混入组合时遵循请求的架构。
- 当未提供 `--allow-network` 或 `--deny-network` 时，工具包的网络允许列表不再替换账户的网络策略。
- 云创建在配置之前拒绝超出 15 秒到 24 小时范围的 TTL 值、显式空的超时操作和显式空的沙盒名称。
- 拒绝沙盒移动会取消它并返回非零退出状态。显式空的目的地名称在工作开始之前被拒绝。
- HTTP 代理后面的云 API 连接失败报告 API 不可达并建议 `sbx --cloud diagnose`，而不是返回通用 500 错误。
- 文件复制区分失败的路径检查和缺失的源路径。
- 云 exec 拒绝 `--detach-keys`，与本地 exec 匹配。对于 `sbx exec` 和 `sbx env exec` 都省略此标志。
- 计划运行接受 `--workdir` 和 `-w`。计划持续时间接受不区分大小写的单位。
- 帮助澄清云模板选择、继承的大小、不兼容的启动选项和支持的云 SSH 设置工作流程。

##### CLI 和诊断

- `sbx diagnose --format json` 和 `--format yaml` 包括每个检查的稳定 `id`。在脚本中按 `id` 匹配检查；`name` 是可以更改的显示文本。
- 诊断包使用唯一的输出文件，以便现有的工作空间链接不会导致其他主机文件被覆盖。
- MCP 进度、警告、客户端密钥指南和密钥列表诊断输出到 stderr，保留 stdout 用于命令结果。
- 沙盒和工具包检查报告输出写入失败，而不是静默成功。
- 仅云命令报告所需模式而不启动本地守护进程。
- 已安装的技能可以使用 `sbx skills delete` 别名移除。
- 参数验证、shell 补全和密钥移除帮助更一致地反映支持的选项。工具包签名拒绝冲突的凭证源，工具包推送拒绝签名选项，除非启用签名。
- 当挂载的源路径现在解析到不同目录时，具有保存挂载的沙盒不再重启；使用 `sbx umount` 移除挂载并再次挂载目录。(CVE-2026-126139)

## 0.53.0

*2026-11-11*

[GitHub 发布](https://github.com/docker/sbx-releases/releases/tag/v0.53.0)

### 亮点

Docker 沙盒 v0.53.0 添加了本地磁盘使用报告、Chrome 中的 Claude 访问以及工具包的自动回环端口发布。它还改进了主机网络更改后的恢复、沙盒启动、凭证处理和脚本的命令输出。

> [!NOTE]
> v0.52.0 被跳过。这些发布说明涵盖自 v0.51.0 以来的变更。

### 破坏性变更

#### Gemini 代理退役

内置的 `gemini` 代理名称已退役。现有的 Gemini 沙盒保持运行，但无法使用 `sbx move` 移动。

#### 代理参数

当您传递提示或子命令时，`sbx run <agent> -- <args>` 保留镜像的入口点参数，匹配云行为。如果入口点已包含子命令，请从参数中省略该子命令以避免运行两次。例如，使用 `sbx run kiro -- "explain this project"` 而不重复 `chat`。要运行不同的子命令，请在运行中的沙盒中直接使用 `sbx exec` 调用代理。

#### 凭证提供商和设置

- 内置密钥引用提供商从临时目录运行主机工具，并忽略空或相对 `PATH` 条目。将提供商工具放在绝对 `PATH` 目录中，使用绝对配置路径，并全局配置 asdf 或 mise 版本，而不是依赖仅项目选择。
- `DOCKER_SANDBOXES_USE_DHI` 不再被读取。使用 `sbx settings set platform.images.useDHI true` 选择 Docker 加固镜像模板。
- 即使没有运行的守护进程，`sbx logout` 也需要确认。在脚本中使用 `--yes` 或 `-y`。`sbx --cloud logout` 警告注销会影响整个账户，然后执行相同的注销。
- 不支持的 `--detach` 和 `--privileged` 标志已从 `sbx exec` 和 `sbx env exec` 中移除。本地 exec 命令也拒绝 `--detach-keys` 而不是忽略它。

#### HTTP 策略匹配

HTTP 策略匹配将 URL 路径和查询参数名称和值中的 ASCII 字母视为不区分大小写。检查依赖大小写来区分允许和拒绝请求的规则。

### 新功能

#### 安全和凭证

- 沙盒重启根据原始静态挂载源检查文件系统策略，并拒绝不一致的保存挂载元数据。如果挂载源解析到其他地方，请恢复原始主机路径或重新创建沙盒。对于不匹配的保存元数据，重新创建沙盒。在移除之前保存可访问的沙盒文件。
- 表示为参数列表的工具包安装钩子按字面传递每个参数，没有 shell 解释。
- Claude Code 远程控制将环境和会话凭证保留在主机上，并省略远程提供的环境变量和 MCP 配置。访问需要 `claude.remoteControl` 设置。
- 诊断包编辑账户名称、主目录安装路径和归档文件名中的用户名。净化的错误还编辑包含空格或 Unicode 的路径，人类可读的检查输出移除终端控制字符。
- `sbx rm`、`sbx prune` 和 `sbx env rm` 避免删除在确认移除后接管名称的不同沙盒。

#### 工具包、代理和技能

- 启用 `claude.chrome` 让沙盒化的 Claude Code 使用 Chrome 中的 Claude 与您存储的 Claude 订阅 OAuth 登录。安装主机浏览器扩展，使用相同账户登录，并使用 `--chrome` 启动 Claude Code。仅 API 密钥身份验证是不够的。关闭该设置会阻止进一步的连接；结束现有浏览器会话以撤销活动访问。
- 使用 `approval: none` 授予 `ports.publish` 的工具包可以请求自动分配的回环主机端口而不提示。这些绑定在沙盒停止时消失。固定的主机端口仍需要批准。
- 未使用的源工具包构建镜像在七天后有资格清理。由现有沙盒、保存的模板或正在进行的操作引用的镜像被保留。收集的构建可能需要在以后使用时恢复或重建。
- 从 Docker Console 启动的工具包接收配置的代理管理的 API 密钥变量，包括 Hermes 等代理使用的 Anthropic 和 OpenAI 变量。
- Codex 使用通过 `--model` 选择的本地模型，而不是回退到 OpenAI。包装在 `tini` 中的代理启动器正确处理位置提示和子命令。
- 使用 `--clone` 时，工具包安装钩子可以访问工作空间中的克隆项目。V3 工具包接收请求的特权容器访问，因此工具包构建器可以在沙盒内启动 Docker。
- 工具包检查和验证警告不支持的静态文件路径。安装进度识别没有描述的命令，`sbx kit add` 解释何时记录的挂载被拒绝或其主机路径缺失。
- 技能导入预览按源目录分组技能，仅使用 `--verbose` 显示缺失的代理目录，并避免不正确的覆盖警告。

#### 沙盒生命周期和工作空间

- 当另一个具有相同名称的目录已接管默认沙盒名称时，`sbx run` 重新附加到当前目录的沙盒。创建拒绝仅在大小写上与现有本地名称不同的名称。
- 环境文件使用最后匹配的端口、MCP 服务器名称或其他工作空间目标，包括跨合并文件。替换会替换整个条目，因此请重复您要保留的每个字段。无效的主机 IP 绑定在计划之前被拒绝。
- 当工作空间根不是 Git 仓库时，沙盒继承主机的全局 Git 身份。SSH 会话使用沙盒用户的登录 shell。
- 当 stdin 是 `/dev/null` 或关闭的管道时，`sbx run` 保留代理输出。当使用缓存的镜像时，镜像拉取重试继续到代理会话。
- 沙盒创建和恢复在保留原始镜像和 DHI 设置的同时重试临时注册表失败。macOS 上的并发命令在读取缓存元数据时不太可能导致启动失败。
- 当 Docker 手动安装在沙盒内但无法启动时，沙盒可以重启，除非其配置需要沙盒内的 Docker。
- 在引擎检查期间取消创建、运行或工具包添加会立即停止。Shell 环境恢复停止挂起的子进程，退出 TUI 在保留已打开的终端的同时取消待处理的 shell 启动。
- `sbx cp` 支持将目录复制到以 `/` 结尾的新路径，并在上传之前报告缺失的目的地目录。
- 剪贴板图像粘贴忽略大于 64 MiB 的图像，向代理返回空剪贴板。

#### 网络和策略

- 停滞的出站连接默认在约 30 秒后关闭，允许客户端在主机网络更改（如连接 VPN）后重新连接。使用 `egress.stalledConnectionTimeoutSeconds` 调整超时，或将其设置为 `0` 禁用它。重启守护进程以将更改的值应用于现有沙盒。
- 修复了通过拒绝提供 ML-DSA 证书签名握手的 TLS 检查代理（包括一些 Zscaler、Palo Alto 和 F5 配置）登录和其他请求期间的 `EOF` 错误。
- 已发布的回环端口与 WSL2 镜像网络一起工作，恢复对克隆模式 Git 远程的访问。
- 取消发布自动分配的端口在沙盒重启后保持未发布状态。(CVE-2026-126330)
- 已发布的端口端点在列表和检查输出（包括 JSON 和 YAML）中用方括号括住 IPv6 主机地址。
- 工具包拉取与 Artifactory 和自托管 GitLab 等注册表一起工作，这些注册表的令牌服务使用具有私有 IP 地址的单独主机。当配置 GitHub 密钥时，GitHub 发布资产 HEAD 请求不再因 401 失败。
- DNS 答案包括别名主机名的 CNAME 记录，支持 Kerberos 等工具。HTTPS 代理连接保留目的地名称中的尾随点。
- 禁用 UDP 出口后，每个沙盒网络的前 20 个不同的被拒绝外部目的地会获得单独的日志条目。更多目的地共享一个 `<further blocked attempts>` 条目并保持阻塞。被拒绝的主机 UDP 流量标记为 `host.docker.internal`。
- 空策略规则列表在结构化输出中返回空列表。拒绝 `sbx policy reset` 返回错误，策略初始化拒绝显式空的沙盒范围。

#### 身份验证、MCP 和模型

- Docker 登录在速率限制访问拒绝响应后重试设备代码轮询。在 Linux 上，在钥匙链可用之前启动的守护进程建议 `sbx daemon restart` 而不是反复请求登录。
- 无法访问的 OAuth 回调在 60 秒后超时。取消浏览器、剪贴板、MCP 元数据或镜像拉取请求也会取消关联的辅助工作和凭证读取。
- 环境文件可以为多个沙盒注册主机 MCP 命令，具有独立的批准和撤销。损坏的范围注册不再阻塞不相关的 MCP 网关。
- 当名称共享时，使用 `--sandbox` 与 `sbx mcp inspect` 或 `sbx mcp rm --registration-only` 选择沙盒拥有的注册。恢复保留其他沙盒的注册和保存的凭证。
- MCP、模型提供商和凭证错误包括不支持的标头、注册冲突、缺失的提供商、移除失败和模型服务器启动超时的纠正命令。
- 当确认输入结束时，密钥导入取消。冲突的密钥源标志、模糊的安静密钥列表和没有 `--command` 提供的 MCP 命令参数会被拒绝而不是静默接受。

#### 云沙盒

- 使用 `sbx --cloud schedule` 创建和管理定期云沙盒任务。使用手动运行测试任务，检查运行历史，并暂停或恢复定期运行。
- 沙盒移动在捕获或传输源之前拒绝占用的显式目的地名称。`--name` 设置确切的目的地名称。云到本地移动从源沙盒名称派生默认目的地名称，即使按 ID 选择。
- 使用 `--to cloud` 移动已在云中的沙盒会以解释性消息干净退出。恢复一致地识别运行的生命周期状态，容器创建失败的沙盒可以被删除而不是保持卡住。
- 云登录失败产生警告并在适当时建议再次登录。即使缓存的证书可用，无效的 SSH 证书生命周期也会被拒绝。
- 失败的卷和模板移除在 JSON 和 YAML 中包含失败记录。端口发布在结构化输出中包含报告的协议。
- 云密钥和策略命令拒绝不支持的仅本地标志和过滤器，而不是静默忽略它们。特别是，云密钥写入拒绝 `--ref` 和 `--command` 而不是存储字面值。

#### CLI、模板和诊断

- `sbx df` 报告本地镜像、容器和托管卷磁盘使用情况以及估计可回收空间。使用 `--verbose` 获取单个资源。估计不是仅 `sbx prune` 移除的量。
- `sbx template ls --all --digests --no-trunc` 显示无标签和仅摘要的本地镜像。按仓库摘要或镜像 ID 移除它们。JSON 和 YAML 列表保留完整的镜像 ID。
- `sbx inspect` 在帮助和 shell 补全中列出。本地 JSON 和 YAML 检查包括沙盒 ID 和创建时间。
- 更新通知、确认预览和诊断指南输出到 stderr 以保留重定向的结果。工具包拉取、签名和添加命令以及本地模板保存和加载命令将成功结果写入 stdout。
- Shell 补全涵盖更多支持的值，包括拉取策略、超时操作、捕获模式、共享技能模式和移动目的地。模板保存补全建议源沙盒，模板标志省略匿名镜像 ID。
- 策略检查和 MCP 授权接受 `-v` 作为 `--verbose`。MCP 列表接受 `list` 作为 `ls` 的别名，SSH 设置移除接受 `rm` 作为 `remove` 的别名。
- 命令在执行工作之前拒绝更多无效参数和不支持的选项。当裸主机环境变量未设置时，本地 exec 保留沙盒环境值。需要确认的命令解释 `--no-input` 如何阻止它们继续。
- `sbx diagnose --upload` 即使守护进程 API 无响应也会捕获守护进程 goroutine 堆栈，并保留更多崩溃信息和轮换的日志。在 macOS 和 Linux 上，向 `sandboxd` 发送 `SIGUSR1` 以保存 goroutine 堆栈而不停止它。
- Linux 包推荐 GNOME Keyring 而不是要求它。沙盒创建解释缺失或无法访问的 `/dev/kvm`。Windows 处理重定向的 AppData 路径，并在每用户 MSI 升级和卸载期间停止守护进程而不打开不可见的控制台。

<!-- END GENERATED RELEASES -->

## 早期版本

有关旧版本，请参阅 [GitHub 上的 Docker 沙盒发布](https://github.com/docker/sbx-releases/releases)。
