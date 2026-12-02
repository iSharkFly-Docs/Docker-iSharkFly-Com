---
title: 管理许可证
description: 查看组织的许可证库存，并通过团队、邀请或自动分配为 Docker Team 或 Business、AI 治理和 Offload 分配许可证给团队或成员。
---

# 管理许可证

许可证控制哪些组织成员可以使用支持的 Docker 产品。作为组织所有者，您可以管理组织的许可证可用性。

> [!TIP]
> 要了解有关产品许可证、Docker Team 和 Business 席位以及其他 Docker 附加组件的更多信息，请参阅 [Docker 计划](/subscription-billing/plans/)，或<a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_admin_licenses" class="link" rel="noopener">联系销售</a>以购买许可证。

## 许可证分配

您有几种将许可证分配给成员的选项。您可以通过以下方式分配：

- 通过团队，这样该团队的每个成员都会获得许可证，包括以后加入团队的人
- 通过 **Members**（成员）页面的操作菜单或通过邀请
- 通过启用自动分配，以便成员在使用支持的产品时获得许可证。

如果成员从其团队、个人分配或自动分配中获得许可证，他们就可以使用该产品。每个成员每个产品使用一个许可证。通过另一个团队或作为个人分配再次分配相同的产品不会消耗第二个许可证。

## 分配许可证

从 **Teams**（团队）视图、**Members**（成员）视图、通过邀请或使用自动分配来分配许可证。

### 团队

将许可证分配给团队可确保该团队的每个成员都获得许可证，包括以后加入团队的成员。

1. 登录到 [Docker Home](https://app.docker.com)，然后选择您的组织。
1. 从左侧导航栏选择 **Teams**（团队），然后选择团队名称。
1. 在 **Licenses**（许可证）卡上，选择 **edit**（编辑）图标以打开 **Add licenses**（添加许可证）。
1. 在 **Licenses**（许可证）下，选择一个或多个许可证。
    - 每个许可证显示有多少可用
    - 模态框报告有多少成员获得每个许可证
1. 选择 **Save**（保存）。

Docker 仅向尚未拥有许可证的团队成员授予许可证。

- 如果成员已经拥有该许可证，他们将保持访问权限，额外的分配不会消耗另一个许可证。

### 成员

1. 登录到 [Docker Home](https://app.docker.com)，然后选择您的组织。
1. 从左侧导航栏选择 **Members**（成员）。
1. 选择成员行末尾的 **action menu**（操作菜单）以分配或撤销活动许可证。
1. 可选。要为多个成员分配或撤销许可证，请使用多选选择要管理的成员，然后选择 **Bulk actions**（批量操作）菜单。

### 邀请

如果许可证可用，分配将在接受时发生：

- 如果他们接受时许可证可用，Docker 会将其分配给他们，可用许可证数量减少一个。
- 如果他们接受时没有剩余许可证，他们仍然会加入您的组织，但没有许可证。
- Docker 不会在邀请时保留或扣除许可证。

您可以在邀请待处理时在 **Licenses**（许可证）页面上监控可用性。

要通过邀请选择许可证：

1. 登录到 [Docker Home](https://app.docker.com)，然后选择您的组织。
1. 从左侧导航栏选择 **Members**（成员），然后选择 **Invite**（邀请）。
1. 选择 **Emails or usernames**（电子邮件或用户名）。
1. 输入要邀请的人员的电子邮件地址或 Docker ID，然后分配他们的[角色](/security/roles-and-permissions/)。
1. 在 **Licenses (optional)**（许可证（可选））下，选择您的组织可用的一个或多个许可证。
1. 选择 **Invite**（邀请）以发送邀请。

用户可以从邀请电子邮件中的链接或从其 **Notifications Center**（通知中心）接受。有关发送、重新发送和删除邀请的更多信息，包括 CSV 文件限制，请参阅[管理组织成员](/accounts/organization/manage/members)。

### 自动分配

自动许可证分配在成员使用支持的产品时为其提供产品许可证。使用 **Licenses**（许可证）页面上产品许可证卡上的 **Automatic license assignment**（自动许可证分配）切换。该切换仅在该产品支持自动分配时出现，因此您可能不会在每张卡上都看到它。

当切换打开时：

- Docker Team 或 Business：成员在使用 Docker Desktop 时获得许可证。
- AI 治理：成员在使用 [Docker Sandboxes](/ai/sandboxes/) 时获得许可证。
- 许可证按先到先得的原则配置。
- 许可证将分配直到用尽。
  - 一旦可用许可证用尽，自动许可证分配将停止，直到有更多许可证可用。
  - 成员仍然可以使用 Docker Sandboxes 或 Docker Desktop，但这些产品的组织策略不会影响他们的使用。

AI 治理许可证包括单点登录（SSO）和使用跨域身份管理系统（SCIM）或即时（JIT）配置，即使您的组织没有 Docker Business 订阅。通过 SSO 加入的成员在使用 Docker Sandboxes 时可以获得自动分配的许可证，与您邀请的成员相同。请参阅[身份验证](/security/authentication/)。

## 查看许可证

**Licenses**（许可证）页面显示您有多少许可证、分配了多少，以及这些分配是给团队还是给个人成员。使用它来检查剩余容量、查看拥有许可证的成员或团队、向订阅添加许可证，以及打开或关闭自动分配。

1. 登录到 [Docker Home](https://app.docker.com)，然后选择您的组织。
1. 从左侧导航栏选择 **Licenses**（许可证）。

您尚未购买的产品显示为带有 **Learn more**（了解更多）和 **Add licenses**（添加许可证）的卡。您拥有的产品显示：

- **Available**（可用）下的剩余许可证，以及您的总数中有多少已分配。要查看拥有许可证的成员，请选择 **View all**（查看全部）。
- **Team assignment**（团队分配）下的团队分配的许可证。要查看这些团队，请选择 **View teams with this license**（查看拥有此许可证的团队）。
- **Direct assignment**（直接分配）下的个人分配

## 删除许可证

从团队中删除许可证或[删除团队](/accounts/organization/manage/manage-a-team#delete-a-team)会从团队的每个成员中删除该许可证，除非他们从直接分配或通过另一个团队的成员身份中拥有它。许可证会返回到可用池中。当成员离开团队时也是如此。从一个成员撤销许可证会将该许可证返回到可用池中。

要删除许可证：

1. 登录到 [Docker Home](https://app.docker.com)，然后选择您的组织。
1. 要从团队中删除许可证：
    - 选择 **Teams**（团队），然后选择团队名称。
    - 在 **Licenses**（许可证）卡上，选择 **edit**（编辑）图标。
    - 删除您不再希望团队分配的许可证。
1. 要从一个成员撤销许可证：
    - 选择 **Members**（成员）。
    - 使用成员行末尾的 **action menu**（操作菜单）。
    - 选择 **Remove**（删除）。
1. 查看确认消息，然后选择 **Remove license**（删除许可证）。
