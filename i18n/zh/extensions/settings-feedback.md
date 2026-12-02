---
title: Docker 扩展的设置和反馈
description: 扩展
---

# Docker 扩展的设置和反馈

## 设置

### 打开或关闭扩展

Docker 扩展默认关闭。要更改你的设置：

1. 导航到 **设置**。
2. 选择 **扩展** 选项卡。
3. 在 **启用 Docker 扩展** 旁边，选择或清除复选框以设置你想要的状态。
4. 在右下角，选择 **应用**。

> [!NOTE]
>
> 如果你是[组织所有者](/accounts/organization/manage/manage-a-team#what-is-an-organization-owner)，你可以为用户关闭扩展。打开 `settings-store.json` 文件，并将 `"extensionsEnabled"` 设置为 `false`。
> `settings-store.json` 文件位于：
>   - Mac 上的 `~/Library/Group Containers/group.com.docker/settings-store.json`
>   - Windows 上的 `C:\Users\[USERNAME]\AppData\Roaming\Docker\settings-store.json`
>
> 这也可以通过[强化的 Docker Desktop](/desktop/enterprise/hardened-desktop/) 完成

### 打开或关闭市场中不可用的扩展

你可以通过市场或扩展 SDK 工具安装扩展。你可以选择仅允许已发布的扩展。这些是已在扩展市场中审查和发布的扩展。

1. 导航到 **设置**。
2. 选择 **扩展** 选项卡。
3. 在 **仅允许通过 Docker 市场分发的扩展** 旁边，选择或清除复选框以设置你想要的状态。
4. 在右下角，选择 **应用**。

### 查看由扩展创建的容器

默认情况下，由扩展创建的容器在 Docker Desktop 仪表板和 Docker CLI 的容器列表中是隐藏的。要使它们可见，请更新你的设置：

1. 导航到 **设置**。
2. 选择 **扩展** 选项卡。
3. 在 **显示 Docker 扩展系统容器** 旁边，选择或清除复选框以设置你想要的状态。
4. 在右下角，选择 **应用**。

> [!NOTE]
>
> 启用扩展本身不会使用计算机资源（CPU / 内存）。
>
> 特定扩展可能会使用计算机资源，这取决于每个扩展的功能和实现，但启用扩展没有保留的资源或使用成本。

## 提交反馈

可以通过专用的 Slack 频道或 GitHub 向扩展作者提供反馈。要提交关于特定扩展的反馈：

1. 导航到 Docker Desktop 仪表板并选择 **管理** 选项卡。
   这将显示你已安装的扩展列表。
2. 选择你想要提供反馈的扩展。
3. 滚动到扩展描述的底部，根据扩展选择：
    - 支持
    - Slack
    - 问题。你将被发送到 Docker Desktop 外部的页面以提交你的反馈。

如果扩展没有提供反馈方式，请联系我们，我们将为你传递反馈。要提供反馈，请选择 **扩展市场** 右侧的 **提供反馈**。
