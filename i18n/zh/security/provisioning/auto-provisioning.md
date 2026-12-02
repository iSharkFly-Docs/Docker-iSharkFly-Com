---
title: 自动配置
description: 当电子邮件地址与已验证的域匹配时，通过将成员关联到您的组织来自动配置用户。
---

# 自动配置

自动配置会在用户使用与您的已验证域匹配的电子邮件地址登录时，自动将用户添加到您的组织。在启用自动配置之前，您必须验证域。

> [!IMPORTANT]
>
> 对于属于 SSO 连接的域，即时（JIT）配置在将用户添加到组织时优先于自动配置。

### 概述

当为已验证的域启用自动配置时：

- 使用匹配电子邮件地址登录 Docker 的用户会自动添加到您的组织。
- 自动配置仅将现有 Docker 用户添加到您的组织，它不会创建新账户。
- 用户的登录过程不会发生任何变化。
- 当添加新用户时，公司和组织所有者会收到电子邮件通知。
- 您可能需要[管理席位](/accounts/organization/manage/manage-seats)以容纳新用户。

### 启用自动配置

自动配置是按域配置的。要启用它：

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的公司或组织。
1. 选择 **Identity & auth**，然后选择 **Domain management**。
1. 选择您要为其启用自动配置的域旁边的 **Actions menu**。
1. 选择 **Enable auto-provisioning**。
1. 可选。如果在公司级别启用自动配置，请选择一个组织。
1. 选择 **Enable** 以确认。

该域的 **Auto-provisioning** 列将更新为 **Enabled**。

### 禁用自动配置

要为域禁用自动配置：

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。如果您的组织是公司的一部分，请选择公司并在公司级别为组织配置域。
1. 选择 **Identity & auth**，然后选择 **Domain management**。
1. 选择您的域旁边的 **Actions menu**。
1. 选择 **Disable auto-provisioning**。
1. 选择 **Disable** 以确认。

## 后续步骤

要选择不同的方法来配置用户，您可以设置：

- [SCIM 配置](/security/provisioning/scim/)以进行高级用户管理。
- [组映射](/security/provisioning/scim/group-mapping)以自动将用户分配给团队。
