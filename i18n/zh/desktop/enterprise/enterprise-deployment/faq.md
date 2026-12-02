---
title: 企业部署常见问题解答
description: 大规模部署 Docker Desktop 的常见问题
---

# 企业部署常见问题解答

## MSI

关于使用 MSI 安装程序安装 Docker Desktop 的常见问题。

### 如果用户有旧的 Docker Desktop 安装（即 `.exe`），用户数据会怎么样？

用户必须在使用新的 MSI 版本之前[卸载](/desktop/uninstall)旧的 `.exe` 安装。`.exe` 安装程序包含一个 `--keep-data` 标志，可在保留底层资源（如容器 VM）的同时删除 Docker Desktop：

```powershell
# 对于所有用户安装
& 'C:\Program Files\Docker\Docker\Docker Desktop Installer.exe' uninstall --keep-data

# 对于单用户安装
& '%LOCALAPPDATA%\Programs\DockerDesktop\Docker Desktop Installer.exe' uninstall --keep-data

```

对于所有用户安装，您可以使用 `REMOVEEXISTINGINSTALL` 属性让 MSI 为您执行此操作，如下一个答案中所述。

### 如果用户的机器上有旧的 `.exe` 安装会怎么样？

MSI 安装程序会检测现有的 `.exe` 安装，并默认阻止安装。解决方式取决于 `.exe` 是为所有用户安装还是为单个用户安装。

#### 所有用户 `.exe` 安装

安装停止并显示：

```text
You need to uninstall the previous Docker Desktop version in order to use the MSI installer.
```

可以先使用 `--keep-data` 卸载，如前一个答案所述，或者通过设置 `REMOVEEXISTINGINSTALL=1` 让 MSI 执行此操作：

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log" /quiet /norestart REMOVEEXISTINGINSTALL=1
```

这将使用 `--keep-data` 运行现有的卸载程序，因此设置和容器数据将被保留。

#### 单用户 `.exe` 安装

从 Docker Desktop 版本 4.84 及更高版本开始，安装停止并显示：

```text
Docker Desktop is installed per-user for one or more accounts on this machine: <usernames>.
Please have each affected user uninstall Docker Desktop first before running the MSI installer.
```

`REMOVEEXISTINGINSTALL` 在这里不起作用。MSI 以机器范围的权限运行，无法可靠地卸载安装在其他用户配置文件下的软件，因此每个列出的用户必须在 MSI 继续之前自己卸载 Docker Desktop。

对于 Docker Desktop 版本 4.83 及更早版本，MSI 不检测单用户安装。

> [!NOTE]
>
> 从 Docker Desktop 版本 4.83 开始，单用户安装变得更加普遍，当时 EXE 安装程序开始默认选择单用户安装。预计在开发人员自己安装 Docker Desktop 的机器上会遇到这些安装。

### 我可以按单用户方式安装 MSI 吗？

不可以。MSI 安装程序仅支持所有用户安装。

从 Docker Desktop 版本 4.92 及更高版本开始，传递 `MSIINSTALLPERUSER` 将失败并显示：

```text
Docker Desktop does not support per-user installation with the MSI installer.
```

对于 Docker Desktop 版本 4.91 及更早版本，MSI 接受 `MSIINSTALLPERUSER`，但会产生后续更新无法升级的安装。

如果需要单用户安装，请使用带有 `--user` 标志的 EXE 安装程序。

### 我的安装失败了，如何找出发生了什么？

MSI 安装可能会静默失败，几乎不提供诊断反馈。

要调试失败的安装，请在启用详细日志记录的情况下再次运行安装：

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log"
```

安装失败后，打开日志文件并搜索出现的 `value 3`。这是 Windows 安装程序在失败时输出的退出代码。在该行上方，您将找到失败的原因。

### 为什么安装程序在每次全新安装结束时都提示重新启动？

安装程序提示重新启动是因为它假设已对系统进行了需要重新启动才能完成配置的更改。

例如，如果您选择 WSL 引擎，安装程序会添加所需的 Windows 功能。安装这些功能后，系统会重新启动以完成配置，使 WSL 引擎能够正常运行。

您可以在从命令行启动安装程序时使用 `/norestart` 选项来抑制重新启动：

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log" /norestart
```

### 为什么使用 Intune 或其他 MDM 解决方案安装 MSI 时 `docker-users` 组没有填充？

MDM 解决方案通常在系统帐户的上下文中安装应用程序。这意味着 `docker-users` 组不会填充用户的帐户，因为系统帐户无权访问用户的上下文。

例如，您可以通过在提升的命令提示符中使用 `psexec` 运行安装程序来重现这种情况：

```powershell
psexec -i -s msiexec /i "DockerDesktop.msi"
```
安装应该成功完成，但 `docker-users` 组不会被填充。

作为解决方法，您可以创建一个在用户帐户上下文中运行的脚本。

该脚本将负责确保 `docker-users` 组存在并使用正确的用户填充它。

> [!WARNING]
>
> `docker-users` 中的成员资格授予对 Docker 守护程序套接字的访问权限，这相当于授予主机上的管理权限。仅添加需要访问 Windows 容器或 Hyper-V VM 管理的用户。对于使用 WSL 2 后端的 Linux 容器，不需要此组成员资格。有关更多信息，请参阅[保护 Docker 守护程序套接字](/engine/security/protect-access)。

以下是一个示例脚本，如果需要，它会创建 `docker-users` 组并将当前用户添加到其中（要求可能因环境而异）：

```powershell
$Group = "docker-users"
$CurrentUser = [System.Security.Principal.WindowsIdentity]::GetCurrent().Name

# 如果组不存在则创建
if (-not (Get-LocalGroup -Name $Group -ErrorAction SilentlyContinue)) {
    New-LocalGroup -Name $Group
}

# 将用户添加到组
Add-LocalGroupMember -Group $Group -Member $CurrentUser
```

> [!NOTE]
>
> 在将新用户添加到 `docker-users` 组后，用户必须注销然后重新登录才能使更改生效。

## MDM

关于使用移动设备管理（MDM）工具（如 Jamf、Intune 或 Workspace ONE）部署 Docker Desktop 的常见问题。

### 为什么我的 MDM 工具不能一次性应用所有 Docker Desktop 配置设置？

某些 MDM 工具（如 Workspace ONE）可能不支持在单个 XML 文件中应用多个配置设置。在这些情况下，您可能需要在单独的 XML 文件中部署每个设置。

有关特定部署要求或限制，请参阅您的 MDM 提供商的文档。
