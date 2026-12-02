---
title: 将身份提供商组映射到 Docker 团队
description: 通过使用 SSO 或 SCIM 映射身份提供商的组来自动化 Docker 团队成员身份。
---

# 将身份提供商组映射到 Docker 团队

> **订阅：** Business  
> **适用于：** 管理员

组映射可将身份提供商（IdP）中的组与 Docker 组织中的团队同步。例如，当您在 IdP 中将开发人员添加到 `moby:backend` 组时，Docker 会将他们添加到 `moby` 组织的 `backend` 团队。

使用组映射通过 SAML SSO、SCIM 或两者来管理团队成员身份。

> [!TIP]
>
> 使用组映射可将用户添加到多个组织或团队。要将每个用户分配给一个组织或团队，您可以使用 SCIM [用户级属性](/security/provisioning/scim/provision-scim#set-up-role-mapping)。

## 前提条件

在开始之前，您必须具备：

- 为您的组织配置了 SSO
- 拥有 Docker Home 和身份提供商的管理员访问权限

## 组映射的工作原理

组映射使用 IdP 属性来保持 Docker 团队成员身份同步：

- 使用 SAML SSO 时，IdP 会在用户登录时发送组成员身份。
- 使用 SCIM 时，IdP 会按其配置计划同步组成员身份。
- Docker 通过电子邮件地址识别用户。每个 Docker 账户必须具有唯一的电子邮件地址。
- 当映射组引用不存在的团队时，Docker 会创建团队。

## 设置组映射

配置组映射：

- 使用 Docker 的命名格式在 IdP 中创建组
- 配置 IdP 以发送组数据
- 将用户添加到组
- 测试成员身份是否同步

您可以单独使用 SAML SSO 的组映射，或与 SCIM 结合使用以进行用户生命周期管理。

### 组命名格式

使用格式 `organization:team` 在 IdP 中创建组。

例如：

- 对于"moby"组织中的"developers"团队：`moby:developers`
- 对于多组织访问：`moby:backend` 和 `whale:desktop`

如果团队在组同步时不存在，Docker 会自动创建团队。

### 支持的属性

| 属性 | 描述 |
| :--- | :--- |
| `id` | UUID 格式的组唯一 ID。此属性为只读。 |
| `displayName` | `organization:team` 格式的组名称。 |
| `members` | 属于该组的用户列表。 |
| `members(x).value` | 组中用户的唯一 ID。 |

## 使用 SSO 配置组映射

对使用 SAML 认证方法的 SSO 连接使用组映射。

> [!NOTE]
>
> Microsoft Entra ID OIDC 认证方法不支持通过 SSO 进行组映射。对于 OIDC 连接，请使用 SCIM 同步组。

<Tabs :tabs="[{label:'Okta',value:'Okta'},{label:'Entra ID',value:'Entra ID'}]">

<TabItem value="Okta">

IdP 界面可能与这些步骤不同。有关更多信息，请参阅 [Okta 文档](https://help.okta.com/oie/en-us/content/topics/apps/define-group-attribute-statements.htm)。

设置组映射：

1. 登录 Okta 并打开您的应用程序。
1. 导航到应用程序的 **SAML Settings** 页面。
1. 在 **Group Attribute Statements (optional)** 中，配置以下值：
   - **Name**：`groups`
   - **Name format**：`Unspecified`
   - **Filter**：**Starts with** 和 `organization:`，其中 `organization` 是您的 Docker 组织名称
1. 通过选择 **Directory**，然后选择 **Groups** 来创建组。
1. 以 `organization:team` 格式添加与您的 Docker 组织和团队名称匹配的组。
1. 将用户分配给组。

用户下次登录时，Docker 会将他们映射到您定义的团队。

</TabItem>

<TabItem value="Entra ID">

IdP 界面可能与这些步骤不同。有关更多信息，请参阅 [Microsoft Entra ID 文档](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-fed-group-claims)。

设置组映射：

1. 登录 Entra ID 并打开您的应用程序。
1. 选择 **Manage**，然后选择 **Single sign-on**。
1. 选择 **Add a group claim**。
1. 在 **Group Claims** 中，选择 **Groups assigned to the application**，源属性为 **Cloud-only group display names**。
1. 选择 **Advanced options**，然后选择 **Filter groups** 选项。
1. 配置属性如下：
   - **Attribute to match**：`Display name`
   - **Match with**：`Contains`
   - **String**：`:`
1. 选择 **Save**。
1. 选择 **Groups** > **All groups** > **New group** 创建您的组。
1. 将用户分配给组。

用户下次登录时，Docker 会将他们映射到您定义的团队。

</TabItem>

</Tabs>

## 使用 SCIM 配置组映射

使用 SCIM 的组映射按 IdP 的配置计划同步成员身份。在开始之前，请[设置 SCIM](/security/provisioning/scim/provision-scim#enable-scim-in-docker)。

<Tabs :tabs="[{label:'Okta',value:'Okta'},{label:'Entra ID',value:'Entra ID'}]">

<TabItem value="Okta">

IdP 界面可能与这些步骤不同。有关更多信息，请参阅 [Okta 文档](https://help.okta.com/en-us/Content/Topics/users-groups-profiles/usgp-enable-group-push.htm)。

设置您的组：

1. 登录 Okta 并打开您的应用程序。
1. 选择 **Applications**，然后选择 **Provisioning** 和 **Integration**。
1. 选择 **Edit**，启用 **Push Groups**，然后选择 **Save**。**Push Groups** 选项卡将出现在您的应用程序中。
1. 通过导航到 **Directory** 并选择 **Groups** 来创建您的组。
1. 以 `organization:team` 格式添加与您的 Docker 组织和团队名称匹配的组。
1. 将用户分配给组。
1. 返回 **Integration**，然后选择 **Push Groups**。
1. 选择 **Push Groups**，然后选择 **Find groups by rule**。
1. 按如下方式配置规则组：
   - 输入规则名称，例如 `Sync groups with Docker`。
   - 按名称匹配组。例如，对于多个组织，使用 **Starts with** 和 `moby:`，或 **Contains** 和 `:`。
   - 要在组或分配更改后同步，启用 **Immediately push groups by rule**。

在 **Pushed Groups** 列的 **By rule** 下找到规则。匹配的组将出现在组表中。

从此表推送组：

1. 选择 **Group in Okta**。
1. 选择 **Push Status** 下拉菜单。
1. 选择 **Push Now**。

</TabItem>

<TabItem value="Entra ID">

IdP 界面可能与这些步骤不同。有关更多信息，请参阅 [Microsoft Entra ID 文档](https://learn.microsoft.com/en-us/entra/identity/app-provisioning/use-scim-to-provision-users-and-groups)。

1. 登录 Entra ID 并转到您的应用程序。
1. 在您的应用程序中，选择 **Provisioning**，然后选择 **Mappings**。
1. 选择 **Provision Microsoft Entra ID Groups**。
1. 将 **Enabled** 设置为 **Yes**。
1. 确认以下属性映射：
   - `displayName` 到 `displayName`
   - `objectId` 到 `externalId`
   - `members` 到 `members`
1. 选择 **Save**。

接下来，设置组映射：

1. 转到 **Users and groups**。
1. 选择 **Add user/group**。
1. 选择使用 `organization:team` 格式的组。
1. 选择 **Assign**。
1. 转到 **Provisioning** 并选择 **Start provisioning**。

要验证同步，选择 **Monitor**，然后选择 **Provisioning logs**。在 Docker Home 中，确认成员出现在映射的团队中。

</TabItem>

</Tabs>

同步后，Docker 会将用户添加到 IdP 中映射的组织和团队。

> [!TIP]
>
> [启用 SCIM](/security/provisioning/scim/provision-scim) 以自动配置和取消配置用户。通过 SSO 的组映射管理团队成员身份，但不会取消配置用户。

## 下一步

- 为组织成员[分配角色](/security/roles-and-permissions/core-roles)。
- 为您的组织[强制执行登录](/desktop/enterprise/enforce-sign-in/)。
