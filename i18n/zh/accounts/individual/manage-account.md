---
title: 管理 Docker 账户
description: 更新您的个人资料、电子邮件、密码以及关联的 Google 或 GitHub 账户
---

# 管理 Docker 账户

更新您的个人资料、电子邮件、密码以及 Google 或 GitHub 登录。

## 更新账户信息

其他 Docker 用户可以看到您的账户信息。

1. 登录到 [Docker Home](https://app.docker.com/login)。
1. 选择右上角的头像并选择 **Account settings**（账户设置）。
1. 选择 **Account information**（账户信息）。
1. 更新以下任何字段，然后选择 **Save**（保存）：
   - **Full name**（全名）
   - **Company**（公司）
   - **Location**（位置）
   - **Website**（网站）
   - **Gravatar email**（Gravatar 电子邮件）

## 更新电子邮件地址

Docker 账户有一个经过验证的电子邮件地址。如果您的账户使用单点登录（SSO）或跨域身份管理系统（SCIM）配置，请联系您的管理员更改您的电子邮件。

1. 登录到 [Docker Home](https://app.docker.com/login)。
1. 选择右上角的头像并选择 **Account settings**（账户设置）。
1. 选择 **Email**（电子邮件）。
1. 在 **New email address**（新电子邮件地址）中输入新地址。
1. 在 **Enter your password to confirm**（输入您的密码以确认）中输入您的密码。
1. 选择 **Verify email**（验证电子邮件）。
1. 在 **Enter code**（输入代码）中输入六位数代码。代码将在 15 分钟后过期。
1. 再次登录以完成更新。

## 更改您的密码

如果您的账户使用单点登录（SSO），请联系您的管理员更改您的密码。

1. 登录到 [Docker Home](https://app.docker.com/login)。
1. 选择右上角的头像并选择 **Account settings**（账户设置）。
1. 选择 **Password**（密码）。
1. 选择 **Reset password**（重置密码）。

Docker 会通过电子邮件向您发送重置密码的说明。

您还可以[更新或删除个人访问令牌](/security/access-tokens/personal-access-tokens#update-or-delete)和[更新您的双因素身份验证](/security/authentication/2fa/manage#disable-two-factor-authentication)。

## 管理关联的账户

在您连接该提供商后，Google 或 GitHub 会出现在 **Connected accounts**（关联的账户）下。此页面上没有连接按钮。您通过使用提供商登录来连接。

### 连接提供商

> [!IMPORTANT]
>
> 如果 Google 或 GitHub 电子邮件与您的 Docker 账户电子邮件不匹配，Docker 会启动新的注册并创建第二个账户，而不是链接提供商。

使用与您的 Docker 账户相同的电子邮件登录 Google 或 GitHub，以将该提供商添加为登录方法。

1. 如果您已登录 Docker，请先登出。
1. 访问 [Docker 登录页面](https://app.docker.com/login)。
1. 选择 **Continue with Google**（使用 Google 继续）或 **Continue with GitHub**（使用 GitHub 继续）。
1. 选择使用与您的 Docker 账户相同电子邮件地址的 Google 或 GitHub 账户，然后完成提供商登录。

Docker 会将提供商链接到您的账户，并通过电子邮件向您发送确认。然后，提供商将显示在 **Account settings**（账户设置）下的 **Connected accounts**（关联的账户）中。

### 断开提供商连接

从 **Connected accounts**（关联的账户）中删除 Google 或 GitHub 作为登录方法。您的 Docker ID 保持不变。

1. 登录到 [Docker Home](https://app.docker.com/login)。
1. 选择右上角的头像并选择 **Account settings**（账户设置）。
1. 选择 **Connected accounts**（关联的账户）。
1. 在该提供商上选择 **Disconnect**（断开连接）。

要从 Google 或 GitHub 账户中删除 Docker，请参阅该提供商的文档：

- [管理您的 Google 账户和第三方之间的连接](https://support.google.com/accounts/answer/13533235?hl=en)
- [审查和撤销 GitHub 应用程序的授权](https://docs.github.com/en/apps/using-github-apps/reviewing-and-revoking-authorization-of-github-apps)

## 后续步骤

- [管理双因素身份验证](/security/authentication/2fa/manage)
- [创建和管理个人访问令牌](/security/access-tokens/personal-access-tokens)
- [将 Docker 账户转换为组织](/accounts/organization/setup/convert-account)
