---
title: 在 RHEL 上安装 Docker Desktop
description: 在 RHEL 上安装 Docker Desktop 的说明
---

# 在 RHEL 上安装 Docker Desktop

> **Docker Desktop 条款**
>
> 在大型企业（超过 250 名员工或年收入超过 1000 万美元）中商业使用 Docker Desktop 需要[付费订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopRhelInstall)。

本页包含有关如何在 Red Hat Enterprise Linux (RHEL) 发行版上安装、启动和升级 Docker Desktop 的信息。

## 先决条件

要成功安装 Docker Desktop，你必须:

- 满足[一般系统要求](/desktop/setup/install/linux/#general-system-requirements)。
- 拥有 64 位版本的 RHEL 9 或 RHEL 10。

- 如果未安装 `pass`，或无法安装，你必须启用 [CodeReady Linux Builder (CRB) 仓库](https://access.redhat.com/articles/4348511)和 [Extra Packages for Enterprise Linux (EPEL)](https://docs.fedoraproject.org/en-US/epel/)。

   <Tabs :tabs="[{label:'RHEL 10',value:'RHEL 10'},{label:'RHEL 9',value:'RHEL 9'}]" group-id="os_version">

   <TabItem value="RHEL 10">

   ```console
   $ sudo subscription-manager repos --enable codeready-builder-for-rhel-10-$(arch)-rpms
   $ sudo dnf install https://dl.fedoraproject.org/pub/epel/epel-release-latest-10.noarch.rpm
   $ sudo dnf install pass
   ```

   </TabItem>

   <TabItem value="RHEL 9">

   ```console
   $ sudo subscription-manager repos --enable codeready-builder-for-rhel-9-$(arch)-rpms
   $ sudo dnf install https://dl.fedoraproject.org/pub/epel/epel-release-latest-9.noarch.rpm
   $ sudo dnf install pass
   ```

   </TabItem>

   </Tabs>

- 对于 GNOME 桌面环境，你必须安装 AppIndicator 和 KStatusNotifierItem [GNOME 扩展](https://extensions.gnome.org/extension/615/appindicator-support/)。你还必须启用 EPEL。

   <Tabs :tabs="[{label:'RHEL 10',value:'RHEL 10'},{label:'RHEL 9',value:'RHEL 9'}]" group-id="os_version">

   <TabItem value="RHEL 10">

   ```console
   $ # 如上所述启用 EPEL
   $ sudo dnf install gnome-shell-extension-appindicator
   $ sudo gnome-extensions enable appindicatorsupport@rgcjonas.gmail.com
   ```

   </TabItem>

   <TabItem value="RHEL 9">

   ```console
   $ # 如上所述启用 EPEL
   $ sudo dnf install gnome-shell-extension-appindicator
   $ sudo gnome-extensions enable appindicatorsupport@rgcjonas.gmail.com
   ```

   </TabItem>

   </Tabs>

- 如果你不使用 GNOME，则必须安装 `gnome-terminal` 以启用从 Docker Desktop 访问终端:

   ```console
   $ sudo dnf install gnome-terminal
   ```

## 安装 Docker Desktop

要在 RHEL 上安装 Docker Desktop:

1. 设置 Docker 的包仓库，如下所示:

   ```console
   $ sudo dnf config-manager --add-repo https://download.docker.com/linux/rhel/docker-ce.repo
   ```

2. 下载最新的 [RPM 包](https://desktop.docker.com/linux/main/amd64/docker-desktop-x86_64-rhel.rpm?utm_source=docker&utm_medium=webreferral&utm_campaign=docs-driven-download-linux-amd64)。

3. 使用 dnf 安装包，如下所示:

   ```console
   $ sudo dnf install ./docker-desktop-x86_64-rhel.rpm
   ```

RPM 包包含一个后安装脚本，该脚本会自动完成额外的设置步骤。

后安装脚本:

- 在 Docker Desktop 二进制文件上设置功能以映射特权端口和设置资源限制。
- 将 Kubernetes 的 DNS 名称添加到 `/etc/hosts`。
- 创建从 `/usr/local/bin/com.docker.cli` 到 `/usr/bin/docker` 的符号链接。这是因为经典 Docker CLI 安装在 `/usr/bin/docker`。Docker Desktop 安装程序还会安装一个 Docker CLI 二进制文件，该二进制文件包括云集成功能，本质上是 Compose CLI 的包装器，位于 `/usr/local/bin/com.docker.cli`。符号链接确保包装器可以访问经典 Docker CLI。
- 创建从 `/usr/libexec/qemu-kvm` 到 `/usr/local/bin/qemu-system-x86_64` 的符号链接。

## 启动 Docker Desktop

要启动 Docker Desktop for Linux:

1. 在你的 Gnome/KDE 桌面中导航到 Docker Desktop 应用程序。

2. 选择 **Docker Desktop** 以启动 Docker。

   Docker 订阅服务协议显示。

3. 选择 **Accept** 继续。接受条款后 Docker Desktop 启动。

   请注意，如果你不同意条款，Docker Desktop 将不会运行。你可以选择稍后通过打开 Docker Desktop 来接受条款。

   有关更多信息，请参阅 [Docker Desktop 订阅服务协议](https://www.docker.com/legal/docker-subscription-service-agreement)。建议你还阅读[常见问题](https://www.docker.com/pricing/faq)。

或者，打开终端并运行:

```console
$ systemctl --user start docker-desktop
```

当 Docker Desktop 启动时，它会创建一个专用的 [context](https://docs.docker.com/engine/context/working-with-contexts)，Docker CLI 可以将其用作目标，并将其设置为当前使用的上下文。这是为了避免与可能在 Linux 主机上运行并使用默认上下文的本地 Docker Engine 发生冲突。在关闭时，Docker Desktop 会将当前上下文重置为之前的上下文。

Docker Desktop 安装程序会更新主机上的 Docker Compose 和 Docker CLI 二进制文件。它安装 Docker Compose V2 并让用户可以选择从设置面板将其链接为 docker-compose。Docker Desktop 在 `/usr/local/bin/com.docker.cli` 中安装新的 Docker CLI 二进制文件，该二进制文件包括云集成功能，并在 `/usr/local/bin` 创建指向经典 Docker CLI 的符号链接。

成功安装 Docker Desktop 后，你可以通过运行以下命令检查这些二进制文件的版本:

```console
$ docker compose version
Docker Compose version v2.39.4

$ docker --version
Docker version 28.4.0, build d8eb465

$ docker version
Client:
 Version:           28.4.0
 API version:       1.51
 Go version:        go1.24.7
<...>
```

要启用 Docker Desktop 在登录时启动，从 Docker 菜单中选择 **Settings** > **General** > **Start Docker Desktop when you sign in to your computer**。

或者，打开终端并运行:

```console
$ systemctl --user enable docker-desktop
```

要停止 Docker Desktop，选择 Docker 菜单图标以打开 Docker 菜单并选择 **Quit Docker Desktop**。

或者，打开终端并运行:

```console
$ systemctl --user stop docker-desktop
```

> [!TIP]
>
> 要将 Red Hat 订阅数据附加到容器，请参阅 [Red Hat 验证的解决方案](https://access.redhat.com/solutions/5870841)。
>
> 例如:
> ```console
> $ docker run --rm -it -v "/etc/pki/entitlement:/etc/pki/entitlement" -v "/etc/rhsm:/etc/rhsm-host" -v "/etc/yum.repos.d/redhat.repo:/etc/yum.repos.d/redhat.repo" registry.access.redhat.com/ubi9
> ```

## 升级 Docker Desktop

一旦发布了 Docker Desktop 的新版本，Docker UI 会显示通知。每次要升级 Docker Desktop 时，你都需要首先删除之前的版本，然后下载新包。运行:

```console
$ sudo dnf remove docker-desktop
$ sudo dnf install ./docker-desktop-<arch>-rhel.rpm
```

## 下一步

- 查看 [Docker 的订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopRhelInstall)，了解 Docker 可以为你提供什么。
- 查看[开始使用 Docker](https://docs.docker.com/learn/paths/get-started-with-docker-containers/) 以了解如何构建镜像并将其作为容器化应用程序运行。
- [探索 Docker Desktop](/desktop/use-desktop/) 及其所有功能。
- [故障排除](/desktop/troubleshoot-and-support/troubleshoot/)描述了常见问题、解决方法、如何运行和提交诊断以及提交问题。
- [常见问题](/desktop/troubleshoot-and-support/faqs/general)提供了常见问题的答案。
- [发行说明](/desktop/release-notes)列出了与 Docker Desktop 版本相关的组件更新、新功能和改进。
- [备份和恢复数据](/desktop/settings-and-maintenance/backup-and-restore)提供了有关备份和恢复与 Docker 相关的数据的说明。
