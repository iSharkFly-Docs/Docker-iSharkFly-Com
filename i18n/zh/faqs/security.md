---
title: 安全常见问题解答
description: 关于 Docker 单点登录、身份提供商、用户管理、SSO 强制执行和域验证的常见问题解答
outline:
  - 2
  - 2
---

# 安全常见问题解答

## SSO

### Docker 支持哪些 SSO 流程？

Docker 支持服务提供商发起 (SP-initiated) 的 SSO 流程。用户必须登录 Docker Hub 或 Docker Desktop 以启动 SSO 身份验证过程。

### Docker SSO 是否支持多因素身份验证？

当组织使用 SSO 时，多因素身份验证在身份提供商级别控制，而不是在 Docker 平台上。

### 使用 SSO 时我可以保留我的 Docker ID 吗？

拥有个人 Docker ID 的用户保留其仓库、镜像和资产的所有权。强制执行 SSO 时，具有公司域电子邮件的现有账户会连接到组织。没有现有账户的用户登录时会自动创建新账户和 Docker ID。

### SSO 配置是否需要任何防火墙规则？

只要可以访问 `login.docker.com`，就不需要特定的防火墙规则。此域通常默认可访问，但如果 SSO 设置遇到问题，某些组织可能需要在其防火墙设置中允许它。

### Docker 是否使用我的 IdP 的默认会话超时？

是的，Docker 使用自定义的 `dockerSessionMinutes` SAML 属性而不是标准的 `SessionNotOnOrAfter` 元素来支持您的 IdP 的会话超时。有关更多信息，请参阅 [SSO 属性](/security/authentication/single-sign-on/connect#sso-attributes)。

### 我可以在 Docker SSO 中使用多个身份提供商吗？

可以。Docker 支持多个 IdP 配置，一个域可以与多个 IdP 关联。

### Docker SSO 支持哪些身份提供商？

Docker 支持任何 SAML 2.0 身份提供商，以及 Microsoft Entra ID（以前称为 Azure AD）的 OpenID Connect (OIDC)。在 Docker Home 中，选择 **SAML 2.0** 或 **Azure AD (OIDC)** 连接类型。OAuth 2.0 不是单独的 SSO 连接类型。

SCIM 配置用户并与登录分离。请参阅[配置用户](/security/provisioning/)。

### 配置 SSO 后我可以更改身份提供商吗？

可以。在您的 Docker SSO 连接中删除现有的 IdP 配置，然后[使用新的 IdP 配置 SSO](/security/authentication/single-sign-on/connect)。如果您已经启用了强制执行，请在更新提供商连接之前关闭强制执行。

### 配置 SSO 需要从身份提供商获取哪些信息？

将这些值从您的 IdP 粘贴到 Docker 中：

- SAML 2.0，包括 Microsoft Entra ID SAML：SAML 登录 URL 和公共 X.509 证书。Entra ID 将登录 URL 称为 **Login URL**。
- Microsoft Entra ID 的 OpenID Connect (OIDC)：**Client ID**、**Client Secret** 和 **Azure AD Domain**。

从 Docker 复制 SAML **Entity ID** 和 **ACS URL**，或 OIDC **Redirect URI**，并粘贴到您的 IdP 中。请参阅[设置单点登录](/security/authentication/single-sign-on/connect)。

### 如果我的现有证书过期会发生什么？

联系您的身份提供商以获取新的 X.509 证书。在 Docker Home 的 [SSO 配置设置](/security/authentication/single-sign-on/manage#manage-sso-connections)中使用新证书进行更新。

- 如果您的组织强制执行 SSO，用户名和密码凭据将无法使用。
- 如果您的组织不强制执行 SSO，用户可以使用其用户名和密码凭据登录。

如果您需要额外的帮助，请联系 [Docker 支持](https://app.docker.com/support/contact)。

### 启用 SSO 时如果我的 IdP 宕机会发生什么？

如果强制执行 SSO，当您的 IdP 宕机时，用户无法访问 Docker Hub。用户仍然可以使用个人访问令牌从 CLI 访问 Docker Hub 镜像。

如果启用了 SSO 但未强制执行，用户可以回退到用户名/密码身份验证。

### 机器人账户是否需要席位才能访问使用 SSO 的组织？

是的，机器人账户需要像普通用户一样的席位，需要在 IdP 中使用非别名域电子邮件，并在 Docker Hub 中使用一个席位。您可以将机器人账户添加到 IdP 并创建访问令牌来替换其他凭据。

### 如何排查 Entra ID SSO 连接错误？

确认您已在 Entra ID 中为 SSO 连接配置了必要的 API 权限。您需要在 Entra ID 租户内授予管理员同意。请参阅 [Entra ID（以前称为 Azure AD）文档](https://learn.microsoft.com/en-us/azure/active-directory/manage-apps/grant-admin-consent?pivots=portal#grant-admin-consent-in-app-registrations)。

## 配置

### SAML SSO 是否使用即时配置？

是的。当您配置 SSO 连接时，Docker 会启用即时 (JIT) 配置。配置并测试 SCIM 后，您可以关闭 JIT。请参阅[即时配置](/security/provisioning/just-in-time)。

### 我可以同时使用 JIT 和 SCIM 吗？

可以，但 Docker 建议使用一个配置源。当两者都启用时，登录和 SCIM 同步都可以更改用户的全名和团队成员资格，因此这些值可能会来回变化。在启用两者之前，请查看 [SCIM 如何与 JIT 配合使用](/security/provisioning/scim/#choose-how-scim-works-with-jit)。

### 如何让用户通过 SCIM 立即获得访问权限？

如果您的 IdP 支持按需配置，请使用它在下一次计划的 SCIM 同步之前同步用户。这在不启用 JIT 的情况下提供即时配置。

### 我是否需要手动将用户添加到我的组织？

当 JIT、SCIM 或自动配置覆盖该用户时不需要。如果这些方法都不适用，例如当 JIT 关闭且用户未分配到您的 IdP 中的 Docker 应用程序时，组织所有者必须邀请该用户。

### 用户可以使用不同的电子邮件地址通过 SSO 进行身份验证吗？

所有用户必须使用 SSO 设置期间指定的电子邮件域进行身份验证。如果未强制执行 SSO，电子邮件地址与已验证域不匹配的用户可以使用用户名和密码作为访客登录，但前提是他们已被邀请。

### 用户如何知道他们被添加到 Docker 组织？

启用 SSO 后，用户下次登录 Docker Hub 或 Docker Desktop 时会提示通过 SSO 进行身份验证。系统会检测到他们的域电子邮件，并提示他们使用 SSO 凭据登录。

对于 CLI 访问，用户必须使用个人访问令牌进行身份验证。

### 我可以将现有用户从非 SSO 账户转换为 SSO 账户吗？

可以，您可以将现有用户转换为 SSO 账户。确保用户具有：

- 公司域电子邮件地址和您的 IdP 中的账户
- Docker Desktop 版本 4.4.2 或更高版本
- 创建的个人访问令牌以替换 CLI 访问的密码
- 更新的 CI/CD 流水线以使用 [PAT 或 OAT](/security/access-tokens/) 而不是密码，或用于 GitHub Actions 的 [OIDC 连接](/security/authentication/oidc-connections/)

有关详细说明，请参阅[配置单点登录](/security/authentication/single-sign-on/connect)。

### Docker SSO 是否与 IdP 完全同步？

仅使用 JIT 不能完全同步。JIT 在用户进行身份验证时配置用户，但不会取消配置离开您的 IdP 的用户。您必须[手动删除这些用户](/accounts/organization/manage/members#remove-member-from-organization)。

[SCIM](/security/provisioning/scim/) 提供持续的用户和组同步，包括自动取消配置。

### 关闭即时配置会如何影响用户登录？

您只能在启用 SCIM 时关闭 JIT。关闭 JIT 后，用户必须已经是成员、有待处理的邀请或通过 SCIM 配置。不符合这些条件的用户会收到"访问被拒绝"错误，需要管理员邀请他们。

请参阅[禁用 JIT 配置](/security/provisioning/just-in-time#disable)。

### 有人可以在没有邀请的情况下加入组织吗？

可以。JIT 可以在用户通过 SSO 登录时添加用户，SCIM 可以配置在 IdP 中分配的用户，自动配置可以添加电子邮件地址与已验证域匹配的现有 Docker 用户。如果没有自动配置方法，组织所有者必须邀请该用户。

### 启用 SCIM 时，现有的许可用户会发生什么？

SCIM 可以管理和取消配置其电子邮件域在 SSO 连接上已验证的组织成员，包括通过 JIT 创建或手动添加的用户。当您的 IdP 推送具有匹配电子邮件地址的用户时，SCIM 会链接现有的 Docker 账户。电子邮件域未在连接上验证的成员会保留在 SCIM 之外。要使用 SCIM 作为唯一的配置源，请参阅[从 JIT 迁移到 SCIM](/security/provisioning/scim/migrate-scim)。

### 用户信息在 Docker Hub 中可见吗？

所有 Docker 账户都有与其命名空间关联的公共个人资料。如果您不希望用户信息（如全名）可见，请从您的 SSO 和 SCIM 映射中删除这些属性，或使用不同的标识符替换用户的全名。

## 强制执行

### Docker SSO 是否支持通过命令行进行身份验证？

强制执行 SSO 时，[密码无法访问 Docker CLI](/security/security-announcements#deprecation-of-password-logins-on-cli-when-sso-enforced)。每个用户必须使用[个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens) 登录。在强制执行 SSO 之前已经使用 PAT 的用户可以继续使用该 PAT。

对于 CI/CD 和其他自动化，使用[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens) 或 PAT。对于 GitHub Actions，您可以使用 [OIDC 连接](/security/authentication/oidc-connections/)而不是存储长期令牌。请参阅[访问令牌](/security/access-tokens/)。

### SSO 如何影响自动化系统和 CI/CD 流水线？

在强制执行 SSO 之前，将自动化和 CI/CD 中的密码替换为访问令牌。对于组织拥有的流水线，优先使用[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens)。当作业应作为个人运行时，使用[个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens)。对于 GitHub Actions，您可以使用 [OIDC 连接](/security/authentication/oidc-connections/)而不是存储长期令牌。

### 我可以在不立即强制执行的情况下启用 SSO 吗？

可以，您可以在不强制执行的情况下启用 SSO。用户可以在登录屏幕上选择 Docker ID（标准电子邮件和密码）或域验证的电子邮件地址 (SSO)。

### 为什么在强制执行 SSO 时用户可以使用用户名和密码登录？

不属于您注册域但已被邀请到您的组织的访客用户不会通过您的 SSO 身份提供商登录。SSO 强制执行仅适用于属于您的已验证域的用户。

### 我可以在投入生产之前测试 SSO 功能吗？

可以，您可以使用 5 个席位的 Business 订阅创建测试组织。测试时，启用 SSO 但不强制执行，否则所有域电子邮件用户都将被强制登录到测试环境。

### 强制执行 SSO 与强制执行登录有什么区别？

这些是您可以独立或一起使用的单独功能：

- 强制执行 SSO 确保用户使用 SSO 凭据而不是其 Docker ID 登录，从而实现更好的凭据管理。
- 强制执行 Docker Desktop 登录确保用户始终登录到属于您的组织的成员账户，从而始终应用安全设置和订阅好处。

有关更多详细信息，请参阅[为 Desktop 强制执行登录](/desktop/enterprise/enforce-sign-in/#enforcing-sign-in-versus-enforcing-single-sign-on-sso)。

## 域

### 我可以添加子域吗？

可以，您可以向 SSO 连接添加子域。所有电子邮件地址必须使用您已添加到连接的域。验证您的 DNS 提供商是否支持同一域的多个 TXT 记录。

### 我是否需要永久保留 DNS TXT 记录？

您可以在一次性验证以添加域后删除 TXT 记录。但是，如果您的组织更改身份提供商并需要再次设置 SSO，您将需要再次验证域。

### 我可以为多个组织验证同一个域吗？

您不能在组织级别为多个组织验证同一个域。要为多个组织验证一个域，您必须拥有 Docker Business 订阅并创建一个公司。公司允许集中管理组织和公司级别的域验证。
