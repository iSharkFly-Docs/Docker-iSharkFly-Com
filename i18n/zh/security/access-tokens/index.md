---
title: 访问令牌
description: 选择个人或组织访问令牌来向 Docker Hub 和云沙盒进行身份验证。
---

# 访问令牌

访问令牌用于向 Docker Hub 进行身份验证，代替密码。Docker Hub 提供两种类型：与您的账户绑定的个人访问令牌（PAT）和由组织拥有的组织访问令牌（OAT）。两者都可以与 `docker login` 配合使用并用于自动化，您可以随时停用或删除令牌而无需更改密码。

## 选择令牌类型

为以您身份运行的工作选择 PAT，或为组织拥有的自动化选择 OAT。

## 个人访问令牌（PATs）{#pats}

PAT 对账户可以访问的每个仓库都有[一个仓库权限](/security/access-tokens/reference#personal-access-token-permissions)。PAT 还可以授予[云沙盒访问权限](/security/access-tokens/reference#cloud-sandboxes-access)，这是令牌上的单独设置。

在 Docker Desktop、由[镜像访问管理](/desktop/enterprise/hardened-desktop/image-access-management)管理的环境以及其他以您身份运行的工具中使用 PAT。当启用了双因素身份验证（2FA）或强制执行单点登录（SSO）时，PAT 也是登录 CLI 所必需的，因为在这些情况下 CLI 不接受您的密码。

## 组织访问令牌（OATs）{#oats}

在生产系统中使用 OAT，这些系统在部署期间拉取镜像、监控或备份工具检查仓库状态或拉取镜像、与您的仓库集成的第三方服务以及调用 [Docker Hub API](/security/access-tokens/reference#docker-hub-api) 的脚本。OAT 不能与 Docker Desktop 或镜像访问管理配合使用。

OAT 可以限制为特定的仓库和操作，并且它有自己的 Docker Hub 使用限制，与个人账户分开。要查看范围，请参阅[访问令牌参考](/security/access-tokens/reference)。

## OIDC 连接

如果您的自动化在 GitHub Actions 中运行，则不需要存储令牌。[OIDC 连接](/security/authentication/oidc-connections/)允许工作流在每次运行时将 GitHub 的短期身份令牌交换为 Docker 访问权限，因此没有需要轮换、限定范围或泄漏的长期凭证。组织所有者设置 OIDC 连接，它们需要 Docker Team 或 Docker Business 订阅。

当自动化在 GitHub Actions 之外运行时，或当您需要可从任何系统使用 `docker login` 的凭证时，请改用 OAT。

## 下一步

- [个人访问令牌](/security/access-tokens/personal-access-tokens)：使用与您的账户绑定的令牌对 Docker CLI 和工具进行身份验证。
- [组织访问令牌](/security/access-tokens/organization-access-tokens)：向 CI/CD 和其他自动化授予组织拥有的 Hub 访问权限。
- [参考](/security/access-tokens/reference)：查找 PAT 权限、OAT 范围和 Hub API 支持。
