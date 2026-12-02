---
title: 管理 SSO 域和连接
description: 了解如何管理单点登录域、连接、用户和组织或公司的配置。
---

# 管理 SSO 域和连接

> **订阅：** Business  
> **适用于：** 管理员

在设置单点登录 (SSO) 后，您可以添加或删除域、编辑或删除连接，以及更改用户的配置方式。

## 管理域

### 添加域

要向现有 SSO 连接添加域：

1. 登录 [Docker Home](https://app.docker.com) 并从左上角的账户下拉列表中选择您的公司或组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 SSO 连接表中，为您的连接选择 **Actions** 菜单，然后选择 **Edit connection**。
1. 选择 **Next** 导航到域部分。
1. 在 **Domains** 部分，选择 **Add domain**。
1. 输入您要添加到连接的域。
1. 选择 **Next** 以确认或更改连接的组织。
1. 选择 **Next** 以确认或更改默认组织和团队配置选择。
1. 查看连接详细信息并选择 **Update connection**。

### 从 SSO 连接中删除域

> [!IMPORTANT]
>
> 如果您对同一域使用多个身份提供商，则必须从每个 SSO 连接中单独删除域。

1. 登录 [Docker Home](https://app.docker.com) 并从左上角的账户下拉列表中选择您的公司或组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 **SSO connections** 表中，为您的连接选择 **Actions** 菜单，然后选择 **Edit connection**。
1. 选择 **Next** 导航到域部分。
1. 在 **Domain** 部分，选择您要删除的域旁边的 **X** 图标。
1. 选择 **Next** 以确认或更改连接的组织。
1. 选择 **Next** 以确认或更改默认组织和团队配置选择。
1. 查看连接详细信息并选择 **Update connection**。

> [!NOTE]
>
> 当您重新添加域时，Docker 会分配新的 TXT 记录值。您必须使用新的 TXT 记录再次完成域验证。

## 管理 SSO 连接

### 查看连接

要查看所有已配置的 SSO 连接：

1. 登录 [Docker Home](https://app.docker.com) 并从左上角的账户下拉列表中选择您的公司或组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 **SSO connections** 表中查看所有已配置的连接。

### 编辑连接

要修改现有的 SSO 连接：

1. 登录 [Docker Home](https://app.docker.com) 并从左上角的账户下拉列表中选择您的公司或组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 **SSO connections** 表中，为您的连接选择 **Actions** 菜单，然后选择 **Edit connection**。
1. 按照屏幕上的说明修改您的连接设置。

### 删除连接

要删除 SSO 连接：

1. 登录 [Docker Home](https://app.docker.com) 并从左上角的账户下拉列表中选择您的公司或组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 **SSO connections** 表中，为您的连接选择 **Actions** 菜单，然后选择 **Delete connection**。
1. 按照屏幕上的说明确认删除。

> [!WARNING]
>
> 删除 SSO 连接会移除通过该连接进行身份验证的所有用户的访问权限。

## 管理用户和配置

Docker 在用户通过 SSO 登录时通过 Just-in-Time (JIT) 配置自动配置用户。您还可以手动管理用户并配置不同的配置方法。

### 配置的工作原理

Docker 支持以下配置方法：

- JIT 配置（默认）：用户在通过 SSO 登录时会自动添加到您的组织
- SCIM 配置：将用户和组从您的身份提供商同步到 Docker
- 组映射：将您的身份提供商中的用户组与 Docker 组织中的团队同步
- 手动邀请：直接邀请用户。您只能在启用 SCIM 后关闭 JIT。

有关配置方法的更多信息，请参阅
[配置用户](/security/provisioning/)。

### 添加访客用户

要邀请不通过您的身份提供商进行身份验证的用户：

1. 登录 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Members**。
1. 选择 **Invite**。
1. 按照屏幕上的说明邀请用户。

用户会收到一封邀请电子邮件，可以创建 Docker 账户或使用其现有账户登录。

### 删除用户

要从您的组织中删除用户：

1. 登录 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Members**。
1. 找到您要删除的用户并选择其名称旁边的 **Actions** 菜单。
1. 选择 **Remove** 并确认删除。

用户在删除后会立即失去对您组织的访问权限。
