---
title: 使用 JSON 文件配置设置管理
description: 使用 admin-settings.json 文件配置和强制执行 Docker Desktop 设置
---

# 使用 JSON 文件配置设置管理

> **订阅:** Business  
> **适用于:** 管理员

设置管理允许您使用 `admin-settings.json` 文件配置和强制执行整个组织的 Docker Desktop 设置。这可以标准化 Docker Desktop 环境并确保所有用户的配置一致。

## 先决条件

在开始之前,请确保您具有：

- 为您的组织[强制登录](/desktop/enterprise/enforce-sign-in/)
- Docker Business 订阅

Docker Desktop 仅在用户登录到具有 Docker Business 订阅的帐户时才应用 `admin-settings.json` 文件。为确保设置生效,该文件的存在需要登录。

在用户使用 Business 帐户登录之前,Docker Desktop 会提示他们登录并且不应用设置。要要求登录到特定组织,请使用[登录强制](/desktop/enterprise/enforce-sign-in/)方法。

## 第一步：创建设置文件

您可以通过两种方式创建 `admin-settings.json` 文件：

- 使用 `--admin-settings` 安装程序标志自动生成文件：
  - [Mac](/desktop/setup/install/mac-install#install-from-the-command-line) 安装指南
  - [Windows](/desktop/setup/install/windows-install#install-from-the-command-line) 安装指南
- 手动创建（UTF-8 无 BOM）并将其放置在以下位置：
  - Mac: `/Library/Application Support/com.docker.docker/admin-settings.json`
  - Windows: `C:\ProgramData\DockerDesktop\admin-settings.json`
  - Linux: `/usr/share/docker-desktop/admin-settings.json`

> [!IMPORTANT]
>
> 将文件放置在受保护的目录中以防止未经授权的更改。使用移动设备管理 (MDM) 工具（如 Jamf）在整个组织中大规模分发文件。

## 第二步：配置设置

> [!TIP]
>
> 有关可用设置的完整列表、它们支持的平台以及它们适用的配置方法,请参阅[设置参考](/desktop/enterprise/hardened-desktop/settings-management/settings-reference)。

`admin-settings.json` 文件使用结构化键来定义可配置的设置以及值是否强制执行。

每个设置都支持一个 `locked` 字段,用于控制用户权限：

- 当 `locked` 设置为 `true` 时,用户无法在 Docker Desktop、CLI 或配置文件中更改该值。
- 当 `locked` 设置为 `false` 时,该值就像默认建议一样,用户仍然可以更新它。

如果用户已在 `settings-store.json`、`settings.json` 或 `daemon.json` 中自定义了该值,则 `locked` 设置为 `false` 的设置在现有安装上会被忽略。

### 分组设置

Docker Desktop 将一些设置组合在一起,使用单个切换来控制整个部分。这些包括：

- 增强容器隔离 (ECI)：使用主切换 (`enhancedContainerIsolation`) 启用/禁用整个功能,并为特定配置提供子设置
- Kubernetes：使用主切换 (`kubernetes.enabled`) 和用于集群配置的子设置
- Docker Scout：在 `scout` 对象下对设置进行分组

配置分组设置时：

1. 设置主切换以启用该功能
1. 在该组内配置子设置
1. 当您锁定主切换时,用户无法修改该组中的任何设置

`enhancedContainerIsolation` 的示例：

```json
"enhancedContainerIsolation": {
  "locked": true,  // 这会锁定整个 ECI 部分
  "value": true,   // 这会启用 ECI
  "dockerSocketMount": {  // 这些是子设置
    "imageList": {
      "images": ["docker.io/testcontainers/ryuk:*"]
    }
  }
}
```

### 示例 `admin-settings.json` 文件

以下示例是配置了常见企业设置的 `admin-settings.json` 文件。您可以将此示例用作 [`admin-settings.json` 配置](#admin-settingsjson-配置)的模板：

```json
{
  "configurationFileVersion": 2,
  "exposeDockerAPIOnTCP2375": {
    "locked": true,
    "value": false
  },
  "proxy": {
    "locked": true,
    "mode": "system",
    "http": "",
    "https": "",
    "exclude": [],
    "windowsDockerdPort": 65000,
    "enableKerberosNtlm": false,
    "pac": "",
    "embeddedPac": ""
  },
  "containersProxy": {
    "locked": true,
    "mode": "manual",
    "http": "",
    "https": "",
    "exclude": [],
    "pac": "",
    "embeddedPac": "",
    "transparentPorts": ""
  },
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
  },
  "linuxVM": {
    "wslEngineEnabled": {
      "locked": false,
      "value": false
    },
    "dockerDaemonOptions": {
      "locked": false,
      "value": "{\"debug\": false}"
    },
    "vpnkitCIDR": {
      "locked": false,
      "value": "192.168.65.0/24"
    }
  },
  "kubernetes": {
    "locked": false,
    "enabled": false,
    "showSystemContainers": false,
    "imagesRepository": ""
  },
  "windowsContainers": {
    "dockerDaemonOptions": {
      "locked": false,
      "value": "{\"debug\": false}"
    }
  },
  "disableUpdate": {
    "locked": false,
    "value": false
  },
  "analyticsEnabled": {
    "locked": false,
    "value": true
  },
  "extensionsEnabled": {
    "locked": true,
    "value": false
  },
  "scout": {
    "locked": false,
    "sbomIndexing": true,
    "useBackgroundIndexing": true
  },
  "allowBetaFeatures": {
    "locked": false,
    "value": false
  },
  "blockDockerLoad": {
    "locked": false,
    "value": true
  },
  "filesharingAllowedDirectories": [
    {
      "path": "$HOME",
      "sharedByDefault": true
    },
    {
      "path": "$TMP",
      "sharedByDefault": false
    }
  ],
  "useVirtualizationFrameworkVirtioFS": {
    "locked": true,
    "value": true
  },
  "useVirtualizationFrameworkRosetta": {
    "locked": true,
    "value": true
  },
  "useGrpcfuse": {
    "locked": true,
    "value": true
  },
  "displayedOnboarding": {
    "locked": true,
    "value": true
  },
  "desktopTerminalEnabled": {
    "locked": false,
    "value": false
  },
  "enableInference": {
    "locked": false,
    "value": true
  },
  "enableInferenceTCP": {
    "locked": false,
    "value": true
  },
  "enableInferenceTCPPort": {
    "locked": true,
    "value": 12434
  },
  "enableInferenceCORS": {
    "locked": true,
    "value": ""
  },
  "enableInferenceGPUVariant": {
    "locked": true,
    "value": true
  },
  "portBindingBehavior": {
    "locked": true,
    "value": "default-port-binding"
  }
}
```

## 第三步：应用设置

在 Docker Desktop 重新启动并且用户登录后,设置生效。

对于新安装：

1. 启动 Docker Desktop。
1. 使用您的 Docker 帐户登录。

对于现有安装：

1. 完全退出 Docker Desktop。
1. 重新启动 Docker Desktop。

> [!IMPORTANT]
>
> 您必须完全退出并重新打开 Docker Desktop。从菜单重新启动是不够的。

## `admin-settings.json` 配置

以下表格描述了 `admin-settings.json` 文件中所有可用的设置。

> [!NOTE]
>
> 某些设置是特定于平台的或需要最低 Docker Desktop 版本。请检查版本列以了解要求。

### 常规设置

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `configurationFileVersion` | | 指定配置文件格式的版本。 | |
| `analyticsEnabled` | | 如果 `value` 设置为 false,Docker Desktop 不会向 Docker 发送使用统计信息。 | |
| `disableUpdate` | | 如果 `value` 设置为 true,则禁用检查和通知 Docker Desktop 更新。 | |
| `blockDockerLoad` | | 如果 `value` 设置为 `true`,用户将无法再运行 [`docker load`](/reference/cli/docker/image/load),如果尝试运行会收到错误。 | |
| `displayedOnboarding` | | 如果 `value` 设置为 `true`,新用户将不会显示入门调查。将 `value` 设置为 `false` 无效。 | |
| `desktopTerminalEnabled` | | 如果 `value` 设置为 `false`,开发人员无法使用 Docker 终端与主机交互并直接从 Docker Desktop 执行命令。 | |
| `exposeDockerAPIOnTCP2375` | 仅限 Windows | 在指定端口上公开 Docker API。如果 `value` 设置为 true,则在端口 2375 上公开 Docker API。注意：这是未经身份验证的,只有在受适当防火墙规则保护时才应启用。 | |
| `silentModulesUpdate` | | 如果 `value` 设置为 `true`,Docker Desktop 会自动更新不需要重启的组件。例如,Docker CLI 或 Docker Scout 组件。 | |

### 扩展

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `extensionsEnabled` | | 如果 `value` 设置为 false,则禁用 Docker Extensions。 | |
| `onlyMarketplaceExtensions` | | 如果 `value` 设置为 true,开发人员将无法通过命令行安装其他扩展。 | |
| `extensionsPrivateMarketplace` | | 如果 `value` 设置为 true,则激活私有市场,确保 Docker Desktop 连接到由管理员定义和控制的内容,而不是公共 Docker 市场。 | |
| `extensionsPrivateMarketplaceAdminContactURL` | | 定义开发人员在私有市场中请求新扩展的联系链接。 | |

### 文件共享和仿真

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `filesharingAllowedDirectories` | | 指定开发人员可以添加文件共享的路径。还接受 `$HOME`、`$TMP` 或 `$TEMP` 作为 `path` 变量。添加路径时,其子目录也将被允许。如果 `sharedByDefault` 设置为 `true`,该路径将在恢复出厂设置或 Docker Desktop 首次启动时添加。 | |
| `useVirtualizationFrameworkVirtioFS` | 仅限 macOS | 如果 `value` 设置为 `true`,VirtioFS 将设置为文件共享机制。注意：如果 `useVirtualizationFrameworkVirtioFS` 和 `useGrpcfuse` 的 `value` 都设置为 `true`,VirtioFS 优先。如果两者都设置为 `false`,Docker Desktop 将无法启动并显示错误,因为必须启用至少一种文件共享机制。 | |
| `useGrpcfuse` | 仅限 macOS | 如果 `value` 设置为 `true`,gRPC Fuse 将设置为文件共享机制。 | |
| `useVirtualizationFrameworkRosetta` | 仅限 macOS | 如果 `value` 设置为 `true`,Docker Desktop 将打开 Rosetta 以加速 Apple Silicon 上的 x86_64/amd64 二进制仿真。注意：这也会自动启用 `Use Virtualization framework`。 | |

### Docker Scout

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `scout` | | 将 `useBackgroundIndexing` 设置为 `false` 会禁用加载到映像存储的映像的自动索引。将 `sbomIndexing` 设置为 `false` 会阻止用户通过在 Docker Desktop 中检查映像或使用 `docker scout` CLI 命令来索引映像。 | |

### 代理设置

Docker Desktop 有两个具有不同作用域的不同代理设置：

- `proxy` (应用代理)：管理 Docker Desktop 主机级流量 — Desktop 应用程序、Docker CLI 和扩展。当 `containersProxy` 未明确配置时,它也作为守护进程的后备。一旦设置了 `containersProxy`,`proxy` 在守护进程或容器流量中不起作用。
- [`containersProxy`](#容器代理)：始终管理 `docker image pull`。所有 `docker image pull` 和 Compose pull 操作都通过 `containersProxy`,包括任何 PAC 文件规则。当配置了 `transparentPorts` 时,它还管理运行容器的出站流量。

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `proxy` | | 如果 `mode` 设置为 `system` 而不是 `manual`,Docker Desktop 将从系统获取代理值并忽略为 `http`、`https` 和 `exclude` 设置的任何值。将 `mode` 更改为 `manual` 以手动配置代理服务器。如果代理端口是自定义的,请在 `http` 或 `https` 属性中指定它,例如 `"https": "http://myotherproxy.com:4321"`。`exclude` 属性指定要绕过代理的主机和域的逗号分隔列表。 | |
| `windowsDockerdPort` | 仅限 Windows | 在此端口上本地公开 Docker Desktop 的内部代理,供 Windows Docker 守护进程连接。如果设置为 0,则选择随机空闲端口。如果值大于 0,则将该精确值用于端口。默认值为 -1,表示禁用该选项。 | |
| `enableKerberosNtlm` | | 设置为 `true` 时,启用 Kerberos 和 NTLM 身份验证。默认值为 `false`。有关更多信息,请参阅设置文档。 | |
| `pac` | | 指定 PAC 文件 URL。例如,`"pac": "http://proxy/proxy.pac"`。 | |
| `embeddedPac` | | 指定嵌入式 PAC（代理自动配置）脚本。例如,`"embeddedPac": "function FindProxyForURL(url, host) { return \"DIRECT\"; }"`。此设置优先于 HTTP、HTTPS、代理绕过和 PAC 服务器 URL。 | |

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

### 容器代理

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `containersProxy` | | 为 `docker image pull`（始终强制执行）和运行容器的出站流量（在设置 `transparentPorts` 时强制执行）配置代理。有关更多信息,请参阅[离线容器](/desktop/enterprise/hardened-desktop/air-gapped-containers)。 | |

`containersProxy` 设置接受以下嵌套属性：

| 属性 | 描述 |
| :--- | :--- |
| `locked` | 设置为 `true` 时,用户无法修改此设置。 |
| `mode` | 代理模式：`manual` 或 `system`。 |
| `http` | HTTP 代理 URL。例如,`"http": "http://proxy.example.com:8080"`。 |
| `https` | HTTPS 代理 URL。例如,`"https": "https://proxy.example.com:8443"`。 |
| `exclude` | 要绕过代理的地址列表。例如,`"exclude": ["localhost", "127.0.0.1"]`。 |
| `pac` | 指定 PAC 文件 URL。例如,`"pac": "http://containerproxy/proxy.pac"`。 |
| `embeddedPac` | 指定嵌入式 PAC（代理自动配置）脚本。例如,`"embeddedPac": "function FindProxyForURL(url, host) { return \"PROXY 192.168.92.1:2003\"; }"`。此设置优先于 HTTP、HTTPS、代理绕过和 PAC 服务器 URL。 |
| `transparentPorts` | 指定哪些端口应使用透明代理。 |

配置示例：

```json
"containersProxy": {
  "locked": true,
  "mode": "manual",
  "http": "",
  "https": "",
  "exclude": [],
  "pac": "",
  "embeddedPac": "",
  "transparentPorts": ""
}
```

### Linux VM 设置

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `linuxVM` | | 与 Linux VM 选项相关的参数和设置 - 为方便起见组合在一起。 | |
| &nbsp; &nbsp; &nbsp; &nbsp;`wslEngineEnabled` | 仅限 Windows | 如果 `value` 设置为 true,Docker Desktop 将使用基于 WSL 2 的引擎。这将覆盖安装时使用 `--backend=<backend name>` 标志设置的任何内容。 | |
| &nbsp; &nbsp; &nbsp; &nbsp;`dockerDaemonOptions` | | 使用 `value` 中的 JSON 字符串覆盖 Docker Engine 配置文件中的选项。请参阅 [Docker Engine 参考](/reference/cli/dockerd#daemon-configuration-file)。请注意,为了增加安全性,当启用增强容器隔离时,可能会覆盖一些配置属性。 | |
| &nbsp; &nbsp; &nbsp; &nbsp;`vpnkitCIDR` | | 覆盖用于 `*.docker.internal` 的 vpnkit DHCP/DNS 的网络范围 | |

### Windows 容器

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `windowsContainers` | | 与 `windowsContainers` 选项相关的参数和设置 - 为方便起见组合在一起。 | |
| &nbsp; &nbsp; &nbsp; &nbsp;`dockerDaemonOptions` | | 覆盖 Linux 守护进程配置文件中的选项。请参阅 [Docker Engine 参考](/reference/cli/dockerd#daemon-configuration-file)。 | |

> [!NOTE]
>
> 此设置不可通过 Docker Home 配置。

### Kubernetes 设置

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `kubernetes` | | 如果 `enabled` 设置为 true,则在 Docker Desktop 启动时启动 Kubernetes 单节点集群。如果 `showSystemContainers` 设置为 true,Kubernetes 容器将显示在 Docker Desktop Dashboard 中以及运行 `docker ps` 时。[imagesRepository](/desktop/use-desktop/kubernetes#configuring-a-custom-image-registry-for-kubernetes-control-plane-images) 设置允许您指定 Docker Desktop 从哪个存储库拉取控制平面 Kubernetes 映像。 | |

> [!NOTE]
>
> 当将 `imagesRepository` 与增强容器隔离 (ECI) 一起使用时,请将这些映像添加到 [ECI Docker socket 挂载映像列表](#增强容器隔离)：
>
> `[imagesRepository]/desktop-cloud-provider-kind:`
> `[imagesRepository]/desktop-containerd-registry-mirror:`
>
> 这些容器挂载 Docker socket,因此您必须将它们添加到 ECI 映像列表中。否则,ECI 会阻止挂载,Kubernetes 将无法启动。

### 网络设置

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `defaultNetworkingMode` | 仅限 Windows 和 Mac | 定义新 Docker 网络的默认 IP 协议：`dual-stack`（IPv4 + IPv6,默认）、`ipv4only` 或 `ipv6only`。 | |
| `dnsInhibition` | 仅限 Windows 和 Mac | 控制返回到容器的 DNS 记录过滤。选项：`auto`（推荐）、`ipv4`、`ipv6`、`none` | |
| `portBindingBehavior` | 仅限基于 Linux 的容器 | 定义端口绑定限制和默认行为,允许管理员控制用户如何从容器公开端口。选项：`default-port-binding`、`default-local-port-binding`、`local-only-port-binding` | Docker Desktop 版本 4.52 及更高版本。 |

有关更多信息,请参阅[网络](/desktop/features/networking/#networking-mode-and-dns-behaviour-for-mac-and-windows)。

### AI 设置

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `enableInference` | | 将 `enableInference` 设置为 `true` 会启用 [Docker Model Runner](/ai/model-runner/)。 | |
| `enableInferenceTCP` | | 启用主机端 TCP 支持。此设置需要首先启用 Docker Model Runner 设置。 | |
| `enableInferenceTCPPort` | | 指定公开的 TCP 端口。此设置需要首先启用 Docker Model Runner 和启用主机端 TCP 支持设置。 | |
| `enableInferenceCORS` | | 指定允许的 CORS 源。空字符串拒绝所有,`*` 接受所有,或逗号分隔的值列表。此设置需要首先启用 Docker Model Runner 和启用主机端 TCP 支持设置。 | |
| `enableInferenceGPUVariant` | 仅限 Windows | 将 `enableInferenceGPUVariant` 设置为 `true` 会启用 GPU 支持的推理。为此所需的附加组件不随 Docker Desktop 一起提供,因此它们将被下载到 `~/.docker/bin/inference`。 | |

### 测试版功能

> [!IMPORTANT]
>
> 对于 Docker Desktop 版本 4.41 及更早版本,其中一些设置位于 **Features in development** 页面的 **Experimental features** 选项卡下。

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `allowBetaFeatures` | | 如果 `value` 设置为 `true`,则启用测试版功能。 | |
| `enableDockerAI` | | 控制是否启用 [Gordon](/ai/gordon/)。接受 `true`/`false` 或 Business 层选项（`"Disabled"`、`"Enabled"`、`"Always Enabled"`）。 | |
| `enableDockerMCPToolkit` | | 如果 `allowBetaFeatures` 为 true,将 `enableDockerMCPToolkit` 设置为 `true` 会默认启用 [MCP Toolkit 功能](/ai/mcp-catalog-and-toolkit/toolkit)。您可以独立于 `allowBetaFeatures` 设置控制此设置。 | |
| `allowExperimentalFeatures` | | 如果 `value` 设置为 `true`,则启用实验性功能。 | |

### 增强容器隔离

| 参数 | 操作系统 | 描述 | 版本 |
| :--- | -------- | :--- | ---- |
| `enhancedContainerIsolation` | | 如果 `value` 设置为 true,Docker Desktop 通过 Linux 用户命名空间以非特权方式运行所有容器,防止它们修改 Docker Desktop VM 内的敏感配置,并使用其他高级技术来隔离它们。有关更多信息,请参阅[增强容器隔离](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)。 | |
| &nbsp; &nbsp; &nbsp; &nbsp;`dockerSocketMount` | | 默认情况下,增强容器隔离会阻止将 Docker Engine socket 绑定挂载到容器中（例如,`docker run -v /var/run/docker.sock:/var/run/docker.sock ...`）。这允许您以受控方式放宽此限制。有关更多信息,请参阅 [ECI 配置](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/config)。 | |
| &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; `imageList` | | 指示允许哪些容器映像绑定挂载 Docker Engine socket。 | |
| &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; `commandList` | | 限制容器可以通过绑定挂载的 Docker Engine socket 发出的命令。 | |
