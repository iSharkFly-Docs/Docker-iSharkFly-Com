---
title: 个人 Docker 账户的双因素身份验证
description: 了解双因素身份验证如何保护 Docker 账户、Docker 何时要求输入代码以及恢复代码的作用。
---

# 个人 Docker 账户的双因素身份验证

> **订阅：** Personal、Pro  
> **适用对象：** 个人

双因素身份验证（2FA）在您登录 Docker 账户时，会在密码之外添加来自身份验证器应用程序的代码。即使有人知道您的密码，仍需要来自您设备的代码才能登录。

> [!TIP]
>
> 组织和公司设置不包括 2FA。要控制成员如何在整个组织中登录，请使用[单点登录](/security/authentication/single-sign-on/)。

## 双因素身份验证的工作原理

当您启用 2FA 时，您需要通过扫描二维码或输入文本代码，将基于时间的一次性密码（TOTP）身份验证器应用程序与您的账户配对。任何支持 TOTP 的身份验证器应用程序都可以使用。Docker 为每个账户保留一个身份验证器。

在多次输入错误代码后，Docker 会返回"登录尝试失败次数过多"并在短时间内阻止进一步的尝试。

## Docker 何时要求输入代码

| 登录方式 | Docker 要求输入的内容 |
| --- | --- |
| 通过浏览器登录 Docker Home 或 Docker Hub | 您的密码，然后是身份验证器应用程序生成的代码 |
| 不带用户名的 `docker login` | 如果浏览器尚未登录，则使用相同的浏览器登录 |
| `docker login -u`、脚本和 CI | 在密码提示符处输入[个人访问令牌](/security/access-tokens/personal-access-tokens)。启用 2FA 后，不支持从 CLI 使用密码登录 |

## 恢复代码

Docker 在您启用 2FA 时会为您提供一个恢复代码。如果您丢失了身份验证器应用程序，该代码可以让您登录，因此请复制、下载或打印它，并将其存放在安全的地方。

当您启用或关闭 2FA、生成恢复代码以及使用恢复代码登录时，Docker 会向您账户上的已验证电子邮件地址发送电子邮件。电子邮件中不包含代码。

## 后续步骤

- [启用或关闭 2FA](/security/authentication/2fa/manage)：设置身份验证器应用程序、保存恢复代码或关闭 2FA。
- [恢复您的账户](/security/authentication/2fa/recover-hub-account)：使用恢复代码登录、生成新代码或联系支持团队。
