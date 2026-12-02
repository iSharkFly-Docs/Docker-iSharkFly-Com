---
title: 管理计费
description: "在 Docker Home 中查看计费：计划、支付方式、发票、使用情况、成本、积分和计费详情，以及您在每个页面上可以执行的操作。"
---

# 管理计费

您可以从 Docker Home 中的 **Billing** 管理 Docker 计划、支付方式、发票、使用情况、成本、积分和计费详情。计费适用于您选择的账户，可以是您的个人账户或组织。

对于组织，您必须是组织所有者，或拥有具有 **View billing** 或 **Manage billing** 权限的[自定义角色](/security/roles-and-permissions/custom-roles/permissions-reference#billing)。如果没有这些权限，Docker Home 会显示 **No access to billing**。

## 概览

**Overview** 是计费主页。它显示默认支付方式、每个活跃计划的卡片，以及您的订阅总额和下次收费日期。该页面还显示：

* 当您有月度计划时显示 **Monthly subscriptions**
* 当您有年度计划时显示 **Annual subscriptions**
* [支付失败](/subscription-billing/manage/payment-method#failed-payments)或[等待验证的银行账户](/subscription-billing/manage/payment-method#verify-a-bank-account)的警报

> [!TIP]
>
> 如果 Docker 销售部门管理您的订阅，侧边栏仅显示 **Overview**。请联系您的 Docker 销售代表以续订、进行更改或请求发票。

## 发票

**Invoices** 列出每张发票及其日期、编号、描述、状态和金额。当您的 Docker 账户有已验证的电子邮件地址时，您可以打开发票或下载 PDF。

## 使用情况

**Usage** 图表显示跨计费周期的基于使用量的收费。您可以按周期、产品和计量器进行筛选，并导出 CSV。

报告使用情况的计划会出现在此处，包括 Docker Build Cloud 分钟数、Testcontainers Cloud 分钟数和 Docker Agentic Platform 计算。如果没有基于使用量的计划，该页面会显示 **No usage-based products**。请参阅[计划](/subscription-billing/plans/#choose-a-plan)了解哪些计划是按量计费的。

## 成本

**Costs** 显示一个计费周期的收费，按每项收费所对应的产品分组。该页面将该列标记为 **Resource**。您可以切换计费周期并导出 CSV。Costs 还显示：

* 周期状态
* 不含税金额
* 当前周期的 **Cost to date**
* 已结束周期的小计
* 账户拥有的积分（如果有）

发票总额可能有所不同，因为发票会加上税费和任何积分。

## 积分

**Credits** 显示您产品的积分余额。打开余额可查看每笔赠款及其剩余金额。Docker 在计费周期结束时将这些余额应用到您的成本中。

## 设置

**Settings** 显示默认支付方式、账单地址、税号和计费电子邮件。您可以在此页面上更新支付方式、地址或计费电子邮件。

## 后续步骤

- [管理计划](/subscription-billing/manage/plans)：添加新计划、升级活跃计划或取消自动续订。
- [添加或更新支付方式](/subscription-billing/manage/payment-method)：为您的个人账户或组织添加或更新支付方式。
- [更新计费信息](/subscription-billing/manage/details)：更新您的个人账户或组织的计费信息。
- [发票](/subscription-billing/manage/history)：查看计费历史记录并下载过往发票。
- [3D Secure 认证](/subscription-billing/manage/3d-secure)：了解 3DS 的工作原理以及如何排查验证问题。
- [税费](/subscription-billing/manage/tax-certificate)：提交美国税收豁免证书或添加 VAT 号码。
