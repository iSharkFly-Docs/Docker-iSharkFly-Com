---
title: 在市场中发布
description: Docker 扩展分发
---

# 在市场中发布

> [!IMPORTANT]
>
> Docker 扩展市场的新提交已暂停，因为 Docker 正在审查市场安全性。您仍然可以更新现有扩展，私有市场扩展不受影响。如果您有其他问题，请联系 extensions@docker.com。

## 将您的扩展提交到市场

Docker Desktop 在 [Docker Desktop](https://open.docker.com/extensions/marketplace) 和 [Docker Hub](https://hub.docker.com/search?q=&type=extension) 的扩展市场中显示已发布的扩展。
扩展市场是一个空间，开发人员可以在其中发现扩展以改善其开发人员体验，并提议将自己的扩展提供给所有 Desktop 用户。

每当您[准备好发布](/extensions/extensions-sdk/extensions/DISTRIBUTION)您的扩展到市场时，您可以[自行发布您的扩展](https://github.com/docker/extensions-submissions/issues/new?assignees=&labels=&template=1_automatic_review.yaml&title=%5BSubmission%5D%3A+)

> [!NOTE]
>
> 随着扩展市场继续为扩展用户和发布者添加新功能，您需要随时间维护您的扩展，以确保它在市场中保持可用。

> [!IMPORTANT]
>
> Docker 对扩展的手动审核流程目前已暂停。请通过[自动提交流程](https://github.com/docker/extensions-submissions/issues/new?assignees=&labels=&template=1_automatic_review.yaml&title=%5BSubmission%5D%3A+)提交您的扩展

### 提交之前

在提交扩展之前，它必须通过[验证](/extensions/extensions-sdk/extensions/validate)检查。

强烈建议您的扩展在提交之前遵循本节中概述的指南。如果您要求 Docker Extensions 团队进行审核但没有遵循这些指南，审核过程可能需要更长时间。

这些指南不能取代 Docker 的服务条款或保证批准：
- 查看[设计指南](/extensions/extensions-sdk/design/design-guidelines)
- 确保 [UI 样式](/extensions/extensions-sdk/design/)符合 Docker Desktop 指南
- 确保您的扩展支持浅色和深色模式
- 考虑扩展的新用户和现有用户的需求
- 与潜在用户一起测试您的扩展
- 测试您的扩展是否存在崩溃、错误和性能问题
- 在各种平台（Mac、Windows、Linux）上测试您的扩展
- 阅读[服务条款](https://www.docker.com/legal/extensions_marketplace_developer_agreement/)

#### 验证流程

提交的扩展将经过自动验证过程。如果所有验证检查都成功通过，扩展将在市场上发布，并在几小时内可供所有用户访问。
这是让开发人员获得他们需要的工具并在您努力发展/完善扩展时从他们那里获得反馈的最快方式。

> [!IMPORTANT]
>
> Docker Desktop 会将市场中可用的扩展列表缓存 12 小时。如果您在市场中看不到您的扩展，可以重启 Docker Desktop 以强制刷新缓存。
