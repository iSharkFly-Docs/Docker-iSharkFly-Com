---
title: Docker Desktop 版本发布常见问题
description: 关于 Docker Desktop 发布频率、支持版本、安装旧版本和下载错误的常见问题解答
---

# Docker Desktop 版本发布常见问题

### 新版本发布频率如何？

除非有需要更快发布的关键修复，否则新版本每周发布一次。

**软件更新**选项卡中的**自动检查更新**设置默认开启。这意味着当有新版本可用时，您会在 Docker 菜单中收到通知，并在 Docker Desktop 仪表板上看到通知徽章。

在 Mac 和 Windows 上，您还可以通过选择**始终下载更新**复选框让 Docker Desktop 在后台自动下载新更新。

有时新版本会在几天内逐步推出。因此，如果您等待，很快就会收到更新。或者，您可以在 Docker 菜单中选择**检查更新**以立即获取最新版本。

### 如何确保组织中的所有用户使用相同的版本？

这由您的 IT 管理员的端点管理软件管理。

### 支持哪些 Docker Desktop 版本？

> [!IMPORTANT]
>
> 距最新版本发布超过六个月的 Docker Desktop 版本无法下载。先前的发布说明可在[文档仓库](https://github.com/docker/docs/tree/main/content/manuals/desktop/previous-versions)中找到。

Docker 支持涵盖：

- Docker Business：比最新版本早六个月以内的版本。修复仅适用于最新版本。
- Docker Pro 和 Team：仅支持最新版本。

有关详细信息，请参阅[支持的版本](/support/#supported-versions)。

Docker 建议运行最新的 Docker Desktop 版本。请参阅[发布说明](/desktop/release-notes)了解最新版本和下载链接。

### 如何安装旧版本？

安装程序仅限于[六个月下载窗口期](#which-docker-desktop-versions-are-supported)。选择在[发布说明](/desktop/release-notes)中仍包含**下载 Docker Desktop** 链接的版本。

安装命令不带版本号。通过下载该版本的安装程序来选择版本，然后运行适用于您操作系统的安装步骤。

1. 打开[发布说明](/desktop/release-notes)。
2. 转到您想要的版本。在版本标题和日期下，查找包含 Windows、Mac 和 Linux 链接的**下载 Docker Desktop** 部分。
3. 如果该部分缺失，Docker 不提供该条目的安装程序。选择包含**下载 Docker Desktop** 的其他版本。
4. 下载适用于您平台的安装程序。
5. 如果已安装较新版本的 Docker Desktop，请在安装旧版本之前先[卸载](/desktop/uninstall)它。
6. 安装您下载的版本：

   - [在 Windows 上安装 Docker Desktop](/desktop/setup/install/windows-install)
   - [在 Mac 上安装 Docker Desktop](/desktop/setup/install/mac-install)
   - [在 Linux 上安装 Docker Desktop](/desktop/setup/install/linux/)

### 为什么下载时出现 403 错误？

`403 Forbidden` 响应意味着该构建的安装程序无法下载。这通常意味着该构建在[六个月下载窗口期](#which-docker-desktop-versions-are-supported)之外。这适用于 Windows、Mac 和 Linux，无论您使用浏览器、包管理器还是其他下载工具。失败发生在获取安装程序时，而不是在运行安装命令时。

下载在[发布说明](/desktop/release-notes)中包含**下载 Docker Desktop** 部分的版本。
