---
title: 在 Mac 上安装 Docker Desktop
description: 安装 Docker Desktop for Mac 以开始使用。本指南涵盖系统要求、下载位置以及安装和更新说明。
---

# 在 Mac 上安装 Docker Desktop

> **Docker Desktop 条款**
>
> 在大型企业（超过 250 名员工或年收入超过 1000 万美元）中商业使用 Docker Desktop 需要[付费订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopMacInstall)。

本页提供了 Docker Desktop on Mac 的下载链接、系统要求和分步安装说明。

[Docker Desktop for Mac with Apple silicon](https://desktop.docker.com/mac/main/arm64/Docker.dmg?utm_source=docker&utm_medium=webreferral&utm_campaign=docs-driven-download-mac-arm64)
[Docker Desktop for Mac with Intel chip](https://desktop.docker.com/mac/main/amd64/Docker.dmg?utm_source=docker&utm_medium=webreferral&utm_campaign=docs-driven-download-mac-amd64)

*有关校验和，请参阅[发行说明](/desktop/release-notes)。*

## 系统要求

<Tabs :tabs="[{label:'Mac with Apple silicon',value:'Mac with Apple silicon'},{label:'Mac with Intel chip',value:'Mac with Intel chip'}]">

<TabItem value="Mac with Apple silicon">

- 受支持的 macOS 版本。

  > [!IMPORTANT]
  >
  > Docker Desktop 支持当前和之前的两个主要 macOS 版本。随着新的 macOS 主要版本正式发布，Docker 停止支持最旧的版本，并支持最新版本的 macOS（以及之前的两个版本）。

- 至少 4 GB 内存。
- 可选: Apple silicon 上提供 Docker VMM。有关更多信息，请参阅[虚拟机管理器](/desktop/features/vmm/)。
- 为获得最佳体验，建议你安装 Rosetta 2。Rosetta 2 不再是严格要求的，但在使用 Darwin/AMD64 时，仍有一些可选的命令行工具需要 Rosetta 2。要从命令行手动安装 Rosetta 2，请运行以下命令:

   ```console
   $ softwareupdate --install-rosetta
   ```

</TabItem>

<TabItem value="Mac with Intel chip">

- 受支持的 macOS 版本。

  > [!IMPORTANT]
  >
  > Docker Desktop 支持当前和之前的两个主要 macOS 版本。随着新的 macOS 主要版本正式发布，Docker 停止支持最旧的版本，并支持最新版本的 macOS（以及之前的两个版本）。

- 至少 4 GB 内存。

</TabItem>

</Tabs>

> **安装或更新之前**
>
> - 退出可能在后台调用 Docker 的工具（Visual Studio Code、终端、代理应用程序）。
>
> - 如果你管理集群或通过 MDM 安装，请使用 [**PKG 安装程序**](/desktop/enterprise/enterprise-deployment/pkg-install-and-configure)。
>
> - 在安装完成之前保持安装程序卷的挂载状态。
>
> 如果遇到 "Docker.app is damaged" 对话框，请参阅[在 macOS 上修复 "Docker.app is damaged"](/desktop/troubleshoot-and-support/troubleshoot/topics)。

## 在 Mac 上安装并运行 Docker Desktop

> [!TIP]
>
> 请参阅[常见问题](/desktop/troubleshoot-and-support/faqs/general#how-do-I-run-docker-desktop-without-administrator-privileges)了解如何安装和运行 Docker Desktop 而无需管理员权限。

### 交互式安装

1. 使用页面顶部的下载按钮或从[发行说明](/desktop/release-notes)下载安装程序。

1. 双击 `Docker.dmg` 打开安装程序，然后将 Docker 图标拖到 **Applications** 文件夹。默认情况下，Docker Desktop 安装在 `/Applications/Docker.app`。

1. 双击 **Applications** 文件夹中的 `Docker.app` 以启动 Docker。

1. Docker 菜单显示 Docker 订阅服务协议。

    以下是关键点的摘要:
    - Docker Desktop 对于小型企业（少于 250 名员工且年收入少于 1000 万美元）、个人使用、教育和非商业开源项目是免费的。
    - 否则，专业使用需要付费订阅。
    - 政府实体也需要付费订阅。
    - Docker Pro、Team 和 Business 订阅包括 Docker Desktop 的商业使用。

1. 选择 **Accept** 继续。

   请注意，如果你不同意条款，Docker Desktop 将不会运行。你可以选择稍后通过打开 Docker Desktop 来接受条款。

   有关更多信息，请参阅 [Docker Desktop 订阅服务协议](https://www.docker.com/legal/docker-subscription-service-agreement)。建议你还阅读[常见问题](https://www.docker.com/pricing/faq)。

1. Docker Desktop 启动。无需进一步配置，也不会要求你输入密码。

   Docker Desktop 应用默认配置，不需要特权访问: Docker CLI 工具安装在 `$HOME/.docker/bin` 下，该目录已添加到你的 `PATH`，并且不会创建默认的 Docker 套接字。要在安装后更改其中任何一项，请转到 **Settings** > **Advanced**。请参阅[高级（仅限 Mac）](/desktop/settings-and-maintenance/settings#advanced-mac-only)。

   > [!NOTE]
   >
   > 在 Docker Desktop 版本 4.88.0 及更早版本中，这些选项在安装期间呈现。从安装窗口中选择:
   >
   > - **Use recommended settings (requires password)**。这让 Docker Desktop 自动设置必要的配置设置。
   > - **Use advanced settings**。然后你可以设置 Docker CLI 工具在系统或用户目录中的位置，启用默认 Docker 套接字，并启用特权端口映射。
   >
   > 然后选择 **Finish**。如果你应用了任何需要密码的配置，请输入密码以确认你的选择。

### 从命令行安装

从页面顶部的下载按钮或从[发行说明](/desktop/release-notes)下载 `Docker.dmg` 后，在终端中运行以下命令以在 **Applications** 文件夹中安装 Docker Desktop:

```console
$ sudo hdiutil attach Docker.dmg
$ sudo /Volumes/Docker/Docker.app/Contents/MacOS/install
$ sudo hdiutil detach /Volumes/Docker
```

默认情况下，Docker Desktop 安装在 `/Applications/Docker.app`。由于 macOS 通常在首次使用应用程序时执行安全检查，因此 `install` 命令可能需要几分钟才能运行。

#### 安装程序标志

`install` 命令接受以下标志:

##### 安装行为

- `--accept-license`: 现在接受 [Docker 订阅服务协议](https://www.docker.com/legal/docker-subscription-service-agreement)，而不是在首次运行应用程序时要求接受。
- `--user=<username>`: 在安装期间一次性执行特权配置。这消除了用户在首次运行时授予 root 权限的需要。有关更多信息，请参阅[特权助手权限要求](/desktop/setup/install/mac-permission-requirements#permission-requirements)。要查找用户名，请在 CLI 中输入 `ls /Users`。
- `--backend=docker-vmm`: 在安装时选择 Docker VMM 引擎。需要 Apple silicon。`docker-vmm` 是 Mac 上唯一受支持的值；任何其他值都会导致安装失败。有关更多信息，请参阅[虚拟机管理器](/desktop/features/vmm/)。

##### 安全和访问

- `--allowed-org=<org namespace>`: 要求用户在运行应用程序时登录并成为指定 Docker Hub [组织命名空间](/accounts/organization/setup/#names-versus-namespaces)的成员。使用命名空间，而不是组织显示名称。有关配置详细信息，请参阅[配置登录强制](/desktop/enterprise/enforce-sign-in/methods)。
- `--admin-settings`: 自动创建 `admin-settings.json` 文件，管理员使用该文件控制其组织内客户端机器上的某些 Docker Desktop 设置。有关更多信息，请参阅[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)。
  - 必须与 `--allowed-org=<org namespace>` 标志一起使用。
  - 例如: `--allowed-org=<org namespace> --admin-settings="{'configurationFileVersion': 2, 'enhancedContainerIsolation': {'value': true, 'locked': false}}"`

##### 代理配置

- `--proxy-http-mode=<mode>`: 设置 HTTP 代理模式。两种模式是 `system`（默认）或 `manual`。
- `--override-proxy-http=<URL>`: 设置必须用于传出 HTTP 请求的 HTTP 代理的 URL。需要 `--proxy-http-mode` 为 `manual`。
- `--override-proxy-https=<URL>`: 设置必须用于传出 HTTPS 请求的 HTTP 代理的 URL，需要 `--proxy-http-mode` 为 `manual`
- `--override-proxy-exclude=<hosts/domains>`: 绕过主机和域的代理设置。这是一个逗号分隔的列表。
- `--override-proxy-pac=<PAC file URL>`: 设置 PAC 文件 URL。此设置仅在使用 `manual` 代理模式时生效。
- `--override-proxy-embedded-pac=<PAC script>`: 指定嵌入式 PAC（代理自动配置）脚本。此设置仅在使用 `manual` 代理模式时生效，并且优先于 `--override-proxy-pac` 标志。
- `--proxy-enable-kerberosntlm`: 启用 Kerberos 和 NTLM 代理身份验证。如果启用此功能，请确保你的代理服务器已正确配置为进行 Kerberos/NTLM 身份验证。

> [!IMPORTANT]
>
> 传递给 `--override-proxy-http` 和 `--override-proxy-https` 的地址在安装期间会进行验证，无效值会导致安装失败:
>
> - 地址必须包含端口，例如 `http://proxy.example.com:3128`。没有端口的地址将被拒绝。
> - 地址不得包含凭据。对于经过身份验证的代理，请使用 `--proxy-enable-kerberosntlm`。
> - 如果省略方案，则会为你添加 `http://`。接受 `http://`、`https://` 和 `socks5://`。

###### 指定 PAC 文件的示例

```console
$ sudo /Applications/Docker.app/Contents/MacOS/install --user testuser --proxy-http-mode="manual" --override-proxy-pac="http://localhost:8080/myproxy.pac"
```

###### 指定 PAC 脚本的示例

```console
$ sudo /Applications/Docker.app/Contents/MacOS/install --user testuser --proxy-http-mode="manual" --override-proxy-embedded-pac="function FindProxyForURL(url, host) { return \"DIRECT\"; }"
```

> [!TIP]
>
> 作为 IT 管理员，你可以使用端点管理（MDM）软件来识别环境中 Docker Desktop 实例的数量及其版本。这可以提供准确的许可证报告，帮助确保你的机器使用最新版本的 Docker Desktop，并使你能够[强制登录](/desktop/enterprise/enforce-sign-in/)。
> - [Intune](https://learn.microsoft.com/en-us/mem/intune/apps/app-discovered-apps)
> - [Jamf](https://docs.jamf.com/10.25.0/jamf-pro/administrator-guide/Application_Usage.html)
> - [Kandji](https://support.kandji.io/support/solutions/articles/72000559793-view-a-device-application-list)
> - [Kolide](https://www.kolide.com/features/device-inventory/properties/mac-apps)
> - [Workspace One](https://blogs.vmware.com/euc/2022/11/how-to-use-workspace-one-intelligence-to-manage-app-licenses-and-reduce-costs.html)

## 下一步

- 探索 [Docker 的订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopMacInstall)，了解 Docker 可以为你提供什么。
- [构建和共享容器化应用程序](https://docs.docker.com/learn/paths/get-started-with-docker-containers/)。
- [探索 Docker Desktop](/desktop/use-desktop/) 及其所有功能。
- [故障排除](/desktop/troubleshoot-and-support/troubleshoot/)描述了常见问题、解决方法、如何运行和提交诊断以及提交问题。
- [常见问题](/desktop/troubleshoot-and-support/faqs/general)提供了常见问题的答案。
- [发行说明](/desktop/release-notes)列出了与 Docker Desktop 版本相关的组件更新、新功能和改进。
- [备份和恢复数据](/desktop/settings-and-maintenance/backup-and-restore)提供了有关备份和恢复与 Docker 相关的数据的说明。
