---
title: SCIM 配置概述
description: 使用 SCIM 配置、更新和取消配置 Docker 用户，并选择 SCIM 与即时配置的协作方式。
---

# SCIM 配置概述

> **订阅：** Business  
> **适用于：** 管理员

跨域身份管理系统（System for Cross-domain Identity Management，SCIM）可在您的身份提供商（IdP）和 Docker 之间同步用户和组。它可配置账户、同步个人资料更新，并在整个账户生命周期中取消配置用户。

## 前提条件

在开始之前，您必须具备：

- 为您的组织配置了 SSO
- 拥有 Docker Home 和身份提供商的管理员访问权限

## SCIM 的工作原理

启用 SCIM 后，在身份提供商中分配给 Docker 应用程序的任何用户都将被配置并添加到您的 Docker 组织。SCIM 会同步来自身份提供商的个人资料更新（例如姓名更改），并重新激活重新分配给应用程序的用户。如果配置了组映射，SCIM 还会同步组。

当用户不再分配给 IdP 中的 Docker 应用程序时，SCIM 会停用该 Docker 账户。

SCIM 自动执行：

- 创建用户
- 更新用户个人资料
- 停用用户
- 重新激活用户
- 配置组映射时同步组

> [!NOTE]
>
> 启用 SCIM 后，它可以管理和取消配置其电子邮件域在 SSO 连接上已验证的任何组织成员。这包括通过 JIT 创建或手动添加的用户。当您的 IdP 推送具有匹配电子邮件地址的用户时，SCIM 会链接现有的 Docker 账户。电子邮件域未在连接上验证的成员将保持在 SCIM 之外。

## 选择 SCIM 与 JIT 的协作方式

当您配置 SSO 连接时，Docker 会开启即时（Just-in-Time，JIT）配置。在启用 SCIM 之前，请选择是由 SCIM 还是 JIT 负责用户配置。

Docker 建议使用单一配置源。使用不带 JIT 的 SCIM 可使 IdP 目录成为用户创建、属性、组成员身份和取消配置的权威来源。

### 不使用 JIT 的 SCIM

关闭 JIT 后，SCIM 会按照 IdP 的同步计划配置用户，而不是在用户登录时配置。这种配置提供持续的属性更新和自动取消配置。

如果您的 IdP 支持按需配置（Provision on Demand），您可以为需要在下次计划同步之前访问的用户触发即时同步。
在[关闭 JIT](/security/provisioning/just-in-time#disable) 之前，请配置并测试 SCIM。

### 结合 JIT 使用 SCIM

JIT 和 SCIM 独立运行。当 JIT 开启时，您仍需要将用户分配给 Docker 应用程序，并在 IdP 中维护组映射。

当两者都启用时，有两个值可能会来回变化：

- 全名。每次 SSO 登录都会将 SSO 断言中的姓名写入 Docker 账户。如果 SCIM 设置了不同的姓名，例如 IdP 个人资料显示"Jon Smith"，但断言发送"Jonathan Smith"，登录会替换 SCIM 值。下次 SCIM 同步可以将其设置回来。
- 团队成员身份。登录时，JIT 从 SSO 断言中读取 `groups` 或 `dockerTeam` 值，并将用户添加到这些团队。它从不删除团队。SCIM 组同步使每个映射组的成员身份与 IdP 组完全匹配。如果 JIT 将用户添加到 IdP 组不包含的团队，该组的下次同步会从团队中删除该用户，而下次登录又会将他们添加回来。

角色不会来回变化。JIT 仅在首次添加用户时设置组织角色。稍后的 SCIM 更新可以更改该角色，下次登录会保留 SCIM 角色。

当用户在 IdP 中未分配给 Docker 应用程序时，下次同步会停用该 Docker 账户。从映射组中删除用户只会从团队中删除该用户。

如果您保持两者都启用：

- 在 SSO 断言和 SCIM 之间精确匹配每个用户的电子邮件地址。
- 将每个可以通过 SSO 登录的用户分配给 IdP 中的 Docker 应用程序。
- 让 IdP 成为角色、组织、团队和组成员身份的权威来源。
- 在登录后和每次 SCIM 同步后，确认全名和团队成员身份仍与 IdP 匹配。

当 IdP 推送具有匹配电子邮件地址的用户时，SCIM 会链接现有账户，包括通过 JIT 创建或手动添加的账户。要将 SCIM 用作唯一的配置源，请参阅[从 JIT 迁移到 SCIM](/security/provisioning/scim/migrate-scim)。

## 下一步

- [设置 SCIM 配置](/security/provisioning/scim/provision-scim)以在 Docker 和您的身份提供商中启用 SCIM。
- [从 JIT 迁移到 SCIM](/security/provisioning/scim/migrate-scim)以在 SCIM 管理您的用户后关闭 JIT。
- [组映射](/security/provisioning/scim/group-mapping)以将身份提供商组与 Docker 团队同步。
- [故障排除配置](/security/provisioning/troubleshoot-provisioning)以解决 SCIM、JIT 和属性问题。
