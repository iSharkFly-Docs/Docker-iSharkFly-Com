---
title: 虚拟机管理器
description: 了解 Docker Desktop 的虚拟机管理器选项,包括适用于 Mac、Windows 和 Linux 的 Docker VMM
---

# 虚拟机管理器

Docker Desktop 支持多个虚拟机管理器(VMM)来为运行容器的 Linux VM 提供支持。可用选项取决于您的平台。

## Docker VMM

> **要求:** Docker Desktop 4.86 或更高版本

Docker VMM 是一个为容器优化的虚拟机管理器。从 Docker Desktop 4.86 开始,它使用 Docker 自己的 VMM 实现,而不是在 Mac 上版本 4.35 到 4.85 中使用的 `libkrun`。专为容器工作负载构建,Docker VMM:

- 当容器不活动时将空闲内存返回给主机,因此 Docker Desktop 不会占用未使用的 RAM
- 改进容器和主机之间的文件 I/O,减少编辑-编译-测试循环中的延迟
- 减少引擎和容器启动时间

由于 Docker 控制虚拟化层,因此可以以第三方后端无法实现的方式对其进行监控和管理。在 Windows 上,Docker VMM 提供了 WSL 2 的稳定替代方案,在容器环境和主机之间提供真正的 VM 边界。

### 要求

- Mac:Apple silicon。有关更多信息,请参阅[在 Mac 上安装 Docker Desktop](/desktop/setup/install/mac-install)。
- Windows:x86_64(不支持 Arm),并启用 Windows Hypervisor Platform 和 Virtual Machine Platform 功能。有关更多信息,请参阅[在 Windows 上安装 Docker Desktop](/desktop/setup/install/windows-install)。
- Linux:Docker Desktop 4.98 或更高版本,以及 KVM 访问权限。有关更多信息,请参阅[在 Linux 上安装 Docker Desktop](/desktop/setup/install/linux/)。

### 切换到 Docker VMM

Docker VMM 至少需要为 Docker Linux VM 分配 4 GB 内存。如果您分配的内存少于此值,Docker Desktop 会要求您确认,然后为您将分配提高到 4 GB。

<Tabs :tabs="[{label:'Mac (Apple Silicon)',value:'Mac (Apple Silicon)'},{label:'Windows',value:'Windows'},{label:'Linux',value:'Linux'}]">

<TabItem value="Mac (Apple Silicon)">

1. 转到 **Settings** > **General** > **Virtual Machine Manager**。
2. 选择 **Docker VMM**。
3. 选择 **Apply & restart**(应用并重启)。

如果您之前选择了 Docker VMM,运行哪个引擎取决于您的版本:

- Docker Desktop 4.35 到 4.85 由 `libkrun` 支持
- Docker Desktop 4.86 及更高版本使用 Docker 自己的 VMM 实现

如果您从版本 4.35 开始升级,您的设置将被保留,Docker Desktop 会在重启时自动切换到新的 Docker VMM。

</TabItem>

<TabItem value="Windows">

1. 转到 **Settings** > **General** > **Virtual Machine Manager**。
2. 选择 **Docker VMM**。
3. 选择 **Apply & restart**(应用并重启)。

所有用户安装程序在您选择 Docker VMM 时会启用所需的 Windows 功能。每用户安装无法执行此操作,因此如果尚未启用,管理员需要启用 Windows Hypervisor Platform。为此,请从管理员 PowerShell 提示符运行以下命令,然后重启 Windows:

```powershell
Enable-WindowsOptionalFeature -Online -FeatureName HypervisorPlatform -All
```

还必须在 BIOS 或 UEFI 设置中启用硬件虚拟化。如果您在虚拟机内运行 Docker Desktop,主机必须公开嵌套虚拟化。

要切换回去,请在相同设置中选择 **WSL 2** 或在所有用户安装上选择 **Hyper-V**。您的镜像、容器和卷不会在 VMM 之间移动。有关更多信息,请参阅[镜像、容器和磁盘](#images-containers-and-disk)。

使用 Docker VMM,Docker CLI 可以在 PowerShell 中工作。它也可以在 WSL 发行版中工作,但有一些限制。有关更多信息,请参阅[使用 Docker VMM 从 WSL 发行版使用 Docker](/desktop/features/wsl/#use-docker-from-wsl-distributions-with-docker-vmm)。

</TabItem>

<TabItem value="Linux">

Docker VMM 在 Linux 上可用,需要 Docker Desktop 4.98 及更高版本。

1. 转到 **Settings** > **General** > **Virtual Machine Manager**。
2. 选择 **Docker VMM**。
3. 选择 **Apply & restart**(应用并重启)。

</TabItem>

</Tabs>

### 已知问题

- 切换到 Docker VMM 后可能需要重启 Docker Desktop。
- 在 Windows 上,当容器绑定挂载未共享的目录时,Docker Desktop 会要求您共享它。如果您拒绝,您会看到 `not shared from the host` 错误。要共享目录,请转到 **Settings** > **Resources** > **File sharing** 并添加它。
- 在 Mac 和 Linux 上,要在容器中使用默认共享目录之外的目录,请在 **Settings** > **Resources** > **File sharing** 下添加它。

#### 仅限 Mac

- Docker VMM 目前不支持 Rosetta,因此 amd64 架构的模拟速度很慢。Docker 正在探索潜在的解决方案。
- 某些数据库(例如 MongoDB 和 Cassandra)在使用 virtiofs 与 Docker VMM 时可能会失败。预计此问题将在未来版本中解决。

#### 仅限 Windows

- 如果在 Docker Desktop 运行时连接驱动器,则必须在 **Settings** > **Resources** > **File sharing** 中添加它并选择 **Apply & restart**(应用并重启),然后容器才能使用它。接受该驱动器的文件共享提示是不够的。
- 如果套接字的完整 Windows 路径超过 107 字节,则在绑定挂载目录中创建 Unix 域套接字会失败并显示 `EINVAL` 错误。

## Linux 的替代 VMM

### QEMU

QEMU 是 Linux 上的默认 VMM。它使用 KVM 运行 Docker Desktop VM。

## Mac 的替代 VMM

### Apple Virtualization framework

Apple Virtualization framework 是在 Mac 上管理虚拟机的稳定且完善的选项。多年来,它一直是许多 Mac 用户的可靠选择。

### HyperKit(旧版)适用于基于 Intel 的 Mac

> [!NOTE]
>
> HyperKit 已弃用。Docker 建议切换到 Apple Virtualization framework。

HyperKit 是适用于基于 Intel 的 Mac 的旧版虚拟化选项。Docker 建议切换到现代替代方案以获得更好的性能并为您的设置做好未来准备。

## Windows 的替代 VMM

### WSL 2

WSL 2(Windows Subsystem for Linux 2)是 Docker Desktop 的默认 Windows 后端。它在轻量级 VM 中运行完整的 Linux 内核,并与 Windows 主机文件系统和网络紧密集成。WSL 2 在每用户和所有用户安装模式下都可用,不需要管理员权限。

有关更多信息,请参阅 [Docker Desktop WSL 2 后端](/desktop/features/wsl/)。

### Hyper-V

Hyper-V 是 Windows 的原生管理程序。它在完全隔离的虚拟机中运行 Docker Linux VM,在容器环境和 Windows 主机之间提供强边界。Hyper-V 仅在所有用户安装模式下可用,并需要管理员权限。

### 比较 Docker VMM 与 WSL 2 和 Hyper-V

Docker VMM 专为运行容器而设计,与 Windows 上的其他 VMM 相比,它可以提供一些优势:

- Docker Engine 和容器的启动速度更快。
- 空闲时内存使用更少,未使用的内存返回给 Windows。
- 通过绑定挂载更快地访问 Windows 驱动器上的文件,例如大型仓库中的 Git 操作。
- 容器和主机之间的网络连接更快。
- 提高稳定性,因为 Docker 控制运行容器的整个虚拟化层。

与 WSL 2 不同,Docker VMM 在自己的 VM 中运行您的容器,与您的 WSL 发行版分离,因此更新或重启 WSL 不会影响它们。您的容器也只能访问您选择共享的 Windows 文件夹。

Docker VMM 也不需要管理员权限、特权助手服务或 `docker-users` 组成员身份即可运行,并且它在 Windows Home 和每用户安装中可用。

下表总结了 Docker VMM 与 WSL 2 和 Hyper-V 的区别:

|                                    | WSL 2                                             | Hyper-V                                       | Docker VMM                                    |
| ---------------------------------- | ------------------------------------------------- | --------------------------------------------- | --------------------------------------------- |
| 安装模式                  | 每用户或所有用户                             | 仅所有用户                                | 每用户或所有用户                         |
| Windows Home                       | 支持                                         | 不支持                                 | 支持                                     |
| `docker-users` 组成员身份    | 仅在启用 hosts 文件更新时            | 必需                                      | 不需要                                  |
| 运行 Linux VM 使用             | WSL 2 实用程序 VM                              | Hyper-V                                       | Windows Hypervisor Platform                   |
| CPU、内存和交换限制       | 在 `.wslconfig` 中设置                               | 在 **Settings** > **Resources** 中设置           | 在 **Settings** > **Resources** 中设置           |
| WSL 发行版中的 Docker        | 完整 WSL 集成                              | 不可用                                 | 仅 Docker CLI                               |
| GPU 直通(`--gpus`)         | 支持,使用 NVIDIA GPU                       | 不支持                                 | 不支持                                 |

#### WSL 发行版的内存和 CPU

使用 WSL 2 引擎,Docker Desktop 在与其他 WSL 发行版相同的 WSL 2 VM 中运行,因此它们共享来自 [`.wslconfig` 文件](https://learn.microsoft.com/en-us/windows/wsl/wsl-config#configure-global-options-with-wslconfig)的一组内存和 CPU 限制。

使用 Docker VMM,与 Hyper-V 一样,Docker Desktop 在自己的 VM 中运行,与 WSL 分离。如果您还使用 WSL 发行版,则两个 Linux VM 同时运行,每个都有自己的限制:

- Docker VMM 使用 **Settings** > **Resources** > **Advanced** 中的 **CPU limit**(CPU 限制)、**Memory limit**(内存限制)和 **Swap**(交换)设置。
- 您的 WSL 发行版继续使用 `.wslconfig` 文件中的限制。

设置其中任何一个时,请考虑另一个,以便两个 VM 和 Windows 本身都有足够的内存。

#### 文件共享

使用 WSL 2 引擎,容器可以绑定挂载任何 Windows 路径以及 WSL 发行版内的文件,无需任何设置。

使用 Docker VMM,容器只能绑定挂载 **Settings** > **Resources** > **File sharing** 中列出的目录。在您添加之前,此列表为空。Docker VMM 将目录添加到正在运行的 VM,因此您无需重启 Docker Desktop。Hyper-V 使用相同的共享目录列表。

Docker VMM 无法绑定挂载存储在 WSL 发行版内的文件,例如 `\\wsl.localhost\` 下的路径。将绑定挂载到容器中的项目保留在 Windows 驱动器上。

#### WSL 发行版

使用 Docker VMM,您可以从 WSL 2 发行版使用 Docker CLI,但不能使用完整的 WSL 集成。`docker` 和 `docker compose` 无需任何设置即可工作,但发行版中没有 Docker 套接字,并且您只能绑定挂载存储在 Windows 驱动器上的文件。**Settings** > **Resources** 中的 **WSL integration**(WSL 集成)页面仅适用于 WSL 2 引擎。有关更多信息和其他限制,请参阅[使用 Docker VMM 从 WSL 发行版使用 Docker](/desktop/features/wsl/#use-docker-from-wsl-distributions-with-docker-vmm)。

#### 网络

**Add the \*.docker.internal names to the host's /etc/hosts file**(将 \*.docker.internal 名称添加到主机的 /etc/hosts 文件)设置仅在 WSL 2 引擎中可用。

#### GPU 访问

使用 `--gpus` 对容器进行 GPU 直通仅在 WSL 2 引擎中可用。如果您的容器需要访问 NVIDIA GPU,请使用 WSL 2。有关更多信息,请参阅 [GPU 支持](/desktop/features/gpu)。

#### 镜像、容器和磁盘

每个 VMM 将其数据存储在单独的磁盘镜像中。使用一个 VMM 创建的镜像、容器和卷在另一个 VMM 中不可用。切换 VMM 时,来自先前 VMM 的数据会保留在磁盘上,如果切换回来,则再次可用。

默认情况下,Docker VMM 将其磁盘镜像存储在 `%LOCALAPPDATA%\Docker\vm-data` 中。要移动它,请转到 **Settings** > **Resources** > **Advanced** 并更改 **Disk image location**(磁盘镜像位置)。
