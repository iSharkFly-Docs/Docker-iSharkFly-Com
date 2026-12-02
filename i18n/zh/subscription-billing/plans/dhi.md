---
title: DHI 计划
description: 管理组织账户的 Docker Hardened Images Select 和 Enterprise 仓库，包括购买、添加仓库和停用
---

# DHI 计划

[Docker Hardened Images (DHI)](/dhi/) 是由 Docker 维护的安全、最小化、生产就绪的容器镜像。

- DHI Community 免费，每个开发人员都可以使用。
- DHI Select 是面向需要合规就绪镜像和 SLA 支持的补丁的组织的付费计划。您可以在计费门户中自助服务。
- DHI Enterprise 适用于具有高级安全性和自定义要求的组织。要订阅，请<a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_plans_dhi_enterprise" class="link" rel="noopener">联系销售部门</a>。

有关完整的计划比较，请参阅 [Docker 定价页面](https://www.docker.com/pricing/)。

## 使用情况

DHI Community 允许您免费从公共注册表访问强化基础镜像，无需额外设置。任何组织都可以直接从 `dhi.io` 拉取强化基础镜像。

当您从 DHI Community 升级到 DHI Select 时，您购买一定数量的仓库，这些仓库会镜像到您组织的命名空间中。权限的范围限定于您在结账时分配给它们的组织账户。然后，所有组织成员都可以从这些镜像仓库中拉取。

DHI Enterprise 在 DHI Select 的基础上扩展了无限自定义、可选的完整目录访问、Hardened System Packages 仓库和 Extended Lifecycle Support 附加组件。

有关设置和管理仓库的详细信息，请参阅[开始使用 DHI Select 和 Enterprise](/dhi/how-to/select-enterprise)。

> [!TIP]
>
> EU 数据驻留处于早期访问阶段。Docker 可以在 EU 区域配置您组织的 DHI 订阅。要请求它，请联系您的 Docker 客户代表或 <a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_plans_dhi_eu_region" class="link" rel="noopener">Docker 销售部门</a>。有关详细信息，请参阅 [Docker Hardened Images 的 EU 数据驻留](/dhi/explore/eu-region)。

## 计费周期

DHI Select 是从您的计划开始日期起按仓库计费的年度计划。周期中期添加的仓库按计费周期剩余时间按比例收费。有关步骤，请参阅[添加仓库](#add-repositories)。

## 添加仓库

您添加的仓库立即生效，并按计费周期剩余时间按比例收费。

1. 登录到 [Docker Home](https://app.docker.com/) 并转到 **Billing**。
1. 从 **Active plans** 中，在 **Hardened Images** 旁边选择 **Manage**。
1. 选择 **Add repositories**。
1. 选择仓库数量，验证您的计费详情，继续付款并完成结账。

## 禁用自动续订

如果您想将计划恢复为 DHI Community，则必须禁用自动续订。禁用自动续订将推迟到当前计费周期结束，您的仓库访问在此之前保持活跃状态。要禁用自动续订：

1. 登录到 [Docker Home](https://app.docker.com/) 并转到 **Billing**。
1. 从 **Active plans** 中，在 **Hardened Images** 旁边选择 **Manage**。
1. 选择 **Disable auto-renewal**。

如果您禁用了自动续订且计划仍处于活跃状态，**Manage** 将包括 **Enable auto-renewal**。

## 删除仓库

您还可以从计划中删除仓库。仓库删除将推迟到当前计费周期结束。您可以随时删除仓库，但不能中途停止计划以获得部分退款。仓库访问在周期结束之前保持活跃状态。

要删除仓库：

1. 登录到 [Docker Home](https://app.docker.com/) 并转到 **Billing**。
1. 从 **Active plans** 中，在 **Hardened Images** 旁边选择 **Manage**。
    - 选择 **Remove repositories** 以调整您的仓库数量。
    - 要在续订后保持当前的仓库数量，请选择 **Cancel scheduled change**。
    - 取消和仓库删除在当前年度计费周期结束时生效。

如果您订阅了 DHI Enterprise，请联系您的销售代表以更改您的 DHI 计划。
