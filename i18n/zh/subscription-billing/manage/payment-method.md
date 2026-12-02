---
title: 添加或更新支付方式
description: 在 Docker Home 中管理卡、美国银行账户和 Stripe Link，并在订阅组织年度计划时选择通过发票付款。
---

# 添加或更新支付方式

Docker 支持付费个人账户和组织的多种支付方式。本页面描述了支持的支付类型、如何从 [Docker Home](https://app.docker.com/) 管理支付，以及如何设置通过发票付款。

## 支持的支付类型

您可以随时添加或更新支付方式。所有费用均以美元 (USD) 计价。Docker 支持以下支付方式：

| 类别       | 支付类型                                                                 |
| ---------- | ------------------------------------------------------------------------ |
| 卡         | Visa、MasterCard、American Express、Discover、JCB、Diners、UnionPay     |
| 钱包       | Stripe Link                                                              |
| 银行账户   | 通过已验证的美国银行账户进行自动清算所 (ACH) 转账                       |

某些支付方式在您将其设置为默认方式之前需要额外的设置。例如：

- 在选择[银行账户](#verify-a-bank-account)作为支付方式之前先验证它。
- 使用现有的 Stripe Link 账户，或输入您的卡信息来设置 Stripe Link。

## 管理支付方式

付费个人账户和组织遵循相同的程序来添加、更新或删除支付方式。

### 添加支付方式

您可以在计费门户中添加多种支付方式。当您添加新的支付方式时，您需要将其设置为默认方式。

1. 登录到 [Docker Home](https://app.docker.com/)。
1. 为个人账户选择您的用户名，或为组织选择您的组织名称。
1. 选择 **Billing** 以转到计费门户，然后在 **Payment method** 卡片中选择 **Change**。
1. 从 **Change payment method** 模态框中，选择添加卡、美国银行账户或 Stripe Link 支付。
   - 要使用卡支付，请输入您的卡信息。
   - 要使用美国银行账户支付，请验证您的 **Email** 和 **Full name**。
     - 如果您的银行已列出，请选择您银行的名称。
     - 如果您的银行未列出，请选择 **Search for your bank**。
   - 要通过 Stripe Link 支付，请选择现有的支付方式，然后选择 **Use this card**。
1. 对于首次设置，请输入您的计费信息。
1. 通过选择 **Save as default** 完成添加支付方式。

### 更改默认支付方式

添加一个或多个支付方式后，您可以将其中一个设置为默认方式。

1. 从 **Billing** 转到 **Payment method** 卡片。
1. 选择 **Change** 以打开 **Change payment method** 模态框，然后在您当前的默认方式旁边选择 **Change**。
1. 选择您想要设置为默认的支付方式。
1. 验证您的信息，然后选择 **Save as default**。

### 删除支付方式

您只能删除次要支付方式。要删除次要支付方式：

1. 从 **Billing** 转到 **Payment method** 卡片。
1. 选择 **Change** 以打开 **Change payment method** 模态框。
1. 在您想要删除的支付方式旁边选择 **Actions** 菜单，然后选择 **Remove**。
1. 验证您的计费详情，然后选择 **Save as default**。

要删除您的默认支付方式，请先将不同的支付方式设置为默认，或[降级到免费订阅](/subscription-billing/plans/docker#cancel-a-docker-plan)。

## 通过发票付款

> [!TIP]
>
> 当您订阅组织的[年度 Docker Team 或 Docker Business 计划](https://www.docker.com/pricing?ref=Docs&refAction=DocsBillingPaymentMethod)时，可以使用通过发票付款。

通过发票付款意味着您使用卡或 ACH 银行转账支付第一个订阅期。在续订时，Docker 会通过电子邮件发送发票以手动支付，而不是自动从您的默认支付方式收费。

您在组织订阅结账期间选择此选项。当您升级或更改现有订阅时不可用。

1. 在 [Docker Home](https://app.docker.com/) 中开始年度组织订阅。
1. 在支付页面上，选择 **Pay by invoice for future renewals**。
1. 使用卡或美国银行账户完成第一个周期的结账。

如果 Docker 通过销售部门管理您的订阅，请联系您的 Docker 销售代表以更改续订的收款方式。

## 验证银行账户

您可以通过即时验证来验证支持的银行的银行账户。在添加您的银行作为支付方式时，您必须登录到您的美国银行账户：

1. 从 **Billing** 转到 **Payment method** 卡片并选择 **Change**。
1. 选择 **US bank account** 作为您的支付方式。
1. 验证您的 **Email** 和 **Full name**。
1. 搜索您的银行，然后选择它以启动登录流程。
1. 查看条款和条件。此协议允许 Docker 从您连接的银行账户中扣除付款。
1. 选择 **Agree and continue**。
1. 选择要链接和验证的账户，然后选择 **Connect account**。

当账户被验证后，会出现成功消息。

## 支付失败

如果您的支付失败，请选择 **Pay now** 通过 Stripe 重试支付。

您有 15 天的宽限期（包括到期日），当您的支付失败时。Docker 会使用以下时间表尝试三次收款：

- 到期日后 3 天
- 上次尝试后 5 天
- 上次尝试后 7 天

Docker 还会在每次支付失败尝试后发送电子邮件通知 `Action Required - Credit Card Payment Failed`，并附上未付发票。

如果发票在宽限期后仍未付款，订阅将降级为免费订阅，并禁用所有付费功能。
