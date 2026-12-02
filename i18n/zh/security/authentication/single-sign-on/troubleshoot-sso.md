---
title: 排查单点登录问题
description: 排查常见的 Docker 单点登录配置和身份验证问题。
outline:
  - 2
  - 2
---

# 排查单点登录问题

单点登录 (SSO) 问题可能源于您的身份提供商 (IdP) 配置或 Docker 设置。以下部分描述了常见错误及其解决方法。

## 检查错误

如果您遇到 SSO 问题，请先检查 Docker 和您的身份提供商是否存在错误。

### 检查 Docker 错误日志

1. 登录 [Docker Home](https://app.docker.com/) 并从左上角的账户下拉列表中选择您的组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 SSO 连接表中，选择 **Action** 菜单，然后选择 **View
   error logs**。
1. 有关特定错误的更多详细信息，请选择错误消息旁边的 **View error details**。
1. 记下此页面上看到的任何错误以进行进一步故障排除。

### 检查身份提供商错误

1. 查看您的 IdP 的日志或审计跟踪以查找任何失败的身份验证或配置尝试。
1. 确认您的 IdP 的 SSO 设置与 Docker 中提供的值匹配。
1. 如果适用，确认您已正确配置用户配置并且已在 IdP 中启用。
1. 如果适用，验证您的 IdP 是否正确映射了 Docker 所需的用户属性。
1. 尝试从您的 IdP 配置测试用户并验证他们是否出现在 Docker 中。

有关进一步的故障排除，请查看您的 IdP 文档或联系其支持团队。

## 组的格式不正确

### 错误消息

当此问题发生时，以下错误消息很常见：

```text
Some of the groups assigned to the user are not formatted as '<organization name>:<team name>'. Directory groups will be ignored and user will be provisioned into the default organization and team.
```

### 原因

- 身份提供商 (IdP) 中的组名称格式不正确：Docker
  要求组遵循格式 `<organization>:<team>`。如果分配给用户的组不遵循此格式，它们将被忽略。
- IdP 和 Docker 组织之间的组不匹配：如果您的
  IdP 中的组在 Docker 中没有相应的团队，它将不会被识别，
  并且用户将被放入默认组织和团队。

### 受影响的环境

- 使用 Okta 或 Azure AD 等 IdP 的 Docker 单点登录设置
- 在 Docker 中使用基于组的角色分配的组织

### 复现步骤

要复现此问题：

1. 尝试使用 SSO 登录 Docker。
1. 用户在 IdP 中被分配了组，但未被放入预期的 Docker 团队。
1. 查看 Docker 日志或 IdP 日志以查找错误消息。

### 解决方案

在您的 IdP 中更新组名称：

1. 转到您的 IdP 的组管理部分。
1. 检查分配给受影响用户的组。
1. 确保每个组都遵循所需的格式：`<organization>:<team>`
1. 更新任何格式不正确的组以匹配此模式。
1. 保存更改并重试使用 SSO 登录。

## 用户未分配到组织

### 错误消息

当此问题发生时，以下错误消息很常见：

```text
User '$username' is not assigned to this SSO organization. Contact your administrator. TraceID: XXXXXXXXXXXXX
```

### 原因

- 用户未分配到组织：如果禁用了 Just-in-Time (JIT) 配置，
  则用户可能未分配到您的组织。
- 用户未被邀请加入组织：如果禁用了 JIT 并且您不想
  将其打开，则必须手动邀请用户。
- SCIM 配置配置错误：如果您使用 SCIM 进行用户配置，它
  可能未正确从 IdP 同步用户。

### 解决方案

#### 启用 JIT 配置

当您启用 SSO 时，默认情况下会启用 JIT。如果您已禁用 JIT 并且需要重新启用它：

1. 登录 [Docker Home](https://app.docker.com/) 并从左上角的账户下拉列表中选择您的组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 SSO 连接表中，选择 **Action** 菜单，然后选择 **Enable
   JIT provisioning**。
1. 选择 **Enable** 以确认。

#### 手动邀请用户

当禁用 JIT 时，用户在通过 SSO 进行身份验证时不会自动添加到您的组织。要手动邀请用户，请参阅
[邀请成员](/accounts/organization/manage/members#invite-members)。

#### 配置 SCIM 配置

如果您启用了 SCIM，请使用以下步骤对您的 SCIM 连接进行故障排除：

1. 登录 [Docker Home](https://app.docker.com/) 并从左上角的账户下拉列表中选择您的组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 SSO 连接表中，选择 **Action** 菜单，然后选择 **View
   error logs**。有关特定错误的更多详细信息，请选择错误消息旁边的 **View error
   details**。记下此页面上看到的任何错误。
1. 导航回 **Identity & auth**，然后转到 **SSO and SCIM**，并验证您的
   SCIM 配置：
   - 确保您的 IdP 中的 SCIM Base URL 和 API Token 与 Docker 中提供的相匹配。
   - 验证是否在 Docker 和您的 IdP 中都启用了 SCIM。
1. 确保从您的 IdP 同步的属性与 Docker 的
   [支持的属性](/security/provisioning/scim/provision-scim#supported-attributes)
   匹配。
1. 通过尝试通过您的 IdP 配置测试用户来测试用户配置，
   并验证他们是否出现在 Docker 中。

## 未为连接启用 IdP 发起的登录

### 错误消息

当此问题发生时，以下错误消息很常见：

```text
IdP-Initiated sign in is not enabled for connection '$ssoConnection'.
```

### 原因

Docker 不支持 IdP 发起的 SAML 流。当用户尝试从您的 IdP 进行身份验证时，例如在登录页面上使用 Docker SSO 应用磁贴，会发生此错误。

### 解决方案

#### 从 Docker 应用进行身份验证

用户必须从 Docker 应用程序（如 Docker
Hub 或 Docker Desktop）发起身份验证。用户需要在 Docker
应用中输入其电子邮件地址，然后将被重定向到为其域配置的 SSO IdP。

#### 隐藏 Docker SSO 应用

您可以在 IdP 中向用户隐藏 Docker SSO 应用。这可以防止用户尝试从 IdP 仪表板开始身份验证。您必须在 IdP 中隐藏并配置此设置。

## 组织中没有足够的席位

### 错误消息

当此问题发生时，以下错误消息很常见：

```text
Not enough seats in organization '$orgName'. Add more seats or contact your administrator.
```

### 原因

当通过 Just-in-Time (JIT) 配置或 SCIM 配置用户时，组织没有可用席位，就会发生此错误。

### 解决方案

#### 向组织添加更多席位

购买额外的 Docker Business 订阅席位。有关详细信息，请参阅
[管理订阅席位](/accounts/organization/manage/manage-seats)。

#### 删除用户或待处理的邀请

查看您的组织成员和待处理的邀请。删除不活跃的用户或待处理的邀请以释放席位。有关更多详细信息，请参阅
[管理组织成员](/accounts/organization/manage/members)。

## 域未为 SSO 连接验证

### 错误消息

当此问题发生时，以下错误消息很常见：

```text
Domain '$emailDomain' is not verified for your SSO connection. Contact your company administrator. TraceID: XXXXXXXXXXXXXX
```

### 原因

如果 IdP 通过 SSO 对用户进行身份验证，并且返回给 Docker 的用户主体名称 (UPN) 与 Docker 中配置的 SSO 连接关联的任何已验证域不匹配，就会发生此错误。

### 解决方案

#### 验证 UPN 属性映射

确保 IdP SSO 连接在断言属性中返回正确的 UPN 值。

#### 添加并验证所有域

添加并验证您的 IdP 用作 UPN 的所有域和子域，并将它们与您的 Docker SSO 连接关联。有关详细信息，请参阅
[配置单点登录](/security/authentication/single-sign-on/connect)。

## 无法找到会话

### 错误消息

当此问题发生时，以下错误消息很常见：

```text
We couldn't find your session. You may have pressed the back button, refreshed the page, opened too many sign-in dialogs, or there is some issue with cookies. Try signing in again. If the issue persists, contact your administrator.
```

### 原因

以下原因可能会导致此问题：

- 用户在身份验证期间按下了后退或刷新按钮。
- 身份验证流程失去了对初始请求的跟踪，从而阻止了完成。

### 解决方案

#### 避免中断身份验证流程

在登录期间不要按下后退或刷新按钮。

#### 重新启动身份验证

关闭浏览器选项卡并从 Docker 应用程序（如 Docker Desktop 或 Docker Hub）重新启动身份验证流程。

## Name ID 不是电子邮件地址

### 错误消息

当此问题发生时，以下错误消息很常见：

```text
The name ID sent by the identity provider is not an email address. Contact your company administrator.
```

### 原因

以下原因可能会导致此问题：

- IdP 发送的 Name ID (UPN) 不符合 Docker 所需的电子邮件格式。
- Docker SSO 要求 Name ID 是用户的主要电子邮件地址。

### 解决方案

在您的 IdP 中，确保 Name ID 属性格式正确：

1. 验证您的 IdP 中的 Name ID 属性格式是否设置为
   `EmailAddress`。
1. 调整您的 IdP 设置以返回正确的 Name ID 格式。

## 在目录中找不到应用程序

### 错误消息

在 Azure AD (OIDC) 登录期间，Microsoft Entra 可能返回：

```text
AADSTS700016: Application with identifier '{identifier}' was not found in the directory '{directory}'.
```

### 原因

Docker SSO 连接上的 **Client ID** 不是应用注册 **Overview** 页面上的 **Application
(client) ID**。将 **Secret ID** 粘贴到 **Client ID** 中会使 Entra 搜索不存在的应用程序。

当登录请求转到不包含应用注册的目录时，Entra 也会返回此错误。

### 解决方案

在 Docker 中替换应用程序标识符：

1. 在 [Microsoft Entra 管理中心](https://entra.microsoft.com/) 中，打开
   应用注册。
1. 在 **Overview** 页面上，复制 **Application (client) ID**。
1. 登录 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 SSO 连接表中，选择 **Action** 菜单，然后选择 **Edit
   connection**。
1. 将 **Application (client) ID** 粘贴到 **Client ID** 中。**Secret ID**
   和密钥 **Value** 不是应用程序标识符。

如果错误中命名的目录不是您注册应用的租户，请更新 Docker 连接上的 **Azure AD Domain**，以便登录使用该租户。有关连接步骤，请参阅
[设置单点登录](/security/authentication/single-sign-on/connect)。
