---
title: 了解 Windows 的权限要求
description: 了解 Docker Desktop for Windows 的权限要求
---

# 了解 Windows 的权限要求

本页包含有关在 Windows 上运行和安装 Docker Desktop 的权限要求、特权助手进程 `com.docker.service` 的功能以及采用这种方法的原因的信息。

它还澄清了以 `root` 身份运行容器与在主机上拥有 `Administrator` 访问权限之间的区别，以及 Docker 引擎和 Windows 容器的权限。

Windows 上的 Docker Desktop 在设计时考虑了安全性。仅在绝对必要时才需要管理员权限。

## 权限要求

安装和运行 Docker Desktop 所需的权限取决于你使用的[安装模式](/desktop/setup/install/windows-install#installation-modes)。
 
### 每用户安装
 
在每用户模式下，Docker Desktop 安装到 `%LOCALAPPDATA%\Programs\DockerDesktop` 并仅写入当前用户注册表键（`HKCU`）。这意味着:
 
- 安装或更新 Docker Desktop 不需要管理员权限。
- 安装后，可以在没有管理员权限的情况下运行 Docker Desktop。
- **Settings** 中标记为 **Requires password** 的某些设置仍然需要提升权限。当你更改其中一项设置并选择 **Apply** 时，Docker Desktop 会打开 UAC 提示以获取管理员访问权限。
 
每用户安装不会自动安装特权助手服务 `com.docker.service`。因此，依赖它的功能（例如 Hyper-V 后端和 Windows 容器）不可用。Docker VMM 在每用户模式下可用，不需要特权助手。对于大多数用户，WSL 2 或 Docker VMM 后端涵盖了大多数用例。
 
### 全用户安装
 
在全用户模式下，Docker Desktop 安装到 `C:\Program Files\Docker\Docker` 并写入本地机器注册表键（`HKLM`）。这两个位置都需要管理员权限才能修改，因此:
 
- 安装和更新 Docker Desktop 需要管理员权限。
- 在安装时，你会收到一个 UAC 提示，该提示允许安装特权助手服务 `com.docker.service`。
- 安装后，可以在没有管理员权限的情况下运行 Docker Desktop。
 
在没有特权助手的情况下运行 Docker Desktop 不要求用户具有 `docker-users` 组成员资格。但是，某些需要特权操作的功能将有此要求。
 
如果你执行了安装，你会自动添加到 `docker-users` 组，但其他用户必须手动添加。这允许管理员控制谁可以访问需要更高权限的功能，例如创建和管理 Hyper-V VM，或使用 Windows 容器。
 
当 Docker Desktop 启动时，会创建所有非特权命名管道，以便只有以下用户可以访问它们:
- 启动 Docker Desktop 的用户。
- 本地 `Administrators` 组的成员。
- `LOCALSYSTEM` 帐户。
 
### 始终需要提升权限的操作
 
无论安装模式如何，以下操作都需要管理员权限。
 
- 首次启用 WSL 2: 必须在机器上启用 WSL 2，Docker Desktop 才能运行。这是每台机器一次性的操作。一旦启用 WSL 2，就不需要在后续的 Docker Desktop 安装或更新中再次启用它。
- 标记为 **Requires password** 的设置: 某些 Docker Desktop 设置会影响系统级配置，需要管理员凭据才能应用。这些设置清楚地标记为 **Requires password**。当你更改其中一项设置并选择 **Apply** 时，Docker Desktop 会提示你输入管理员凭据。

## 特权助手

Docker Desktop 需要执行一组有限的特权操作，这些操作由特权助手进程 `com.docker.service` 执行。这种方法允许，根据最小权限原则，仅将 `Administrator` 访问权限用于绝对必要的操作，同时仍然能够作为非特权用户使用 Docker Desktop。

> [!NOTE]
>
> `com.docker.service` 仅在全用户安装模式下安装。它不在每用户安装中使用，每用户安装依赖于 WSL 2 或 Docker VMM 后端，不支持 Hyper-V 或 Windows 容器。

特权助手 `com.docker.service` 是一个 Windows 服务，在后台以 `SYSTEM` 权限运行。它在命名管道 `//./pipe/dockerBackendV2` 上侦听。开发人员运行 Docker Desktop 应用程序，该应用程序连接到命名管道并向服务发送命令。此命名管道受到保护，只有属于 `docker-users` 组的用户才能访问它。

该服务执行以下功能:
- 确保在 Win32 hosts 文件中定义了 `kubernetes.docker.internal`。定义 DNS 名称 `kubernetes.docker.internal` 允许 Docker 与容器共享 Kubernetes 上下文。
- 确保在 Win32 hosts 文件中定义了 `host.docker.internal` 和 `gateway.docker.internal`。它们指向主机本地 IP 地址，并允许应用程序使用相同的名称从主机本身或容器解析主机 IP。
- 创建 Hyper-V VM `"DockerDesktopVM"` 并管理其生命周期 - 启动、停止和销毁它。VM 名称在服务代码中是硬编码的，因此该服务不能用于创建或操作任何其他 VM。
- 移动 VHDX 文件或文件夹。
- 启动和停止 Windows Docker 引擎并查询它是否正在运行。
- 删除所有 Windows 容器数据文件。
- 检查是否启用了 Hyper-V。
- 检查引导加载程序是否激活了 Hyper-V。
- 检查所需的 Windows 功能是否已安装和启用。
- 执行健康检查并检索服务本身的版本。
- 安全缓存注册表访问管理策略，该策略对开发人员是只读的。（适用于版本 4.88.0 及更早版本）

服务启动模式取决于选择的容器引擎，对于 WSL，取决于是否需要在 Win32 hosts 文件中维护 `host.docker.internal` 和 `gateway.docker.internal`。这由设置页面中 `Use the WSL 2 based engine` 下的设置控制。设置后，WSL 引擎的行为与 Hyper-V 相同。所以:
- 对于 Windows 容器或 Hyper-v Linux 容器，服务在系统启动时启动并一直运行，即使 Docker Desktop 未运行。这是必需的，以便你可以在没有管理员权限的情况下启动 Docker Desktop。
- 对于 WSL2 Linux 容器，该服务不是必需的，因此在系统启动时不会自动运行。当你切换到 Windows 容器或 Hyper-V Linux 容器，或选择在 Win32 hosts 文件中维护 `host.docker.internal` 和 `gateway.docker.internal` 时，会出现 UAC 提示，要求你接受特权操作以启动服务。如果接受，服务将启动并设置为在下次 Windows 启动时自动启动。

## 容器在 Linux VM 中以 root 身份运行

Linux Docker 守护程序和容器在 Docker 管理的最小、特殊用途的 Linux VM 中运行。它是不可变的，因此你无法扩展它或更改已安装的软件。这意味着，尽管容器默认以 `root` 身份运行，但这不允许更改 VM，也不会授予对 Windows 主机的 `Administrator` 访问权限。Linux VM 充当安全边界并限制可以从主机访问的资源。文件共享使用用户空间制作的文件服务器，从主机绑定挂载到 Docker 容器中的任何目录仍然保留其原始权限。容器无法访问除明确共享的文件之外的任何主机文件。

## 增强容器隔离

此外，Docker Desktop 支持[增强容器隔离模式](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)（ECI），仅适用于 Business 客户，可在不影响开发人员工作流程的情况下进一步保护容器。

ECI 自动在 Linux 用户命名空间内运行所有容器，这样容器中的 root 就会映射到 Docker Desktop VM 内的非特权用户。ECI 使用这种和其他高级技术在 Docker Desktop Linux VM 中进一步保护容器，使它们与 Docker 守护程序和 VM 内运行的其他服务进一步隔离。

## Windows 容器

> [!WARNING]
>
> 启用 Windows 容器具有重要的安全含义。

> [!NOTE]
>
> 仅在全用户安装模式下支持 Windows 容器。在每用户安装 Docker Desktop 时不可用。请参阅[安装模式](/desktop/setup/install/windows-install#installation-modes)。

与在 VM 中运行的 Linux Docker 引擎和容器不同，Windows 容器是使用操作系统功能实现的，并直接在 Windows 主机上运行。如果你在安装期间启用 Windows 容器，容器内用于管理的 `ContainerAdministrator` 用户就是主机上的本地管理员。在安装期间启用 Windows 容器使得 `docker-users` 组的成员能够提升为主机上的管理员。对于不希望其开发人员运行 Windows 容器的组织，可以使用 `--no-windows-containers` 安装程序标志来禁用其使用。

## 网络

对于网络连接，Docker Desktop 使用用户空间进程（`vpnkit`），它从启动它的用户继承约束，如防火墙规则、VPN、HTTP 代理属性等。
