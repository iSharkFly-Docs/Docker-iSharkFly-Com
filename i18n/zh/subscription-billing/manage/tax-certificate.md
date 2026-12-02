---
title: 销售税豁免和 VAT
description: 了解 Docker 如何收取销售税和 VAT，如何提交美国税收豁免证书，以及如何在结账时添加 VAT 号码。
---

# 销售税豁免和 VAT

根据您的位置，Docker 可能会对您的订阅收取销售税或 VAT。在这两种情况下，税收减免是相同的想法，但过程不同：

- 美国客户通过 Docker Support 提交税收豁免证书来请求豁免。计费门户没有为美国客户提供自助服务税号字段。
- VAT 国家/地区的客户在购买 Docker 计划时自己输入税号或 VAT 号码。

> [!NOTE]
>
> 对于位于瑞士的客户，Docker 从 2026 年 12 月 1 日开始收取 VAT。

## 美国税收豁免

美国客户提交支持案例，附上有效的税收豁免证书以获得免税状态。Docker 审查证书并将豁免应用于您的计费配置文件。您可以申请免税状态：

- 在购买之前，提交您的证书并等待 Docker 批准。批准后，您可以无需缴纳销售税即可购买。
- 如果您被收取销售税，请打开支持案例与 Docker Support 协调豁免状态。

### 前提条件

在提交您的证书之前，请确认以下内容：

- 客户名称与证书上的名称匹配。
- 证书将 Docker, Inc. 列为卖方或供应商，并填写了所有相关字段。
- 证书已签名、注明日期且未过期。
- 您已包含证书适用的所有账户的 Docker ID 或命名空间。

> [!TIP]
>
> 在适用的情况下，您可以对多个命名空间使用同一证书。

### 联系信息

在您的证书上使用以下联系信息：

```text
Docker, Inc.
3790 El Camino Real #1052
Palo Alto, CA 94306
(415) 941-0376
```

### 提交税收豁免证书

1. [提交 Docker Support 案例](https://app.docker.com/support/contact?topic=Billing&subtopic=Tax%20information)以开始税收证书注册流程。
1. 输入 **Tax certificate** 作为支持案例的 **Subject**。
1. 在 **Details** 字段中，输入 **Submitting a tax certificate**。
1. 按照出现的提交税收证书的说明进行操作。
1. 填写支持表单上的所有必填字段。
1. 在文件上传部分，通过拖放文件或选择 **Browse files** 来添加税收证书。
1. 选择 **Submit**。

如果需要其他信息，Docker Support 会与您联系。在将税收豁免状态应用于您的账户后，Docker 会发送电子邮件确认。

## 添加 VAT 号码或税号

当您在结账期间选择适用 VAT 的国家/地区时，会出现税号字段。VAT 国家/地区的客户在结账期间输入其税号或 VAT 号码，无需打开支持案例。

您的 VAT 号码必须包含您的国家/地区前缀。例如，对于德国 VAT 号码，输入 `DE123456789`。

> [!NOTE]
>
> 税号字段仅在您选择 **I'm purchasing as a business** 时才会在结账期间出现。当您在计费设置中编辑现有支付方式或计费详情时，它不会出现。

在[设置新计划](/subscription-billing/manage/plans#set-up-a-new-plan)时添加 VAT 号码或税号。
