---
title: Docker 认证发布者计划
description: 了解 Docker 认证发布者计划是什么以及它如何工作
outline:
  - 2
  - 2
---

# Docker 认证发布者计划

[Docker 认证发布者计划](https://hub.docker.com/search?badges=verified_publisher)是一项付费订阅计划，提供由 Docker 验证的商业发布者提供的高质量镜像。

这些镜像帮助开发团队构建安全的软件供应链，在流程早期最小化对恶意内容的暴露，从而节省时间和金钱。

## 谁有资格成为认证发布者？

任何在 Docker Hub 上分发软件的独立软件供应商都可以加入认证发布者计划。要申请，请参阅[认证发布者计划申请](https://hub.docker.com/publisher-program/apply)。

> [!NOTE]
>
> DVP 权益按命名空间（组织）应用。如果您运营多个 Docker Hub 命名空间，每个命名空间都需要单独的 DVP 申请和验证过程。

## 计划优势

Docker 认证发布者计划（DVP）为 Docker Hub 发布者提供多项功能和优势。该计划根据参与层级授予以下特权：

- [企业级基础设施](#enterprise-grade-infrastructure)：99.9% 正常运行时间的高可用性托管
- [认证发布者徽章](#verified-publisher-badge)：识别高质量商业发布者的特殊徽章
- [仓库徽标](#repository-logo)：为单个仓库上传自定义徽标
- [洞察和分析](#insights-and-analytics)：详细的使用指标和社区参与度数据
- [漏洞分析](#vulnerability-analysis)：使用 Docker Scout 进行自动安全扫描
- [优先搜索排名](#priority-search-ranking)：在 Docker Hub 搜索结果中增强可发现性

### 企业级基础设施

Docker 认证发布者计划运行在 Docker Hub 的企业级基础设施上，为全球数百万开发者提供服务。您发布的内容受益于：

- 高可用性和正常运行时间：Docker 的系统设计为跨多个可用区进行故障转移，具有负载均衡的自动扩展功能，实现 99.9% 的正常运行时间。
- 全球交付和快速下载：Docker 利用全球 CDN 和缓存基础设施实现超过 99% 的缓存命中率，减少对源流量的依赖，并确保世界各地的开发者都能快速访问。
- 持久性：Docker 维护有文档记录的备份策略，并执行生产数据的完整每日备份。

您只需像往常一样将镜像推送到 Docker Hub，Docker 会处理其余工作，为全球数百万开发者提供您的镜像。

![Docker Hub 中的 DVP 流程](/assets/docker-hub/repos/manage/trusted-content/images/dvp-hub-flow.svg)

要了解更多信息，请参阅 [Docker 的可用性](https://www.docker.com/trust/availability/)。

### 认证发布者徽章

作为该计划一部分的镜像在 Docker Hub 上拥有特殊徽章，使用户更容易识别 Docker 已验证为高质量商业发布者的项目。

![Docker 赞助的开源徽章](/assets/docker-hub/images/verified-publisher-badge.png)

### 仓库徽标

DVP 组织可以在 Docker Hub 上为单个仓库上传自定义图像。这使您可以在每个仓库的基础上覆盖默认的组织级徽标。

要管理仓库徽标，请参阅[管理仓库徽标](#manage-repository-logo)。

### 漏洞分析

[Docker Scout](/scout/) 为发布到 Docker Hub 的 DVP 镜像提供自动漏洞分析。扫描镜像可确保发布的内容是安全的，并向开发者证明他们可以信任该镜像。

您可以在每个仓库的基础上启用分析。有关使用此功能的更多信息，请参阅[基本漏洞扫描](/docker-hub/repos/manage/vulnerability-scanning)。

### 优先搜索排名

认证发布者镜像在 Docker Hub 搜索结果中获得增强的可见性，使开发者更容易发现您的内容。这种改进的可发现性有助于推动您的镜像在开发者社区中的采用。

### 洞察和分析

洞察和分析服务提供社区如何使用 Docker 镜像的使用指标，让您深入了解用户行为。

有一个用于访问分析数据的 [Web 界面](/docker-hub/repos/manage/trusted-content/insights-analytics)和一个 [API](/reference/api/dvp/latest/)。

使用指标显示按标签或按摘要的镜像拉取次数、地理位置、云提供商、客户端等。

## 支持

该计划不会改变您组织的支持。支持遵循您组织的 Docker 订阅，或者如果您没有付费的 Docker 订阅，则遵循您的计划层级。有关详细信息，请参阅[支持响应时间](/support/#support-response-times)。

## 管理仓库徽标

加入 Docker 认证发布者计划后，您可以为组织中的每个仓库设置自定义徽标。适用以下要求：

- 徽标图像支持的文件类型为 JPEG 和 PNG。
- 允许的最小图像尺寸（以像素为单位）为 120×120。
- 允许的最大图像尺寸（以像素为单位）为 1000×1000。
- 允许的最大图像文件大小为 5MB。

只有拥有组织所有者或编辑者角色的用户才能更改仓库徽标。

### 设置仓库徽标

1. 登录 [Docker Hub](https://hub.docker.com)。
2. 转到您想要更改徽标的仓库页面。
3. 选择上传徽标按钮，由相机图标（![相机图标](/assets/docker-hub/images/upload_logo_sm.png)）表示，该图标覆盖在当前仓库徽标上。
4. 在打开的对话框中，选择您想要上传的 PNG 图像，将其设置为仓库的徽标。

### 移除徽标

选择**清除**按钮（![清除按钮](/assets/docker-hub/images/clear_logo_sm.png)）以移除徽标。

移除徽标会使仓库默认使用组织徽标（如果已设置），或者如果未设置则使用以下默认徽标。

![默认徽标，一个 3D 灰色立方体](/assets/docker-hub/images/default_logo_sm.png)
