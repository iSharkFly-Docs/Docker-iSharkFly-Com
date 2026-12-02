---
title: Docker Compose 安装概述
description: 了解如何安装 Docker Compose。Compose 在 Docker Desktop 上原生可用，也可作为 Docker Engine 插件和独立工具使用。
outline:
  - 2
  - 3
---

# Docker Compose 安装概述

本页总结了根据您的平台和需求安装 Docker Compose 的不同方式。

## 安装场景 

### Docker Desktop（推荐）

获取 Docker Compose 最简单且推荐的方法是安装 Docker Desktop。

Docker Desktop 包含 Docker Compose 以及 Docker Engine 和 Docker CLI，这些都是 Compose 的先决条件。

Docker Desktop 适用于：
- [Linux](/desktop/setup/install/linux/)
- [Mac](/desktop/setup/install/mac-install)
- [Windows](/desktop/setup/install/windows-install)

> [!TIP]
> 
> 如果您已经安装了 Docker Desktop，可以通过 Docker 菜单 ![whale menu](/assets/desktop/images/whale-x.svg) 中选择 **关于 Docker Desktop** 来检查您拥有的 Compose 版本。

### 插件（仅限 Linux）

> [!IMPORTANT]
>
> 此方法仅在 Linux 上可用。

如果您已经安装了 Docker Engine 和 Docker CLI，可以通过以下任一方式从命令行安装 Docker Compose 插件：
- [使用 Docker 的仓库](/compose/install/linux#install-using-the-repository)
- [手动下载并安装](/compose/install/linux#install-the-plugin-manually)

### 独立版本（旧版）

> [!WARNING]
>
> 不推荐使用此安装场景，仅出于向后兼容目的而支持。

您可以在 Linux 或 Windows Server 上[安装 Docker Compose 独立版本](/compose/install/standalone)。
