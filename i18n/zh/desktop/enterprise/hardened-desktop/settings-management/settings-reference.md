---
title: 设置参考
description: 所有 Docker Desktop 设置和配置选项的完整参考
outline:
  - 2
  - 2
---

# 设置参考

此参考文档记录了管理员可以使用[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)配置的 Docker Desktop 设置。使用此页面了解可用的设置、它们接受的值、平台兼容性以及适用的配置方法。
 
> [!NOTE]
>
> 此页面仅涵盖为向组织部署 Docker Desktop 的管理员提供的可配置设置。有关 Docker Desktop 面向用户的设置的完整列表,请参阅[更改设置](/desktop/settings-and-maintenance/settings)。

## 常规

### 发送使用统计信息

控制 Docker Desktop 是否收集和发送本地使用统计信息和崩溃报告到 Docker。不影响通过 Docker Hub 或其他后端服务收集的服务器端遥测,例如登录时间戳、拉取或构建。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `analyticsEnabled` |
| Docker Home | **Send usage statistics** |

> [!NOTE]
>
> 使用 Insights Dashboard 的组织可能需要启用此设置以确保开发人员活动完全可见。如果用户选择退出且设置未锁定,他们的活动可能会从分析视图中排除。

### 自动检查更新

控制 Docker Desktop 是否检查并通知用户可用的更新。设置为 `true` 时,将禁用更新检查和通知。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `disableUpdate` |
| Docker Home | **Disable update** |

> [!NOTE]
>
> 在加固环境中,启用此设置并锁定它。这保证只安装内部审查的版本。

### 自动更新组件

允许 Docker Desktop 自动更新不需要重新启动的组件,例如 Docker Compose、Docker Scout 和 Docker CLI。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `silentModulesUpdate` |
| Docker Home | **Automatically update components** |

### 启用 Gordon

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值（个人） | `true`、`false` |
| 接受的值（Business 层） | `"Disabled"`、`"Enabled"`、`"Always Enabled"` |
| JSON 键 | `enableDockerAI` |
| Docker Home | **Enable Gordon** |

> [!IMPORTANT]
>
> Docker Business 客户必须在 Docker Home 中将其设置为 `"Enabled"` 或 `"Always Enabled"`。仅将其设置为 `"User Defined"` 不会激活 Gordon。

### 阻止 `docker load`

防止用户使用 `docker load` 命令加载本地 Docker 映像,通过要求所有映像来自注册表来强制执行映像来源。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `blockDockerLoad` |
| Docker Home | **Block Docker Load** |

> [!NOTE]
>
> 在加固环境中,启用并锁定此设置。这强制所有映像来自您的安全、已扫描的注册表。

### 隐藏入门调查

防止向新用户显示入门调查。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `displayedOnboarding` |
| Docker Home | **Hide onboarding survey** |

### 启用 Docker 终端

允许或限制访问用于主机系统交互的内置终端。设置为 `false` 时,用户无法使用 Docker 终端与主机交互或直接从 Docker Desktop 执行命令。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| Docker Desktop GUI | **General** 选项卡 |
| JSON 键 | `desktopTerminalEnabled` |
| Docker Home | 不可用 |

### 在 TCP 2375 上公开 Docker API <Badge type="info" text="仅限 Windows" />

通过端口 2375 上的未经身份验证的 TCP socket 公开 Docker API。仅建议用于隔离和受保护的环境。支持需要 TCP API 访问的传统集成。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `exposeDockerAPIOnTCP2375` |
| Docker Home | **Expose Docker API** |

> [!NOTE]
>
> 在加固环境中,禁用并锁定此设置。这确保 Docker API 只能通过安全的内部 socket 访问。

## 扩展

### 启用 Docker 扩展

控制用户是否可以安装和运行 Docker Extensions。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `extensionsEnabled` |
| Docker Home | **Allow Extensions** |

> [!NOTE]
>
> 在加固环境中,禁用并锁定此设置。这防止安装第三方或未验证的插件。

### 仅允许通过 Docker Marketplace 分发的扩展

防止安装第三方或本地开发的扩展。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `onlyMarketplaceExtensions` |
| Docker Home | **Only marketplace extensions** |

### 启用私有市场

确保 Docker Desktop 连接到由管理员定义和控制的内容,而不是公共 Docker Marketplace。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `extensionsPrivateMarketplace` |
| Docker Home | **Extensions private marketplace** |

## AI

### 启用 Docker Model Runner

启用用于在容器中运行 AI 模型的 Docker Model Runner 功能。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `enableInference` |
| Docker Home | **Enable Docker Model Runner** |

#### 启用主机端 TCP 支持

为 Docker Model Runner 服务启用 TCP 连接,允许外部应用程序通过 TCP 连接到 Model Runner。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `enableInferenceTCP` |
| Docker Home | **Host-side TCP support** |
| 需要 | 启用 Docker Model Runner |

##### 端口

指定用于 Model Runner TCP 连接的端口。

| 属性 | 值 |
|------|-----|
| 默认值 | `12434` |
| 接受的值 | 整数 |
| 格式 | 整数 |
| JSON 键 | `enableInferenceTCPPort` |
| Docker Home | **Host-side TCP port** |
| 需要 | 启用 Docker Model Runner 和主机端 TCP 支持 |

##### CORS 允许的源

控制 Model Runner Web 集成的跨源资源共享。

| 属性 | 值 |
|------|-----|
| 默认值 | 空字符串 |
| 接受的值 | 空字符串（拒绝所有）、`*`（接受所有）或逗号分隔的源列表 |
| 格式 | 字符串 |
| JSON 键 | `enableInferenceCORS` |
| Docker Home | **CORS Allowed Origins** |
| 需要 | 启用 Docker Model Runner 和主机端 TCP 支持 |

### 启用 GPU 支持的推理 <Badge type="info" text="仅限 Windows" />

启用 GPU 支持的推理。将下载为此所需的附加组件到 `~/.docker/bin/inference`。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `enableInferenceGPUVariant` |
| Docker Home | **Enable GPU-backed inference** |

## 文件共享和仿真

### 文件共享目录

定义容器可以访问的主机目录以进行开发工作流。

| 属性 | 值 |
|------|-----|
| 默认值 | 因操作系统而异 |
| 接受的值 | 文件路径列表 |
| 格式 | 字符串数组 |
| JSON 键 | `filesharingAllowedDirectories` |
| Docker Home | 是 — **Allowed file sharing directories** |

### VirtioFS <Badge type="info" text="仅限 Mac" />

使用 VirtioFS 在主机和容器之间进行快速、原生的文件共享。如果 VirtioFS 和 gRPC FUSE 都设置为 `true`,VirtioFS 优先。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `useVirtualizationFrameworkVirtioFS` |
| Docker Home | **Use VirtioFS for file sharing** 选项卡 |

### gRPC FUSE <Badge type="info" text="仅限 Mac" />

为 macOS 文件共享启用 gRPC FUSE。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `useGrpcfuse` |
| Docker Home | **Use gRPC FUSE for file sharing** |

### Rosetta <Badge type="info" text="仅限 Mac" />

在 Apple Silicon 上使用 Rosetta 进行 x86_64/amd64 仿真。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `useVirtualizationFrameworkRosetta` |
| Docker Home | **Use Rosetta for x86_64/amd64 emulation on Apple Silicon** |

## Scout

### 启用 Scout 映像分析

为容器映像启用漏洞扫描和软件物料清单 (SBOM) 分析。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `sbomIndexing` |
| Docker Home | **SBOM indexing** |

### 启用后台 Scout SBOM 索引

通过在空闲时间或映像操作后进行索引来保持映像元数据最新。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `useBackgroundIndexing` |
| Docker Home | **Background indexing** |

## 代理

> [!NOTE]
>
> 代理配置是一种特殊情况,因为它必须在两个位置配置：
>
> 1. 在 Docker Home 中为您的组织配置。
> 2. 在安装 Docker Desktop 的用户系统上。
>
> 在用户的机器上,通过 `admin-settings.json` 文件或在 Docker Desktop 安装期间使用安装程序标志配置代理。有关详细说明,请参阅[安装指南](/desktop/setup/install/windows-install#proxy-configuration)。
> 
> 此附加配置是必需的,因为 Docker Desktop 必须在完成用户登录并从 Docker Home 检索组织设置之前知道要使用哪个代理服务器。

### 嵌入式 PAC 脚本

指定嵌入式代理自动配置 (PAC) 脚本。例如：`"embeddedPac": "function FindProxyForURL(url, host) { return \"DIRECT\"; }"`。

| 属性 | 值 |
|------|-----|
| 默认值 | `""` |
| 接受的值 | 嵌入式 PAC 脚本内容 |
| 格式 | 字符串 |
| JSON 键 | `embeddedPac` |
| Docker Home | 是 **Embedded PAC script** |

### PAC 文件 URL

指定 Docker Desktop 在路由网络流量时使用的 PAC 文件 URL。例如：`"pac": "http://proxy/proxy.pac"`。

| 属性 | 值 |
|------|-----|
| 默认值 | `""` |
| 接受的值 | PAC 文件 URL |
| 格式 | 字符串 |
| JSON 键 | `pac` |
| Docker Home | **PAC file** |

### 覆盖 Windows "dockerd" 端口 <Badge type="info" text="仅限 Windows" />

在此端口上本地公开 Docker Desktop 的内部代理,供 Windows Docker 守护进程连接。如果设置为 0,则选择随机空闲端口。如果值大于 0,则将该精确值用于端口。

| 属性 | 值 |
|------|-----|
| 默认值 | `-1` |
| 接受的值 | `-1` `0` |
| 格式 | 字符串 |
| JSON 键 | `windowsDockerdPort` |
| Docker Home | **Override Windows "dockerd" port** |

### 启用 Kerberos 和 NTLM 身份验证

为 Kerberos 和 NTLM 协议启用企业代理身份验证支持。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `proxy.enableKerberosNtlm` |
| Docker Home | **Kerberos NTLM** |

### 代理绕过

定义容器在使用代理设置时应绕过的网络地址。

| 属性 | 值 |
|------|-----|
| 默认值 | `""` |
| 接受的值 | 地址列表 |
| 格式 | 字符串 |
| Docker Desktop GUI | **Proxies** 选项卡 |
| JSON 键 | `proxy`（使用 `manual` 和 `exclude` 模式） |
| Docker Home | 是 — **Proxy** 部分 |

## 容器代理

### 离线容器代理

配置一个 HTTP/HTTPS 代理来管理两个不同的流量路径：

- 守护进程映像拉取（始终强制执行）：Docker Desktop 始终在 VM 启动时在 `daemon.json` 中注入 `http.docker.internal:3128` 作为守护进程的代理。所有 `docker pull` 和 Compose pull 操作都通过 `containersProxy` 路由,包括任何 PAC 文件规则。无论是否配置了 `transparentPorts`,都适用此规则。
- 运行容器的出站流量（选择性加入）：只有在配置了 `transparentPorts` 时,容器 TCP 流量才受 `containersProxy` 规则的约束。如果没有它,运行的容器直接连接,PAC 文件规则不适用于它们的出站流量。

> [!IMPORTANT]
>
> 如果您在 `containersProxy` 下配置 PAC 文件,PAC 文件必须返回适当的代理服务器以连接到托管映像的注册表。

[`proxy`](#代理) 设置管理 Docker Desktop 主机级流量：Desktop 应用程序、Docker CLI 和扩展。当 `containersProxy` 未明确配置时,它仅作为守护进程的后备。一旦设置了 `containersProxy`,`proxy` 在守护进程或容器流量中不起作用。

| 属性 | 值 |
|------|-----|
| 默认值 | 请参见下面的示例 |
| 接受的值 | JSON 对象 |
| 格式 | JSON 对象 |
| JSON 键 | `containersProxy` |
| Docker Home | **Containers proxy** 部分 |

```json
"containersProxy": {
  "locked": true,
  "mode": "manual",
  "http": "",
  "https": "",
  "exclude": [],
  "pac": "",
  "transparentPorts": ""
}
```

有关更多信息,请参阅[离线容器](/desktop/enterprise/hardened-desktop/air-gapped-containers)。

## LinuxVM

### 启用 WSL 引擎 <Badge type="info" text="仅限 Windows" />

设置为 `true` 时,Docker Desktop 使用基于 WSL 2 的引擎。覆盖安装时使用 `--backend=<backend name>` 设置的任何后端标志。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `wslEngineEnabled` |
| Docker Home | **Windows Subsystem for Linux (WSL) Engine** |

### Docker 守护进程选项

覆盖容器中使用的 Docker 守护进程配置,而不修改本地配置文件。

| 属性 | 值 |
|------|-----|
| 默认值 | `{}` |
| 接受的值 | JSON 对象 |
| 格式 | 字符串化的 JSON |
| JSON 键 | `linuxVM.dockerDaemonOptions` |
| Docker Home | LinuxVM 下拉菜单中的 **Docker Daemon options** |

### VPNKit CIDR <Badge type="info" text="仅限 Mac" />

设置用于 Docker Desktop 内部 VPNKit DHCP/DNS 服务的网络子网。防止在具有重叠网络子网的环境中发生 IP 地址冲突。

| 属性 | 值 |
|------|-----|
| 默认值 | `192.168.65.0/24` |
| 接受的值 | CIDR 表示法 |
| 格式 | 字符串 |
| JSON 键 | `vpnkitCIDR` |
| Docker Home | **VPNKit CIDR** |

## Windows 容器

### Docker 守护进程选项

覆盖 Windows 容器中使用的 Docker 守护进程配置,而不修改本地配置文件。

| 属性 | 值 |
|------|-----|
| 默认值 | `{}` |
| 接受的值 | JSON 对象 |
| 格式 | 字符串化的 JSON |
| JSON 键 | `windowsContainers.dockerDaemonOptions` |
| Docker Home | **Windows containers dropdown** 中的 **Docker Daemon options** |

## Kubernetes

### 启用 Kubernetes

启用与 Docker Desktop 的本地 Kubernetes 集群集成。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `kubernetes` |
| Docker Home | **Enable Kubernetes** |

### 显示系统容器

控制 Kubernetes 系统容器在 Docker Desktop Dashboard 中的可见性。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| Docker Home | **Show system containers** |

### Kubernetes 映像存储库

指定用于 Kubernetes 控制平面映像的注册表,而不是 Docker Hub。覆盖映像名称的 `[registry[:port]/][namespace]` 部分。映像必须从 Docker Hub 镜像并具有匹配的标签。

| 属性 | 值 |
|------|-----|
| 默认值 | `""` |
| 接受的值 | 注册表 URL |
| 格式 | 字符串 |
| JSON 键 | `KubernetesImagesRepository` |
| Docker Home | **Kubernetes Images Repository** |

> [!NOTE]
>
> 映像必须从 Docker Hub 镜像并具有匹配的标签。所需的映像取决于集群配置方法。

> [!IMPORTANT]
>
> 当将自定义映像存储库与增强容器隔离一起使用时,请将这些映像添加到 ECI 允许列表：`[imagesRepository]/desktop-cloud-provider-kind:*` 和 `[imagesRepository]/desktop-containerd-registry-mirror:*`。

### 集群配置方法

控制 Kubernetes 集群拓扑和节点配置。

| 属性 | 值 |
|------|-----|
| 默认值 | `kubeadm` |
| 接受的值 | `kubeadm`、`kind` |
| 格式 | 字符串 |
| Docker Home | **Kubernetes mode** |

### 节点版本

固定用于集群节点的 Kubernetes 版本。

| 属性 | 值 |
|------|-----|
| 默认值 | `1.31.1` |
| 接受的值 | 语义版本（例如 `1.29.1`） |
| 格式 | 字符串 |
| Docker Home | **Node version** 选项卡 |

### 节点计数

设置多节点 Kubernetes 集群中的节点数。

| 属性 | 值 |
|------|-----|
| 默认值 | `1` |
| 接受的值 | 整数 |
| 格式 | 整数 |
| Docker Home | **Nodes count** |

## 开发中的功能

### 访问测试版功能

控制用户是否可以访问公开测试版中的所有 Docker Desktop 功能。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `allowBetaFeatures` |
| Docker Home | **Access beta features** |

### 启用 Docker MCP Toolkit（Beta）

在 Docker Desktop 中启用 [Docker MCP Toolkit](/ai/mcp-catalog-and-toolkit/) 以用于 AI 模型开发工作流。

| 属性 | 值 |
|------|-----|
| 默认值 | `true` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `enableDockerMCPToolkit` |
| Docker Home | 不可用 |

## 增强容器隔离

### 启用增强容器隔离

防止容器修改 Docker Desktop VM 配置或访问敏感的主机区域。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `enhancedContainerIsolation` |
| Docker Home | **Enable enhanced container isolation** |

### Docker socket 访问控制（ECI 异常）

定义在增强容器隔离处于活动状态时允许使用 Docker socket 的特定映像和命令。支持需要 Docker socket 访问的工具,如 Testcontainers、LocalStack 或 CI 系统,同时保持安全性。

| 属性 | 值 |
|------|-----|
| 接受的值 | JSON 对象 |
| 格式 | JSON 对象 |
| JSON 键 | `dockerSocketMount` |
| Docker Home | **Image list**、**Command list** |

```json
"enhancedContainerIsolation": {
  "locked": true,
  "value": true,
  "dockerSocketMount": {
    "imageList": {
      "images": [
        "docker.io/localstack/localstack:*",
        "docker.io/testcontainers/ryuk:*"
      ]
    },
    "commandList": {
      "type": "deny",
      "commands": ["push"]
    }
  }
}
```

## 网络

### 网络模式

设置 Docker 创建新网络时使用的默认 IP 协议。

| 属性 | 值 |
|------|-----|
| 默认值 | `dual-stack` |
| 接受的值 | `ipv4only`、`ipv6only` |
| 格式 | 字符串 |
| JSON 键 | `defaultNetworkingMode` |
| Docker Home | **Default network IP mode** |

有关更多信息,请参阅[网络](/desktop/features/networking/#networking-mode-and-dns-behaviour-for-mac-and-windows)。

### 抑制 IPv4/IPv6 的 DNS 解析

过滤不支持的 DNS 记录类型,以提高仅支持 IPv4 或 IPv6 的环境中的可靠性。需要 Docker Desktop 4.43 及更高版本。

| 属性 | 值 |
|------|-----|
| 默认值 | `auto` |
| 接受的值 | `ipv4`、`ipv6`、`none` |
| 格式 | 字符串 |
| JSON 键 | `dnsInhibition` |
| Docker Home | **DNS filtering behavior** |

有关更多信息,请参阅[网络](/desktop/features/networking/#networking-mode-and-dns-behaviour-for-mac-and-windows)。

### 端口绑定行为

指定如何处理新容器的端口绑定。

| 属性 | 值 |
|------|-----|
| 默认值 | `default-port-binding` |
| 接受的值 | `default-local-port-binding`、`local-only-port-binding`、`default-port-binding` |
| 格式 | 字符串 |
| JSON 键 | `portBindingBehavior` |
| Docker Home | **Port binding behavior** |

## 其他

### 启用 Docker Offload

控制 [Docker Offload v1](/offload/v1/) 可用性。启用后,用户在 Docker Desktop 标头中看到 Docker Offload 切换。

| 属性 | 值 |
|------|-----|
| 默认值 | `false` |
| 接受的值 | `true`、`false` |
| 格式 | 布尔值 |
| JSON 键 | `enableCloud` |
| Docker Home | **Enable Docker Offload** |

> [!NOTE]
>
> 仅当为组织启用 Docker Offload 功能时,此设置才可用。
