---
title: Docker 赞助的开源项目计划
description: 了解 Docker 赞助的开源项目计划及其工作原理
---

# Docker 赞助的开源项目计划

[Docker 赞助的开源镜像](https://hub.docker.com/search?badges=open_source) 是由 Docker 通过该计划赞助的开源项目发布和维护的。

作为该计划一部分的镜像在 Docker Hub 上拥有特殊徽章，使用户更容易识别 Docker 已验证为可信、安全且活跃的开源项目。

![Docker 赞助的开源徽章](/assets/docker-hub/images/sponsored-badge-iso.png)

Docker 赞助的开源项目（DSOS）计划为非商业开源开发者提供多项功能和优势。

该计划为符合条件的项目授予以下特权：

- 仓库徽标
- 已验证的 Docker 赞助的开源徽章
- 洞察和分析
- 访问 [Docker Scout](#docker-scout) 以进行软件供应链管理
- 为开发者移除速率限制
- 在 Docker Hub 上提高可发现性

这些优势有效期为一年，如果项目仍满足计划要求，发布者可以每年续订。计划成员和所有从项目命名空间拉取公共镜像的用户都可以访问无限拉取和无限出站流量。

### 仓库徽标

DSOS 组织可以在 Docker Hub 上为单个仓库上传自定义图像。这使您可以在每个仓库的基础上覆盖默认的组织级徽标。

只有拥有组织所有者或编辑者角色的用户才能更改仓库徽标。

#### 图像要求

- 徽标图像支持的文件类型为 JPEG 和 PNG。
- 允许的最小图像尺寸（以像素为单位）为 120×120。
- 允许的最大图像尺寸（以像素为单位）为 1000×1000。
- 允许的最大图像文件大小为 5MB。

#### 设置仓库徽标

1. 登录 [Docker Hub](https://hub.docker.com)。
2. 转到您想要更改徽标的仓库页面。
3. 选择上传徽标按钮，由相机图标（![相机图标](/assets/docker-hub/images/upload_logo_sm.png)）表示，该图标覆盖在当前仓库徽标上。
4. 在打开的对话框中，选择您想要上传的 PNG 图像，将其设置为仓库的徽标。

#### 移除徽标

选择**清除**按钮（![清除按钮](/assets/docker-hub/images/clear_logo_sm.png)）以移除徽标。

移除徽标会使仓库默认使用组织徽标（如果已设置），或者如果未设置则使用以下默认徽标。

![默认徽标，一个 3D 灰色立方体](/assets/docker-hub/images/default_logo_sm.png)

### 已验证的 Docker 赞助的开源徽章

Docker 验证开发者可以信任 Docker Hub 上带有此徽章的镜像为活跃的开源项目。

![带有 Docker 赞助的开源徽章的 Fluent 组织](/assets/docker-hub/images/sponsored-badge.png)

### 洞察和分析

[洞察和分析](https://docs.docker.com/docker-hub/publish/insights-analytics)服务提供社区如何使用 Docker 镜像的使用指标，让您深入了解用户行为。

使用指标显示按标签或按摘要的镜像拉取次数，以及按地理位置、云提供商、客户端等的细分。

您可以选择要查看分析数据的时间跨度。您还可以以摘要或原始格式导出数据。

### Docker Scout

DSOS 项目可以免费在最多 100 个仓库上启用 Docker Scout。Docker Scout 提供自动镜像分析、改进供应链管理的策略评估、与 CI 平台和源代码管理等第三方系统的集成等功能。

您可以在每个仓库的基础上启用 Docker Scout。有关如何使用此产品的信息，请参阅 [Docker Scout 文档](/scout/)。

### 谁有资格参加 Docker 赞助的开源项目计划？

要获得该计划的资格，发布者必须在公共仓库中共享项目命名空间，符合[开源倡议定义](https://opensource.org/docs/osd)，并且正在积极开发中且没有商业化路径。

通过前往 [Docker 赞助的开源项目计划](https://www.docker.com/community/open-source/application/)申请页面了解更多信息。
