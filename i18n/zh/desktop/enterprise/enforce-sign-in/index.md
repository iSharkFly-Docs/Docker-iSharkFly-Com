---
title: 强制登录 Docker Desktop
description: 要求用户登录 Docker Desktop 以访问组织权益和安全功能
outline:
  - 2
  - 2
---

# 强制登录 Docker Desktop

> **订阅：**Team、Business  
> **面向：**管理员

默认情况下，用户可以在不登录到您的组织的情况下访问 Docker Desktop。
当用户不作为组织成员登录时，他们将错过订阅权益，并可能绕过为您的组织配置的安全功能。

您可以使用几种方法强制登录，具体取决于您的设置：

- [注册表键方法（仅限 Windows）](/desktop/enterprise/enforce-sign-in/methods#windows-registry-key-method)
- [配置配置文件方法（仅限 Mac）](/desktop/enterprise/enforce-sign-in/methods#mac-configuration-profiles-method-recommended)
- [`.plist` 方法（仅限 Mac）](/desktop/enterprise/enforce-sign-in/methods#mac-plist-file-method)
- [`registry.json` 方法（所有平台）](/desktop/enterprise/enforce-sign-in/methods#all-platforms-registryjson-method)

通过[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)部署 `admin-settings.json` 文件也会强制登录。请参阅[设置管理和强制登录](/desktop/enterprise/enforce-sign-in/methods#settings-management-and-sign-in-enforcement)。

本页提供了强制登录工作原理的概述。

## 强制登录的工作原理

当 Docker Desktop 检测到注册表键、配置配置文件、`.plist` 文件或
`registry.json` 文件时：

- 将出现一个**使用您的工作电子邮件地址登录**提示，要求用户
  作为组织成员登录才能使用 Docker Desktop。提示会说明需要哪些
  组织以及哪种方法强制执行它。
- 如果用户使用非组织成员的账户登录，他们会
  自动退出登录且无法使用 Docker Desktop。提示会更改为
  **您已退出登录**并解释原因。他们可以使用不同的账户重新登录。
- 当用户使用组织成员账户登录时，他们可以正常使用 Docker
  Desktop。
- 当用户退出登录时，登录提示会重新出现，他们
  将无法再使用 Docker Desktop，除非重新登录。

### 对 Docker CLI 的影响

强制登录也会阻止 Docker CLI。在显示登录提示时，Docker Desktop 的 API 代理会拒绝几乎所有请求，并在终端显示说明，例如：

```text
Sign in to continue using Docker Desktop. Membership in the [myorg] organization
is required. Sign in enforced by your administrators (via registry.json).
```

括号中的值是您在
`allowedOrgs`、`ALLOWEDORG` 或 `--allowed-org` 中配置的任何值。该值必须是
[组织命名空间](/accounts/organization/setup/#names-versus-namespaces)，
而不是组织显示名称。请参阅
[配置强制登录](/desktop/enterprise/enforce-sign-in/methods)。

- `docker run`、`docker pull`、`docker build`、`docker ps` 和其他到达
  引擎的命令将失败，直到用户登录。
- `docker version`、`docker info` 和 `docker login` 继续工作，因此用户
  可以从 CLI 登录。

> [!IMPORTANT]
>
> 在推出强制登录之前，请确保您已计划阻止 Docker CLI。在强制执行的机器上，任何脚本化或 CI 对 Docker CLI 的使用都将停止工作，直到该机器的用户作为组织成员登录。

强制登录与[强制 SSO](#enforcing-sign-in-versus-enforcing-single-sign-on-sso) 是分开的，后者管理用户如何进行身份验证，而不是他们是否必须进行身份验证。

### 对已登录用户的影响

首次部署强制登录时，已经运行 Docker Desktop 的用户不会立即受到影响。Docker Desktop 会在启动时以及用户登录或退出时重新评估强制登录。它不会在运行时轮询新配置，因此新部署的注册表键、配置配置文件、`.plist` 或 `registry.json` 文件将在下次重启时生效。

在下次 Docker Desktop 重启时：

- 使用组织成员账户登录的用户会自动重新认证并继续不间断地工作。
- 使用非成员账户登录的用户会在启动时立即退出登录，并看到**需要登录！**提示。

## 强制登录与强制单点登录（SSO）

强制 Docker Desktop 登录和[强制 SSO](/security/authentication/single-sign-on/connect#enforce-sso) 是不同的功能，服务于不同的目的：

| 强制执行                       | 描述                                                     | 好处                                                                                                                                                                                                                                                   |
|:----------------------------------|:----------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 仅强制登录              | 用户在使用 Docker Desktop 之前必须登录                 | 确保用户获得您订阅的权益并确保应用安全功能。此外，您可以了解用户的活动情况。                                                                                                    |
| 仅强制单点登录（SSO） | 如果用户登录，他们必须使用 SSO 登录                  | 集中身份验证并强制执行身份提供商设置的统一策略。                                                                                                                                                                     |
| 同时强制两者                      | 用户在使用 Docker Desktop 之前必须使用 SSO 登录       | 确保用户获得您订阅的权益并确保应用安全功能。此外，您可以了解用户的活动情况。它还集中身份验证并强制执行身份提供商设置的统一策略。 |
| 两者都不强制                   | 如果用户登录，他们可以使用 SSO 或其 Docker 凭据 | 让用户无障碍访问 Docker Desktop，但代价是降低安全性和洞察力。                                                                                                                                                  |

## 下一步

- 要设置强制登录，请参阅[配置强制登录](/desktop/enterprise/enforce-sign-in/methods)。
- 要配置 SSO 强制执行，请参阅[强制 SSO](/security/authentication/single-sign-on/connect)。
