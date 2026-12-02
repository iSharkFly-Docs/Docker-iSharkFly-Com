---
title: 账户常见问题解答
description: 关于 Docker ID、账户创建、组织、公司、席位、成员和 Insights 的常见问题解答
outline:
  - 2
  - 2
---

# 账户常见问题解答

## 个人账户

### 什么是 Docker ID？

Docker ID 是您的 Docker 账户的用户名，可以让您访问 Docker 产品。要创建 Docker ID，您需要以下其中之一：

- 电子邮件地址
- Google 账户
- GitHub 账户

您的 Docker ID 必须在 4 到 30 个字符之间，只能包含数字和小写字母。不能使用任何特殊字符或空格。

有关更多信息，请参阅[创建 Docker 账户](/accounts/individual/create-account)。

### 我可以更改我的 Docker ID 吗？

不可以。Docker ID 一旦创建就无法更改。如果您需要不同的 Docker ID，必须使用新的 Docker ID 创建新的 Docker 账户。

Docker ID 在停用后无法重新使用。

### 如果我的 Docker ID 已被占用怎么办？

所有 Docker ID 均按先到先得的原则分配，但对用户名拥有美国商标的公司除外。

如果您对您的 Docker ID 拥有商标权，[Docker 支持](https://app.docker.com/support/contact/)可以为您找回该 Docker ID。

### 为什么我的个人访问令牌之一消失了？

登录 Docker Desktop 会创建一个自动生成的个人访问令牌用于 CLI 身份验证。一个账户可以拥有五个这样的令牌。当 Docker Desktop 创建另一个令牌时，它会删除最近最少使用的自动生成令牌。从未使用过的令牌按创建时间排名。被删除的令牌会从您的令牌列表中移除。

您自己创建的令牌不会以这种方式删除。它们会一直保留在列表中，直到您删除它们。已撤销的令牌会保留在列表中，状态为**已撤销**。

有关这些令牌如何创建以及如何区分它们，请参阅[自动生成的 PAT](/security/access-tokens/personal-access-tokens#auto-generated-tokens)。

### 为什么登录失败并显示"认证凭据不正确"？

当用户名和密钥不匹配可以登录的凭据时，`docker login` 返回`认证凭据不正确`。当个人访问令牌错误、过期、处于非活动状态或已撤销时，以及当用户名不是拥有该令牌的账户时，消息都是相同的。

请检查以下内容：

1. 用户名是拥有该令牌的账户的 Docker ID。
   仅对[组织访问令牌](/security/access-tokens/organization-access-tokens)使用组织名称。
1. 您粘贴了完整的令牌，没有空格或换行符。Docker 只显示一次令牌。如果您不再拥有它，
   [创建新的个人访问令牌](/security/access-tokens/personal-access-tokens#create)。
1. 在**个人访问令牌**页面上，找到该令牌并使用其状态：
   - **已过期：**创建新令牌。您无法更改过期日期。
   - **非活动：**选择**激活**。
   - **已撤销：**该令牌无法再次使用。删除它并创建新令牌。

## 组织

### 什么是组织名称或命名空间？

组织命名空间和组织名称是不同的。

命名空间是组织的永久标识符。镜像名称将其用作第一部分，如 `namespace/image:tag`。您无法更改它，并且它不能与现有的 Docker ID 匹配。

组织名称是组织的公开名称。您可以更改它。

有关创建组织时设置的字段，请参阅[创建 Docker 组织](/accounts/organization/setup/orgs)。

### 如何查看我的组织中有多少活跃用户？

如果您的组织使用软件资产管理工具，您可以使用它来了解有多少用户安装了 Docker Desktop。如果您的组织不使用此软件，您可以进行内部调查以了解谁在使用 Docker Desktop。

有关更多信息，请参阅[识别您的 Docker 用户及其 Docker 账户](/accounts/organization/setup/onboard#step-one-identify-your-docker-users)。

### 所有者将用户添加到组织之前，用户是否需要先向 Docker 进行身份验证？

不需要。组织所有者可以使用用户的电子邮件地址邀请用户，并在邀请过程中将他们分配到团队。

### 我可以强制组织成员在使用 Docker Desktop 之前进行身份验证吗？有什么好处？

可以。您可以[强制登录](/desktop/enterprise/enforce-sign-in/)。配置强制执行时，使用您的[组织命名空间](/accounts/organization/setup/#names-versus-namespaces)，而不是组织显示名称。请参阅[配置登录强制执行](/desktop/enterprise/enforce-sign-in/methods)。

强制登录的一些好处包括：

- 确保用户获得订阅的好处。
- 确保应用安全功能，如[镜像访问管理](/desktop/enterprise/hardened-desktop/image-access-management)和[注册表访问管理](/desktop/enterprise/hardened-desktop/registry-access-management)。
- 确保您能够深入了解用户的活动。

### 我可以将我的个人 Docker ID 转换为组织账户吗？

可以。您可以将用户账户转换为组织账户。一旦将用户账户转换为组织，就无法将其还原为个人用户账户。

有关先决条件和说明，请参阅[将账户转换为组织](/accounts/organization/setup/convert-account)。

### 我可以转换使用单点登录的个人账户吗？

不可以。**转换**显示"您的账户使用单点登录。请联系您的管理员来管理这些设置。"

### 为什么将账户转换为组织后无法登录？

转换会将您注销并从每个 Docker 账户中删除您的电子邮件地址，因此您无法再使用它登录。使用您指定为所有者的 Docker ID 登录，并在 Docker Home 中选择该组织。如果您指定其他人为所有者，请再次注册并要求该所有者邀请您。有关完整说明，请参阅[将 Docker 账户转换为组织](/accounts/organization/setup/convert-account#conversion)。

### 组织受邀者会占用席位吗？

会。受邀加入组织的用户将占用一个已配置的席位，即使该用户尚未接受邀请。

要管理邀请，请参阅[管理组织成员](/accounts/organization/manage/members)。

### 组织所有者会占用席位吗？

会。组织所有者占用一个席位。

### 用户、受邀者、席位和成员之间有什么区别？

- 用户：拥有 Docker ID 的 Docker 用户。
- 受邀者：管理员已邀请加入组织但尚未接受邀请的用户。
- 席位：组织中购买的席位数量。
- 成员：已收到并接受加入组织邀请的用户。成员也可以指组织内团队的成员。

### 如果我有两个组织，一个用户同时属于这两个组织，他们会占用两个席位吗？

会。在用户属于两个组织的情况下，他们在每个组织中各占用一个席位。

### 为什么某些用户的 Insights 数据缺失？

旧版本的 Docker Desktop 可能会省略某些指标。将这些用户更新到最新的 Docker Desktop 版本。

有关先决条件以及如何打开 Insights，请参阅 [Insights](/accounts/organization/insights)。

### 为什么选择退出的用户在 Insights 中缺失？

Insights 仅在**发送使用统计信息** (`analyticsEnabled`) 开启时才包含用户。为选择退出的用户打开该设置。对于大规模操作，使用[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)并将 `analyticsEnabled` 设置为 `true`。

### 为什么 Insights 中缺少 Docker Engine 使用情况？

只有 Docker Desktop 会发送 Insights 数据。独立的 Docker Engine 安装不发送任何数据。

### 为什么某些用户被排除在 Insights 之外？

Insights 包括使用与您的组织关联的账户登录的用户。要包含其余用户，[强制登录](/desktop/enterprise/enforce-sign-in/)。

### 为什么 Insights 不显示任何数据？

在您验证组织的域之前，Insights 可能不显示任何数据。[验证域](/security/provisioning/domain-management)。

### 公司

#### 如果我的某些组织没有 Docker Business 订阅，我可以使用父公司吗？

可以，但您只能将具有 Docker Business 订阅的组织添加到公司。有关更多详细信息，请参阅[添加更多组织](/accounts/company/new-company#add-more-organizations)。

#### 如果我的某个组织从 Docker Business 降级，但我作为公司所有者仍需要访问权限，会发生什么？

要访问和管理嵌套组织，它必须具有 Docker Business 订阅。如果组织从 Docker Business 降级，其所有者必须在公司之外管理它。有关更多详细信息，请参阅[添加更多组织](/accounts/company/new-company#add-more-organizations)。

#### 公司所有者会占用订阅席位吗？

公司所有者不占用席位，除非满足以下条件之一：

- 他们被添加为公司下某个组织的成员
- 启用了 SSO，公司所有者通过 SSO 登录，这会自动将他们添加为组织成员

当您首次创建公司时，您的账户既是公司所有者又是组织所有者，因此只要您仍然是组织所有者，就会占用一个席位。要释放该席位，[将另一个用户指定为组织所有者](/accounts/organization/manage/members#update-member-role)并将自己从组织中删除。作为公司所有者，您保留完整的管理访问权限，而不使用订阅席位。

#### 公司所有者在关联/嵌套组织中拥有哪些权限？

公司所有者可以导航到**组织**页面，在单个位置查看其所有嵌套组织。他们还可以查看或编辑组织成员，并更改单点登录 (SSO) 和跨域身份管理系统 (SCIM) 设置。对公司设置的更改会影响公司下每个组织的所有用户。

有关更多信息，请参阅[角色和权限](/security/roles-and-permissions/)。
