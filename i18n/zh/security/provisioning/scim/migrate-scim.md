---
title: 从 JIT 迁移到 SCIM
description: 从即时配置迁移到 SCIM，以便您的身份提供商管理 Docker 用户生命周期。
---

# 从 JIT 迁移到 SCIM

> **订阅：** Business  
> **适用于：** 管理员

从即时（Just-in-Time，JIT）配置迁移到跨域身份管理系统（System for Cross-domain Identity Management，SCIM），作为用户配置的唯一来源。启用 SCIM 后，它可以管理其电子邮件域在 SSO 连接上已验证的组织成员，包括通过 JIT 创建的用户。当您的身份提供商（IdP）推送具有匹配电子邮件地址的用户时，SCIM 会链接现有的 Docker 账户。

## 为什么要迁移

关闭 JIT 后，您的身份提供商将成为访问权限的权威来源：

- 当用户离开您的组织时，用户会被取消配置
- 用户属性和组成员身份与 IdP 保持同步

Docker 建议使用关闭 JIT 的 SCIM。如果您的 IdP 支持按需配置（Provision on Demand），当用户需要在下次计划同步之前访问时，可以使用该功能。

## 前提条件

在迁移之前：

- 在 Docker 和 IdP 中[设置并测试 SCIM](/security/provisioning/scim/provision-scim)。
- 确认每个用户的电子邮件地址在 IdP 和 Docker 之间完全匹配。
- 在 IdP 中设置要保留的组成员身份和任何 `dockerRole` 值。

## 在 IdP 中分配用户

1. 将应该属于 Docker 组织的每个用户分配给 IdP 中的 Docker 应用程序。
1. 确认已配置并测试组到团队的映射。请参阅[组映射](/security/provisioning/scim/group-mapping)。

当用户未分配给 Docker 应用程序时，下次同步会停用该 Docker 账户。

## 同步和验证

触发同步或使用按需配置，以便 SCIM 链接现有账户。

1. 在 IdP 的配置日志中，确认这些用户的配置已成功。
1. 在 [Docker Home](https://app.docker.com) 中，选择您的组织，然后选择 **Members**。
1. 确认用户仍是成员，并且他们的角色和团队与 IdP 匹配。

要将 Docker 成员列表与 IdP 进行比较，请导出它：

1. 在 **Members** 页面上，选择 **Export members**。
1. Docker 会通过电子邮件向您发送下载 CSV 文件的链接。

## 禁用 JIT 配置

在验证链接的账户后关闭 JIT。只有在启用 SCIM 时才能关闭 JIT。

1. 转到 [Docker Home](https://app.docker.com/)，然后从左上角的账户下拉菜单中选择您的组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 **SSO connections** 表中，选择 **Action** 图标，然后选择 **Disable JIT provisioning**。
1. 选择 **Disable** 以确认。

关闭 JIT 后，用户必须已经是成员、有待处理的邀请或通过 SCIM 配置。

## 解决未链接的账户

电子邮件域未在 SSO 连接上验证的成员将保持在 SCIM 之外。IdP 中的不同电子邮件地址也会导致现有的 Docker 账户未链接。

1. 比较 IdP 中的电子邮件地址与 Docker 账户。
1. 确认用户的电子邮件域已在 SSO 连接上验证。
1. 将用户分配给 Docker 应用程序并再次运行配置。
1. 在 **Members** 下确认用户。

如果账户仍未链接，请删除该用户，以便 SCIM 可以再次配置他们。

> [!WARNING]
>
> 删除用户会删除他们的资源所有权，例如存储库。在删除用户之前转移所有权。不要删除唯一的组织所有者。首先将所有者角色分配给另一个成员。

1. 在 Docker Home 中，选择 **Members** 并删除用户。
1. 从 IdP 触发配置。
1. 确认用户以预期的角色和团队重新出现。

有关更多故障排除指导，请参阅[故障排除配置](/security/provisioning/troubleshoot-provisioning)。

## 迁移结果

关闭 JIT 后：

- SCIM 管理链接的用户，包括最初通过 JIT 创建的用户
- 您的 IdP 通过停用 Docker 账户来取消配置用户
- 登录不再通过 JIT 添加用户

## 下一步

- 设置[组映射](/security/provisioning/scim/group-mapping)。
- 为组织成员[分配角色](/security/roles-and-permissions/core-roles)。
- 为您的组织[强制执行登录](/desktop/enterprise/enforce-sign-in/)。
