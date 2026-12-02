---
title: Docker 计划
description: 了解升级个人和组织账户的 Docker 计划，包括使用权限、计费周期和降级选项。
---

# Docker 计划

Docker 计划将您的账户从免费的 Docker Personal 计划升级到具有更高使用限制、商业许可和扩展功能的付费计划。

- Docker Personal 对个人开发者免费。Docker Pro 添加无限私有仓库、Docker Build Cloud 和商业 Docker Desktop 使用。
- Docker Team 和 Docker Business 是组织的计划。Team 添加审计日志和基于角色的访问控制。Business 添加单点登录 (SSO)、SCIM、Hardened Docker Desktop 和 Image Access Management。

要升级到 Docker Pro，请访问 <a href="https://www.docker.com/pricing/" id="dkr_docs_pricing_docker_pro" class="link" rel="noopener">Docker 定价页面</a>并选择 **Buy now**。要升级到 Docker Team 或 Docker Business，请参阅[管理计划](/subscription-billing/manage/plans)。

## 使用情况

Docker Personal 和 Docker Pro 适用于个人账户。Docker Team 和 Docker Business 适用于组织账户。有关完整的功能和定价比较，请参阅 <a href="https://www.docker.com/pricing/" id="dkr_docs_index_pricing_docker_plans" class="link" rel="noopener">Docker 定价页面</a>。

> [!TIP]
> 如果您要从 Personal 计划升级到 Team 计划并希望保留您的用户名，请[将您的用户账户转换为组织](/accounts/organization/setup/convert-account)。

## 计费周期

Docker 计划按每月每用户的固定费率计费，可选择月度或年度计费。升级您的计划会立即扩展对所有功能和权限的访问。

### 切换到年度计费

当您自己管理订阅且计划按月计费时，操作菜单包括 **Switch to annual billing**。审查显示年度总额和当前月度周期未使用部分的 **Prorated credit**。今天应付的金额标记为 **Prorated for this year**。

1. 登录到 [Docker Home](https://app.docker.com/) 并转到 **Billing**。
1. 从 **Active subscriptions** 中，在您的 Docker 计划旁边选择操作菜单。
1. 选择 **Switch to annual billing**。
1. 查看年度总额和按比例积分，然后完成结账。

### 组织席位

对于 Docker Team 和 Docker Business，每个席位将您的付费计划扩展到另一个成员。您只能删除未使用的席位。要删除更多，请先从您的组织中[删除成员](/accounts/organization/manage/members#remove-member-from-organization)。

要添加或删除席位：

1. 登录到 [Docker Home](https://app.docker.com/)，然后选择您的组织账户。
1. 转到 **Billing** 以查看 Overview 页面，然后转到 **Active subscriptions**。
1. 从 Docker Team 或 Docker Business 卡片中，选择操作菜单，然后选择 **Add seats** 或 **Remove seats**。
1. 选择席位数量并查看您的新总额。
1. 对于添加的席位，验证您的计费详情，继续付款并完成结账。

要了解如何从 Docker Home 管理席位，请参阅[管理席位](/accounts/organization/manage/manage-seats)。

### Docker Offload 许可证

[Docker Offload](/offload/) 许可证可用于 Docker Team 和 Docker Business 计划。分配到您的账户后，组织所有者可以在 Docker Home 中[管理许可证](/accounts/organization/manage/manage-licenses)。

要添加 Docker Offload 许可证，您必须<a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_plans_docker_offload" class="link" rel="noopener">联系销售部门</a>。

### Docker Build Cloud 分钟数

每个计划每月包括 [Docker Build Cloud](/build-cloud/) 构建分钟数的基础配额。基础分钟数按年度或月度节奏重置，不会累积。额外购买的分钟数在计费周期结束时到期。

要购买额外的分钟数：

1. 从 [Docker Home](https://app.docker.com/) 选择您的组织。
1. 选择 **Build Cloud**，然后选择 **Build minutes**。
1. 从 **Minute breakdown** 表中，选择 **Add minutes**。
1. 选择您的额外分钟数量。
1. 验证您的计费详情，继续付款并完成结账。

您的额外分钟数立即出现在 Build minutes 页面上。

### Testcontainers Cloud 分钟数

每个计划每月包括 Testcontainers Cloud 运行时分钟数的基础配额。基础分钟数每月重置，不会累积。

您可以通过两种方式添加 Testcontainers Cloud 运行时分钟数：

- <a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_plans_docker_testcontainers" class="link" rel="noopener">联系销售部门</a>以 3 美元每 100 分钟的价格预购运行时分钟数。预购的分钟数在计费周期结束时到期。
- 以 4 美元每 100 分钟的价格使用按需运行时分钟数，在每个月度周期结束时计费。

## 取消 Docker 计划

> [!NOTE]
> 如果您有销售协助的 Docker Business 计划，请联系您的客户经理以取消。

您可以在续订日期之前的任何时间取消，但不能暂停或延迟计划。您的计划未使用部分不可退款，但您在当前计费周期结束之前保留对付费功能的访问。如果发票在到期日之前未付款，从到期日开始有 15 天的宽限期。

> [!NOTE]
>
> 计费周期以 UTC 计算。如果您的时区落后于 UTC，例如美国太平洋时间的 UTC−7 或 UTC−8，在您当地一天的晚些时候取消或进行更改可能会落入下一个计费日。

取消付费计划可能会影响协作者和组织成员：

- Docker Pro 私有仓库协作者被删除，额外的私有仓库被锁定。
- 通过 SCIM 配置的没有密码的 Docker Team 或 Docker Business 成员被锁定。如果您的组织使用单点登录，请删除 SSO 连接和已验证的域。
- 对于付费个人和组织计划，您必须转换私有仓库以适应新的计划限制。

取消付费计划会将您的账户恢复为 Docker Personal 或基本组织账户。要取消您的计划：

1. 登录到 [Docker Home](https://app.docker.com/) 并转到 **Billing**。
1. 从 **Active subscriptions** 中，在您的 Docker 计划旁边选择操作菜单。
1. 选择 **Cancel plan** 并完成反馈调查。

如果您取消且计划仍在其当前计费周期内，操作菜单包括 **Reactivate**。

## 后续步骤

- 要添加或升级计划，请参阅[管理计划](/subscription-billing/manage/plans)
- 要管理组织的席位，请参阅[管理席位](/accounts/organization/manage/manage-seats)
- 要跨计划跟踪使用情况，请参阅[使用情况](/subscription-billing/manage/#usage)
