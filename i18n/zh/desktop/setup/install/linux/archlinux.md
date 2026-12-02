---
title: 在基于 Arch 的发行版上安装 Docker Desktop
description: 在基于 Arch 的各种发行版上安装 Docker Desktop Arch 包的说明。主要面向想要在各种基于 Arch 的发行版上试用 Docker Desktop 的黑客。
---

# 在基于 Arch 的发行版上安装 Docker Desktop

> **可用性:** 实验性

> **Docker Desktop 条款**
>
> 在大型企业（超过 250 名员工或年收入超过 1000 万美元）中商业使用 Docker Desktop 需要[付费订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopArchlinuxInstall)。

本页包含有关如何在基于 Arch 的发行版上安装、启动和升级 Docker Desktop 的信息。

## 先决条件

要成功安装 Docker Desktop，你必须满足[一般系统要求](/desktop/setup/install/linux/#general-system-requirements)。

## 安装 Docker Desktop

1. [在 Linux 上安装 Docker 客户端二进制文件](/engine/install/binaries#install-daemon-and-client-binaries-on-linux)。Docker 客户端的静态二进制文件可用于 Linux，作为 `docker`。你可以使用:

   ```console
   $ wget https://download.docker.com/linux/static/stable/x86_64/docker-29.10.1.tgz -qO- | tar xvfz - docker/docker --strip-components=1
   $ sudo cp -rp ./docker /usr/local/bin/ && rm -r ./docker
   ```

2. 从[发行说明](/desktop/release-notes)下载最新的 Arch 包。

3. 安装包:

   ```console
   $ sudo pacman -U ./docker-desktop-x86_64.pkg.tar.zst
   ```

   默认情况下，Docker Desktop 安装在 `/opt/docker-desktop`。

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

## 下一步

- 探索 [Docker 的订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsDesktopArchlinuxInstall)，了解 Docker 可以为你提供什么。
- 查看[开始使用 Docker](https://docs.docker.com/learn/paths/get-started-with-docker-containers/) 以了解如何构建镜像并将其作为容器化应用程序运行。
- [探索 Docker Desktop](/desktop/use-desktop/) 及其所有功能。
- [故障排除](/desktop/troubleshoot-and-support/troubleshoot/)描述了常见问题、解决方法、如何运行和提交诊断以及提交问题。
- [常见问题](/desktop/troubleshoot-and-support/faqs/general)提供了常见问题的答案。
- [发行说明](/desktop/release-notes)列出了与 Docker Desktop 版本相关的组件更新、新功能和改进。
- [备份和恢复数据](/desktop/settings-and-maintenance/backup-and-restore)提供了有关备份和恢复与 Docker 相关的数据的说明。
