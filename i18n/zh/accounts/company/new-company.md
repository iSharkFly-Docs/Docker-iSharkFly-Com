---
title: 设置公司
description: 在 Docker Home 中设置 Docker 公司。创建公司、添加所有者、邀请成员、添加组织和管理席位。
outline:
  - 2
  - 2
---

# 设置公司

> **订阅：** Business  
> **适用对象：** 管理员

在 Docker Home 中设置公司时，您需要创建公司，然后添加所有者、邀请成员并根据需要添加更多组织。您必须是要添加到公司的组织的所有者。

## 创建公司

创建公司时，您选择的组织会自动迁移到新公司。公司名称不能与现有的用户、组织或公司命名空间相同。

要创建新公司：

1. 登录到 [Docker Home](https://app.docker.com/) 并选择要添加到公司的组织。
1. 选择 **Organization settings**（组织设置）。
1. 选择 **Create a company**（创建公司）。
1. 为您的公司输入唯一名称，然后选择 **Continue**（继续）。
1. 查看迁移详细信息，然后选择 **Create company**（创建公司）。

有关如何向公司添加更多组织的更多信息，请参阅[添加更多组织](#add-more-organizations)。

## 公司所有者

公司可以有多个所有者来管理公司及其所有组织。一个公司最多可以有 10 个所有者。有关公司所有者角色及其如何影响席位的详细信息，请参阅[公司结构](/accounts/company/#company-structure)。

### 添加公司所有者

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的公司。
1. 选择 **Company owners**（公司所有者），然后选择 **Add owner**（添加所有者）。
1. 指定成员的 Docker ID，然后选择 **Add company owner**（添加公司所有者）。

当公司已有 10 个所有者时，**Add owner**（添加所有者）不可用。

### 删除公司所有者

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的公司。
1. 选择 **Company owners**（公司所有者）。
1. 找到要删除的公司所有者并选择 **Actions**（操作）菜单，然后选择 **Remove as company owner**（删除为公司所有者）。

## 公司邀请

您通过邀请成员加入公司内的组织来将成员添加到公司。公司所有者可以使用 Docker ID、电子邮件地址或包含电子邮件地址的 CSV 文件批量邀请成员加入公司中的任何组织。

成员和邀请属于单个组织，而不是公司本身。待处理的邀请会占用席位，直到受邀者接受为止。

### 邀请成员加入组织

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的公司。
1. 选择 **Users**（用户），然后选择 **Invite**（邀请）。
1. 通过以下方式之一添加受邀者：
   - **电子邮件或用户名。** 选择 **Emails or usernames**（电子邮件或用户名）。输入受邀者的 Docker ID 或电子邮件地址。为每个受邀者选择一个组织。
   - **CSV 上传。** 选择 **CSV upload**（CSV 上传）。上传包含电子邮件地址的 CSV 文件。为受邀者选择一个组织。

受邀者将收到一封包含接受说明的电子邮件。接受后，新成员将显示在 **Users**（用户）页面上。该表格显示每个成员所属的组织数量。

### 重新发送邀请

公司所有者可以从公司级别的 **Users**（用户）页面重新发送邀请。

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的公司。
1. 选择 **Users**（用户）。
1. 重新发送一个邀请，或重新发送多个邀请：
   - **一个受邀者。** 在表格中找到受邀者。选择 **Actions**（操作）菜单，然后选择 **Resend**（重新发送）。在重新发送之前，确认您选择了正确的受邀者。重新发送邀请模态框会显示您最初邀请受邀者的日期。选择 **Invite**（邀请）以确认。
   - **多个受邀者。** 选择受邀者旁边的复选框。选择 **Resend invites**（重新发送邀请），然后选择 **Resend**（重新发送）以确认。

### 取消邀请

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的公司。
1. 选择 **Users**（用户）。
1. 找到受邀者并选择 **Actions**（操作）菜单，然后选择 **Remove**（删除）。
1. 通过以下方式之一完成删除：
   - **一个组织。** 选择 **Remove**（删除）。
   - **多个组织。** 选择组织，然后选择 **Remove**（删除）。

删除受邀者会取消待处理的邀请。

## 添加更多组织

当公司所有者也是该组织的所有者时，他们可以添加 Docker Business 组织。您可以向公司添加的组织数量没有限制。

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的公司。
1. 选择 **Managed organizations**（管理的组织）。
1. 选择 **Add organization**（添加组织），然后从下拉列表中选择一个组织。

嵌套组织必须保持其 Docker Business 订阅才能继续由公司管理。如果组织从 Docker Business 降级，您将无法再通过公司管理它，其所有者必须单独管理它。

## 向组织添加席位

如果您有没有待处理订阅更改的自助订阅，则可以使用 Docker Home 添加席位。有关添加席位的更多信息，请参阅[管理席位](/accounts/organization/manage/manage-seats#add-seats-to-your-subscription)。

如果您有销售协助订阅，则必须联系 Docker 支持或销售人员以添加席位。

## 后续步骤

- [管理公司成员](/accounts/company/manage) 以更改角色、删除用户或导出成员 CSV
- [管理组织成员](/accounts/organization/manage/members) 进行组织级别的邀请和团队管理
- [公司概述](/accounts/company/) 了解公司结构和所有者席位
- [角色和权限](/security/roles-and-permissions/) 了解每个角色可以执行的操作
