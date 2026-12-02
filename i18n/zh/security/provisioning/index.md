---
title: 用户配置概述
description: 使用 SCIM、JIT、组映射或自动配置来配置 Docker 组织用户，并从您的身份提供商映射 SSO 和 SAML 属性。
---

# 用户配置概述

> **订阅：** Business  
> **适用于：** 管理员

在配置单点登录（SSO）之后，选择 Docker 如何创建账户并将用户添加到您的组织。组织所有者配置配置。对于公司，公司所有者配置它。
SSO 需要 Docker Business 订阅。

## 选择配置方法

配置会从您的身份提供商（IdP）创建和更新账户。Docker 支持以下方法：

| 配置方法 | 运行时机 | 生命周期管理 | 默认设置 |
| :--- | :--- | :--- | :--- |
| [跨域身份管理系统（SCIM）](/security/provisioning/scim/) | 根据 IdP 的同步计划或通过按需配置 | 创建和更新用户、同步已配置的组，并取消配置用户 | 禁用 |
| [即时（JIT）](/security/provisioning/just-in-time) | 当用户通过 SSO 登录时 | 创建用户并应用来自 SSO 断言的属性。它不会取消配置用户 | 配置 SSO 时启用 |
| [自动配置](/security/provisioning/auto-provisioning) | 当现有 Docker 用户登录或验证其电子邮件，且该地址使用已验证的域时 | 将用户添加到组织。它不会创建或取消配置账户 | 禁用 |

在选择配置方法后，您可以启用[组映射](/security/provisioning/scim/group-mapping)以将用户分配给一个或多个 Docker 组织和团队。组映射仅适用于 SAML SSO 或 SCIM。

> [!IMPORTANT]
>
> 在同一域上使用 JIT 和自动配置可能会导致意外结果。避免为属于 SSO 连接的域同时启用这两个功能。

## 同时管理 JIT 和 SCIM

在配置 SSO 连接时，您必须至少启用一种配置方法。默认情况下，Docker 会启用 JIT 配置。如果您想关闭 JIT，则必须启用 SCIM；相反，如果您想关闭 SCIM，则必须重新启用 JIT。如果您同时启用 SCIM 和 JIT，请选择哪一个管理用户和属性。在选择之前，请查看 [SCIM 如何与 JIT 配合工作](/security/provisioning/scim/#choose-how-scim-works-with-jit)。

## 在身份提供商中设置属性名称

当用户通过 SSO 登录时，Docker 会识别账户并根据 IdP 发送的内容保持其电子邮件地址和全名为最新状态。IdP 对这两个属性使用不同的声明名称。在您的身份提供商中，将全名和电子邮件地址各自设置为 Docker 已接受的声明名称。Docker 使用您设置的名称将值存储在已登录用户的账户上。有关接受的声明名称，请参阅 [SSO 和 SAML 属性](/security/authentication/single-sign-on/connect#sso-and-saml-attributes)。

组织、团队和角色不是您为 SSO 登录设置的属性，您的身份提供商也不包含它们。对于 SCIM，您在身份提供商中创建自定义属性，并将外部名称设置为 `dockerOrg`、`dockerTeam` 和 `dockerRole`。IdP 将这些名称发送给 Docker。Docker 识别每个名称，将用户放置在该组织和团队中，并分配角色。有关如何创建属性的信息，请参阅[设置角色映射](/security/provisioning/scim/provision-scim#set-up-role-mapping)。

## 后续步骤

选择适合您组织的配置方法：

- [添加和管理域](/security/provisioning/domain-management)以添加、验证和管理用于自动配置的域。
- [SCIM 配置](/security/provisioning/scim/)以在您的 IdP 和 Docker 之间同步用户数据。
- [即时（JIT）配置](/security/provisioning/just-in-time)以在首次 SSO 登录时创建用户账户。
- [自动配置](/security/provisioning/auto-provisioning)以添加其电子邮件地址与已验证域匹配的用户。
- [配置故障排除](/security/provisioning/troubleshoot-provisioning)如果用户在您更改方法后获得错误的角色或团队。
