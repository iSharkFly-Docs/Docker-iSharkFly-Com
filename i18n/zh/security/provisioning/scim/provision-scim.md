---
title: 设置 SCIM 配置
description: 为 Docker 配置 SCIM 用户配置和角色映射，支持 Okta 或 Microsoft Entra ID。
---

# 设置 SCIM 配置

> **订阅：** Business  
> **适用于：** 管理员

## 支持的属性

跨域身份管理系统（System for Cross-domain Identity Management，SCIM）使用属性在身份提供商（IdP）和 Docker 之间同步用户信息。映射这些属性以配置用户，并在使用单点登录（SSO）时防止重复账户。

Docker 支持以下 SCIM 属性：

| 属性 | 描述 |
| :--- | :--- |
| `userName` | 用户的主要电子邮件地址，用作唯一标识符 |
| `externalId` | IdP 中用户的标识符。Docker 存储该值 |
| `name.givenName` | 用户的名字 |
| `name.familyName` | 用户的姓氏 |
| `active` | 指示用户是否已启用。设置为 `false` 以取消配置用户 |

有关支持的属性和 SCIM 的更多详细信息，请参阅 [Docker Hub API SCIM 参考](/reference/api/hub/latest/#tag-scim)。

> [!IMPORTANT]
>
> 配置 SSO 时，Docker 默认会开启即时（Just-in-Time，JIT）配置。在设置 SCIM 之前，请查看 [SCIM 与 JIT 的协作方式](/security/provisioning/scim/#choose-how-scim-works-with-jit)，然后决定使用哪种方法管理配置。

## 在 Docker 中启用 SCIM

启用 SCIM：

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 **SSO connections** 表中，选择连接的 **Actions** 图标，然后选择 **Enable SCIM**。
1. 在 **Enable SCIM provisioning** 对话框中，选择 **Enable**。
1. 复制 **SCIM Base URL** 和 **API Token**，然后将这些值粘贴到您的 IdP 中。

要再次查看 **SCIM Base URL** 和 **API Token**，请选择 **Actions** 图标，然后选择 **Edit SCIM**。

## 在 IdP 中启用 SCIM

IdP 界面可能与这些步骤不同。有关更多信息，请参阅您的 IdP 文档：

- [Okta](https://help.okta.com/en-us/Content/Topics/Apps/Apps_App_Integration_Wizard_SCIM.htm)
- [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/app-provisioning/user-provisioning)

> [!NOTE]
>
> Microsoft Entra ID 不支持在同一非画廊应用程序中同时使用 SCIM 和 OIDC。对于 OIDC 连接，请创建单独的非画廊应用程序以进行 SCIM 配置。

<Tabs :tabs="[{label:'Okta',value:'Okta'},{label:'Entra ID (OIDC)',value:'Entra ID (OIDC)'},{label:'Entra ID (SAML 2.0)',value:'Entra ID (SAML 2.0)'}]">

<TabItem value="Okta">

### 步骤一：启用 SCIM

1. 登录 Okta 并选择 **Admin** 以打开管理员门户。
1. 打开您在配置 SSO 连接时创建的应用程序。
1. 在应用程序页面上，选择 **General** 选项卡，然后选择 **Edit App Settings**。
1. 启用 SCIM 配置，然后选择 **Save**。
1. 选择 **Provisioning**，然后选择 **Edit SCIM Connection**。
1. 要在 Okta 中配置 SCIM，请使用以下值和设置：
   - **SCIM connector base URL**：Docker Home 中的 **SCIM Base URL**
   - **Unique identifier field for users**：`email`
   - **Supported provisioning actions**：**Push New Users** 和 **Push Profile Updates**
   - **Authentication Mode**：**HTTP Header**
   - **Authorization**：Docker Home 中的 **API Token**
1. 选择 **Test Connector Configuration**。
1. 查看测试结果并选择 **Save**。

### 步骤二：启用同步

1. 在 Okta 中，选择 **Provisioning**。
1. 选择 **To App**，然后选择 **Edit**。
1. 启用 **Create Users**、**Update User Attributes** 和 **Deactivate Users**。
1. 选择 **Save**。
1. 删除不必要的映射。必要的映射是：
   - Username
   - Given name
   - Family name
   - Email

接下来，[设置角色映射](#set-up-role-mapping)。

</TabItem>

<TabItem value="Entra ID (OIDC)">

Microsoft 不支持在同一非画廊应用程序中同时使用 SCIM 和 OIDC。您必须在 Entra ID 中为 SCIM 配置创建第二个非画廊应用程序。

### 步骤一：创建单独的 SCIM 应用程序

1. 在 Microsoft Entra 管理中心，转到 **Microsoft Entra ID** > **Enterprise Applications** > **New application**。
1. 选择 **Create your own application**。
1. 命名您的应用程序并选择 **Integrate any other application you don't find in the gallery**。
1. 选择 **Create**。

### 步骤二：配置 SCIM 配置

1. 在新的 SCIM 应用程序中，转到 **Provisioning** > **Get started**。
1. 将 **Provisioning Mode** 设置为 **Automatic**。
1. 在 **Admin Credentials** 下：
   - **Tenant URL**：粘贴 Docker Home 中的 **SCIM Base URL**。
   - **Secret Token**：粘贴 Docker Home 中的 **SCIM API token**。
1. 选择 **Test Connection** 进行验证。
1. 选择 **Save** 以保存凭据。

接下来，[设置角色映射](#set-up-role-mapping)。

</TabItem>

<TabItem value="Entra ID (SAML 2.0)">

1. 在 Microsoft Entra 管理中心，转到 **Microsoft Entra ID** > **Enterprise Applications**，并选择您的 Docker SAML 应用程序。
1. 选择 **Provisioning** > **Get started**。
1. 将 **Provisioning Mode** 设置为 **Automatic**。
1. 在 **Admin Credentials** 下：
   - **Tenant URL**：粘贴 Docker Home 中的 **SCIM Base URL**。
   - **Secret Token**：粘贴 Docker Home 中的 **SCIM API token**。
1. 选择 **Test Connection** 进行验证。
1. 选择 **Save** 以保存凭据。

接下来，[设置角色映射](#set-up-role-mapping)。

</TabItem>

</Tabs>

## 设置角色映射

您可以通过在 IdP 中添加可选的 SCIM 属性来为用户分配 [Docker 角色](/security/roles-and-permissions/core-roles)。这些属性会覆盖 SSO 配置中设置的默认角色和团队值。

> [!NOTE]
>
> SCIM 和即时（Just-in-Time，JIT）配置都支持角色映射。对于 JIT，角色映射仅在首次配置用户时应用。

下表列出了支持的可选用户级属性：

| 属性 | 可能的值 | 注释 |
| :--- | :--- | :--- |
| `dockerRole` | `member`、`editor` 或 `owner` | 覆盖默认角色。如果未设置，用户将具有 `member` 角色 |
| `dockerOrg` | Docker 组织名称，例如 `moby` | 覆盖默认组织。如果设置了 `dockerOrg` 和 `dockerTeam`，用户将被配置到此组织中的团队 |
| `dockerTeam` | Docker 团队名称，例如 `developers` | 将用户配置到默认或指定组织中的团队。如果团队不存在，Docker 会创建它。您还可以使用[组映射](/security/provisioning/scim/group-mapping)将用户分配给多个团队或组织 |

这些属性的外部命名空间是 `urn:ietf:params:scim:schemas:extension:docker:2.0:User`。在 IdP 中为 Docker 创建自定义 SCIM 属性时，请输入此值。

<Tabs :tabs="[{label:'Okta',value:'Okta'},{label:'Entra ID (SAML 2.0 and OIDC)',value:'Entra ID (SAML 2.0 and OIDC)'}]">

<TabItem value="Okta">

### 步骤一：在 Okta 中设置角色映射

1. 设置 [SSO](/security/authentication/single-sign-on/connect) 和 SCIM。
1. 在 Okta 管理员门户中，转到 **Directory**，选择 **Profile Editor**，然后选择 **User (Default)**。
1. 选择 **Add Attribute** 并为要添加的角色、组织或团队配置值。不需要精确命名。
1. 返回 **Profile Editor** 并选择您的应用程序。
1. 选择 **Add Attribute** 并输入必需的值。**External Name** 和 **External Namespace** 必须精确。
   - 组织/团队/角色映射的外部名称值是 `dockerOrg`、`dockerTeam` 和 `dockerRole`，如上表所列。
   - 外部命名空间对所有这些都是相同的：`urn:ietf:params:scim:schemas:extension:docker:2.0:User`。
1. 创建属性后，导航到页面顶部并选择 **Mappings**，然后选择 **Okta User to YOUR APP**。
1. 转到新创建的属性并将变量名称映射到外部名称，然后选择 **Save Mappings**。如果您使用 JIT 配置，请继续执行以下步骤。
1. 导航到 **Applications** 并选择 **YOUR APP**。
1. 选择 **General**，然后选择 **SAML Settings** 和 **Edit**。
1. 选择 **Step 2** 并配置从用户属性到 Docker 变量的映射。

### 步骤二：按用户分配角色

1. 在 Okta 管理员门户中，选择 **Directory**，然后选择 **People**。
1. 选择 **Profile**，然后选择 **Edit**。
1. 选择 **Attributes** 并将属性更新为所需的值。

### 步骤三：按组分配角色

1. 在 Okta 管理员门户中，选择 **Directory**，然后选择 **People**。
1. 选择 **YOUR GROUP**，然后选择 **Applications**。
1. 打开 **YOUR APPLICATION** 并选择 **Edit** 图标。
1. 将属性更新为所需的值。

如果用户尚未设置属性，添加到组的用户将在配置时继承这些属性。

</TabItem>

<TabItem value="Entra ID (SAML 2.0 and OIDC)">

### 步骤一：配置属性映射

1. 完成 [SCIM 配置设置](/security/provisioning/scim/provision-scim#enable-scim-in-docker)。
1. 在 Microsoft Entra 管理中心，打开 **Microsoft Entra ID** > **Enterprise Applications**，并选择您的 SCIM 应用程序。
1. 转到 **Provisioning** > **Mappings** > **Provision Microsoft Entra ID Users**。
1. 添加或更新以下映射：
   - `userPrincipalName` -> `userName`
   - `mail` -> `emails.value`
   - 可选。使用[映射方法](/security/provisioning/scim/provision-scim#set-up-role-mapping)之一映射 `dockerRole`、`dockerOrg` 或 `dockerTeam`。
1. 删除任何不支持的属性以防止同步错误。
1. 可选。转到 **Mappings** > **Provision Microsoft Entra ID Groups**：
   - 如果组配置导致错误，请将 **Enabled** 设置为 **No**。
   - 如果启用，请仔细测试组映射。
1. 选择 **Save** 以应用映射。

### 步骤二：选择角色映射方法

您可以使用以下方法之一映射 `dockerRole`、`dockerOrg` 或 `dockerTeam`：

#### 表达式映射

如果您只需要分配 Docker 角色（如 `member`、`editor` 或 `owner`），请使用此方法。

1. 在 **Edit Attribute** 视图中，将映射类型设置为 **Expression**。
1. 在 **Expression** 字段中：
   1. 如果您的应用角色与 Docker 角色完全匹配，请使用：`SingleAppRoleAssignment([appRoleAssignments])`
   1. 如果不匹配，请使用切换表达式：`Switch(SingleAppRoleAssignment([appRoleAssignments]), "My Corp Admins", "owner", "My Corp Editors", "editor", "My Corp Users", "member")`
1. 设置：
   - **Target attribute**：`urn:ietf:params:scim:schemas:extension:docker:2.0:User:dockerRole`
   - **Match objects using this attribute**：No
   - **Apply this mapping**：Always
1. 保存更改。

> [!WARNING]
>
> 此方法不能使用 `dockerOrg` 或 `dockerTeam`。表达式映射仅与一个属性兼容。

#### 直接映射

如果需要映射多个属性（`dockerRole` + `dockerTeam`），请使用此方法。

1. 对于每个 Docker 属性，选择唯一的 Entra 扩展属性（`extensionAttribute1`、`extensionAttribute2` 等）。
1. 在 **Edit Attribute** 视图中：
   - 将映射类型设置为 **Direct**。
   - 将 **Source attribute** 设置为您选择的扩展属性。
   - 将 **Target attribute** 设置为以下之一：
     - `dockerRole: urn:ietf:params:scim:schemas:extension:docker:2.0:User:dockerRole`
     - `dockerOrg: urn:ietf:params:scim:schemas:extension:docker:2.0:User:dockerOrg`
     - `dockerTeam: urn:ietf:params:scim:schemas:extension:docker:2.0:User:dockerTeam`
   - 将 **Apply this mapping** 设置为 **Always**。
1. 保存更改。

使用 Microsoft Graph 分配扩展属性值。

### 步骤三：分配用户和组

对于任一映射方法：

1. 在 SCIM 应用程序中，转到 **Users and Groups** > **Add user/group**。
1. 选择要配置到 Docker 的用户或组。
1. 选择 **Assign**。

如果您使用表达式映射：

1. 转到 **App registrations** > 您的 SCIM 应用程序 > **App Roles**。
1. 创建与 Docker 角色匹配的应用角色。
1. 在 **Users and Groups** 下将用户或组分配给应用角色。

如果您使用直接映射：

1. 转到 [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer) 并以租户管理员身份登录。
1. 使用 Microsoft Graph API 分配属性值。示例 PATCH 请求：

```bash
PATCH https://graph.microsoft.com/v1.0/users/{user-id}
Content-Type: application/json

{
  "onPremisesExtensionAttributes": {
    "extensionAttribute1": "owner",
    "extensionAttribute2": "moby",
    "extensionAttribute3": "developers"
  }
}
```

> [!NOTE]
>
> 您必须为每个 SCIM 字段使用不同的扩展属性。Microsoft Graph 可以更新尚未从本地目录同步的仅云用户的这些属性。

</TabItem>

</Tabs>

有关更多详细信息，请参阅您的 IdP 文档：

- [Okta](https://help.okta.com/en-us/Content/Topics/users-groups-profiles/usgp-add-custom-user-attributes.htm)
- [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/app-provisioning/customize-application-attributes#provisioning-a-custom-extension-attribute-to-a-scim-compliant-application)

## 测试 SCIM 配置

完成角色映射后，您可以手动测试配置。

<Tabs :tabs="[{label:'Okta',value:'Okta'},{label:'Entra ID (OIDC and SAML 2.0)',value:'Entra ID (OIDC and SAML 2.0)'}]">

<TabItem value="Okta">

1. 在 Okta 管理员门户中，转到 **Directory > People**。
1. 选择您已分配给 SCIM 应用程序的用户。
1. 选择 **Provision User**。
1. 等待几秒钟，然后在 [Docker Home](https://app.docker.com) 中检查 Docker **Members**。
1. 如果用户未出现，请在 **Reports > System Log** 中查看日志，并在应用程序中确认 SCIM 设置。

</TabItem>

<TabItem value="Entra ID (OIDC and SAML 2.0)">

1. 在 Microsoft Entra 管理中心，转到 **Microsoft Entra ID** > **Enterprise Applications**，并选择您的 SCIM 应用程序。
1. 转到 **Provisioning** > **Provision on demand**。
1. 选择用户或组并选择 **Provision**。
1. 确认用户出现在 [Docker Home](https://app.docker.com) 的 Docker **Members** 中。
1. 如有需要，请检查 **Provisioning logs** 以查找错误。

</TabItem>

</Tabs>

## 禁用 SCIM

只有在开启 JIT 配置时才能禁用 SCIM。当 SCIM 关闭时，用户将保留在组织中，但来自 IdP 的更改将停止同步。要取消配置这些用户，请手动从组织中删除他们。

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 **SSO connections** 表中，选择 **Actions** 图标。
1. 如果 JIT 已关闭，请选择 **Enable JIT provisioning**，然后选择 **Enable**。再次打开 **Actions** 菜单。
1. 选择 **Disable SCIM**。
1. 选择 **Disable** 以确认。

## 下一步

- 设置[组映射](/security/provisioning/scim/group-mapping)。
- [故障排除配置](/security/provisioning/troubleshoot-provisioning)。
