---
title: 安装 Docker Engine
description: 了解如何选择最适合您的方法来安装 Docker Engine。此客户端-服务器应用程序可用于 Linux、Mac、Windows 以及静态二进制文件。
---

# 安装 Docker Engine

本节介绍如何在 Linux 上安装 Docker Engine。Docker Engine 也可以通过 Docker Desktop 在 Windows、macOS 和 Linux 上使用。有关如何安装 Docker Desktop 的说明，请参阅：[Docker Desktop 概述](/desktop/)。

## 支持平台的安装步骤

点击平台链接以查看相关的安装步骤。

| 平台                                           | x86_64 / amd64 | arm64 / aarch64 | arm (32-bit) | ppc64le | s390x |
| :--------------------------------------------- | :------------: | :-------------: | :----------: | :-----: | :---: |
| [AlmaLinux](/engine/install/almalinux)                      |       ✅       |       ✅        |              |         |       |
| [CentOS](/engine/install/centos)                            |       ✅       |       ✅        |              |   ✅    |       |
| [Debian](/engine/install/debian)                            |       ✅       |       ✅        |      ✅      |   ✅    |       |
| [Fedora](/engine/install/fedora)                            |       ✅       |       ✅        |              |   ✅    |       |
| [Oracle Linux](/engine/install/oraclelinux)                 |       ✅       |       ✅        |              |         |       |
| [Raspberry Pi OS (32-bit)](/engine/install/raspberry-pi-os) |                |                 |      ⚠️      |         |       |
| [RHEL](/engine/install/rhel)                                |       ✅       |       ✅        |              |         |  ✅   |
| [Rocky Linux](/engine/install/rockylinux)                   |       ✅       |       ✅        |              |         |       |
| [Ubuntu](/engine/install/ubuntu)                            |       ✅       |       ✅        |      ✅      |   ✅    |  ✅   |
| [二进制文件](/engine/install/binaries)                        |       ✅       |       ✅        |      ✅      |         |       |

### 其他 Linux 发行版

> [!NOTE]
>
> 虽然以下说明可能有效，但 Docker 不会在衍生发行版上进行测试或验证安装。

- 如果您使用 Debian 衍生版本，如 "BunsenLabs Linux"、"Kali Linux" 或 "LMDE"(基于 Debian 的 Mint)，应遵循 [Debian](/engine/install/debian) 的安装说明，将您的发行版版本替换为相应的 Debian 版本。请参考您的发行版文档，了解哪个 Debian 版本与您的衍生版本相对应。
- 同样，如果您使用 Ubuntu 衍生版本，如 "Kubuntu"、"Lubuntu" 或 "Xubuntu"，您应遵循 [Ubuntu](/engine/install/ubuntu) 的安装说明，将您的发行版版本替换为相应的 Ubuntu 版本。请参考您的发行版文档，了解哪个 Ubuntu 版本与您的衍生版本相对应。
- 一些 Linux 发行版通过其软件包存储库提供 Docker Engine 软件包。这些软件包由 Linux 发行版的软件包维护者构建和维护，可能在配置上有所不同或是从修改过的源代码构建的。Docker 不参与这些软件包的发布，您应该向您的 Linux 发行版的问题跟踪器报告涉及这些软件包的任何错误或问题。

Docker 提供了用于手动安装 Docker Engine 的[二进制文件](/engine/install/binaries)。这些二进制文件是静态链接的，您可以在任何 Linux 发行版上使用它们。

## 发布渠道

Docker Engine 有两种类型的更新渠道，**稳定版** 和 **测试版**：

* **稳定版**渠道为您提供正式发布的最新版本。
* **测试版**渠道为您提供正式发布前准备测试的预发布版本。

请谨慎使用测试版渠道。预发布版本包括可能会发生重大更改的实验性和早期访问功能。

## 支持

Docker Engine 是一个开源项目，由 Moby 项目维护者和社区成员支持。Docker 不为 Docker Engine 提供支持。Docker 为 Docker 产品（包括使用 Docker Engine 作为其组件之一的 Docker Desktop）提供支持。

有关开源项目的信息，请参阅 [Moby 项目网站](https://mobyproject.org/)。

### 升级路径

补丁版本始终与其主版本和次版本向后兼容。

### 许可

在拥有超过 250 名员工或年收入超过 1000 万美元的大型企业中，通过 Docker Desktop 获得的 Docker Engine 的商业使用需要[付费订阅](https://www.docker.com/pricing?ref=Docs&refAction=DocsEngineInstall)。
Apache 许可证 2.0 版本。完整许可证请参阅 [LICENSE](https://github.com/moby/moby/blob/master/LICENSE)。

## 报告安全问题

如果您发现安全问题，我们要求您立即引起我们的注意。

请勿提交公开问题。请将您的报告私下提交至 security@docker.com。

我们非常感谢安全报告，Docker 将公开感谢您。

## 开始使用

设置 Docker 后，您可以通过[构建和共享容器化应用程序](https://docs.docker.com/learn/paths/get-started-with-docker-containers/)学习基础知识。
