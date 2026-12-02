---
title: Docker 组织入职
description: 为 Team 或 Business 组织邀请成员、配置 SSO 和 SCIM，并强制执行 Docker Desktop 登录。
outline:
  - 2
  - 2
---

# Docker 组织入职

> **订阅：** Team、Business  
> **适用对象：** 管理员

组织入职包括：

- 识别用户以便您可以分配订阅席位
- 邀请成员和所有者
- 保护身份验证和授权
- 强制执行 Docker Desktop 登录

这些操作使管理员能够了解用户活动并强制执行安全设置。组织成员在登录后也会获得更高的拉取限制和其他优势。

## 前提条件

在组织入职之前，您需要 Docker Team 或 Business 订阅。有关详细信息，请参阅 [Docker 订阅和功能](https://www.docker.com/pricing?ref=Docs&refAction=DocsAdminOnboard)。当您购买自助订阅时，屏幕上的说明会指导您创建组织。

如果您通过 Docker 销售购买了订阅但尚未创建组织，请参阅[创建组织](/accounts/organization/setup/orgs)。

## 引导式入职

您可以使用引导式设置来完成第一批入职任务：

1. 登录到 [Docker Home](https://app.docker.com)。
1. 在左侧边栏底部选择 **Guided setup**（引导式设置）。

引导式设置引导您完成以下步骤：

- **Invite your team**（邀请您的团队）：邀请所有者和成员。
- **Manage user access**（管理用户访问）：认领您公司的域、使用 SSO 管理成员并强制执行 Docker Desktop 登录。
- **Docker Desktop security**（Docker Desktop 安全）：配置镜像访问管理、注册表访问管理和设置管理。

## 手动入职

### 第一步：识别您的 Docker 用户

识别您的用户可以帮助您分配席位并确保他们获得您的 Docker 订阅优势。

1. 识别组织中的 Docker 用户。
   - 如果您的组织使用设备管理软件，例如 MDM 或 Jamf，请使用它来查找安装了 Docker Desktop 的机器：
     - Mac：`/Applications/Docker.app`
     - Windows：`C:\Program Files\Docker\Docker`（所有用户安装）或 `%LOCALAPPDATA%\Programs\DockerDesktop`（单用户安装）
     - Linux：`/opt/docker-desktop`
   - 如果您的组织不使用设备管理软件，或者用户尚未安装 Docker Desktop，请询问他们谁使用 Docker Desktop。
1. 要求用户将其 Docker 账户电子邮件地址更新为您组织域中的地址，或使用该电子邮件创建账户。
   - 要更新电子邮件地址，请参阅[更新电子邮件地址](/accounts/individual/manage-account#update-email-address)。
   - 要创建账户，用户需要使用您组织域中的电子邮件地址[注册](https://hub.docker.com/signup)并验证该地址。
1. 识别已经使用您组织域的 Docker 账户：
   - 询问您的 Docker 销售代表，或<a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_org_onboarding" class="link" rel="noopener">联系销售</a>，以获取使用您域中电子邮件地址的 Docker 账户列表。

### 第二步：邀请所有者

创建组织时，您是唯一的所有者。添加更多所有者是可选的，但额外的所有者可以帮助您入职和管理组织。

要添加所有者，请邀请用户并分配所有者角色。有关详细信息，请参阅[邀请成员](/accounts/organization/manage/members)和[角色和权限](/security/roles-and-permissions/)。

### 第三步：邀请成员

当您将用户添加到组织时，您可以查看他们的活动并强制执行安全设置。成员在登录后也会获得更高的拉取限制和其他组织范围的优势。

要添加成员，请邀请用户并分配成员角色。有关详细信息，请参阅[邀请成员](/accounts/organization/manage/members)和[角色和权限](/security/roles-and-permissions/)。

### 第四步：使用 SSO 和 SCIM 管理用户访问

SSO 和 SCIM 是可选的，适用于 Docker Business 订阅者。要将 Docker Team 订阅升级到 Docker Business，请参阅[升级计划](/subscription-billing/manage/plans#upgrade-plans)。

使用您的身份提供商（IdP）管理成员并通过 SSO 和 SCIM 将他们配置到 Docker：

- [配置 SSO](/security/authentication/single-sign-on/connect) 以在成员通过您的身份提供商登录时对他们进行身份验证并添加他们。
- 可选。[强制执行 SSO](/security/authentication/single-sign-on/connect) 以便用户在登录 Docker 时必须使用 SSO。

  > [!NOTE]
  >
  > 强制执行单点登录（SSO）和强制执行 Docker Desktop 登录是不同的功能。有关详细信息，请参阅[强制执行登录与强制执行单点登录（SSO）](/desktop/enterprise/enforce-sign-in/#enforcing-sign-in-versus-enforcing-single-sign-on-sso)。

- [配置 SCIM](/security/provisioning/scim/) 以通过您的身份提供商配置、添加和取消配置成员。

### 第五步：强制执行 Docker Desktop 登录

默认情况下，组织成员可以在不登录的情况下使用 Docker Desktop。当用户不以您组织成员的身份登录时，他们不会获得[组织订阅的优势](https://www.docker.com/pricing?ref=Docs&refAction=DocsAdminOnboard)，并且他们可以绕过 [Docker 的安全功能](/desktop/enterprise/hardened-desktop/)。

您可以通过多种方式强制执行登录：

- [注册表键方法（仅限 Windows）](/desktop/enterprise/enforce-sign-in/methods#registry-key-method-windows-only)
- [`.plist` 方法（仅限 Mac）](/desktop/enterprise/enforce-sign-in/methods#plist-method-mac-only)
- [`registry.json` 方法（所有平台）](/desktop/enterprise/enforce-sign-in/methods#registryjson-method-all)

### 第六步：管理 Docker Desktop 安全

使用以下功能管理组织的安全态势：

- [镜像访问管理](/desktop/enterprise/hardened-desktop/image-access-management)：控制开发人员可以从 Docker Hub 拉取哪些类型的镜像。
- [注册表访问管理](/desktop/enterprise/hardened-desktop/registry-access-management)：定义开发人员可以访问哪些注册表。
- [设置管理](/desktop/enterprise/hardened-desktop/settings-management/)：为用户设置和控制 Docker Desktop 设置。

## 后续步骤

- [规划您的推出](/accounts/organization/setup/rollout) 以与您的 IT 团队协调试点测试和部署。

- [管理 Docker 产品](/accounts/organization/manage/manage-products) 以配置访问和查看使用情况。
- 配置[强化 Docker Desktop](/desktop/enterprise/hardened-desktop/) 以加强容器化开发的安全性。
- [管理您的域](/security/provisioning/domain-management) 以便您域中的 Docker 用户成为您组织的一部分。
