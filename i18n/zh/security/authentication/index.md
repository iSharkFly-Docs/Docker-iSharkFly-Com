---
title: 身份验证
description: 配置单点登录、OIDC 连接和双因素身份验证。
---

# 身份验证

Docker Home 中的身份验证是用户和工作负载在访问 Docker 产品之前证明其身份的方式。

双因素身份验证（2FA）保护个人账户。单点登录（SSO）为组织或公司联合登录。OpenID Connect（OIDC）连接对 CI 工作负载（如 GitHub Actions）进行身份验证。

## 选择身份验证方法

| 方法 | 覆盖范围 | 配置者 | 身份验证工作原理 |
| --- | --- | --- | --- |
| 双因素身份验证（2FA） | 个人 Docker 账户 | 账户持有人 | 密码加身份验证器应用程序生成的基于时间的一次性密码（TOTP） |
| 单点登录（SSO） | 组织或公司 | 组织或公司所有者 | 用户通过组织的身份提供商（IdP）登录 |
| OIDC 连接 | GitHub Actions 和类似工作负载 | 组织所有者或编辑者 | Docker 交换每个工作流运行签发的短期令牌 |

SSO 需要 Docker Business 订阅或 [AI 治理](/accounts/organization/manage/manage-licenses)许可证。OIDC 连接需要 Docker Team 或 Business 订阅。

要要求 Docker Desktop 用户以组织成员身份登录，请参阅[强制登录](/desktop/enterprise/enforce-sign-in/)。强制登录在 Enterprise 中配置，而不是在本节中。

## 后续步骤

- [单点登录](/security/authentication/single-sign-on/)：通过您的身份提供商对用户进行身份验证。
- [双因素身份验证](/security/authentication/2fa/)：为个人 Docker 账户添加 TOTP 安全代码。
- [OIDC 连接](/security/authentication/oidc-connections/)：使用短期令牌对 GitHub Actions 进行身份验证。
