---
title: PKG 安装程序
description: 了解如何使用 PKG 安装程序大规模部署 Docker Desktop for Mac。
---

# PKG 安装程序

> **订阅：** Business  
> **面向：** 管理员

PKG 包支持各种 MDM（移动设备管理）解决方案，使其成为批量安装的理想选择，消除了个别用户手动设置的需要。使用此包，IT 管理员可以确保标准化、策略驱动的 Docker Desktop 安装，提高其组织的效率和软件管理能力。

## 交互式安装

1. 在 [Docker Home](http://app.docker.com) 中，选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Deploy**。
1. 在 **macOS** 选项卡中，选择 **Download PKG installer** 按钮。
1. 下载完成后，双击 `Docker.pkg` 运行安装程序。
1. 按照安装向导上的说明授权安装程序并继续安装。
   - **Introduction**：选择 **Continue**。
   - **License**：查看许可协议并选择 **Agree**。
   - **Destination Select**：此步骤是可选的。建议您保留默认的安装目标（通常是 `Macintosh HD`）。选择 **Continue**。
   - **Installation Type**：选择 **Install**。
   - **Installation**：使用管理员密码或 Touch ID 进行身份验证。
   - **Summary**：安装完成后，选择 **Close**。

> [!NOTE]
>
> 使用 PKG 安装 Docker Desktop 时，应用内更新会自动禁用。这确保组织可以保持版本一致性并防止未经批准的更新。对于使用 `.dmg` 安装程序安装的 Docker Desktop，应用内更新仍然受支持。
>
> Docker Desktop 会在有更新可用时通知您。要更新 Docker Desktop，请从 Docker Home 下载最新的安装程序。导航到 **Deploy** 页面。
>
> 要了解新版本的最新信息，请查看[发行说明](/desktop/release-notes)页面。

## 从命令行安装

1. 在 [Docker Home](http://app.docker.com) 中，选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Deploy**。
1. 在 **macOS** 选项卡中，选择 **Download PKG installer** 按钮。
1. 在终端中，运行以下命令：

   ```console
   $ sudo installer -pkg "/path/to/Docker.pkg" -target /Applications
   ```

## 其他资源

- 了解如何使用 [Intune](/desktop/enterprise/enterprise-deployment/use-intune) 或 [Jamf Pro](/desktop/enterprise/enterprise-deployment/use-jamf-pro) 部署 Docker Desktop for Mac
- 探索如何为您的用户[强制登录](/desktop/enterprise/enforce-sign-in/methods#mac-plist-file-method)。
