---
title: Docker Verified Publisher 计划
description: 管理组织账户的 DVP Starter 和 DVP Growth，包括如何申请、添加消费域和处理计费。
---

# Docker Verified Publisher 计划

> [!TIP]
> DVP 计划需要在您订阅之前获得批准的申请。请参阅[申请 DVP Starter 或 Growth](#apply-for-dvp-starter-or-growth)。

[Docker Verified Publisher (DVP)](/docker-hub/repos/manage/trusted-content/dvp-program) 是面向在 Docker Hub 上分发内容的商业发布者的计划。DVP Starter 和 DVP Growth 是付费组织计划，可将发布者分析和报告添加到已验证的发布者状态。

- DVP Starter 包括已验证的发布者徽章、优先搜索排名、[Docker Scout](/scout/) 漏洞扫描以及每周和每月摘要报告。
- DVP Growth 包括 DVP Starter 中的所有内容，以及趋势、域级报告和基准报告，包含 25 个消费域。

有关计划比较，请参阅 [DVP 登陆页面](https://hub.docker.com/publisher-program)。

## 使用情况

组织可以持有 DVP 计划，DVP 权限按组织命名空间应用。如果您运营多个命名空间，每个命名空间都需要自己的 DVP 申请。如果您只有 Docker Personal 或 Docker Pro 账户，您可以在申请时创建组织。

消费域是拉取您的镜像的唯一公司域。在 DVP Growth 上，您可以从计费门户以 25 个为增量添加更多消费域。有关步骤，请参阅[添加消费域](#add-consuming-domains)。

有关已验证发布者可用报告的详细信息，请参阅[见解和分析](/docker-hub/repos/manage/trusted-content/insights-analytics)。

## 申请 DVP Starter 或 Growth

要添加 DVP Starter 或 DVP Growth，您必须申请 DVP 计划。在 Docker 批准您的申请后，完成结账以订阅。

1. 转到 [DVP 登陆页面](https://hub.docker.com/publisher-program)。该页面包含有关 DVP Starter 和 DVP Growth 的信息。
1. 选择 **Apply for DVP**。如果出现提示，请登录。
1. 选择现有的组织命名空间，或根据需要创建新的命名空间。
1. 填写您想要发布的内容并选择 DVP Starter 或 DVP Growth。
1. 使用 **Submit application** 提交您的申请以供审查。
1. 批准后，Docker 会向您发送电子邮件结账链接。打开链接，然后选择 DVP Starter 或 DVP Growth。
1. 验证您的计费详情，继续付款并完成结账。

> [!IMPORTANT]
> Docker 在批准您的申请后会通过电子邮件发送结账链接。当您完成付款时会收费。

## 添加消费域

在 DVP Growth 计划上，您可以从计费门户添加消费域：

1. 登录到 [Docker Home](https://app.docker.com/) 并转到 **Billing**。
1. 从 **Active plans** 中，在 **Docker Verified Publisher** 旁边选择 **Manage**。
1. 在 **Consuming Domains** 下选择 **Add consuming domains**。
1. 选择您想要添加到订阅的消费域数量。
1. 验证您的计费详情，继续付款并完成结账。

## 计费周期

DVP Starter 和 DVP Growth 按年计费。您可以从 DVP Starter 升级到 DVP Growth，无需新的申请。升级立即生效。降级在年度周期结束时生效。有关步骤，请参阅[升级或降级](#upgrade-or-downgrade)。

在 DVP Growth 上，消费域附加组件从购买日期到计费周期剩余时间按比例收费，并在您的年度订阅结束时到期。您可以随时减少附加组件数量。删除在当前计费周期结束时生效。

> [!IMPORTANT]
> 当您减少消费域附加组件或结束 DVP 计划时，不会发放周期中期的退款。

## 升级或降级

您可以从计费门户在 DVP Starter 和 DVP Growth 之间移动。

1. 登录到 [Docker Home](https://app.docker.com/) 并转到 **Billing**。
1. 从 **Active plans** 中，在 **Docker Verified Publisher** 旁边选择 **Manage**。
1. 选择您想要的更改：
   - 要升级，选择 **Upgrade to Growth**，然后验证您的计费详情，继续付款并完成结账。升级立即生效。
   - 要降级，选择 **Downgrade to Starter**。降级安排在年度周期结束时，在此之前您保留 DVP Growth。

如果安排了降级并且您改变主意，请选择 **Manage**，然后选择 **Cancel scheduled downgrade** 以在续订后保留 DVP Growth。

## 禁用自动续订

要结束 DVP 计划，请禁用自动续订。您的计划在计费周期结束之前保持活跃状态，然后到期。要禁用自动续订：

1. 登录到 [Docker Home](https://app.docker.com/) 并转到 **Billing**。
1. 从 **Active plans** 中，在 **Docker Verified Publisher** 旁边选择 **Manage**。
1. 选择 **Disable auto-renewal**。
1. 可选。要删除消费域，选择 **Remove consuming domains**，然后选择要删除的数量。

如果您禁用了自动续订且计划仍处于活跃状态，**Manage** 将包括 **Enable auto-renewal**。
