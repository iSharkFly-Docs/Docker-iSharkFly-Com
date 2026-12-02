---
title: 邀请和管理组织成员
description: 在 Docker Home 中邀请组织成员、分配角色和许可证、管理团队、使用或不使用 SCIM 删除成员以及导出 CSV 成员列表。
---

# 邀请和管理组织成员

在 Docker Home 中邀请和管理组织成员。

## 邀请成员

所有者可以使用 Docker ID、电子邮件地址或电子邮件地址的 CSV 文件邀请新成员。如果受邀者没有 Docker 账户，他们必须创建一个并验证其电子邮件地址才能接受邀请。待处理的邀请会占用一个席位。

当您邀请成员时，您需要为他们分配一个角色。有关每个角色的访问权限的详细信息，请参阅[角色和权限][roles-permissions]。

您还可以为受邀者选择一个或多个产品许可证。Docker 会在他们接受时分配可用的许可证。与席位不同，许可证在受邀者接受之前不会从组织的可用许可证中扣除。请参阅[邀请][license-invitations]。

**Members**（成员）页面是您使用其行上的 **action menu**（操作菜单）或 **Bulk actions**（批量操作）菜单为一个成员分配或撤销许可证的地方。要将许可证分配给整个团队或查看您的组织有多少许可证，请使用 **Teams**（团队）和 **Licenses**（许可证）视图。请参阅[管理许可证][manage-licenses]。

<Tabs :tabs="[{label:'Email or username',value:'Email or username'},{label:'CSV upload',value:'CSV upload'}]">

<TabItem value="Email or username">

1. 登录到 [Docker Home](https://app.docker.com) 并从左上角账户下拉菜单中选择您的组织。
1. 选择 **Members**（成员），然后选择 **Invite**（邀请）。
1. 选择 **Emails or usernames**（电子邮件或用户名）。
1. 按照屏幕上的说明邀请成员。最多邀请 1000 名成员，并用逗号、分号或空格分隔多个条目。

</TabItem>

<TabItem value="CSV upload">

1. 登录到 [Docker Home](https://app.docker.com) 并从左上角账户下拉菜单中选择您的组织。选择 **Members**（成员）> **Invite**（邀请）> **CSV upload**（CSV 上传）。
1. 可选。选择 **Download the template CSV file**（下载模板 CSV 文件）以下载示例 CSV 文件。以下是有效 CSV 文件内容的示例：

   ```text
   email
   docker.user-0@example.com
   docker.user-1@example.com
   ```

   CSV 文件要求：
   - 文件必须包含一个标题行，其中至少有一个名为 `email` 的标题。允许额外的列，但在导入时会被忽略。
   - 文件最多包含 1000 个电子邮件地址（行）。要邀请超过 1000 名成员，请创建多个 CSV 文件并为每个文件完成此过程。

1. 创建新的 CSV 文件或从另一个应用程序导出 CSV 文件。
   - 要从另一个应用程序导出 CSV 文件，请参阅该应用程序的文档。
   - 要创建新的 CSV 文件，请在文本编辑器中打开新文件，在第一行输入 `email`，在后续行每行输入一个电子邮件地址，然后以 `.csv` 扩展名保存文件。

1. 选择 **Browse files**（浏览文件）并选择您的 CSV 文件，或将 CSV 文件拖放到 **Select a CSV file to upload**（选择要上传的 CSV 文件）框中。一次只能选择一个 CSV 文件。
1. CSV 文件上传后，选择 **Review**（审查）以识别无效的电子邮件地址、有待处理邀请的受邀者、已在组织中的成员或同一 CSV 文件中的重复电子邮件地址。
1. 按照屏幕上的说明邀请成员。

</TabItem>

</Tabs>

您还可以使用 Docker Hub API 批量邀请成员。有关更多信息，请参阅[批量创建邀请][bulk-invites] API 端点。

待处理的邀请显示在成员表中。受邀者可以从邀请电子邮件或 **Notifications Center**（通知中心）接受或拒绝。

## 接受邀请

要从邀请电子邮件接受：

1. 打开 Docker 邀请电子邮件并选择指向 Docker Hub 的链接。
1. Docker 账户创建页面打开。如果您已有账户，请选择 **Already have an account? Sign in**（已有账户？登录）。如果您没有账户，请使用收到邀请的相同电子邮件地址创建一个。
1. 可选。如果您创建了新账户，请打开您的电子邮件收件箱并使用 Docker 验证电子邮件验证您的电子邮件地址。
1. 登录到 Docker Hub 后，从顶级导航菜单中选择 **My Hub**。
1. 在您的邀请上选择 **Accept**（接受）。

要从 **Notifications Center**（通知中心）接受：

1. 登录到 [Docker Hub](https://hub.docker.com/) 或 [Docker Home](https://app.docker.com/)。
1. 在标题中打开 **Notifications Center**（通知中心）。
1. 在邀请上选择 **Accept**（接受）。

接受邀请后，您就是组织的成员。

邀请电子邮件链接在 14 天后过期。如果您的链接已过期，您仍然可以从 **Notifications Center**（通知中心）接受。

## 管理邀请

邀请成员后，您可以重新发送或删除邀请。每个受邀者占用一个席位。如果 CSV 文件中的电子邮件地址数量超过可用席位数量，则无法邀请更多成员。

> [!TIP]
>
> 需要为您的组织增加更多席位？
> 向您的订阅[添加席位](/accounts/organization/manage/manage-seats)，或查看 [Docker 定价][docker-pricing]了解计划选项。

### 重新发送邀请

您可以从 Docker Home 重新发送单个或批量邀请。

要重新发送单个邀请：

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Members**（成员）。
1. 选择受邀者旁边的 **Actions**（操作）菜单，然后选择 **Resend**（重新发送）。
1. 选择 **Invite**（邀请）以确认。

要批量重新发送邀请：

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Members**（成员）。
1. 使用 **Usernames**（用户名）旁边的复选框选择受邀者。
1. 选择 **Resend invites**（重新发送邀请）。
1. 选择 **Resend**（重新发送）以确认。

### 删除邀请

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Members**（成员）。
1. 选择受邀者旁边的 **Actions**（操作）菜单，然后选择 **Remove invitee**（删除受邀者）。
1. 选择 **Remove**（删除）以确认。

## 管理团队成员

使用 Docker Hub 或 Docker Home 添加或删除团队成员。组织所有者可以将成员添加到组织内的一个或多个团队。

### 添加成员

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Teams**（团队）。
1. 选择团队名称。
1. 选择 **Add member**（添加成员）。按电子邮件地址或用户名搜索成员。

受邀者必须接受邀请才能将他们添加到团队。

### 更新成员角色

组织所有者可以管理组织内的[角色](/security/roles-and-permissions/)。如果组织是公司的一部分，公司所有者也可以管理该组织的角色。如果启用了 SSO，您可以使用 [SCIM 进行角色映射][scim-role-mapping]。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Members**（成员）。
1. 找到要编辑角色的成员的用户名。选择 **Actions**（操作）菜单，然后选择 **Edit role**（编辑角色）。

如果您是组织的唯一所有者并且想要编辑您的角色，请先分配一个新所有者，以便您可以更改自己的角色。

### 从团队中删除成员

如果您的组织使用 [SCIM 组映射](/security/provisioning/scim/group-mapping)来管理团队，请在您的身份提供商（IdP）中更新团队成员资格。您也可以按照以下步骤在 Docker Home 中从团队中删除成员。

从团队中删除成员会撤销他们对该团队允许资源的访问权限。要在启用 SCIM 时将某人完全从组织中删除，请参阅[从组织中删除成员](#remove-member-from-organization)。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Teams**（团队），然后选择团队。
1. 选择成员姓名旁边的 **X** 以将其从团队中删除。
1. 出现提示时，选择 **Remove**（删除）以确认。

## 从组织中删除成员

组织所有者可以从组织中删除成员。删除成员会撤销他们对组织资源和团队的访问权限。

如果您的组织使用启用了 [SCIM](/security/provisioning/scim/) 的 SSO，请改为从您的 IdP 中删除成员。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Members**（成员）。
1. 找到要删除的成员的用户名。选择 **Actions**（操作）菜单，然后选择 **Remove member**（删除成员）。
1. 选择 **Remove**（删除）以确认。

## 导出成员列表 CSV

组织所有者可以导出所有成员的 CSV 文件。Docker 异步生成文件，并在准备就绪时通过电子邮件发送给所有者。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Members**（成员）。
1. 选择 **Download**（下载）图标以开始导出。
1. 打开 Docker 的电子邮件并选择链接以下载 CSV 文件。

   <details class="details custom-block">
   <summary>CSV 字段</summary>

   - Name：成员姓名
   - Username：成员的 Docker ID
   - Email：成员的电子邮件地址
   - Type：条目是成员还是受邀者
   - Role：成员在组织中的角色
   - Teams：成员所属的团队
   - Date Joined：成员加入组织的时间

   </details>

## 后续步骤

邀请和管理成员后，探索这些相关主题：

- [管理订阅席位](/accounts/organization/manage/manage-seats)以为待处理邀请添加席位
- [管理许可证分配](/accounts/organization/manage/manage-licenses)以控制产品访问
- [创建和管理团队](/accounts/organization/manage/manage-a-team)以对成员分组并设置仓库权限
- [角色和权限][roles-permissions]了解角色定义
- [SCIM 配置][scim-provisioning]以自动化成员和角色管理

[roles-permissions]: /security/roles-and-permissions/
[license-invitations]: /accounts/organization/manage/manage-licenses#invitations
[manage-licenses]: /accounts/organization/manage/manage-licenses
[bulk-invites]: https://docs.docker.com/reference/api/hub/latest/operations/postV2InvitesBulk/
[docker-pricing]: https://www.docker.com/pricing?ref=Docs&refAction=DocsAdminMembers
[scim-role-mapping]: /security/provisioning/scim/
[scim-provisioning]: /security/provisioning/scim/
