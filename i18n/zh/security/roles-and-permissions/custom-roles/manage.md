---
title: 在 Docker Home 中管理自定义角色
description: 在 Docker Home 中为组织用户和团队创建、编辑、分配、重新分配和删除自定义角色
---

# 在 Docker Home 中管理自定义角色

> **订阅：** Business  
> **适用于：** 管理员

创建自定义角色、管理它们的权限，并将它们分配给用户和团队。使用自定义角色仅授予用户或团队所需的权限。有关完整的权限列表，请参阅[自定义角色权限参考](/security/roles-and-permissions/custom-roles/permissions-reference)。

## 创建自定义角色

在分配自定义角色之前，请先创建一个：

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Roles**，然后选择 **Create role**。
1. 定义角色：
   - 提供一个 **Label**（标签）
   - 输入一个唯一的 **Name**（名称）标识符。该标识符是永久的。
   - 添加可选的 **Description**（描述）
1. 通过展开权限类别并选择权限复选框来设置角色的权限。有关可用权限的完整列表，请参阅[自定义角色权限参考](/security/roles-and-permissions/custom-roles/permissions-reference)。
1. 选择 **Review** 以查看配置和选定的权限。
1. 选择 **Create**。

创建自定义角色后，您可以[将其分配给用户或团队](#assign-custom-roles)。

## 编辑自定义角色

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Roles**。
1. 在列表中找到您的自定义角色，然后选择 **Actions** 菜单。
1. 选择 **Edit**。
1. 编辑以下任何设置：
   - **Label**（标签）
   - **Description**（描述）
   - **Permissions**（权限）
1. 选择 **Save**。

## 分配自定义角色

<Tabs :tabs="[{label:'Individual users',value:'Individual users'},{label:'Bulk users',value:'Bulk users'},{label:'Teams',value:'Teams'}]">

<TabItem value="Individual users">

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Members**。
1. 找到您要分配自定义角色的成员，然后选择 **Actions** 菜单。
1. 选择 **Change role**。
1. 从 **Select a role** 下拉列表中，选择您的自定义角色。
1. 选择 **Save**。

</TabItem>

<TabItem value="Bulk users">

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Members**。
1. 使用用户名列中的复选框选择您要分配自定义角色的用户。
1. 选择 **Change role**。
1. 从 **Select a role** 下拉列表中，选择您的自定义角色或核心角色。
1. 选择 **Save**。

</TabItem>

<TabItem value="Teams">

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Teams**。
1. 找到您要分配自定义角色的团队，然后选择 **Actions** 菜单。
1. 选择 **Assign role**。
1. 选择您的自定义角色，然后选择 **Assign**。

角色列将更新为新分配的角色。

</TabItem>

</Tabs>

## 查看角色分配

要查看哪些用户和团队被分配了角色：

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Roles**。
1. 在角色列表中，查看 **Users** 和 **Teams** 列以了解分配计数。
1. 选择一个角色以详细查看其权限和分配。

## 重新分配自定义角色

<Tabs :tabs="[{label:'Individual users',value:'Individual users'},{label:'Bulk users',value:'Bulk users'},{label:'Teams',value:'Teams'}]">

<TabItem value="Individual users">

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Members**。
1. 找到您要重新分配的成员，然后选择 **Actions** 菜单。
1. 选择 **Change role**。
1. 从 **Select a role** 下拉列表中，选择新角色。
1. 选择 **Save**。

</TabItem>

<TabItem value="Bulk users">

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Members**。
1. 使用用户名列中的复选框选择您要重新分配的用户。
1. 选择 **Change role**。
1. 从 **Select a role** 下拉列表中，选择新角色。
1. 选择 **Save**。

</TabItem>

<TabItem value="Teams">

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Teams**。
1. 找到团队，然后选择 **Actions** 菜单。
1. 选择 **Change role**。
1. 从下拉列表中选择一个角色，然后选择 **Save**。

</TabItem>

</Tabs>

## 删除自定义角色

> [!IMPORTANT]
>
> 在删除自定义角色之前，请将使用该角色的每个用户和团队重新分配到不同的角色。

1. 登录 [Docker Home](https://app.docker.com)。
1. 选择 **Roles**。
1. 在列表中找到您的自定义角色，然后选择 **Actions** 菜单。
1. 如果该角色已分配给用户或团队：
   - 在 **Members** 页面上，更改分配给此自定义角色的每个用户的角色
   - 在 **Teams** 页面上，重新分配拥有此自定义角色的每个团队
1. 当没有用户或团队被分配时，返回 **Roles**。
1. 找到您的自定义角色并选择 **Actions** 菜单。
1. 选择 **Delete**。
1. 在确认窗口中，选择 **Delete** 以确认。

## 下一步

- [自定义角色权限参考](/security/roles-and-permissions/custom-roles/permissions-reference)：查看您可以授予自定义角色的权限
- [核心角色和权限](/security/roles-and-permissions/core-roles)：比较内置的成员、编辑者和所有者权限
- [管理组织成员](/accounts/organization/manage/members)：在您的组织中邀请和管理用户
