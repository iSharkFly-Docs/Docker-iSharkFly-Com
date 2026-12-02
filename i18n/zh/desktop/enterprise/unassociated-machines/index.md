---
title: 管理未关联的机器
description: 了解如何在 Docker Home 中管理未关联的机器
---

# 管理未关联的机器

> **订阅：** Team、Business  
> **适用于：** 管理员

组织所有者可以识别、查看和管理可能与其组织相关联的 Docker Desktop 机器，
这些机器基于使用情况，但目前尚未链接到用户帐户。此自助服务功能可帮助您了解整个组织中的 Docker
Desktop 使用情况，并在无需 IT 参与的情况下简化用户入职流程。

## Docker 如何识别未关联的机器

Docker 使用遥测数据来识别哪些机器可能属于您的组织：

- 域名匹配：使用与您组织相关联的电子邮件域名登录的用户
- 注册表模式：分析表明组织使用情况的容器注册表访问模式

## 查看未关联的机器

要查看有关未关联机器的详细信息：

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Unassociated**。

机器列表显示：

- 机器 ID（Docker 生成的标识符）
- 用于预测用户是否属于您组织的注册表地址
- 用户电子邮件（仅在用户使用时登录到 Docker Desktop 时显示）
- Docker Desktop 版本
- 操作系统（OS）
- 最后活动日期
- 强制登录状态

您可以：

- 将列表导出为 CSV
- 对单个或多个机器执行操作

## 为未关联的机器启用强制登录

> [!IMPORTANT]
>
> 未关联机器的强制登录与通过 `registry.json` 和配置配置文件提供的
> [组织级强制登录](/desktop/enterprise/enforce-sign-in/)不同。此强制登录
> 仅要求用户登录，以便管理员可以识别谁在使用该机器，这意味着用户可以使用任何电子邮件地址登录。
> 对于限制登录仅限于已经是您组织成员的用户的更严格的安全控制，请参阅
> [强制登录](/desktop/enterprise/enforce-sign-in/)。

强制登录可帮助您识别谁在使用您组织中未关联的机器。当您启用强制登录时，这些机器上的用户将
被要求登录到 Docker Desktop。一旦他们登录，他们的电子邮件地址将出现在未关联列表中，从而允许您将他们
添加到您的组织。

您可以使用两种方法启用强制登录：

- 为您组织中的所有未关联机器启用
- 为单个未关联机器启用

### 为所有未关联的机器启用

要为所有未关联的机器启用强制登录：

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Unassociated**。
1. 打开 **Enforce sign-in** 切换开关。
1. 在弹出的模态框中，选择 **Require sign-in** 以确认。

**Sign-in required** 状态会将所有未关联的机器更新为 **Yes**。

强制登录仅在重新启动 Docker Desktop 后生效。
用户可以继续使用 Docker Desktop 直到下次重新启动。

> [!NOTE]
>
> 当您为所有未关联的机器启用强制登录时，将来检测到的任何新机器都会自动启用强制登录。

### 为单个未关联的机器启用

要为单个未关联的机器启用强制登录：

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Unassociated**。
1. 找到您想要为其启用强制登录的机器。
1. 选择 **Actions** 菜单并选择 **Turn on sign-in enforcement**。
1. 在弹出的模态框中，选择 **Require sign-in** 以确认。

单个机器的 **Sign-in required** 状态更新为 **Yes**。

### 强制登录时会发生什么

在您启用强制登录后：

- 当用户打开 Docker Desktop 时，他们会看到登录提示。他们必须登录才能继续使用 Docker Desktop。
- 用户电子邮件地址会出现在 **Unassociated** 列表中。
- 您可以将用户添加到您的组织。

用户可以在登录后立即继续使用 Docker Desktop，即使在被添加到您的组织之前也是如此。

## 将未关联的机器添加到您的组织

当您组织中的用户在未登录的情况下使用 Docker 时，他们的机器会出现在 **Unassociated** 列表中。
您可以通过两种方式将这些用户添加到您的组织：

- 自动添加：
  - 自动配置：如果您已启用自动配置的已验证域，使用匹配电子邮件域登录的用户将自动添加到您的组织。
    有关验证域和自动配置的更多信息，请参阅[域管理](/security/provisioning/domain-management)。
  - SSO 用户配置：如果您已配置了
    [即时配置](/security/provisioning/just-in-time)的 SSO，
    通过您的 SSO 连接登录的用户将自动添加到您的组织。
- 手动添加：如果您没有设置自动配置或 SSO，或者用户的电子邮件域与您配置的域不匹配，
  他们的电子邮件将出现在 **Unassociated** 列表中，您可以选择直接添加他们。

> [!NOTE]
>
> 如果您添加用户但您的组织中没有足够的席位，将出现一个弹出窗口提示您 **Get more seats**。

### 添加单个用户

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Unassociated**。
1. 找到您想要添加到组织的机器。
1. 选择 **Actions** 菜单并选择 **Add to organization**。
1. 在弹出的模态框中，选择 **Add user**。

### 批量添加用户

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Unassociated**。
1. 使用**复选框**选择您想要添加到组织的机器。
1. 选择 **Add to organization** 按钮。
1. 在弹出的模态框中，选择 **Add users** 以确认。

## 禁用强制登录

### 为所有未关联的机器禁用

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Unassociated**。
1. 关闭 **Enforce sign-in** 切换开关。
1. 在弹出的模态框中，选择 **Turn off sign-in requirement** 以确认。

所有未关联机器的 **Sign-in required** 状态更新为 **No**。

### 为特定未关联的机器禁用

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Unassociated**。
1. 找到您想要禁用强制登录的机器。
1. 选择 **Actions** 菜单并选择 **Turn off sign-in enforcement**。
1. 在弹出的模态框中，选择 **Turn off sign-in requirement** 以确认。

单个机器的 **Sign-in required** 状态更新为 **No**。
