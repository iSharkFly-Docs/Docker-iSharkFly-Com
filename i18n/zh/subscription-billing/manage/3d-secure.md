---
title: 使用 3D Secure 认证进行 Docker 计费
description: 了解 3D Secure 认证如何用于 Docker 订阅付款以及如何排查验证问题。
---

# 使用 3D Secure 认证进行 Docker 计费

Docker 支持 3D Secure (3DS)，这是某些信用卡支付所需的额外认证层。如果您的银行或发卡机构需要 3DS，您可能需要在完成支付之前验证您的身份。

## 工作原理

当在结账时触发 3DS 检查时，您的银行或发卡机构可能会要求您验证身份。这可能包括：

- 输入发送到您手机的一次性密码
- 通过您的移动银行应用批准收费
- 回答安全问题或使用生物识别

具体的验证步骤取决于您的金融机构的要求。

## 何时需要验证

在执行以下任何操作时，您可能会被要求验证身份：

- 开始[付费订阅](/subscription-billing/manage/plans)
- 将您的[计费周期](/subscription-billing/manage/details#billing-cycle)从月度更改为年度
- [升级您的订阅](/subscription-billing/manage/plans#upgrade-plans)
- 向现有订阅[添加席位](/accounts/organization/manage/manage-seats)

如果需要 3DS 且您的支付方式支持，验证提示将在结账时出现。

## 排查支付验证问题

如果您由于 3DS 而无法完成支付：

1. 重试您的交易。确保您在同一浏览器标签页中完成验证提示。
1. 使用不同的支付方式。
1. 联系您的银行以确认它是否正在阻止支付或 3DS 验证尝试。

> [!NOTE]
>
> 禁用广告拦截器或阻止弹出窗口的浏览器扩展可以帮助 3DS 提示正确显示。
