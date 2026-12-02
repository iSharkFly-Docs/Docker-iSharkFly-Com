---
title: 为扩展配置私有市场
description: 如何配置和使用 Docker 扩展的私有市场
---

# 为扩展配置私有市场

> **可用性：** 测试版  
> **适用于：** 管理员

了解如何为你的 Docker Desktop 用户配置和设置包含精选扩展列表的私有市场。

Docker 扩展的私有市场专为不向开发人员提供其机器 root 访问权限的组织设计。它利用[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)，使管理员可以完全控制私有市场。

## 前提条件

- [下载并安装 Docker Desktop](/desktop/release-notes)。
- 你必须是你组织的管理员。
- 你有能力通过设备管理软件（如 [Jamf](https://www.jamf.com/)）将 `extension-marketplace` 文件夹和 `admin-settings.json` 文件推送到下面指定的位置。

## 步骤一：初始化私有市场

1. 在本地为将部署到开发人员机器上的内容创建一个文件夹：

   ```console
   $ mkdir my-marketplace
   $ cd my-marketplace
   ```

2. 初始化你的市场配置文件：

   <Tabs :tabs="[{label:'Mac',value:'Mac'},{label:'Windows',value:'Windows'},{label:'Linux',value:'Linux'}]" group-id="os_version">

   <TabItem value="Mac">

   ```console
   $ /Applications/Docker.app/Contents/Resources/bin/extension-admin init
   ```

   </TabItem>

   <TabItem value="Windows">

   ```console
   # 对于所有用户安装
   $ C:\Program Files\Docker\Docker\resources\bin\extension-admin init

   # 对于单用户安装
   $ %LOCALAPPDATA%\Programs\DockerDesktop\resources\bin\extension-admin init
   ```

   </TabItem>

   <TabItem value="Linux">

   ```console
   $ /opt/docker-desktop/extension-admin init
   ```

   </TabItem>

   </Tabs>

这将创建 2 个文件：

- `admin-settings.json`，一旦应用到开发人员机器上的 Docker Desktop，它将激活私有市场功能。
- `extensions.txt`，它确定要在你的私有市场中列出哪些扩展。

> [!IMPORTANT]
>
> 如果你的组织正在通过 [Docker Home](https://docs.docker.com/extensions/manuals/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console/) 使用[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)，你将不需要 `admin-settings.json` 文件。删除生成的文件，仅保留 `extensions.txt` 文件。

## 步骤二：设置行为

生成的 `admin-settings.json` 文件包含你可以修改的各种设置。

> [!IMPORTANT]
>
> 如果你的组织正在通过 [Docker Home](https://docs.docker.com/extensions/manuals/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console/) 管理设置，你将在 Docker Home 中定义相同的设置，而不是在 `admin-settings.json` 文件中。

每个设置都有一个你可以设置的 `value`，包括一个 `locked` 字段，让你锁定设置并使开发人员无法更改它。

- `extensionsEnabled` 启用 Docker 扩展。
- `extensionsPrivateMarketplace` 激活私有市场，并确保 Docker Desktop 连接到由管理员定义和控制的内容，而不是公共 Docker 市场。
- `onlyMarketplaceExtensions` 允许或阻止开发人员使用命令行安装其他扩展。开发新扩展的团队必须将此设置解锁（`"locked": false`）以安装和测试正在开发的扩展。
- `extensionsPrivateMarketplaceAdminContactURL` 定义开发人员在私有市场中请求新扩展的联系链接。如果 `value` 为空，则不会向 Docker Desktop 上的开发人员显示任何链接，否则这可以是 HTTP 链接或"mailto:"链接。例如，

  ```json
  "extensionsPrivateMarketplaceAdminContactURL": {
    "locked": true,
    "value": "mailto:admin@acme.com"
  }
  ```

要了解有关 `admin-settings.json` 文件的更多信息，请参阅[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)。

## 步骤三：列出允许的扩展

生成的 `extensions.txt` 文件定义了你的私有市场中可用的扩展列表。

文件中的每一行都是一个允许的扩展，遵循 `org/repo:tag` 的格式。

例如，如果你想允许磁盘使用扩展，你将在 `extensions.txt` 文件中输入以下内容：

```console
docker/disk-usage-extension:0.2.8
```

如果未提供标签，则使用镜像可用的最新标签。你还可以使用 `#` 注释掉行，以便忽略扩展。

此列表可以包含不同类型的扩展镜像：

- 来自公共市场或存储在 Docker Hub 中的任何公共镜像的扩展。
- 存储在 Docker Hub 中作为私有镜像的扩展镜像。开发人员需要登录并具有对这些镜像的拉取访问权限。
- 存储在私有注册表中的扩展镜像。开发人员需要登录并具有对这些镜像的拉取访问权限。

> [!IMPORTANT]
>
> 你的开发人员只能安装你列出的扩展版本。

## 步骤四：生成私有市场

一旦 `extensions.txt` 中的列表准备好，你可以生成市场：

<Tabs :tabs="[{label:'Mac',value:'Mac'},{label:'Windows',value:'Windows'},{label:'Linux',value:'Linux'}]" group-id="os_version">

<TabItem value="Mac">

```console
$ /Applications/Docker.app/Contents/Resources/bin/extension-admin generate
```

</TabItem>

<TabItem value="Windows">

```console
# 对于所有用户安装
$ C:\Program Files\Docker\Docker\resources\bin\extension-admin generate

# 对于单用户安装
$ %LOCALAPPDATA%\Programs\DockerDesktop\resources\bin\extension-admin generate
```

</TabItem>

<TabItem value="Linux">

```console
$ /opt/docker-desktop/extension-admin generate
```

</TabItem>

</Tabs>

这将创建一个 `extension-marketplace` 目录，并下载所有允许扩展的市场元数据。

市场内容是从扩展镜像信息（作为镜像标签）生成的，这与[公共扩展的格式](/extensions/extensions-sdk/extensions/labels)相同。它包括扩展标题、描述、截图、链接等。

## 步骤五：测试私有市场设置

建议你在 Docker Desktop 安装上尝试私有市场。

1. 在终端中运行以下命令。此命令会自动将生成的文件复制到 Docker Desktop 读取配置文件的位置。根据你的操作系统，位置为：

    - Mac：`/Library/Application\ Support/com.docker.docker`
    - Windows：`C:\ProgramData\DockerDesktop`
    - Linux：`/usr/share/docker-desktop`

   <Tabs :tabs="[{label:'Mac',value:'Mac'},{label:'Windows (以管理员身份运行)',value:'Windows (run as admin)'},{label:'Linux',value:'Linux'}]" group-id="os_version">

   <TabItem value="Mac">

   ```console
   $ sudo /Applications/Docker.app/Contents/Resources/bin/extension-admin apply
   ```

   </TabItem>

   <TabItem value="Windows (run as admin)">

   ```console
   # 对于所有用户安装
   $ C:\Program Files\Docker\Docker\resources\bin\extension-admin apply

   # 对于单用户安装
   $ %LOCALAPPDATA%\Programs\DockerDesktop\resources\bin\extension-admin apply
   ```

   </TabItem>

   <TabItem value="Linux">

   ```console
   $ sudo /opt/docker-desktop/extension-admin apply
   ```

   </TabItem>

   </Tabs>

2. 退出并重新打开 Docker Desktop。
3. 使用 Docker 账户登录。

> [!IMPORTANT]
>
> > 如果你的组织正在通过 [Docker Home](https://docs.docker.com/extensions/manuals/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console/) 管理设置，在 Docker Desktop 4.59 及更早版本中，你必须在步骤 2 之前手动删除 `apply` 命令在目标文件夹中创建的 `admin-settings.json` 文件。在 Docker Desktop 4.60 及更高版本中，不再需要此步骤。

当你选择 **扩展** 选项卡时，你应该看到私有市场仅列出你在 `extensions.txt` 中允许的扩展。

## 步骤六：分发私有市场

一旦你确认私有市场配置有效，最后一步是使用你组织使用的 MDM 软件将文件分发到开发人员的机器上。例如，[Jamf](https://www.jamf.com/)。

要分发的文件包括：
* `admin-settings.json`（除非你的组织正在通过 [Docker Home](https://docs.docker.com/extensions/manuals/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console/) 管理设置）
* 整个 `extension-marketplace` 文件夹及其子文件夹

这些文件必须放置在开发人员的机器上。根据你的操作系统，目标位置为（如上所述）：

- Mac：`/Library/Application\ Support/com.docker.docker`
- Windows：`C:\ProgramData\DockerDesktop`
- Linux：`/usr/share/docker-desktop`

确保你的开发人员已登录到 Docker Desktop，以便私有市场配置生效。作为管理员，你应该[强制登录](/desktop/enterprise/enforce-sign-in/)。

## 反馈

通过向 `extensions@docker.com` 发送电子邮件来提供反馈或报告你可能发现的任何错误。
