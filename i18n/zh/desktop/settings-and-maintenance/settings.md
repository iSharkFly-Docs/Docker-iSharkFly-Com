---
title: 更改 Docker Desktop 设置
description: 了解和更改 Docker Desktop 的设置
---

# 更改 Docker Desktop 设置

通过 Docker Desktop 的设置自定义 Docker Desktop 行为并优化性能和资源使用。

要打开**设置**,可以:

- 选择 Docker 菜单 ![whale menu](/assets/desktop/images/whale-x.svg),然后选择**设置**
- 从 Docker Desktop 仪表板选择**设置**图标。

您还可以在以下位置找到 `settings-store.json` 文件:
 - Mac: `~/Library/Group\ Containers/group.com.docker/settings-store.json`
 - Windows: `C:\Users\[USERNAME]\AppData\Roaming\Docker\settings-store.json`
 - Linux: `~/.docker/desktop/settings-store.json`

有关在组织级别强制执行设置的信息,请参阅[设置管理](/desktop/enterprise/hardened-desktop/settings-management/settings-reference)。

## 常规

配置 Docker Desktop 的启动行为、UI 外观、终端首选项和功能默认值。

| 设置                                                           | 描述                                                                | 默认值            | 平台     | 备注                                 |
| ----------------------------------------------------------------- | -------------------------------------------------------------------------- | ------------------ | ------------ | ------------------------------------- |
| **登录计算机时启动 Docker Desktop**        | 登录计算机时自动启动 Docker Desktop。        | 禁用           | 全部          | 建议经常使用的用户启用。        |
| **Docker Desktop 启动时打开 Docker 仪表板**              | 启动 Docker Desktop 时自动打开仪表板。              | 禁用           | 全部          |                                       |
| **仪表板主题**                               | 为 Docker Desktop 应用**浅色**或**深色**主题。 | **使用系统设置**。 | 全部 |                                   |
| **配置 Shell 自动完成**                                  | 编辑您的 Shell 配置以在终端中按 `<Tab>` 时启用命令、标志和 Docker 对象的单词完成。有关更多信息,请参阅[自动完成](/engine/cli/completion)。 | 禁用 | 全部 | |
| **选择容器终端** | 设置选择容器终端时打开哪个终端。使用集成终端从仪表板在运行的容器中运行命令。有关更多信息,请参阅[浏览容器](/desktop/use-desktop/container)。 | 集成式 | 全部 | |
| **启用集成终端**。                                       | 与主机交互并直接从 Docker Desktop 执行命令。  | 禁用 | 全部 | |
| **默认启用 Docker Debug**                                | 打开集成终端时默认使用 Docker Debug。有关更多信息,请参阅[浏览容器](/desktop/use-desktop/container#integrated-terminal)。   | 禁用 | 全部 | |
| **在 Time Machine 备份中包含 VM**                            | 备份 Docker Desktop 虚拟机。 | 禁用 | Mac | |
| **使用 containerd 拉取和存储镜像**     | 使用 containerd 镜像存储而不是经典镜像存储。有关更多信息,请参阅 [containerd 镜像存储](/desktop/features/containerd)。| 启用  | 全部   |           |
| **在 tcp://localhost:2375 上公开守护进程而不使用 TLS** | 允许旧版客户端连接到 Docker 守护进程。请谨慎使用,因为在没有 TLS 的情况下公开守护进程可能导致远程代码执行攻击。 | 禁用                  | Windows(仅限 Hyper-V 后端) | |
| **使用基于 WSL 2 的引擎** | WSL 2 提供比 Hyper-V 后端更好的性能。有关更多信息,请参阅 [Docker Desktop WSL 2 后端](/desktop/features/wsl/)。 | 禁用 | Windows | |
| **将 \*.docker.internal 添加到主机文件**                | 添加内部 DNS 条目。                                  | 启用                   | Windows                        | 帮助解析 Docker 内部域名 |
| **选择虚拟机管理器(VMM)**              | 选择用于创建和管理 Docker Desktop Linux VM 的 VMM。有关更多信息,请参阅[虚拟机管理器](/desktop/features/vmm/)。 | | Mac、Windows | 选择 **Docker VMM** 以优化容器性能。 |
| **为容器选择文件共享实现**(适用于 Apple Virtualization framework VMM) | 选择是使用 **VirtioFS** 还是 **gRPC FUSE** 共享文件 | **VirtioFS** | Mac | 使用 VirtioFS 实现快速文件共享。VirtioFS 将完成文件系统操作所需的时间减少了[高达 98%](https://github.com/docker/roadmap/issues/7#issuecomment-1044452206)。这是 Docker VMM 支持的唯一文件共享实现。 |
|**在 Apple Silicon 上使用 Rosetta 进行 x86_64/amd64 模拟**(适用于 Apple Virtualization framework VMM) | 在 Apple Silicon 上加速 x86/AMD64 二进制模拟。 | 禁用 | Mac | |
| **发送使用统计信息** | 向 Docker 发送诊断、崩溃报告和使用数据以改进和排查应用程序故障。Docker 可能会定期提示您提供更多信息。 | 启用 | 全部 | |
| **使用增强容器隔离** | 防止容器突破 Linux VM。有关更多信息,请参阅[增强容器隔离](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)。 | 禁用 | 全部 | 必须登录并拥有 Docker Business 订阅。 |
| **显示 CLI 提示**                                   | 在终端中显示有用的 CLI 建议。               | 启用                  | 全部        | 提高可发现性              |
| **启用 Docker Scout 镜像分析**                | 检查镜像时显示**开始分析**按钮,该按钮使用 Docker Scout 分析镜像。         | 启用                   | 全部   | |
| **启用后台 SBOM 索引** | 自动分析您构建或拉取的镜像。 | 禁用 | 全部 | |
| **自动检查配置** | 定期检查您的配置以确保没有被其他应用程序意外更改。如果发现更改,会通知您,并提供直接从通知中恢复配置的选项。有关更多信息,请参阅[常见问题](/desktop/troubleshoot-and-support/faqs/macfaqs#why-do-i-keep-getting-a-notification-telling-me-an-application-has-changed-my-desktop-configurations)。 | 启用 | Mac | Docker Desktop 检查安装期间配置的设置是否被 Orbstack 等外部应用程序更改。Docker Desktop 检查 Docker 二进制文件到 `/usr/local/bin` 的符号链接以及默认 Docker 套接字的符号链接。此外,Docker Desktop 确保在启动时将上下文切换到 `desktop-linux`。 |

## VM 资源

控制 Docker Desktop 可用的 CPU、内存、磁盘、文件共享、代理和网络资源。

### 高级

| 设置             | 描述                               | 平台 | 备注                                 |
| ------------------- | ----------------------------------------- | -------- | ------------------------------------- |
| **CPU 限制** | 指定 Docker Desktop 要使用的最大 CPU 数量。 | Mac、Linux、Windows Hyper-V | |
| **内存限制** | 分配给 Docker VM 的 RAM | Mac、Linux、Windows Hyper-V | 默认为主机内存的 50%。 |
| **交换空间** | 根据需要配置交换文件大小。 | Mac、Linux、Windows Hyper-V | 默认 1 GB。 |
| **磁盘使用限制** | 指定引擎可以使用的最大磁盘空间量。 | Mac、Linux、Windows Hyper-V | |
|  **磁盘镜像位置** | 指定存储容器和镜像的 Linux 卷的位置。在**高级**部分,您可以限制 Docker Linux VM 可用的资源。 | Mac、Linux、Windows Hyper-V | 您还可以将磁盘镜像移动到其他位置。如果您尝试将磁盘镜像移动到已经有磁盘镜像的位置,系统会询问您是要使用现有镜像还是替换它。 |
| **资源节省模式** | 启用或禁用[资源节省模式](/desktop/use-desktop/resource-saver),当 Docker Desktop 空闲时,它会自动关闭 Linux VM,从而显著减少主机上的 CPU 和内存使用率。 | Mac、Linux、Windows Hyper-V | 容器运行时自动重启。重启可能需要 3-10 秒。 |

在 WSL 2 模式下,在 [WSL 2 实用程序 VM](https://docs.microsoft.com/en-us/windows/wsl/wsl-config#configure-global-options-with-wslconfig) 上配置内存、CPU 和交换限制。

> [!TIP]
>
> 如果您感觉 Docker Desktop 开始变慢或正在运行多容器工作负载,请增加内存和磁盘镜像空间分配。

### 文件共享

使用文件共享允许将机器上的本地目录与 Linux 容器共享。这对于在主机上的 IDE 中编辑源代码同时在容器中运行和测试代码特别有用。

| 设置             | 描述                               | 平台 | 备注                                 |
| ------------------- | ----------------------------------------- | -------- | ------------------------------------- |
| **同步文件共享** | 快速灵活的主机到 VM 文件共享,通过使用同步文件系统缓存增强绑定挂载性能。要了解更多信息,请参阅[同步文件共享](/desktop/features/synchronized-file-sharing)。 | Mac、Linux、Windows Hyper-V | 适用于 Pro、Team 和 Business 订阅。 |
| **虚拟文件共享** | 与 Linux 容器共享本地目录。默认情况下共享 `/Users`、`/Volumes`、`/private`、`/tmp` 和 `/var/folders` 目录。如果您的项目在此目录之外,则必须将其添加到列表中,否则您可能会在运行时遇到 `Mounts denied` 或 `cannot start service` 错误。 | Mac、Linux、Windows Hyper-V | |


- 仅与容器共享所需的目录。文件共享会引入开销,因为对主机上文件的任何更改都需要通知 Linux VM。共享太多文件会导致高 CPU 负载和文件系统性能缓慢。
- 共享文件夹设计用于允许在主机上编辑应用程序代码的同时在容器中执行。对于非代码项(如缓存目录或数据库),如果它们使用[数据卷](/engine/storage/volumes)(命名卷)或[数据容器](/engine/storage/volumes)存储在 Linux VM 中,性能会好得多。
- 如果您将整个主目录共享到容器中,Mac 可能会提示您授予 Docker 对主目录个人区域(如提醒或下载)的访问权限。
- 默认情况下,Mac 文件系统不区分大小写,而 Linux 区分大小写。在 Linux 上,可以创建两个单独的文件:`test` 和 `Test`,而在 Mac 上这些文件名实际上引用同一个底层文件。这可能导致应用在开发人员的机器上(文件内容共享)正常工作,但在生产环境中的 Linux 上运行时失败(文件内容不同)。为了避免这种情况,Docker Desktop 坚持所有共享文件都必须以其原始大小写访问。因此,如果创建了一个名为 `test` 的文件,则必须以 `test` 打开。尝试打开 `Test` 将失败,并显示错误"No such file or directory"。同样,一旦创建了名为 `test` 的文件,尝试创建第二个名为 `Test` 的文件将失败。

有关更多信息,请参阅[卷挂载需要对 `/Users` 之外的任何项目目录进行文件共享](/desktop/troubleshoot-and-support/troubleshoot/topics)。

### 代理

Docker Desktop 支持 HTTP/HTTPS 和 SOCKS5 代理。SOCKS5 需要 Business 订阅。

要防止开发人员意外更改代理设置,请参阅[设置管理](/desktop/enterprise/hardened-desktop/settings-management/#what-features-can-i-configure-with-settings-management)。

#### Docker Desktop 代理

用于 Docker Desktop 主机级流量:登录 Docker、Desktop 应用程序、CLI 和扩展。仅当未配置[容器代理](#containers-proxy)时,才作为 `docker image pull` 的后备。

| 代理模式 | 描述 |
|------------|-------------|
| **系统代理** | 使用主机上配置的代理(静态或代理自动配置(PAC))。Docker Desktop 自动读取此配置。 |
| **无代理** | 直接连接,不使用代理。 |
| **手动配置** | 手动输入 **Web 服务器(HTTP)** 和**安全 Web 服务器(HTTPS)** URL。使用格式 `http://proxy:port` 或 `https://proxy:port`。您还可以指定应该绕过代理的主机和域,例如:`registry-1.docker.com,*.docker.com,10.0.0.0/8`。 |

Docker Desktop 读取主机上静态配置的代理或 PAC URL。例如手动代理设置、静态 PAC 文件 URL 或 GPO 管理的覆盖。在 Windows 和 Mac 上都未测试 WPAD(Web 代理自动发现协议)自动发现,且不正式支持。如果您的代理只能通过 WPAD(DHCP 选项 252 或 `wpad.<domain>` DNS 约定)发现,请改为配置静态 PAC URL 或代理地址。

> [!NOTE]
>
> 如果您使用托管在 Web 服务器上的 PAC 文件,请为 `.pac` 扩展名添加 MIME 类型 `application/x-ns-proxy-autoconfig`。如果没有这个,PAC 文件可能无法正确解析。请参阅[强化的 Docker Desktop](/desktop/enterprise/hardened-desktop/air-gapped-containers#proxy-auto-configuration-files)。

#### 容器代理

用于 `docker image pull`(始终强制执行 - 所有 `docker pull` 和 Compose pull 操作都通过此代理)以及在配置了空气隔离容器强制执行时运行容器的出站流量。如果在此处配置了 PAC 文件,请确保它为 Docker 注册表端点返回适当的代理服务器,否则镜像拉取将失败。

| 代理模式 | 描述 |
|------------|-------------|
| **与主机代理相同** | 使用与 Docker Desktop 代理相同的代理配置。 |
| **系统代理** | 使用主机上配置的代理。 |
| **无代理** | 直接连接,不使用代理。 |
| **手动配置** | 手动输入 **Web 服务器(HTTP)** 和**安全 Web 服务器(HTTPS)** URL。使用格式 `http://proxy:port` 或 `https://proxy:port`。您还可以指定应该绕过代理的主机和域,例如:`registry-1.docker.com,*.docker.com,10.0.0.0/8`。 |

> [!NOTE]
>
> 用于镜像扫描的 HTTPS 代理使用 `HTTPS_PROXY` 环境变量配置。

#### Windows Docker 守护进程代理

运行 Windows 容器时,启用**为 Windows Docker 守护进程使用代理**以让 Windows Docker 守护进程连接到 Docker Desktop 的内部代理。这允许 Windows 容器使用配置的 Docker Desktop 代理,如果您希望[注册表访问管理](/desktop/enterprise/hardened-desktop/registry-access-management)限制应用于 Windows 镜像操作,则这是必需的。管理员可以使用 [**覆盖 Windows "dockerd" 端口**](/desktop/enterprise/hardened-desktop/settings-management/settings-reference#override-windows-dockerd-port) 管理相同的行为。

#### 代理身份验证

| 方法 |  行为 | 备注 |
|--------|-----------| ----- |
| **基本** | Docker Desktop 提示输入凭据并将其缓存在操作系统凭据存储中。 | 使用 `https://` 代理 URL 保护传输中的密码。支持 TLS 1.3。 |
| **Kerberos / NTLM** |  集中式身份验证 — 不会提示开发人员输入凭据,降低帐户锁定的风险。如果代理在 407 响应中返回多个方案,Docker Desktop 默认为基本方案。 | 需要 Business 订阅。要启用 Kerberos 或 NTLM 代理身份验证,您必须在通过命令行安装期间传递 `--proxy-enable-kerberosntlm` 安装程序标志,并确保您的代理服务器正确配置了 Kerberos 或 NTLM 身份验证。 |

### 网络

> [!NOTE]
>
> 在 Windows 上,**网络**选项卡在 Windows 容器模式下不可用,因为 Windows 管理网络。

| 设置 | 描述 | 平台 |
|---------|-------------|----------|
| **Docker 子网** | 设置自定义子网以避免与环境中的 IP 冲突。Docker Desktop 使用专用 IPv4 网络用于内部服务,包括 DNS 服务器和 HTTP 代理。默认值:`192.168.65.0/24`。 | 全部 |
| **对 UDP 使用内核网络** | 对 UDP 流量使用更高效的内核网络路径。可能与 VPN 软件不兼容。 | Mac |
| **启用主机网络** | 允许使用 `--net=host` 启动的容器使用 `localhost` 连接到主机上的 TCP 和 UDP 服务。还允许主机软件使用 `localhost` 连接到容器中的 TCP 和 UDP 服务。 | Mac |

在 Windows 和 Mac 上,您还可以设置默认网络模式和 DNS 解析行为。有关更多信息,请参阅[网络](/desktop/features/networking/networking-how-tos#network-how-tos-for-mac-and-windows)。

### WSL 集成(仅限 Windows)

| 设置             | 描述                               | 备注                               |
| ------------------- | ----------------------------------------- | ------------------------------------- |
| WSL 发行版集成| 选择启用了 Docker WSL 集成的 WSL 2 发行版。 | 默认情况下,在您的默认 WSL 发行版上启用集成。要更改默认发行版,请运行 `wsl --set-default <distribution name>`。 |

有关配置 Docker Desktop 使用 WSL 2 的更多详细信息,请参阅 [Docker Desktop WSL 2 后端](/desktop/features/wsl/)。

## AI 功能

从 AI 功能部分,您可以配置以下设置:

- [Gordon](/ai/gordon/),AI 驱动的助手,可对您的 Docker 工作流程采取行动。
- [Docker Model Runner](/ai/model-runner/),它使使用 Docker 管理、运行和部署 AI 模型变得容易。

## Beta 功能

Beta 功能提供对未来产品功能的访问。这些功能仅用于测试和反馈,因为它们可能在版本之间发生更改而不发出警告,或者从未来版本中完全删除。Beta 功能不得在生产环境中使用。Docker 不为 beta 功能提供支持。

您还可以从 **Beta 功能**部分注册[开发者预览计划](https://www.docker.com/community/get-involved/developer-preview/)。

有关 Docker CLI 中当前实验性功能的列表,请参阅 [Docker CLI 实验性功能](https://github.com/docker/cli/blob/master/experimental/README.md)。

## 构建器

使用**构建器**部分检查和管理 Docker Desktop 设置中的构建器。

### 检查

要检查构建器,找到要检查的构建器并选择展开图标。您只能检查活动的构建器。

检查活动构建器会显示:

- BuildKit 版本
- 状态
- 驱动程序类型
- 支持的功能和平台
- 磁盘使用情况
- 端点地址

### 选择不同的构建器

**选定的构建器**部分显示选定的构建器。要选择不同的构建器:

1. 在**可用构建器**下找到要使用的构建器
2. 打开构建器名称旁边的下拉菜单。
3. 选择**使用**切换到此构建器。

您的构建命令现在默认使用选定的构建器。

### 创建构建器

要创建构建器,请使用 Docker CLI。请参阅[创建新构建器](/build/builders/manage#create-a-new-builder)

### 删除构建器

如果满足以下条件,您可以删除构建器:

- 该构建器不是您的[选定构建器](/build/builders/#selected-builder)
- 该构建器未[与 Docker 上下文关联](/build/builders/#default-builder)。

  要删除与 Docker 上下文关联的构建器,请使用 `docker context rm` 命令删除上下文。

要删除构建器:

1. 在**可用构建器**下找到要删除的构建器
2. 打开下拉菜单。
3. 选择**删除**以删除此构建器。

如果构建器使用 `docker-container` 或 `kubernetes` 驱动程序,构建缓存也会与构建器一起删除。

### 停止和启动构建器

使用 [`docker-container` 驱动程序](/build/builders/drivers/docker-container)的构建器在容器中运行 BuildKit 守护进程。您可以使用下拉菜单启动和停止 BuildKit 容器。

运行构建会在容器停止时自动启动容器。

您只能启动和停止使用 `docker-container` 驱动程序的构建器。

## Docker Engine

使用 JSON 配置文件配置 Docker 守护进程。

该文件位于 `$HOME/.docker/daemon.json`。直接在 Docker Desktop 仪表板或文本编辑器中编辑它。

要查看可能的配置选项的完整列表,请参阅 [dockerd 命令参考](/reference/cli/dockerd)。

## 扩展

启用 Docker 扩展并控制哪些扩展可以安装和运行。

| 设置             | 描述                               |
| ------------------- | ----------------------------------------- |
| **启用 Docker 扩展** | 打开或关闭 Docker 扩展。默认关闭。 |
| **仅允许通过 Docker Marketplace 分发的扩展** | 将扩展限制为仅 Marketplace 批准的来源。 |
| **显示 Docker 扩展系统容器** | 显示 Docker 扩展使用的容器。 |

有关 Docker 扩展的更多信息,请参阅 [Docker 扩展](/extensions/)。

## Docker Offload

启用 [Docker Offload v1](/offload/v1/) 并配置基于云的工作负载的空闲超时和 GPU 支持。

| 设置             | 描述                               | 备注                                 |
| ------------------- | ----------------------------------------- | ------------------------------------- |
| **启用 Docker Offload** | 使用 [Docker Offload v1](/offload/v1/) 在云中运行您的容器。  | 需要登录和 Offload 订阅 |
| **空闲超时** | 设置无活动和 Docker Offload 进入空闲模式之间的持续时间。有关空闲超时的详细信息,请参阅[会话管理和空闲状态](/offload/v1/core-concepts#session-management-and-idle-state)。 | |
| **启用 GPU 支持** | 让您的工作负载在可用时使用云 GPU。 | |

## Kubernetes

> [!NOTE]
>
> 在 Windows 上,**Kubernetes** 部分在 Windows 容器模式下不可用。

启用和配置内置的独立 Kubernetes 集群以测试容器部署。

| 设置             | 描述                               |
| ------------------- | ----------------------------------------- |
| **启用 Kubernetes** | 安装并运行独立的 Kubernetes 服务器作为 Docker 容器以测试部署。 |
| **集群配置方法** | 选择 **Kubeadm**(单节点集群,版本由 Docker Desktop 设置)或 **Kind**(多节点集群,您可以设置版本和节点数量)。 |
| **显示系统容器(高级)** | 使用 Docker 命令时显示内部容器。 |
| **重置 Kubernetes 集群** | 删除所有堆栈和 Kubernetes 资源。 |

有关使用 Docker Desktop 的 Kubernetes 集成的更多信息,请参阅[浏览 Kubernetes 视图](/desktop/use-desktop/kubernetes)。

## 高级(仅限 Mac)

重新配置 CLI 工具安装路径和特权系统权限。对于 Docker Desktop 版本 4.88.0 及更早版本,这些可以在安装期间设置。

| 设置             | 描述                               | 备注                               |
| ------------------- | ----------------------------------------- | ------------------------------------- |
| CLI 工具安装 — **系统** | 将 Docker CLI 工具安装到 `/usr/local/bin`。 | 版本 4.89.0 及更高版本需要密码。 |
| CLI 工具安装 — **用户** | 将 Docker CLI 工具安装到 `$HOME/.docker/bin`。这是版本 4.89.0 及更高版本的默认设置。 | 版本 4.89.0 及更高版本自动添加到您的 PATH。 |
| **允许使用默认 Docker 套接字** | 创建 `/var/run/docker.sock`,某些第三方客户端可能使用它与 Docker Desktop 通信。有关更多信息,请参阅 [macOS 权限要求](/desktop/setup/install/mac-permission-requirements#installing-symlinks)。 | 需要密码 |
| **允许特权端口映射** | 启动特权帮助进程,该进程绑定 1 到 1024 之间的端口。有关更多信息,请参阅 [macOS 权限要求](/desktop/setup/install/mac-permission-requirements#binding-privileged-ports)。 | 适用于版本 4.88.0 及更早版本。需要密码 |
| **允许特权端口转发到外部机器** | 允许将特权端口(1 到 1024)公开给本地网络上的其他机器。关闭时,特权端口只能通过回环地址访问。有关更多信息,请参阅 [Mac 权限要求](/desktop/setup/install/mac-permission-requirements#binding-privileged-ports)。 | 适用于版本 4.97 及更高版本。不需要密码 |

## 通知

选择您想要接收的 Docker Desktop 通知类型。

| 通知类型 | 默认值|
| ----------------- | ------ |
| 任务和进程状态更新 | 启用 |
| 来自 Docker 的建议 | 启用 |
| Docker 公告 | 启用 |
| Docker 调查 | 启用 |
| 错误通知 | 始终启用(无法更改) |
| 新版本 | 始终启用(无法更改) |

通知会短暂出现在 Docker Desktop 仪表板的右下角,然后移至**通知**抽屉,可从仪表板右上角访问。

## 更新

管理 Docker Desktop 检查和下载更新的方式和时间。

| 设置             | 描述                               | 默认值                             |
| ------------------- | ----------------------------------------- | ------------------------------------- |
| **自动检查更新** | 在 Docker 菜单和仪表板页脚中通知您可用的更新。 | 启用 |
| **始终下载更新** | 在后台自动下载新版本的 Docker Desktop。 | 禁用 |
