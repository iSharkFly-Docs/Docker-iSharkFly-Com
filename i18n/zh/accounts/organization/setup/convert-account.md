---
title: 将 Docker 账户转换为组织
description: 将个人 Docker 账户转换为组织。保留相同的 Docker ID 和仓库命名空间，然后分配新所有者以进行共享访问。
outline:
  - 2
  - 3
---

# 将 Docker 账户转换为组织

> **订阅：** Team、Business  
> **适用对象：** 管理员

当您转换时，您的 [Docker ID](/accounts/) 变为组织而不是个人账户。Docker ID 保持不变，因此仓库命名空间和名称保持不变。当多人需要访问该账户及其仓库时，将现有的个人账户转换为组织。要选择新的命名空间并保留您的 Docker ID 作为个人账户，请参阅[创建 Docker 组织](/accounts/organization/setup/orgs)。

## 转换

将账户转换为组织会执行以下操作：

- 该账户获得 [Docker Team](/subscription-billing/plans/docker) 订阅。如果个人账户是付费计划，它将保持相同的计费周期。
- Docker 会将您登出。您的电子邮件地址不再与任何 Docker 账户关联。您可以再次使用它[注册](https://hub.docker.com/signup)或更新现有账户以使用它。
- 仓库协作者将被删除。[邀请他们加入您的组织](/accounts/organization/manage/members)，然后将他们添加到有权访问仓库的[团队](/accounts/organization/manage/manage-a-team)。
- 现有的自动构建会显示为新所有者设置的。

## 前提条件

在将个人账户转换为组织之前：

- 个人账户必须有经过验证的电子邮件地址。
- 您需要一个单独的 Docker ID 来[分配为组织所有者](#choose-an-organization-owner)。
- 个人账户不能属于组织、团队或公司。如果是，您必须在转换之前[离开组织](#leave-an-existing-organization)。

> [!TIP]
>
> 转换账户后，来自该账户的个人访问令牌将停止工作。以新所有者身份登录并为转换后的组织创建[组织访问令牌（OAT）](/security/access-tokens/organization-access-tokens)。

### 选择组织所有者

要转换，您必须指定一个所有者。该所有者拥有完全的管理访问权限来配置和管理组织。转换后您可以添加更多所有者。每个所有者登录到单独的个人账户，然后在 Docker Home 中选择组织。

要将其他人指定为所有者，请在转换期间输入该人的 Docker ID。如果转换后您仍需要访问权限，您必须重新注册，以便新所有者可以邀请您加入组织。

如果您想成为唯一所有者而不分配另一个所有者，您必须使用不同的电子邮件地址创建第二个个人账户。使用您的新账户的 Docker ID。

- 例如，如果您要转换的账户使用 `alex@example.com`，请使用 `alex.admin@example.com` 创建所有者账户。
- 转换后，`alex@example.com` 不再与任何 Docker 账户关联。

转换后，您可以将 `alex.admin@example.com` 电子邮件更新回 `alex@example.com`。请参阅[更新电子邮件地址](/accounts/individual/manage-account#update-email-address)。

### 离开现有组织

当个人账户已经是组织、团队或公司的成员时，请使用此过程。账户在离开每个组织后才能转换。如果它没有成员资格，请跳过此部分并[转换账户](#convert-to-an-organization)。

如果账户是组织或公司的唯一所有者，请先将所有者角色分配给另一个成员。在该成员可以管理组织或公司后离开。

要离开组织及其团队：

1. 登录到 [Docker Home](https://app.docker.com/) 并选择组织。
1. 选择 **Members**（成员）并找到您的用户名。
1. 选择 **Actions**（操作）菜单，然后选择 **Leave organization**（离开组织）。

## 转换为组织

将账户转换为组织是永久性的。备份您想要保留的任何数据或设置。

1. 登录到 [Docker Home](https://app.docker.com/)。
1. 选择右上角的头像。
1. 选择 **Account settings**（账户设置），然后选择 **Convert**（转换）。
1. 查看警告。您无法撤销此操作。
1. 输入 **Username of new owner**（新所有者的用户名）。
   输入 Docker ID，而不是电子邮件地址。使用 4 到 30 个字母和数字。Docker ID 必须属于与您要转换的账户不同的账户。该账户必须是活跃的并且有经过验证的电子邮件地址。
1. 选择 **Confirm**（确认）。对于 Pro 计划的账户，按钮是 **Confirm and purchase**（确认并购买）。
   新所有者会收到通知电子邮件。使用该账户登录以管理组织。

## 后续步骤

- [组织入职](/accounts/organization/setup/onboard)
- [创建组织访问令牌](/security/access-tokens/organization-access-tokens)
