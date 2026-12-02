---
title: 配置强制登录
description: 使用注册表项、配置文件、plist 文件或 registry.json 文件为 Docker Desktop 配置强制登录
---

# 配置强制登录

> **订阅类型：** Team、Business  
> **适用于：** 管理员

您可以使用多种方法为 Docker Desktop 强制执行登录。请选择最适合您组织基础设施和安全要求的方法。

以下每种方法都需要一个或多个[组织命名空间](/accounts/organization/setup/#names-versus-namespaces)，而不是组织显示名称。命名空间是组织的永久标识符（例如，`namespace/image:tag` 的第一部分）。仅使用小写字母，不包含空格。如果您输入的是显示名称，用户可以成功进行身份验证，但随后会因成员资格错误而被注销，错误中会引用您配置的值。

## 选择您的方法

| 方法 | 平台 |
|:-------|:---------|
| 注册表项 | 仅限 Windows |
| 配置文件 | 仅限 Mac |
| `plist` 文件 | 仅限 Mac |
| `registry.json` | 所有平台 |

> [!TIP]
>
> 对于 Mac，配置文件提供了最高的安全性，因为它们受到 Apple 系统完整性保护 (SIP) 的保护。

## Windows：注册表项方法

<Tabs :tabs="[{label:'手动设置',value:'Manual setup'},{label:'组策略部署',value:'Group Policy deployment'}]">

<TabItem value="Manual setup">

手动配置注册表项方法：

1. 创建注册表项：

   ```console
   $ HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Docker\Docker Desktop
   ```
1. 创建一个名为 `allowedOrgs` 的多字符串值。
1. 使用您的组织命名空间作为字符串数据。您可以添加多个命名空间：
   - 仅使用小写字母
   - 在单独的行中添加每个命名空间
   - 不要使用空格或逗号作为分隔符
1. 重启 Docker Desktop。
1. 验证 Docker Desktop 中是否出现 **需要登录！** 提示。

您还可以在安装时使用 MSI 安装程序的 `ALLOWEDORG` 属性创建此项，该属性接受用分号分隔的多个组织命名空间：

```powershell
msiexec /i "DockerDesktop.msi" /quiet /norestart ALLOWEDORG="myorg1;myorg2"
```

有关更多信息，请参阅 [MSI 安装程序](/desktop/enterprise/enterprise-deployment/msi-install-and-configure#configuration-options)。

</TabItem>

<TabItem value="Group Policy deployment">

使用组策略在您的组织中部署注册表项：

1. 创建一个具有以下结构的注册表脚本：
   - 路径：`HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Docker\Docker Desktop`
   - 值名称：`allowedOrgs`（多字符串）
   - 值数据：您的组织命名空间，每行一个，仅使用小写字母
1. 在组策略管理中，创建或编辑 GPO。
1. 导航到 **计算机配置** > **首选项** > **Windows 设置** > **注册表**。
1. 右键单击 **注册表** > **新建** > **注册表项**。
1. 配置注册表项：
   - 操作：**更新**
   - 路径：`HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Docker\Docker Desktop`
   - 值名称：`allowedOrgs`
   - 值数据：您的组织命名空间
1. 将 GPO 链接到目标组织单位。
1. 使用 `gpupdate/force` 在小组上进行测试。
1. 验证后进行组织范围的部署。

</TabItem>

</Tabs>

## Mac：配置文件方法（推荐）

配置文件为 Mac 提供了最安全的强制方法，因为它们受到 Apple 系统完整性保护的保护。

有效负载是键值对的字典。Docker Desktop 支持以下键：

- `allowedOrgs`：在单个字符串中设置组织命名空间列表，其中每个命名空间仅使用小写字母，并用分号分隔。

- `overrideProxyHTTP`：设置必须用于传出 HTTP 请求的 HTTP 代理的 URL。
- `overrideProxyHTTPS`：设置必须用于传出 HTTPS 请求的 HTTP 代理的 URL。
- `overrideProxyExclude`：为指定的主机和域绕过代理设置。使用逗号分隔的列表。
- `overrideProxyPAC`：设置 PAC 文件所在的文件路径。它优先于所选代理上的远程 PAC 文件。
- `overrideProxyEmbeddedPAC`：设置内存中 PAC 文件的内容。它优先于 `overrideProxyPAC`。

> [!IMPORTANT]
>
> `allowedOrgs` 必须是 `<string>`，而不是 `<array>`。Docker Desktop 仅从配置文件中读取字符串值，因此数组会被静默忽略，并且不会发生强制执行。这与 [`.plist` 方法](#mac-plist-file-method)不同，后者确实使用数组。

设置至少一个代理键会将 Docker Desktop 的代理置于手动模式并锁定代理设置，因此开发人员无法更改它们。

1. 创建一个名为 `docker.mobileconfig` 的文件，并包含以下内容：
   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
   <plist version="1.0">
   <dict>
      <key>PayloadContent</key>
      <array>
         <dict>
            <key>PayloadType</key>
            <string>com.docker.config</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
            <key>PayloadIdentifier</key>
            <string>com.docker.config</string>
            <key>PayloadUUID</key>
            <string>eed295b0-a650-40b0-9dda-90efb12be3c7</string>
            <key>PayloadDisplayName</key>
            <string>Docker Desktop Configuration</string>
            <key>PayloadDescription</key>
            <string>Configuration profile to manage Docker Desktop settings.</string>
            <key>PayloadOrganization</key>
            <string>Your company name</string>
            <key>allowedOrgs</key>
            <string>first_org;second_org</string>
            <key>overrideProxyHTTP</key>
            <string>http://company.proxy:port</string>
            <key>overrideProxyHTTPS</key>
            <string>https://company.proxy:port</string>
         </dict>
      </array>
      <key>PayloadType</key>
      <string>Configuration</string>
      <key>PayloadVersion</key>
      <integer>1</integer>
      <key>PayloadIdentifier</key>
      <string>com.yourcompany.docker.config</string>
      <key>PayloadUUID</key>
      <string>0deedb64-7dc9-46e5-b6bf-69d64a9561ce</string>
      <key>PayloadDisplayName</key>
      <string>Docker Desktop Config Profile</string>
      <key>PayloadDescription</key>
      <string>Config profile to enforce Docker Desktop settings for allowed organizations.</string>
      <key>PayloadOrganization</key>
      <string>Your company name</string>
   </dict>
   </plist>
   ```
1. 替换占位符：
   - 将 `com.yourcompany.docker.config` 更改为您公司的标识符
   - 将 `PayloadOrganization` 下的 `Your company name` 替换为您的公司或组织显示名称
   - 将 `PayloadUUID` 替换为随机生成的 UUID
   - 使用您的组织命名空间更新 `allowedOrgs` 值（用分号分隔，仅使用小写字母）
   - 将 `company.proxy:port` 替换为 http/https 代理服务器主机（或 IP 地址）和端口
1. 使用您的 MDM 解决方案部署配置文件。
1. 验证该配置文件是否出现在 **系统设置** > **通用** > **设备管理** 下的 **设备（已管理）** 中。确保配置文件列出了正确的名称和设置。

某些 MDM 解决方案允许您将有效负载指定为键值设置的普通字典，而不需要完整的 `.mobileconfig` 包装器：

```xml
<dict>
   <key>allowedOrgs</key>
   <string>first_org;second_org</string>
   <key>overrideProxyHTTP</key>
   <string>http://company.proxy:port</string>
   <key>overrideProxyHTTPS</key>
   <string>https://company.proxy:port</string>
</dict>
```

## Mac：plist 文件方法

<Tabs :tabs="[{label:'手动创建',value:'Manual creation'},{label:'Shell 脚本部署',value:'Shell script deployment'}]">

<TabItem value="Manual creation">

1. 创建文件 `/Library/Application Support/com.docker.docker/desktop.plist`。
1. 添加此内容，将 `myorg1` 和 `myorg2` 替换为您的组织命名空间，并确保它们仅使用小写字母：
   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
   <plist version="1.0">
     <dict>
	     <key>allowedOrgs</key>
	     <array>
             <string>myorg1</string>
             <string>myorg2</string>
         </array>
     </dict>
   </plist>
   ```
1. 设置文件权限以防止非管理员用户编辑。
1. 重启 Docker Desktop。
1. 验证 Docker Desktop 中是否出现 **使用您的工作电子邮件地址登录** 提示。

</TabItem>

<TabItem value="Shell script deployment">

创建和部署用于组织范围分发的脚本：

```bash
#!/bin/bash

# 如果目录不存在则创建
sudo mkdir -p "/Library/Application Support/com.docker.docker"

# 写入 plist 文件
sudo defaults write "/Library/Application Support/com.docker.docker/desktop.plist" allowedOrgs -array "myorg1" "myorg2"

# 设置适当的权限
sudo chmod 644 "/Library/Application Support/com.docker.docker/desktop.plist"
sudo chown root:admin "/Library/Application Support/com.docker.docker/desktop.plist"
```

使用 SSH、远程支持工具或您首选的部署方法部署此脚本。

</TabItem>

</Tabs>

## 所有平台：registry.json 方法

registry.json 方法适用于所有平台，并提供灵活的部署选项。

### 文件位置

在适当的位置创建 `registry.json` 文件（UTF-8）：

| 平台 | 位置 |
| --- | --- |
| Windows | `%ProgramData%\DockerDesktop\registry.json` |
| Mac | `/Library/Application Support/com.docker.docker/registry.json` |
| Linux | `/usr/share/docker-desktop/registry/registry.json` |

### 基本设置

<Tabs :tabs="[{label:'手动创建',value:'Manual creation'},{label:'命令行设置',value:'Command line setup'},{label:'安装时设置',value:'Installation-time setup'}]">

<TabItem value="Manual creation">

1. 确保用户是您的 Docker 组织的成员。
1. 在适合您平台的位置创建 `registry.json` 文件。
1. 添加此内容，将示例值替换为您的组织命名空间，并确保它们仅使用小写字母：
      ```json
      {
         "allowedOrgs": ["myorg1", "myorg2"]
      }
      ```
1. 设置文件权限以防止用户编辑。
1. 重启 Docker Desktop。
1. 验证 Docker Desktop 中是否出现 **使用您的工作电子邮件地址登录** 提示。

如果用户在强制登录后启动 Docker Desktop 时遇到问题，他们可能需要更新到最新版本。

</TabItem>

<TabItem value="Command line setup">

#### Windows（以管理员身份运行 PowerShell）

```shell
Set-Content /ProgramData/DockerDesktop/registry.json '{"allowedOrgs":["myorg1","myorg2"]}'
```

#### Mac

```console
sudo mkdir -p "/Library/Application Support/com.docker.docker"
echo '{"allowedOrgs":["myorg1","myorg2"]}' | sudo tee "/Library/Application Support/com.docker.docker/registry.json"
```

#### Linux

```console
sudo mkdir -p /usr/share/docker-desktop/registry
echo '{"allowedOrgs":["myorg1","myorg2"]}' | sudo tee /usr/share/docker-desktop/registry/registry.json
```

</TabItem>

<TabItem value="Installation-time setup">

在 Docker Desktop 安装期间创建 registry.json 文件：

#### Windows

`--allowed-org` 是 EXE 安装程序上的一个标志。如果您使用 MSI 安装程序部署，请使用 `ALLOWEDORG` 属性，该属性会创建[注册表项](#windows-registry-key-method)。

```shell
# PowerShell
Start-Process '.\Docker Desktop Installer.exe' -Wait 'install --allowed-org=myorg'

# 命令提示符
"Docker Desktop Installer.exe" install --allowed-org=myorg1
```
`--allowed-org` 标志仅接受一个组织命名空间。要在 Mac 上为多个命名空间强制登录，请在安装后配置 `registry.json` 文件。

> [!IMPORTANT]
>
> 对于 Docker Desktop 版本 4.83 及更高版本，`--allowed-org` 不能与 `--user` 结合使用，并且不能用于 Microsoft Store 安装。两者都是按用户安装，安装程序会拒绝这种组合。这很重要，因为从版本 4.83 开始，Windows 安装程序默认选择按用户安装。对于按用户安装，请在安装后配置 `registry.json` 文件。

#### Mac

```console
sudo hdiutil attach Docker.dmg
sudo /Volumes/Docker/Docker.app/Contents/MacOS/install --allowed-org=myorg
sudo hdiutil detach /Volumes/Docker
```

`--allowed-org` 标志仅接受一个组织命名空间。要在 Mac 上为多个命名空间强制登录，请在安装后配置 `registry.json` 文件。

</TabItem>

</Tabs>

## 方法优先级

当同一台机器上存在多个配置方法时，Docker Desktop 会按顺序评估它们，并在第一个配置的方法处停止。顺序取决于平台。

| 平台 | 优先级顺序 |
|:---------|:-----------------|
| Windows | 1. 注册表项<br>2. `registry.json`<br>3. `admin-settings.json` |
| Mac | 1. 配置文件<br>2. `desktop.plist`<br>3. `registry.json`<br>4. `admin-settings.json` |
| Linux | 1. `registry.json`<br>2. `admin-settings.json` |

一旦应用了优先级较高的方法，就不会再查询优先级较低的方法。例如，在同时具有配置文件和 `registry.json` 文件的 Mac 上，仅强制执行配置文件中的组织命名空间。

## 设置管理和强制登录

部署 `admin-settings.json` 文件本身就会强制登录，即使该文件不包含组织列表。没有 Docker Business 订阅的用户会看到登录提示，并且 Docker Engine 会被阻止，直到他们登录。

这与上述四种方法在两个方面有所不同：

- 它不限制对特定组织的登录，因此任何 Docker 账户都可以满足它。如果您需要强制执行组织成员资格，请将其与上述方法之一结合使用。
- 它是优先级最低的方法，因此上述任何方法都会覆盖它。

如果您使用[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)，请在规划推出时考虑到这一点：已注销的开发人员一旦文件到达其机器并且 Docker Desktop 重启，就会被提示登录。

## 强制登录故障排除

如果强制登录不起作用：

- 验证文件位置和权限
- 检查每个值是否为您的 Docker Hub [组织命名空间](/accounts/organization/setup/#names-versus-namespaces)，而不是组织显示名称。命名空间仅使用小写字母，并且匹配区分大小写，因此不匹配会导致每个用户被注销
- 如果用户成功进行身份验证，然后因成员资格错误而被注销，错误中引用了显示名称或混合大小写字符串，请将 `allowedOrgs`、`ALLOWEDORG` 或 `--allowed-org` 更新为组织命名空间并重启 Docker Desktop
- 检查值中是否存在多余的空格。在 Windows 注册表项中，将每个命名空间放在单独的行中，而不是用空格或逗号分隔它们
- 检查是否有优先级更高的方法生效。请参阅[方法优先级](#method-precedence)
- 重启 Docker Desktop 或重启系统。Docker Desktop 在运行时不会获取新配置
- 确认用户是指定组织的成员
- 将 Docker Desktop 更新到最新版本

如果强制执行有效，但开发人员报告 Docker CLI 停止工作，这是预期的。请参阅 [对 Docker CLI 的影响](/desktop/enterprise/enforce-sign-in/#impact-on-the-docker-cli)。
