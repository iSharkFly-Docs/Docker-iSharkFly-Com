---
title: 保护 Docker 账户和组织
description: 在 Docker Home 中保护 Docker 账户、管理访问权限并控制个人和组织的成员资格。
---

# 保护 Docker 账户和组织

使用这些设置来保护您的登录，并控制谁可以加入组织以及他们可以做什么。您可以在 [Docker Home](https://app.docker.com/) 中配置这些设置。

## 浏览文档

- [身份验证](/security/authentication/)：使用双因素身份验证、SSO 和 OIDC 连接来保护登录。
- [访问令牌](/security/access-tokens/)：为 CLI 和自动化访问选择个人或组织访问令牌。
- [用户配置](/security/provisioning/)：选择如何将用户添加到您的组织。
- [角色和权限](/security/roles-and-permissions/)：控制成员加入后可以执行的操作。

## 保护您的账户

Docker 提供了多种方法来保护您的账户。您可以选择如何登录以及 CLI 使用什么来代替您的密码。

- [双因素身份验证](/security/authentication/2fa/)（2FA）需要在您输入密码后，从身份验证器应用程序获取基于时间的一次性密码（TOTP）。
- [个人访问令牌](/security/access-tokens/personal-access-tokens)（PAT）可以让您登录到 Docker CLI 和其他工具，而无需使用密码。当启用双因素身份验证（2FA）或强制执行单点登录（SSO）时，CLI 需要 PAT。
- [关联账户](/accounts/individual/manage-account#manage-connected-accounts)允许您在提供商账户使用与 Docker 账户相同的电子邮件地址时，使用 Google 或 GitHub 登录。

## 保护您的组织

所有者可以选择成员如何登录、Docker 如何添加他们以及他们可以执行的操作。

- [单点登录](/security/authentication/single-sign-on/)（SSO）允许成员通过您的身份提供商登录。
- [用户配置](/security/provisioning/)使用 SCIM、即时（JIT）配置或自动配置来添加用户。一旦建立 SSO 连接，Docker 默认启用 JIT，或者您可以配置 SCIM。
- [组织访问令牌](/security/access-tokens/organization-access-tokens)（OAT）为 Docker Hub 上的选定仓库、组织设置、Docker Build Cloud 和 Docker Governance 提供自动化访问。它属于组织，因此即使人员加入或离开，访问仍然有效。
- [OIDC 连接](/security/authentication/oidc-connections/)允许 GitHub Actions 使用短期令牌而不是长期 OAT 进行登录。组织所有者和编辑者可以创建、更新和删除这些连接。
- [角色和权限](/security/roles-and-permissions/)控制成员加入后可以执行的操作。

## 下一步

- [选择个人或组织访问令牌](/security/access-tokens/)。
- [选择如何添加用户](/security/provisioning/)。
- 在[角色和权限](/security/roles-and-permissions/core-roles)中比较成员可以执行的操作。
