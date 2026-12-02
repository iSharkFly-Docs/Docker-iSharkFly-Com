---
title: 快速安装 Docker Desktop
description: 在您的计算机上安装 Docker Desktop，启动它并运行测试容器。
---

# 快速安装 Docker Desktop

Docker Desktop 包含 Docker Engine、Docker CLI、Buildx 和 Compose。对于没有桌面环境的 Linux 服务器，请改用 [Docker Engine](/get-docker/engine)。

## 下载和安装

<Tabs :tabs="[{label:'Mac',value:'Mac'},{label:'Windows',value:'Windows'},{label:'Linux',value:'Linux'}]">

<TabItem value="Mac">

1. 下载适用于 [Apple silicon](https://desktop.docker.com/mac/main/arm64/Docker.dmg) 或 [Intel](https://desktop.docker.com/mac/main/amd64/Docker.dmg) 的 Docker Desktop。
2. 打开 `Docker.dmg` 并将 Docker 拖到 **Applications**（应用程序）。
3. 从 **Applications**（应用程序）打开 **Docker** 并接受订阅协议以启动 Docker Desktop。

有关系统要求、权限和安装选项，请参阅 [Mac 安装说明](/desktop/setup/install/mac-install)。

</TabItem>

<TabItem value="Windows">

1. 检查 [Windows 系统要求](/desktop/setup/install/windows-install#system-requirements)。
2. 下载 [x86_64 安装程序](https://desktop.docker.com/win/main/amd64/Docker%20Desktop%20Installer.exe)。对于 Arm 设备，请使用 [Windows 安装说明](/desktop/setup/install/windows-install)中的下载链接。
3. 打开安装程序并按照提示操作。如果提示，请重启 Windows。
4. 从**开始**菜单打开 **Docker Desktop** 并接受订阅协议。

完整说明涵盖 WSL 2 设置、支持的 Windows 版本和安装选项。

</TabItem>

<TabItem value="Linux">

Linux 上的 Docker Desktop 需要桌面环境和 KVM 虚拟化。选择您的发行版以获取要求和软件包安装步骤：

- [Ubuntu](/desktop/setup/install/linux/ubuntu)
- [Debian](/desktop/setup/install/linux/debian)
- [Fedora](/desktop/setup/install/linux/fedora)

安装后，从应用程序菜单打开 **Docker Desktop**。有关支持的平台和虚拟化设置，请参阅 [Linux 上的 Docker Desktop](/desktop/setup/install/linux/)。

</TabItem>

</Tabs>

> [!NOTE]
>
> 在大型企业（超过 250 名员工或年收入超过 1000 万美元）中商业使用 Docker Desktop 需要付费订阅。请参阅 [Docker Desktop 许可](/subscription-billing/desktop-license)。

## 检查安装

在 Docker Desktop 运行时，打开终端并运行：

```console
$ docker version
$ docker run hello-world
```

第一个命令显示客户端和服务器版本。第二个命令下载测试镜像并运行一个打印确认消息的容器。
