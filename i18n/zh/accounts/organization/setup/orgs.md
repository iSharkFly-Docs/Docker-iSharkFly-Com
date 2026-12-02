---
title: 创建 Docker 组织
description: 创建 Docker 组织并选择其命名空间和计划。
---

# 创建 Docker 组织

> **订阅：** Team、Business  
> **适用对象：** 管理员

创建组织以将成员和团队分组在一个命名空间和一个订阅下。您的 Docker ID 保持为个人账户。要使用现有的 Docker ID 作为命名空间，请参阅[将 Docker 账户转换为组织](/accounts/organization/setup/convert-account)。

## 前提条件

在创建组织之前，您需要一个 [Docker ID](/accounts/)。

> [!TIP]
>
> 在选择计划之前，请查看 [Docker 订阅和功能](https://www.docker.com/pricing?ref=Docs&refAction=DocsAdminOrgs)。

## 创建组织

创建新组织时，您必须选择 Docker 计划、输入组织详细信息并验证账单详细信息。

1. 登录到 [Docker Home](https://app.docker.com/) 并在组织列表底部选择 **Create new organization**（创建新组织）。
1. 在 **Plan**（计划）上，选择订阅、计费周期和席位数量。选择 **Continue to profile**（继续到配置文件）。
1. 在 **Organization**（组织）上，输入新组织的详细信息。
   - 如果您已经属于一个或多个组织，此步骤将打开为 **Choose an organization**（选择组织），这将把订阅应用于现有组织。
   - 选择 **Create an organization**（创建组织）以创建新组织。选择器将被 **Organization namespace**（组织命名空间）和 **Organization name**（组织名称）字段替换。
   - 有关每个字段的含义，请参阅[名称与命名空间](/accounts/organization/setup/#names-versus-namespaces)。
1. 选择 **Continue to billing**（继续到账单）。
1. 在 **Billing**（账单）上，输入账单信息并选择 **Continue to payment**（继续到付款）。
1. 在 **Payment**（付款）上，输入付款详细信息并选择 **Purchase**（购买）。

您现在可以查看您的新组织。

## 查看组织

1. 登录到 [Docker Home](https://app.docker.com)。
1. 选择您的组织。

Docker Home 列出了您用于配置组织的选项。

## 合并组织

> [!WARNING]
>
> 在您的计费周期结束时合并组织。当您合并一个组织并降级另一个组织时，您会丢失降级组织上的席位。Docker 不为降级提供退款。

如果您有多个组织想要合并为一个：

1. 根据次要组织的席位数量，为要保留的主要组织[购买额外席位](/accounts/organization/manage/manage-seats)。
1. 将用户添加到主要组织并从次要组织中删除他们。
1. 移动您的数据，包括仓库。
1. 在用户和数据转移到主要组织后，将次要账户[降级](/subscription-billing/plans/docker#cancel-a-docker-plan)为免费订阅。Docker 不为计费周期中途的降级提供退款。

如果您的组织拥有带有采购订单的 Docker Business 订阅，请联系支持或您在 Docker 的客户经理。

## 后续步骤

- [组织入职](/accounts/organization/setup/onboard)
- [管理组织成员](/accounts/organization/manage/members)
