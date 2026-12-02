---
title: 设置单点登录
description: 连接 Docker 和您的身份提供商，测试设置并启用强制执行。
---

# 设置单点登录

> **订阅：** Business  
> **适用于：** 管理员

要设置单点登录 (SSO)，您需要在 Docker 和您的身份提供商 (IdP) 之间建立连接。Docker 支持任何 SAML 2.0 身份提供商，以及用于 OpenID Connect (OIDC) 的 Microsoft Entra ID（以前称为 Azure AD）。本指南使用 Okta 作为 SAML 2.0 示例，使用 Microsoft Entra ID 作为 SAML 2.0 和 OIDC 示例。对于其他 SAML 2.0 提供商，请按照 SAML 步骤使用该提供商的值。

如果您不熟悉 SSO 流程，请先查看
[SSO 概述](/security/authentication/single-sign-on/)以
了解 SSO 的工作原理。

## 先决条件

在开始之前，请确保满足以下条件：

- 通知您的公司即将进行 SSO 登录过程。
- 确认每个 Docker 用户都有一个有效的 IdP 账户，使用与其用户主体名称 (UPN) 相同的电子邮件地址。
- 确保 CI/CD 管道使用 PAT 或 OAT 而不是密码。

## 设置 SSO 连接

> [!TIP]
>
> 这些过程要求您在 Docker 和 IdP 之间复制和粘贴值。
> 请在一次会话中完成本指南，为 Docker 和您的 IdP 分别打开单独的浏览器窗口。

### 步骤 1：添加域

要添加域：

1. 登录 [app.docker.com](https://app.docker.com)，然后选择您的
   组织。如果您的组织是公司的一部分，则选择公司以在公司级别管理域。
1. 选择 **Identity & auth**，然后选择 **Domain management**。
1. 选择 **Add a domain**。
1. 在文本框中输入您的域并选择 **Add domain**。
1. 在模态框中，复制提供的用于域验证的 **TXT Record Value**。

### 步骤 2：验证您的域

要确认域所有权，请使用来自 Docker 的 TXT Record Value 向您的域名系统 (DNS) 主机添加 TXT 记录。DNS 传播最多可能需要 72 小时。在此期间，Docker 会自动检查记录。

> [!TIP]
>
> 添加记录名称时，对于根域（如 `example.com`），使用 `@` 或将其留空。避免使用常见值，如 `docker`、`docker-verification`、`www` 或您的域名本身。始终查看您的 DNS 提供商的文档以验证其特定的记录名称要求。

<Tabs :tabs="[{label:'AWS Route 53',value:'AWS Route 53'},{label:'Google Cloud DNS',value:'Google Cloud DNS'},{label:'GoDaddy',value:'GoDaddy'},{label:'其他提供商',value:'Other providers'}]">

<TabItem value="AWS Route 53">

1. 要将您的 TXT 记录添加到 AWS，请参阅
   [使用 Amazon Route 53 控制台创建记录](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-creating.html)。
1. 等待最多 72 小时以进行 TXT 记录验证。
1. 记录生效后，转到 **Identity & auth**，然后转到 **Domain
   management**，并选择 **Verify**。

</TabItem>

<TabItem value="Google Cloud DNS">

1. 要将您的 TXT 记录添加到 Google Cloud DNS，请参阅
   [使用 TXT 记录验证您的域](https://cloud.google.com/identity/docs/verify-domain-txt)。
1. 等待最多 72 小时以进行 TXT 记录验证。
1. 记录生效后，转到 **Identity & auth**，然后转到 **Domain
   management**，并选择 **Verify**。

</TabItem>

<TabItem value="GoDaddy">

1. 要将您的 TXT 记录添加到 GoDaddy，请参阅
   [添加 TXT 记录](https://www.godaddy.com/help/add-a-txt-record-19232)。
1. 等待最多 72 小时以进行 TXT 记录验证。
1. 记录生效后，转到 **Identity & auth**，然后转到 **Domain
   management**，并选择 **Verify**。

</TabItem>

<TabItem value="Other providers">

1. 登录您的域主机。
1. 向您的 DNS 设置添加 TXT 记录并保存记录。
1. 等待最多 72 小时以进行 TXT 记录验证。
1. 记录生效后，转到 **Identity & auth**，然后转到 **Domain
   management**，并选择 **Verify**。

</TabItem>

</Tabs>

### 步骤 3：在 Docker 中创建 SSO 连接

1. 从 [app.docker.com](https://app.docker.com) 选择您的组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 选择 **Create Connection** 并为连接命名。

对话框提供两种连接类型。选择与您在下一步中使用的身份提供商选项卡匹配的类型。

<Tabs :tabs="[{label:'SAML 2.0',value:'SAML 2.0'},{label:'Azure AD (OIDC)',value:'Azure AD (OIDC)'}]">

<TabItem value="SAML 2.0">

此类型适用于 Okta SAML 和 Entra ID SAML 2.0 选项卡。

1. 选择 **SAML 2.0**。
1. 复制 **Entity ID**、**ACS URL** 和 **Connection ID**。对于 SAML
   配置，请将这些值粘贴到您的身份提供商中。

</TabItem>

<TabItem value="Azure AD (OIDC)">

此类型适用于 Azure OpenID Connect (OIDC) 选项卡。

1. 选择 **Azure AD (OIDC)**。
1. 复制 **Redirect URI**。对于 Azure AD 配置，请将 Redirect
   URI（也称为 **Reply URL**）粘贴到您的身份提供商中。

</TabItem>

</Tabs>

保持此窗口打开。在您的 IdP 中创建 SSO 连接后，您将返回此处完成连接。

### 步骤 4：在您的 IdP 中创建 SSO 连接

根据您的 IdP 提供商使用以下选项卡。

<Tabs :tabs="[{label:'Okta SAML',value:'Okta SAML'},{label:'Entra ID SAML 2.0',value:'Entra ID SAML 2.0'},{label:'Azure OpenID Connect (OIDC)',value:'Azure OpenID Connect (OIDC)'}]">

<TabItem value="Okta SAML">

您需要 Okta 组织的
[超级管理员权限](https://help.okta.com/en-us/content/topics/security/administrators-super-admin.htm)。

1. 登录您的 Okta 管理员账户。从顶部导航栏选择 **Admin**
   按钮以转到 Okta 的管理控制台。
1. 从左侧导航栏的 **Applications** 部分选择 **Applications**。
   选择 **Create App Integration**。
1. 选择 SAML 2.0 以匹配您从 Docker Home 的选择。
1. 对于 **General Settings**，将您的应用命名为"Docker"。上传徽标是可选的。
1. 对于 **Configure SAML**，输入以下值：
   - 对于 **Single Sign On URL** 值，粘贴 Docker ACS URL。
   - 对于 **Audience URI (SP Entity ID)** 值，粘贴 Docker Entity ID。
   - 对于 **Name ID format**，选择 `EmailAddress`
   - 对于 **Application username**，选择 `Email`
   - 对于 **Update application username on**，选择 `Create and update`
   - 可选。如果您的组织需要，添加 [SAML 属性](#sso-attributes)。
1. 对于 **Feedback**，在完成前选择 **This is an internal app that we have created**
   复选框。

保持 Okta 窗口打开以进行下一步。

</TabItem>

<TabItem value="Entra ID SAML 2.0">

要使用 Microsoft Entra 启用 SSO，您需要
[云应用程序管理员](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)
权限。

1. 从 Microsoft Entra 管理中心，选择 **Entra ID**，然后转到
   **Enterprise apps**。选择 **All applications**。
1. 选择 **Create your own application** 并将您的应用命名为"Docker"。选择
   **Non-gallery**。
1. 创建应用后，转到 **Single Sign-On** 并选择 **SAML**。
1. 在 **Basic SAML configuration** 部分选择 **Edit**。从 **Basic
   SAML configuration** 中选择 **Edit** 并粘贴您从在 Docker 中创建 SSO 连接时复制的值：
   - 对于 **Identifier** 值，粘贴 Docker Entity ID。
   - 对于 **Reply URL** 值，粘贴 Docker ACS URL。
1. 可选。如果您的组织需要，添加 [SAML 属性](#sso-attributes)。
1. 从 **SAML Signing Certificate** 部分下载您的 **Certificate
   (Base64)**。

</TabItem>

<TabItem value="Azure OpenID Connect (OIDC)">

#### 注册应用

1. 登录 [Microsoft Entra 管理中心](https://entra.microsoft.com/)。
1. 转到 **App Registration** 并选择 **New Registration**。
1. 将应用程序命名为"Docker"。
1. 设置账户类型并粘贴来自 Docker 的 **Redirect URI**。
1. 选择 **Register**。
1. 在应用注册 **Overview** 页面上，复制 **Application (client)
   ID**。此值是 Docker **Client ID**。

#### 创建客户端密钥

1. 在您的应用中，转到 **Certificates & secrets**。
1. 选择 **New client secret**，描述并配置持续时间，然后选择 **Add**。
1. 复制密钥 **Value**，而不是 **Secret ID**。**Value** 是
   Docker **Client Secret**。

   **Value** 是 Entra 生成的密钥字符串。当有人使用此连接登录时，Docker 会使用它。Entra 仅在此屏幕上显示 **Value**。如果您离开页面或刷新页面，该列将为空白。在离开之前创建一个新密钥并复制其 **Value**。

   **Secret ID** 是该行的标识符。它保持可见，因此您可以区分两个密钥，查看哪个密钥即将到期，或删除特定的密钥。Entra 不接受 **Secret ID** 作为 **Client Secret**。

#### 设置 API 权限

1. 在您的应用中，转到 **API permissions**。
1. 选择 **Grant admin consent** 并确认。
1. 选择 **Add a permission**，然后选择 **Delegated permissions**。
1. 搜索并选择 `User.Read`。
1. 确认已授予管理员同意。

</TabItem>

</Tabs>

### 步骤 5：将 Docker 连接到您的 IdP

通过将 IdP 值粘贴到 Docker 中来完成集成。

> [!IMPORTANT]
>
> 当提示复制证书时，请复制整个证书，从
> `-----BEGIN CERTIFICATE-----` 开始，包括
> `-----END CERTIFICATE-----` 行。

<Tabs :tabs="[{label:'Okta SAML',value:'Okta SAML'},{label:'Entra ID SAML 2.0',value:'Entra ID SAML 2.0'},{label:'Azure OpenID Connect (OIDC)',value:'Azure OpenID Connect (OIDC)'}]">

<TabItem value="Okta SAML">

1. 转到 **Applications** 并选择 **Applications**。从 **ACTIVE** 表中选择您的应用。
1. 从 **Sign on** 转到 **View SAML setup instructions**。此页面包含
   **SAML Sign-in URL** 和 **x509 Certificate**。保持此页面打开。
1. 返回您打开的 Docker 窗口以进行 **Create single sign-on
   connection** 步骤。粘贴 **SAML Sign-in URL** 和 **x509 Certificate**
   值。
1. 为此连接选择已验证的域。对于公司，选择要包含的组织，然后选择要将用户配置到的默认组织。
1. 可选。如果您的组织需要，选择默认团队。
1. 查看并选择 **Create connection**。

</TabItem>

<TabItem value="Entra ID SAML 2.0">

1. 在文本编辑器中打开您下载的 **Certificate (Base64)**。
1. 复制以下值：
   - 从 Azure AD：**Login URL**
   - **Certificate (Base64)** 内容
1. 返回 Docker Home，然后粘贴 **Login URL** 和 **Certificate
   (Base64)** 值。
1. 从下拉列表中选择您的域。对于公司，选择要包含的组织，然后选择要将用户配置到的默认组织。
1. 可选。如果您的组织需要，选择默认团队。
1. 查看并选择 **Create connection**。

</TabItem>

<TabItem value="Azure OpenID Connect (OIDC)">

1. 返回 Docker Home。
1. 粘贴以下值：
   - **Client ID**：您复制的 **Application (client) ID**
   - **Client Secret**：您复制的密钥 **Value**
   - **Azure AD Domain**
1. 为此连接选择已验证的域。对于公司，选择要包含的组织，然后选择要将用户配置到的默认组织。
1. 可选。如果您的组织需要，选择默认团队。
1. 查看并选择 **Create connection**。

</TabItem>

</Tabs>

### 步骤 6：测试连接

像 Microsoft Entra 和 Okta 这样的 IdP 可能要求您在测试 SSO 之前将用户分配给应用程序。您可以查看
[Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso#test-single-sign-on) 的
文档和
[Okta](https://help.okta.com/wf/en-us/content/topics/workflows/connector-reference/okta/actions/assignusertoapplicationforsso.htm) 的
文档以了解如何将您自己或其他用户分配给应用。

在将您自己分配给应用后：

1. 打开无痕浏览器窗口并使用您的域电子邮件地址登录 Docker Home。
1. 当重定向到您的 IdP 的登录页面时，使用您的域电子邮件而不是使用您的 Docker ID 进行身份验证。

如果您有多个 IdP，请选择登录选项 **Continue with SSO**。如果您使用 CLI，则必须使用个人访问令牌进行身份验证。

## SSO 和 SAML 属性

每次用户通过 SSO 登录时，Docker 都会从您的 IdP 读取属性以设置用户的身份和权限。Docker SSO 连接使用 SAML 2.0 或 Azure AD (OIDC)。

### SSO 属性

| 属性 | 必需 | 描述 |
| :--- | :--- | :--- |
| Email address | 是 | 用户的唯一标识符 |
| Full name | 是 | 用户的完整姓名 |
| Groups | 否 | 基于组的访问控制 |
| Docker Org | 否 | 用户所属的组织 |
| Docker Team | 否 | 组织内的团队 |
| Docker Role | 否 | Docker 中的权限 |
| Docker session minutes | 否 | 会话长度（以分钟为单位），之后用户需要使用 IdP 再次登录。必须是大于 0 的正整数 |

> [!NOTE]
>
> Docker Desktop 会话最长持续 90 天，如果会话连续 30 天不活动，则会更早到期。Docker Hub 和 Docker
> Home 会话在 24 小时后到期。

### SAML 属性映射

如果您的组织使用 SAML 进行 SSO，Docker 会从 SAML 断言中读取这些属性。身份提供商可能对相同的属性使用不同的名称。

| SSO 属性 | SAML 断言属性 |
| :--- | :--- |
| Email address | `"http://schemas.xmlsoap.org/ws/2005/05/identity/claims/nameidentifier"`<br>`"http://schemas.xmlsoap.org/ws/2005/05/identity/claims/upn"`<br>`"http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress"`<br>`email` |
| Full name | `"http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name"`<br>`name`<br>`"http://schemas.xmlsoap.org/ws/2005/05/identity/claims/givenname"`<br>`"http://schemas.xmlsoap.org/ws/2005/05/identity/claims/surname"` |
| Groups (optional) | `"http://schemas.xmlsoap.org/claims/Group"`<br>`"http://schemas.microsoft.com/ws/2008/06/identity/claims/groups"`<br>`Groups`<br>`groups` |
| Docker Org (optional) | `dockerOrg` |
| Docker Team (optional) | `dockerTeam` |
| Docker Role (optional) | `dockerRole` |
| Docker session minutes (optional) | `dockerSessionMinutes`<br>必须是大于 0 的正整数 |

## 配置多个 IdP

Docker 支持多个身份提供商 (IdP) 配置，允许您将一个域与多个 IdP 关联。每个连接必须使用相同的域，这样用户在登录时选择 **Continue with SSO** 时可以选择他们的 IdP。

要添加多个 IdP：

1. 为每个连接使用相同的域。
1. 重复本页
   [设置 SSO 连接](/security/authentication/single-sign-on/connect#set-up-an-sso-connection)
   过程中的步骤 3-6。为您的组织打算使用的每个 IdP 重复这些步骤。

因为您必须为每个 IdP 使用相同的域，所以您无需重复添加和验证域的步骤。

## 强制执行 SSO

如果未强制执行 SSO，用户仍然可以使用 Docker 用户名和密码登录。强制执行 SSO 要求用户在登录 Docker 时使用 SSO，这集中了身份验证并强制执行 IdP 设置的策略。

在强制执行 SSO 之前，通过 CLI 访问 Docker 的用户必须
[创建个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens)。
PAT 替换其密码进行身份验证。对于 CI/CD 和其他自动化，请使用 PAT 或
[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens) 替换密码。
对于 GitHub Actions，您可以使用
[OIDC 连接](/security/authentication/oidc-connections/)
而不是存储长期令牌。

1. 登录 [Docker Home](https://app.docker.com/) 并选择您的组织或公司。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 SSO 连接表中，选择 **Action** 菜单，然后选择 **Enable
   enforcement**。
1. 按照屏幕上的说明操作。
1. 选择 **Turn on enforcement**。

当您强制执行 SSO 时，您的用户无法修改其电子邮件地址和密码，无法将用户账户转换为组织，也无法通过 Docker Hub 设置 2FA。如果您想使用 2FA，则必须通过 IdP 启用 2FA。

## 下一步

- [配置用户](/security/provisioning/)。
- [强制执行登录](/desktop/enterprise/enforce-sign-in/)。
- [选择 PAT 或 OAT](/security/access-tokens/)。
- [为 GitHub Actions 设置 OIDC 连接](/security/authentication/oidc-connections/)。
- [排查 SSO](/security/authentication/single-sign-on/troubleshoot-sso)
  问题。
