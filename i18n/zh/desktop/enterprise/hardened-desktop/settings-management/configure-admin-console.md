---
title: 在 Docker Home 中配置设置管理
description: 在 Docker Home 中配置和强制执行整个组织的 Docker Desktop 设置
---

# 在 Docker Home 中配置设置管理

> **订阅:** Business  
> **适用于:** 管理员

使用 Docker Home 为整个组织的 Docker Desktop 创建和管理设置策略。设置策略允许您标准化配置、强制执行安全要求并维护一致的 Docker Desktop 环境。

## 先决条件

在开始之前,请确保您具有：

- 安装了 [Docker Desktop](/desktop/release-notes)
- [已验证的域](/security/authentication/single-sign-on/connect#step-1-add-a-domain)
- 为您的组织[强制登录](/desktop/enterprise/enforce-sign-in/)
- Docker Business 订阅

> [!IMPORTANT]
>
> 您可以随时创建设置管理策略,但在策略生效之前,您的组织需要验证域。

## 创建设置策略

要创建新的设置策略：

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Docker Desktop**,然后选择 **Settings Management**。
1. 选择 **Create a settings policy**。
1. 提供名称和可选描述。

   > [!TIP]
   >
   > 您可以上传现有的 `admin-settings.json` 文件来预填充表单。
   > Docker Home 策略会覆盖本地 `admin-settings.json` 文件。

1. 选择策略适用于：
   - 所有用户
   - 特定用户

     > [!NOTE]
     >
     > 用户特定策略会覆盖全局默认策略。在将策略应用于整个组织之前,请先在小组中测试您的策略。

1. 使用状态配置每个设置：

     | Docker Home 状态 | 描述 | `admin-settings.json` 等效项 |
     | :--------------- | :--- |:---------------------------- |
     | **User-defined** | 用户可以更改设置 | 省略该设置 |
     | **Always enabled** | 设置已打开并锁定 | `"value": true`, `"locked": true` |
     | **Enabled** | 设置已打开但可以更改 | `"value": true`, `"locked": false` |
     | **Always disabled** | 设置已关闭并锁定 | `"value": false`, `"locked": true` |
     | **Disabled** | 设置已关闭但可以更改 | `"value": false`, `"locked": false` |

     > [!TIP]
     >
     > 有关可配置设置、支持的平台和配置方法的完整列表,请参阅[设置参考](/desktop/enterprise/hardened-desktop/settings-management/settings-reference)。

1. 选择 **Create** 以保存您的策略。

## 应用策略

在 Docker Desktop 重新启动并且用户登录后,设置策略生效。

对于新安装：

1. 启动 Docker Desktop。
1. 使用您的 Docker 帐户登录。

对于现有安装：

1. 完全退出 Docker Desktop。
1. 重新启动 Docker Desktop。

> [!IMPORTANT]
>
> 用户必须完全退出并重新打开 Docker Desktop。从 Docker Desktop 菜单重新启动是不够的。

Docker Desktop 在启动时检查策略更新,并在运行时每 60 分钟检查一次。

## 验证应用的设置

应用策略后：

- Docker Desktop 将大多数设置显示为灰色
- 某些设置,特别是增强容器隔离配置,可能不会出现在 GUI 中
- 您可以通过检查系统上的 [`settings-store.json` 文件](/desktop/settings-and-maintenance/settings)来验证所有应用的设置

## 管理现有策略

从 Docker Home 中的 **Desktop Settings Management** 页面,使用 **Actions** 菜单：

- 编辑或删除现有的设置策略
- 将设置策略导出为 `admin-settings.json` 文件
- 将用户特定策略提升为新的全局默认策略

## 回滚策略

要回滚设置策略：

- 完全回滚：删除整个策略。
- 部分回滚：将特定设置设置为 **User-defined**。

当您回滚设置时,用户重新获得对这些设置配置的控制权。
