---
title: Docker Desktop 故障排除主题
description: 探索 Docker Desktop 的常见故障排除主题
outline:
  - 2
  - 3
---

# Docker Desktop 故障排除主题

> [!TIP]
>
> 如果您在故障排除中找不到解决方案，请浏览 GitHub 仓库或[创建新问题](https://github.com/docker/desktop-feedback)。

## 所有平台的主题

### 证书设置不正确

#### 错误消息

在使用 `docker run` 尝试从仓库拉取时，您可能会遇到以下错误：

```console
Error response from daemon: Get http://192.168.203.139:5858/v2/: malformed HTTP response "\x15\x03\x01\x00\x02\x02"
```

此外，来自仓库的日志可能显示：

```console
2017/06/20 18:15:30 http: TLS handshake error from 192.168.203.139:52882: tls: client didn't provide a certificate
2017/06/20 18:15:30 http: TLS handshake error from 192.168.203.139:52883: tls: first record does not look like a TLS handshake
```

#### 可能的原因

- Docker Desktop 忽略不安全仓库下列出的证书。
- 客户端证书不会发送到不安全的仓库，导致握手失败。

#### 解决方案

- 确保您的仓库配置了有效的 SSL 证书。
- 如果您的仓库是自签名的，请通过将证书添加到 Docker 的证书目录（Linux 上为 /etc/docker/certs.d/）来配置 Docker 信任该证书。
- 如果问题仍然存在，请检查您的 Docker 守护进程配置并启用 TLS 身份验证。

### Docker Desktop 的 UI 显示为绿色、扭曲或有视觉伪影

#### 原因

Docker Desktop 默认使用硬件加速图形，这可能会导致某些 GPU 出现问题。

#### 解决方案

禁用硬件加速：

1. 编辑 Docker Desktop 的 `settings-store.json` 文件。您可以在以下位置找到此文件：

   - Mac: `~/Library/Group Containers/group.com.docker/settings-store.json`
   - Windows: `C:\Users\[USERNAME]\AppData\Roaming\Docker\settings-store.json`
   - Linux: `~/.docker/desktop/settings-store.json`

1. 添加以下条目：

   ```JSON
   "disableHardwareAcceleration": "always"
   ```

1. 保存文件并重新启动 Docker Desktop。

### 使用挂载卷时出现运行时错误，表示找不到应用程序文件、拒绝访问卷挂载或服务无法启动

#### 原因

如果您的项目目录位于主目录（`/home/<user>`）之外，Docker Desktop 需要文件共享权限才能访问它。

#### 解决方案

在 Mac 和 Linux 版 Docker Desktop 中启用文件共享：

1. 导航到**设置**，选择**资源**，然后选择**文件共享**。
1. 添加包含 Dockerfile 和卷挂载路径的驱动器或文件夹。

在 Windows 版 Docker Desktop 中启用文件共享：

1. 从**设置**中选择**共享文件夹**。
1. 共享包含 Dockerfile 和卷挂载路径的文件夹。

### `port already allocated` 错误

#### 错误消息

启动容器时，您可能会看到如下错误：

```text
Bind for 0.0.0.0:8080 failed: port is already allocated
```

或

```text
listen tcp:0.0.0.0:8080: bind: address is already in use
```

#### 原因

- 系统上的另一个应用程序已在使用指定的端口。
- 先前运行的容器未正确停止，仍然绑定到该端口。

#### 解决方案

要发现此软件的身份，可以：
- 使用 `resmon.exe` GUI，选择**网络**，然后选择**监听端口**
- 在 PowerShell 中，使用 `netstat -aon | find /i "listening "` 来发现当前使用该端口的进程的 PID（PID 是最右侧列中的数字）。

然后，决定是关闭其他进程，还是在您的 Docker 应用程序中使用不同的端口。

## Mac 主题

### 升级需要管理员权限

#### 原因

在 Mac 上，没有管理员权限的用户无法从 Docker Desktop 仪表板执行应用内升级。

#### 解决方案

> [!IMPORTANT]
>
> 升级前不要卸载当前版本。这样做会删除所有本地 Docker 容器、镜像和卷。

要升级 Docker Desktop：

- 请管理员在现有版本上安装较新版本。
- 如果适合您的设置，请使用 [`--user` 安装标志](/desktop/setup/install/mac-install#security-and-access)。

### 持续通知告诉我某个应用程序已更改我的 Desktop 配置

#### 原因

您收到此通知是因为配置完整性检查功能检测到第三方应用程序已更改您的 Docker Desktop 配置。这通常是由于符号链接不正确或缺失而发生的。该通知确保您知道这些更改，以便您可以查看和修复任何潜在问题以保持系统可靠性。

打开通知会显示一个弹出窗口，提供有关检测到的完整性问题的详细信息。

#### 解决方案

如果您选择忽略通知，它只会在下次 Docker Desktop 启动时再次显示。如果您选择修复配置，则不会再次提示您。

如果您想关闭配置完整性检查通知，请导航到 Docker Desktop 的设置，在**常规**选项卡中清除**自动检查配置**设置。

### 退出应用程序后 `com.docker.vmnetd` 仍在运行

特权辅助进程 `com.docker.vmnetd` 由 `launchd` 启动并在后台运行。除非 `Docker.app` 连接到它，否则该进程不会消耗任何资源，因此可以安全地忽略它。

### 检测到不兼容的 CPU

#### 原因

Docker Desktop 需要支持虚拟化的处理器（CPU），更具体地说，需要支持 [Apple Hypervisor 框架](https://developer.apple.com/library/mac/documentation/DriversKernelHardware/Reference/Hypervisor/)。

#### 解决方案

检查：

 - 您已为您的架构安装了正确的 Docker Desktop
 - 您的 Mac 支持 Apple 的 Hypervisor 框架。要检查您的 Mac 是否支持 Hypervisor 框架，请在终端窗口中运行以下命令。

   ```console
   $ sysctl kern.hv_support
   ```

   如果您的 Mac 支持 Hypervisor 框架，该命令会打印 `kern.hv_support: 1`。

   如果不支持，该命令会打印 `kern.hv_support: 0`。

另请参阅 Apple 文档中的 [Hypervisor Framework Reference](https://developer.apple.com/library/mac/documentation/DriversKernelHardware/Reference/Hypervisor/) 和 Docker Desktop [Mac 系统要求](/desktop/setup/install/mac-install#system-requirements)。

### Docker.app 已损坏且无法打开

#### 原因

此问题是由于拖放安装过程中的非原子复制引起的。当您从 DMG 文件中拖放 `Docker.app` 时，如果另一个应用程序（如 VS Code）通过符号链接调用 Docker CLI，复制操作可能会被中断，导致应用程序处于部分复制状态，Gatekeeper 会将其标记为"已损坏"。

#### 解决方案

1. 退出第三方软件

   关闭可能在后台调用 Docker 的任何应用程序：

   - Visual Studio Code 和其他 IDE
   - 终端应用程序
   - 代理应用程序或开发工具
   - 任何使用 Docker CLI 的脚本或进程

1. 删除任何部分安装：

   1. 将 `/Applications/Docker.app` 移至废纸篓并清空废纸篓。
   2. 如果您使用了 DMG 安装程序，请弹出并重新挂载 Docker DMG。

1. 重新安装 Docker Desktop

   按照 [Mac 安装指南](/desktop/setup/install/mac-install)中的说明重新安装 Docker Desktop。

如果在执行恢复步骤后继续看到"已损坏"对话框：

   1. 使用终端收集诊断信息。按照[从终端诊断](/desktop/troubleshoot-and-support/troubleshoot/#diagnose-from-the-terminal)中的说明进行操作。

   - 记下运行诊断后在终端中显示的诊断 ID。

   1. 获取帮助：
      - 如果您有付费 Docker 订阅，请[联系支持](/support/)并包含您的诊断 ID
      - 对于社区用户，请[在 GitHub 上打开问题](https://github.com/docker/desktop-feedback)并包含您的诊断 ID

为避免将来出现此问题：

- 如果您的组织允许，请通过应用内更新流程更新 Docker Desktop
- 在通过 DMG 安装程序拖放方式安装 Docker Desktop 之前，请始终退出使用 Docker 的应用程序
- 在托管环境中，使用 PKG 安装而不是 DMG 拖放
- 保持安装程序卷挂载，直到安装完成

### 容器无法访问本地网络上的设备

容器可以访问互联网，但无法访问本地网络（LAN）上的其他设备，例如 NAS、打印机或 `192.168.x.x` 地址的另一台计算机。设备本身可以访问它们。

#### 原因

Docker Desktop 没有 Mac **本地网络**权限。Mac 然后阻止容器流量到本地网络上的设备（包括您的路由器），而到互联网的流量仍然有效。

#### 解决方案

要为 Docker Desktop 授予本地网络权限：

1. 在您的设备上，打开**系统设置** > **隐私与安全** > **本地网络**。
2. 打开 **Docker**。

更改立即生效，无需重新启动 Docker Desktop。

## Windows 主题

### 安装防病毒软件时 Docker Desktop 无法启动

#### 原因

某些防病毒软件可能与 Hyper-V 和 Microsoft Windows 构建不兼容。冲突通常发生在 Windows 更新之后，表现为来自 Docker 守护进程的错误响应和 Docker Desktop 启动失败。

#### 解决方案

作为临时解决方法，请卸载防病毒软件，或将 Docker 添加到防病毒软件的排除/异常中。

某些防病毒软件（如 Avast）也有自己的硬件辅助虚拟化或强化模式，该模式声称对 Hyper-V 拥有独占访问权限，这会阻止 Docker Desktop 和 WSL 使用它。如果您的 Docker Desktop 启动失败包含错误，例如 `Wsl/Service/RegisterDistro/CreateVm/HCS/ERROR_NOT_SUPPORTED`，请在防病毒软件中禁用此功能。例如，在 Avast 中，转到**菜单** > **设置** > **故障排除**，并清除**启用硬件辅助虚拟化**。

### 共享卷数据目录的权限错误

#### 原因

从 Windows 共享文件时，Docker Desktop 将[共享卷](/desktop/settings-and-maintenance/settings#file-sharing)的权限设置为默认值 [0777](https://chmodcommand.com/chmod-0777/)（`user` 和 `group` 的 `read`、`write`、`execute` 权限）。

共享卷的默认权限不可配置。

#### 解决方案

如果您正在使用需要不同权限的应用程序，可以：
 - 使用非主机挂载的卷
 - 找到一种方法使应用程序与默认文件权限一起工作

### 意外的语法错误，对容器中的文件使用 Unix 样式的行尾

#### 原因

Docker 容器期望 Unix 样式的行尾 `\n`，而不是 Windows 样式：`\r\n`。这包括在命令行引用的用于构建的文件以及 Docker 文件中 RUN 命令中的文件。

在使用 Windows 工具编写文件（如 shell 脚本）时请记住这一点，默认情况下可能是 Windows 样式的行尾。这些命令最终会传递给基于 Unix 的容器内的 Unix 命令（例如，传递给 `/bin/sh` 的 shell 脚本）。如果使用 Windows 样式的行尾，`docker run` 会因语法错误而失败。

#### 解决方案

 - 使用以下命令将文件转换为 Unix 样式的行尾：
   
   ```console
   $ dos2unix script.sh
   ```
- 在 VS Code 中，将行尾设置为 `LF`（Unix）而不是 `CRLF`（Windows）。

### Windows 上的路径转换错误

#### 原因

与 Linux 不同，Windows 需要显式的路径转换才能进行卷挂载。

在 Linux 上，系统负责将一个路径挂载到另一个路径。例如，当您在 Linux 上运行以下命令时：

```console
$ docker run --rm -ti -v /home/user/work:/work alpine
```

它会向目标容器添加一个 `/work` 目录以镜像指定的路径。

#### 解决方案

更新源路径。例如，如果您使用的是传统 Windows shell（`cmd.exe`），您可以使用以下命令：

```console
$ docker run --rm -ti -v C:\Users\user\work:/work alpine
```

这会启动容器并确保卷变得可用。这是可能的，因为 Docker Desktop 检测到 Windows 样式的路径并提供适当的转换来挂载目录。

Docker Desktop 还允许您使用 Unix 样式的路径转换为适当的格式。例如：

```console
$ docker run --rm -ti -v /c/Users/user/work:/work alpine ls /work
```

### Docker 命令在 Git Bash 中失败

#### 错误消息

```console
$ docker run --rm -ti -v C:\Users\user\work:/work alpine
docker: Error response from daemon: mkdir C:UsersUserwork: Access is denied.
```

```console
$ docker run --rm -ti -v $(pwd):/work alpine
docker: Error response from daemon: OCI runtime create failed: invalid mount {Destination:\Program Files\Git\work Type:bind Source:/run/desktop/mnt/host/c/Users/user/work;C Options:[rbind rprivate]}: mount destination \Program Files\Git\work not absolute: unknown.
```

#### 原因

Git Bash（或 MSYS）在 Windows 上提供类似 Unix 的环境。这些工具对命令行应用自己的预处理。

这会影响 `$(pwd)`、冒号分隔的路径和波浪号（`~`）

此外，`\` 字符在 Git Bash 中具有特殊含义。

#### 解决方案

 - 临时禁用 Git Bash 路径转换。例如，使用 MSYS 路径转换禁用运行命令：
    ```console
    $ MSYS_NO_PATHCONV=1 docker run --rm -ti -v $(pwd):/work alpine
    ```
 - 使用正确的路径格式：
    - 使用双斜杠（`\\` `//`）而不是单斜杠（`\` `/`）。
    - 如果引用 `$(pwd)`，请添加额外的 `/`：

脚本的可移植性不受影响，因为 Linux 将多个 `/` 视为单个条目。

### Docker Desktop 因虚拟化不工作而失败

#### 错误消息

典型的错误消息是"Docker Desktop - Unexpected WSL error"，提及错误代码 `Wsl/Service/RegisterDistro/CreateVm/HCS/HCS_E_HYPERV_NOT_INSTALLED` 或 `Wsl/Service/RegisterDistro/CreateVm/HCS/ERROR_NOT_SUPPORTED`。手动执行 `wsl` 命令也会失败并显示相同的错误代码。

#### 原因

- BIOS 中禁用了虚拟化设置。
- 缺少 Windows Hyper-V 或 WSL 2 组件。

请注意，某些第三方软件（如 Android 模拟器）会在安装时禁用 Hyper-V。

#### 解决方案

您的机器必须具有以下功能才能使 Docker Desktop 正常工作：

##### WSL 2 和 Windows Home

1. 虚拟机平台
1. [Windows Subsystem for Linux](https://docs.microsoft.com/en-us/windows/wsl/install-win10)
1. [在 BIOS 中启用虚拟化](https://support.microsoft.com/en-gb/windows/enable-virtualization-on-windows-c5578302-6e43-4b4b-a449-8ced115f58e1)
   请注意，许多 Windows 设备已启用虚拟化，因此这可能不适用。
1. Windows 启动时启用 Hypervisor

![WSL 2 enabled](/assets/desktop/images/wsl2-enabled.png)

必须能够无错误地运行 WSL 2 命令，例如：

```console
PS C:\users\> wsl -l -v
  NAME              STATE           VERSION
* Ubuntu            Running         2
  docker-desktop    Stopped         2
PS C:\users\> wsl -d docker-desktop echo WSL 2 is working
WSL 2 is working
```

如果功能已启用但命令不工作，请首先检查[必须打开虚拟化](#virtualization-must-be-turned-on)，然后如果需要，[在 Windows 启动时启用 Hypervisor](#hypervisor-enabled-at-windows-startup)。如果在虚拟机中运行 Docker Desktop，请确保[虚拟机管理程序已启用嵌套虚拟化](#turn-on-nested-virtualization)。

##### Hyper-V

在 Windows 10 Pro 或 Enterprise 上，您还可以使用启用了以下功能的 Hyper-V：

1. [Hyper-V](https://docs.microsoft.com/en-us/windows-server/virtualization/hyper-v/hyper-v-technology-overview) 已安装并正常工作
1. [在 BIOS 中启用虚拟化](https://support.microsoft.com/en-gb/windows/enable-virtualization-on-windows-c5578302-6e43-4b4b-a449-8ced115f58e1)
   请注意，许多 Windows 设备已启用虚拟化，因此这可能不适用。
1. Windows 启动时启用 Hypervisor

![Hyper-V on Windows features](/assets/desktop/images/hyperv-enabled.png)

Docker Desktop 需要安装并启用 Hyper-V 以及用于 Windows PowerShell 的 Hyper-V 模块。Docker Desktop 安装程序会为您启用它。

Docker Desktop 还需要两个 CPU 硬件功能才能使用 Hyper-V：虚拟化和二级地址转换（SLAT），也称为快速虚拟化索引（RVI）。在某些系统上，必须在 BIOS 中启用虚拟化。所需步骤因供应商而异，但通常 BIOS 选项称为 `Virtualization Technology (VTx)` 或类似名称。运行命令 `systeminfo` 以检查所有所需的 Hyper-V 功能。有关更多详细信息，请参阅 [Windows 10 上 Hyper-V 的先决条件](https://docs.microsoft.com/en-us/virtualization/hyper-v-on-windows/reference/hyper-v-requirements)。

要手动安装 Hyper-V，请参阅[在 Windows 10 上安装 Hyper-V](https://msdn.microsoft.com/en-us/virtualization/hyperv_on_windows/quick_start/walkthrough_install)。安装后*必须*重新启动。如果您在不重新启动的情况下安装 Hyper-V，Docker Desktop 将无法正常工作。

从开始菜单中，键入**打开或关闭 Windows 功能**并按回车。在随后的屏幕中，验证 Hyper-V 已启用。

##### 必须打开虚拟化

除了 [Hyper-V](#hyper-v) 或 [WSL 2](/desktop/features/wsl/) 外，还必须打开虚拟化。检查任务管理器上的性能选项卡。或者，您可以在终端中键入 `systeminfo`。如果您看到 `Hyper-V Requirements: A hypervisor has been detected. Features required for Hyper-V will not be displayed`，则虚拟化已启用。

![Task Manager](/assets/desktop/images/virtualization-enabled.png)

如果您手动卸载 Hyper-V、WSL 2 或关闭虚拟化，Docker Desktop 将无法启动。

要打开嵌套虚拟化，请参阅[在 VM 或 VDI 环境中运行 Windows 版 Docker Desktop](/desktop/setup/vm-vdi#turn-on-nested-virtualization)。

##### Windows 启动时启用 Hypervisor

如果您已完成前面的步骤但仍遇到 Docker Desktop 启动问题，这可能是因为 Hypervisor 已安装但在 Windows 启动期间未启动。某些工具（如旧版本的 Virtual Box）和视频游戏安装程序会在启动时关闭虚拟机管理程序。要重新打开它：

1. 打开管理员控制台提示符。
1. 运行 `bcdedit /set hypervisorlaunchtype auto`。
1. 重新启动 Windows。

您还可以参考 Microsoft TechNet 文章中有关代码流保护（CFG）设置的内容。

##### 打开嵌套虚拟化

如果您使用的是 Hyper-V，并且在 VDI 环境中运行 Docker Desktop 时收到以下错误消息：

```console
The Virtual Machine Management Service failed to start the virtual machine 'DockerDesktopVM' because one of the Hyper-V components is not running
```

尝试[启用嵌套虚拟化](/desktop/setup/vm-vdi#turn-on-nested-virtualization)。

### 使用 Windows 容器的 Docker Desktop 失败，显示"媒体处于写保护状态"

#### 错误消息

`FSCTL_EXTEND_VOLUME \\?\Volume{GUID}: The media is write protected`

#### 原因

如果您在使用 Windows 容器运行 Docker Desktop 时遇到失败，这可能是由于特定的 Windows 配置策略：FDVDenyWriteAccess。

此策略启用后，会导致 Windows 将未经 BitLocker 加密的所有固定驱动器挂载为只读。这也会影响虚拟机卷，因此 Docker Desktop 可能无法启动或正确运行容器，因为它需要对这些卷的读写访问权限。

FDVDenyWriteAccess 是一个 Windows 组策略设置，启用后会阻止对未受 BitLocker 保护的固定数据驱动器的写访问。这通常用于安全意识强的环境，但可能会干扰 Docker 等开发工具。在 Windows 注册表中，可以在 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Policies\Microsoft\FVE\FDVDenyWriteAccess` 找到它。

#### 解决方案

Docker Desktop 不支持在启用 FDVDenyWriteAccess 的系统上运行 Windows 容器。此设置会干扰 Docker 正确挂载卷的能力，这对于容器功能至关重要。

要在 Windows 容器中使用 Docker Desktop，请确保禁用 FDVDenyWriteAccess。您可以在注册表中或通过组策略编辑器（`gpedit.msc`）检查并更改此设置，路径为：

**计算机配置** > **管理模板** > **Windows 组件** > **BitLocker 驱动器加密** > **固定数据驱动器** > **拒绝对未受 BitLocker 保护的固定驱动器的写访问**

> [!NOTE]
>
> 修改组策略设置可能需要管理员权限，并且应符合组织的 IT 策略。如果设置在一段时间后被重置，这通常意味着它被 IT 部门的集中配置覆盖。在进行任何更改之前请与他们联系。

### 启动 Docker Desktop 时出现 `Docker Desktop Access Denied` 错误消息

#### 错误消息

启动 Docker Desktop 时，出现以下错误：

```text
Docker Desktop - Access Denied
```

#### 原因

用户不是 `docker-users` 组的成员，该组是权限所必需的。

#### 解决方案

如果您的管理员帐户与您的用户帐户不同，请添加它：

1. 以管理员身份运行**计算机管理**。
1. 导航到**本地用户和组** > **组** > **docker-users**。
1. 右键单击以将用户添加到组。
1. 注销并重新登录以使更改生效
