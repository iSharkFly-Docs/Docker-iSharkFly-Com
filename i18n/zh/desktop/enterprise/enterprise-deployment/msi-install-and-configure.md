---
title: MSI 安装程序
description: 了解如何使用 MSI 安装程序。同时探索其他配置选项。
---

# MSI 安装程序

> **订阅：** Business  
> **面向：** 管理员

MSI 包支持各种 MDM（移动设备管理）解决方案，使其成为批量安装的理想选择，消除了个别用户手动设置的需要。使用此包，IT 管理员可以确保标准化、策略驱动的 Docker Desktop 安装，提高其组织的效率和软件管理能力。

## 交互式安装

1. 在 [Docker Home](http://app.docker.com) 中，选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Deploy**。
1. 在 **Windows OS** 选项卡中，选择 **Download MSI installer** 按钮。
1. 下载完成后，双击 `DockerDesktop.msi` 运行安装程序。
1. 接受许可协议后，选择安装位置。默认情况下，Docker Desktop 安装在 `C:\Program Files\Docker\Docker`。MSI 安装程序仅支持所有用户安装。如果需要单用户安装，请使用 EXE 安装程序。
1. 配置 Docker Desktop 安装。您可以：
   - 创建桌面快捷方式

   - 将 Docker Desktop 服务启动类型设置为自动

   - 允许此安装使用 Windows 容器。在安装向导中默认清除此项，因此除非您选择它，否则 Windows 容器将被禁用。

   - 选择 Docker Desktop 后端：WSL 或 Hyper-V。
1. 按照安装向导上的说明授权安装程序并继续安装。
1. 安装成功后，选择 **Finish** 完成安装过程。

如果您的管理员帐户与您的用户帐户不同，您必须将用户添加到 **docker-users** 组以访问需要更高权限的功能，例如创建和管理 Hyper-V VM，或使用 Windows 容器：

1. 以**管理员**身份运行**计算机管理**。
1. 导航到 **本地用户和组** > **组** > **docker-users**。
1. 右键单击将用户添加到组。
1. 注销并重新登录以使更改生效。

> [!NOTE]
>
> 使用 MSI 安装 Docker Desktop 时，默认情况下会自动禁用应用内更新。这确保组织可以保持版本一致性并防止未经批准的更新。可以通过[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)将 `disableUpdate` 设置更改为 `false` 来启用 MSI 安装的应用内更新。
>
> Docker Desktop 会在有更新可用时通知您。要更新 Docker Desktop，请从 Docker Home 下载最新的安装程序。导航到 **Deploy** 页面。
>
> 要了解新版本的最新信息，请查看[发行说明](/desktop/release-notes)页面。

## 从命令行安装

本节介绍使用 PowerShell 进行 Docker Desktop 的命令行安装。它提供了您可以运行的常见安装命令。您还可以添加[配置选项](#configuration-options)中列出的其他参数。

安装 Docker Desktop 时，您可以选择交互式或非交互式安装。

交互式安装，不指定 `/quiet` 或 `/qn`，显示用户界面并让您选择自己的属性。

通过用户界面安装时可以：

- 选择目标文件夹
- 创建桌面快捷方式
- 配置 Docker Desktop 服务启动类型
- 禁用 Windows 容器
- 在 WSL 或 Hyper-V 引擎之间选择

非交互式安装是静默的，任何其他配置都必须作为参数传递。

### 常见安装命令

运行以下任何命令都需要管理员权限。

#### 交互式安装并启用详细日志记录

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log"
```

#### 交互式安装不启用详细日志记录

```powershell
msiexec /i "DockerDesktop.msi"
```

#### 非交互式安装并启用详细日志记录

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log" /quiet
```

#### 非交互式安装并禁止重新启动

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log" /quiet /norestart
```

#### 使用管理员设置进行非交互式安装

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log" /quiet /norestart ADMINSETTINGS="{""configurationFileVersion"":2,""enhancedContainerIsolation"":{""value"":true,""locked"":false}}" ALLOWEDORG="your-organization"
```

#### 非交互式安装并允许用户在没有管理员权限的情况下切换到 Windows 容器

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log" /quiet /norestart ALLOWEDORG="your-organization" ALWAYSRUNSERVICE=1
```

#### 交互式安装并指定 PAC 文件

```powershell
PowerShell
 msiexec --% /i "DockerDesktop.msi" /L*V ".\msi.log"  PROXYHTTPMODE="manual" OVERRIDEPROXYPAC="http://localhost:8080/myproxy.pac"
```

#### 交互式安装并指定 PAC 脚本

```powershell
PowerShell
 msiexec --% /i "DockerDesktop.msi" /L*V ".\msi.log"  PROXYHTTPMODE="manual" OVERRIDEPROXYEMBEDDEDPAC="function FindProxyForURL(url,host) {return ""DIRECT"" ;; }"
```

#### 使用被动显示选项安装

您可以使用 `/passive` 显示选项代替 `/quiet`，当您想要执行非交互式安装但显示进度对话框时。

在被动模式下，安装程序不会向用户显示任何提示或错误消息，并且无法取消安装。

例如：

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log" /passive /norestart
```

> [!TIP]
>
> 创建期望 JSON 字符串的值时：
>
> - 属性期望 JSON 格式的字符串
> - 字符串应该用双引号包裹
> - 字符串不应包含任何空格
> - 属性名称应该用双引号包裹

### 常见卸载命令

卸载 Docker Desktop 时，您需要使用最初用于安装应用程序的相同 `.msi` 文件。

如果您不再拥有原始的 `.msi` 文件，您需要使用与安装关联的产品代码。要查找产品代码，请运行：

```powershell
Get-WmiObject Win32_Product | Select-Object IdentifyingNumber, Name | Where-Object {$_.Name -eq "Docker Desktop"}
```

它应该返回类似以下的输出：

```text
IdentifyingNumber                      Name
-----------------                      ----
{10FC87E2-9145-4D7D-B493-2E99E8D8E103} Docker Desktop
```

> [!NOTE]
>
> 此命令可能需要一些时间，具体取决于已安装应用程序的数量。

`IdentifyingNumber` 是应用程序的产品代码，可用于卸载 Docker Desktop。例如：

```powershell
msiexec /x {10FC87E2-9145-4D7D-B493-2E99E8D8E103} /L*V ".\msi.log" /quiet
```

#### 交互式卸载并启用详细日志记录

```powershell
msiexec /x "DockerDesktop.msi" /L*V ".\msi.log"
```

#### 交互式卸载不启用详细日志记录

```powershell
msiexec /x "DockerDesktop.msi"
```

#### 非交互式卸载并启用详细日志记录

```powershell
msiexec /x "DockerDesktop.msi" /L*V ".\msi.log" /quiet
```

#### 非交互式卸载不启用详细日志记录

```powershell
msiexec /x "DockerDesktop.msi" /quiet
```

### 配置选项

除了以下自定义属性外，Docker Desktop MSI 安装程序还支持标准的 [Windows Installer 命令行选项](https://learn.microsoft.com/en-us/windows/win32/msi/standard-installer-command-line-options)。

| 属性                               | 描述                                                                                                                                                                                                                                                                                          | 默认值                  |
| :--------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------- |
| `ENABLEDESKTOPSHORTCUT`            | 创建桌面快捷方式。                                                                                                                                                                                                                                                                                   | 1                       |
| `INSTALLFOLDER`                    | 指定 Docker Desktop 将安装到的自定义位置。                                                                                                                                                                                                                                                           | C:\Program Files\Docker |
| `ADMINSETTINGS`                    | 自动创建一个 `admin-settings.json` 文件，用于在组织内的客户端机器上[控制某些 Docker Desktop 设置](/desktop/enterprise/hardened-desktop/settings-management/)。必须与 `ALLOWEDORG` 属性一起使用。如果单独传递 `ADMINSETTINGS`，安装仍会成功，但不会写入 `admin-settings.json` 文件，也不会报告错误。 | None                    |
| `ALLOWEDORG`                       | 要求用户在运行应用程序时登录并成为指定的 Docker Hub [组织命名空间](/accounts/organization/setup/#names-versus-namespaces)的成员。使用命名空间，而不是组织显示名称。这会在 `HKLM\Software\Policies\Docker\Docker Desktop` 中创建一个名为 `allowedOrgs` 的注册表项。有关配置详细信息，请参阅[配置登录强制](/desktop/enterprise/enforce-sign-in/methods)。 | None                    |
| `ALWAYSRUNSERVICE`                 | 允许用户在没有管理员权限的情况下切换到 Windows 容器                                                                                                                                                                                                                                          | 0                       |
| `DISABLEWINDOWSCONTAINERS`         | 禁用 Windows 容器集成                                                                                                                                                                                                                                                                   | 1                       |
| `ENGINE`                           | 设置用于运行容器的 Docker 引擎。可以是 `wsl`、`hyperv`、`windows` 或 `docker-vmm`。安装向导仅提供 `wsl` 和 `hyperv`。其他选项仅限命令行。`docker-vmm`（Beta，仅限 x86_64）从 Docker Desktop 版本 4.90 及更高版本开始可用。                                                                                                                                                                                       | `wsl`                   |
| `PROXYENABLEKERBEROSNTLM`          | 设置为 1 时，启用对 Kerberos 和 NTLM 代理身份验证的支持。                                                                                                                                                                                                                                    | 0                       |
| `PROXYHTTPMODE`                    | 设置 HTTP 代理模式。可以是 `system` 或 `manual`                                                                                                                                                                                                                             | `system`                |
| `OVERRIDEPROXYHTTP`                | 设置必须用于传出 HTTP 请求的 HTTP 代理的 URL。                                                                                                                                                                                                                                  | None                    |
| `OVERRIDEPROXYHTTPS`               | 设置必须用于传出 HTTPS 请求的 HTTP 代理的 URL。                                                                                                                                                                                                                                 | None                    |
| `OVERRIDEPROXYEXCLUDE`             | 绕过主机和域的代理设置。使用逗号分隔的列表。                                                                                                                                                                                                                               | None                    |
| `OVERRIDEPROXYPAC`                 | 设置 PAC 文件 URL。此设置仅在使用 `manual` 代理模式时生效。                                                                                                                                                                                                                         | None                    |
| `OVERRIDEPROXYEMBEDDEDPAC`         | 指定嵌入式 PAC（代理自动配置）脚本。此设置仅在使用 `manual` 代理模式时生效，并且优先于 `OVERRIDEPROXYPAC` 标志。                                                                                                                      | None                    |
| `HYPERVDEFAULTDATAROOT`            | 指定 Hyper-V VM 磁盘的默认位置。                                                                                                                                                                                                                                                                       | None                    |
| `WINDOWSCONTAINERSDEFAULTDATAROOT` | 指定 Windows 容器的默认位置。                                                                                                                                                                                                                                                        | None                    |
| `WSLDEFAULTDATAROOT`               | 指定 WSL 分发磁盘的默认位置。                                                                                                                                                                                                                                                                 | None                    |
| `DISABLEANALYTICS`                 | 设置为 1 时，将禁用 MSI 的分析收集。有关更多信息，请参阅[分析](#analytics)。                                                                                                                                                                          | 0                       |
| `REMOVEEXISTINGINSTALL`            | 设置为 1 时，在 MSI 安装之前会卸载现有的所有用户 EXE 安装，并保留设置和内容。对单用户 EXE 安装没有影响，必须由拥有它们的用户删除。   | 1 |

此外，您还可以使用 `/norestart` 或 `/forcerestart` 来控制重新启动行为。

默认情况下，安装程序在安装成功后重新启动机器。在静默运行时，重新启动是自动的，不会提示用户。

## 分析

MSI 安装程序收集仅与安装相关的匿名使用统计信息。这是为了更好地了解用户行为并通过识别和解决问题或优化流行功能来改善用户体验。

### 如何选择退出

<Tabs :tabs="[{label:'从 GUI',value:'From the GUI'},{label:'从命令行',value:'From the command line'}]">

<TabItem value="From the GUI">

从默认安装程序 GUI 安装 Docker Desktop 时，选择位于 **Welcome** 对话框左下角的 **Disable analytics** 复选框。

</TabItem>

<TabItem value="From the command line">

从命令行安装 Docker Desktop 时，使用 `DISABLEANALYTICS` 属性。

```powershell
msiexec /i "DockerDesktop.msi" /L*V ".\msi.log" DISABLEANALYTICS=1
```

</TabItem>

</Tabs>

### 持久性

如果您决定为某个安装禁用分析，您的选择将保留在注册表中，并在未来的升级和卸载中得到遵守。

但是，卸载 Docker Desktop 时会删除该键，必须通过前面的方法之一再次配置。

注册表项如下：

```powershell
SOFTWARE\Docker Inc.\Docker Desktop\DisableMsiAnalytics
```

禁用分析后，此键设置为 `1`。

## 其他资源

- [探索常见问题解答](/desktop/enterprise/enterprise-deployment/faq)
