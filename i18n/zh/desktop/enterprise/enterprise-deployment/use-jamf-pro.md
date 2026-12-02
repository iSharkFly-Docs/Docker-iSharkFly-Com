---
title: 使用 Jamf Pro 部署
description: 使用 Jamf Pro 部署 Docker Desktop for Mac
---

# 使用 Jamf Pro 部署

> **面向：** 管理员

了解如何使用 Jamf Pro 部署 Docker Desktop for Mac，包括上传安装程序和创建部署策略。

首先，上传包：

1. 在 Jamf Pro 控制台中，导航到 **Computers** > **Management Settings** > **Computer Management** > **Packages**。
2. 选择 **New** 以添加新包。
3. 上传 `Docker.pkg` 文件。

接下来，创建部署策略：

1. 导航到 **Computers** > **Policies**。
2. 选择 **New** 以创建新策略。
3. 输入策略名称，例如 "Deploy Docker Desktop"。
4. 在 **Packages** 选项卡下，添加您上传的 Docker 包。
5. 配置范围以定位您要在其上安装 Docker 的设备或设备组。
6. 保存策略并部署。

有关更多信息，请参阅 [Jamf Pro 官方文档](https://learn.jamf.com/en-US/bundle/jamf-pro-documentation-current/page/Policies.html)。

## 其他资源

- 了解如何为您的用户[强制登录](/desktop/enterprise/enforce-sign-in/)。
