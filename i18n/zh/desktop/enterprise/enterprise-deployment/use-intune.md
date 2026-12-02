---
title: 使用 Intune 部署
description: 使用 Intune（Microsoft 的基于云的设备管理工具）部署 Docker Desktop
---

# 使用 Intune 部署

> **面向：** 管理员

了解如何使用 Microsoft Intune 在 Windows 和 macOS 设备上部署 Docker Desktop。它涵盖应用程序创建、安装程序配置以及分配给用户或设备。

<Tabs :tabs="[{label:'Windows',value:'Windows'},{label:'Mac',value:'Mac'}]">

<TabItem value="Windows">

1. 登录到您的 Intune 管理中心。
2. 添加新应用程序。选择 **Apps**，然后选择 **Windows**，然后选择 **Add**。
3. 对于应用程序类型，选择 **Windows app (Win32)**
4. 选择 `intunewin` 包。
5. 填写必需的详细信息，例如描述、发布者或应用程序版本，然后选择 **Next**。
6. 可选：在 **Program** 选项卡上，您可以更新 **Install command** 字段以满足您的需求。该字段预填充为 `msiexec /i "DockerDesktop.msi" /qn`。有关可进行的更改的示例，请参阅[常见安装场景](/desktop/enterprise/enterprise-deployment/msi-install-and-configure)。

   > [!TIP]
   >
   > 建议您配置 Intune 部署以在成功安装时计划重新启动机器。
   >
   > 这是因为 Docker Desktop 安装程序会根据您的引擎选择安装 Windows 功能，并更新 `docker-users` 本地组的成员资格。
   >
   > 您可能还想设置 Intune 根据返回代码确定行为并监视返回代码 `3010`。返回代码 3010 表示安装成功但需要重新启动。

7. 完成其余选项卡，然后查看并创建应用程序。

</TabItem>

<TabItem value="Mac">

首先，上传包：

1. 登录到您的 Intune 管理中心。
2. 添加新应用程序。选择 **Apps**，然后选择 **macOS**，然后选择 **Add**。
3. 选择 **Line-of-business app**，然后选择 **Select**。
4. 上传 `Docker.pkg` 文件并填写必需的详细信息。

接下来，分配应用程序：

1. 添加应用程序后，导航到 Intune 中的 **Assignments**。
2. 选择 **Add group** 并选择要将应用程序分配给的用户或设备组。
3. 选择 **Save**。

</TabItem>

</Tabs>

## 其他资源

- [探索常见问题解答](/desktop/enterprise/enterprise-deployment/faq)。
- 了解如何为您的用户[强制登录](/desktop/enterprise/enforce-sign-in/)。
