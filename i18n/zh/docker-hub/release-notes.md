---
title: Docker Hub 发行说明
description: 了解 Docker Hub 的新功能、错误修复和重大更改
outline:
  - 2
  - 2
---

# Docker Hub 发行说明

在这里您可以了解每个 Docker Hub 版本的最新更改、新功能、错误修复和已知问题。

## 2026-08-20

### 新功能

- [Docker 认证发布者计划](/docker-hub/repos/manage/trusted-content/dvp-program)现在可通过自助服务获得。直接在 [DVP 申请页面](https://hub.docker.com/publisher-program/apply)上申请。

## 2026-06-29

### 新功能

- Docker Hub 与 Cloudsmith 集成，让它使用托管令牌处理 Docker Hub 和 Docker 加固镜像（DHI）上游的身份验证。这消除了在设置期间提供您自己的凭据的需要。有关详细信息，请参阅 Cloudsmith 的公告，[使用 Cloudsmith 管理的身份验证设置 Docker Hub 和 DHI 上游](https://cloudsmith.com/changelog/set-up-docker-hub-and-dhi-upstreams-with-cloudsmith-managed-authentication)。

## 2026-05-20

### 基础设施更新

- Docker Hub 已添加 Amazon CloudFront 作为镜像推送和拉取的 CDN，从而提高了可靠性。您可能会在网络日志中看到一个新域名 `production.cloudfront.docker.com`。此域名的 TLS 证书由 Amazon Trust Services 颁发。

  大多数用户不受影响。如果您的环境使用具有域允许列表的出口防火墙、TLS 检查代理或托管的 CA 信任存储，您可能需要采取行动。有关更新的域要求，请参阅 [Docker Desktop 允许列表](/desktop/enterprise/allow-list)。如果您看到 TLS 错误，请确保您的信任存储包含 [Amazon Trust Services 根 CA](https://www.amazontrust.com/repository/)。如果您是付费订阅者，如果您需要更新的 TLS 证书详细信息或问题仍然存在，可以[联系 Docker 支持](https://app.docker.com/support/contact/)。

## 2026-05-06

### 弃用通知

- [Docker Hub 自动构建](/docker-hub/repos/manage/builds/)正在被弃用。现有账户将在 2027 年 4 月 1 日之前可以访问。有关迁移到 GitHub Actions 或 Bitbucket Pipelines 的指南，请参阅[迁移选项](/docker-hub/repos/manage/builds/migrate)。

## 2026-02-13

### 新功能

- 管理员现在可以使用[禁用公共仓库](/docker-hub/settings#disable-creation-of-public-repos)设置防止在组织命名空间内创建公共仓库。

## 2025-02-18

### 新功能

- 您可以使用[镜像管理](/docker-hub/repos/manage/hub-images/manage)删除镜像和镜像索引。

## 2024-12-12

### 新功能

- Docker Hub 中的 AI 目录可直接通过 Docker Desktop 获得。

## 2024-03-23

### 新功能

- 您可以使用[类别](/docker-hub/repos/manage/information#repository-categories)标记 Docker Hub 仓库。

## 2023-12-11

- 高级镜像管理功能以及相应的 API 端点已被停用。请参阅 [docker/roadmap#534](https://github.com/docker/roadmap/issues/534)。

  以下 API 端点已被删除：

  ```text
  /namespaces/{namespace}/repositories/{repository}/images
  /namespaces/{namespace}/repositories/{repository}/images/{digest}/tags
  /namespaces/{namespace}/repositories/{repository}/images-summary
  /namespaces/{namespace}/delete-images
  ```

## 2023-08-28

- 启用了 SSO 的组织可以使用 [SCIM 角色映射](https://docs.docker.com/docker-hub/scim#set-up-role-mapping)将成员分配到角色、组织和团队。

## 2023-07-26

### 新功能

- 组织可以将[编辑者角色](/security/roles-and-permissions/)分配给成员，以授予额外的权限而无需完整的管理访问权限。

## 2023-05-09

### 新功能

- Docker Business 订阅者现在可以在 Docker Hub 中[创建公司](/accounts/company/new-company)来管理组织和设置。

## 2023-03-07

### 新功能

- 您现在可以使用 SSO 和 SCIM 配置的[组映射](/security/provisioning/scim/group-mapping)自动同步用户更新到您的 Docker 组织和团队。

## 2022-12-12

### 新功能

- 新的域审计功能允许您审计不属于您组织成员的用户的域。

## 2022-09-26

### 新功能

- 新的[自动构建功能](/docker-hub/repos/manage/builds/manage-builds#check-your-active-builds)允许您每 30 秒查看一次正在进行的日志，而不是在构建完成时查看。

## 2022-09-21

### 错误修复和增强

- 在 Docker Hub 中，您现在可以下载 [registry.json](/desktop/enterprise/enforce-sign-in/) 文件或复制命令来创建 registry.json 文件以强制为您的组织登录。

## 2022-09-19

### 错误修复和增强

- 您现在可以从您拥有的组织中[导出成员的 CSV 文件](/accounts/organization/manage/members#export-members-csv-file)。

## 2022-07-22

### 错误修复和增强

- 您现在可以使用包含成员电子邮件地址的 CSV 文件邀请成员加入您的组织。CSV 文件可以是您为此特定目的创建的文件，也可以是从另一个内部系统提取的文件。

## 2022-07-19

### 错误修复和增强

- SCIM 现在可用于使用 Entra ID（以前称为 Azure AD）身份提供商的 Docker Business 订阅的组织。

## 2022-06-23

### 新功能

- 使用 [SCIM](https://docs.docker.com/docker-hub/scim)，您可以在 Okta 身份提供商（IdP）中管理用户。此外，您可以在属于 Docker Business 订阅的组织上启用 SCIM。

## 2022-05-24

### 新功能

- [注册表访问管理](/desktop/enterprise/hardened-desktop/registry-access-management)现在可用于所有 Docker Business 订阅。启用后，您的用户可以访问 Docker Hub 中的特定注册表。

## 2022-05-03

### 新功能

- 组织所有者可以通过 Docker ID 或电子邮件地址[邀请新成员](/accounts/organization/manage/members#invite-members)加入组织。

## 2021-11-15

### 新功能

- 您现在可以使用信用卡购买或升级到 Docker Business 订阅。要了解更多信息，请参阅[升级您的订阅](/subscription-billing/plans/docker)。

## 2021-08-31

### 新功能

Docker 已[宣布](https://www.docker.com/blog/updating-product-subscriptions/)对产品订阅进行更新和扩展，以提高我们的开发人员和企业的生产力、协作和安全性。Docker 订阅层现在包括 Personal、Pro、Team 和 Business。

更新的 [Docker 订阅服务协议](https://www.docker.com/legal/docker-subscription-service-agreement)包括对 **Docker Desktop** 条款的更改。

- Docker Desktop 对于小型企业（少于 250 名员工且年收入少于 1000 万美元）、个人使用、教育和非商业开源项目**仍然免费**。
- 对于较大企业中的专业使用，它需要付费订阅（**Pro、Team 或 Business**），每月低至 5 美元。
- 这些条款的生效日期为 2021 年 8 月 31 日。对于需要付费订阅才能使用 Docker Desktop 的用户，有一个宽限期至 2022 年 1 月 31 日。
- Docker Pro 和 Docker Team 订阅现在**包括** Docker Desktop 的商业使用。
- 现有的 Docker Free 订阅已重命名为 **Docker Personal**。
- Docker Engine 或任何其他上游**开源** Docker 或 Moby 项目**没有更改**。

  要了解这些更改如何影响您，请阅读[常见问题解答](https://www.docker.com/pricing/faq)。有关更多信息，请参阅 [Docker 订阅概述](/subscription-billing/)。

## 2021-05-05

### 增强

在管理仓库内容时，您现在可以根据标签的时效性过滤结果，并更轻松地识别未标记的镜像。

有关 Docker Hub API 文档，请参阅 [Docker Hub API 参考](/reference/api/hub/latest/)。

## 2021-04-13

### 增强

**账单详细信息**页面现在显示您拥有的任何组织以及您的个人账户。这使您可以清楚地识别所选命名空间的账单详细信息，并使您能够在个人账户和组织账户之间切换以查看或更新详细信息。

## 2021-04-09

### 增强

您现在可以指定任何电子邮件地址来接收组织的账单相关电子邮件。电子邮件地址不必与组织所有者账户关联。您必须是组织的所有者才能更新任何账单详细信息。

要更改接收账单相关电子邮件的电子邮件地址，请登录 Docker Hub 并导航到组织的**账单**选项卡。选择 **Payment Methods** > **Billing Information**。在**电子邮件**字段中输入您想要使用的新电子邮件地址。单击**更新**以使更改生效。

有关如何更新账单信息的详细信息，请参阅[更新账单信息](/subscription-billing/)。

## 2021-03-22

### 新功能

**高级镜像管理仪表板**

Docker 推出了高级镜像管理仪表板，使您能够查看和管理仓库中的 Docker 镜像。

## 2021-01-25

### 新功能

Docker 推出了审计日志，这是一项新功能，允许团队所有者查看在组织和仓库级别发生的活动列表。此功能从发布日期（即 **2021 年 1 月 25 日**）开始跟踪活动。

有关此功能的更多信息以及如何使用它的说明，请参阅[活动日志](/accounts/organization/activity-logs)。

## 2020-11-10

### 新功能

**仓库**视图现在显示哪些镜像已经过时，因为它们最近没有被拉取或推送。有关更多信息，请参阅[仓库标签](https://docs.docker.com/docker-hub/repos/manage/access/#view-repository-tags)。

## 2020-10-07

### 新功能

Docker 推出了 Hub 漏洞扫描，使您能够使用 Snyk 自动扫描 Docker 镜像的漏洞。有关更多信息，请参阅 [Hub 漏洞扫描](/docker-hub/repos/manage/vulnerability-scanning)。

## 2020-05-14

### 新功能

- Docker 宣布了一种新的按座位定价模式，以加速云原生开发的开发人员工作流程。之前基于私有仓库/并发自动构建的计划已被包含无限私有仓库的新 **Pro** 和 **Team** 计划所取代。有关更多信息，请参阅 [Docker 订阅](/subscription-billing/)。

- Docker 已对 Docker Hub 上的下载和拉取请求启用下载速率限制。这限制了用户在指定时间范围内可以下载的对象数量。有关更多信息，请参阅[使用和限制](/docker-hub/usage/)。

## 2019-11-04

### 增强

- [仓库页面](/docker-hub/repos/)及所有相关设置和选项卡已更新并从 `cloud.docker.com` 移至 `hub.docker.com`。您可以在其新 URL 访问该页面：[https://hub.docker.com/repositories](https://hub.docker.com/repositories)。

### 已知问题

- 某些官方镜像的扫描结果未出现。

## 2019-10-21

### 新功能

- **测试版：** Docker Hub 现在支持双因素身份验证（2FA）。在您的账户设置中的**[安全](https://hub.docker.com/settings/security)**部分启用它。

  > 如果您同时丢失了 2FA 身份验证设备和恢复代码，您可能无法恢复您的账户。

### 增强

- 作为安全措施，当启用双因素身份验证时，Docker CLI 需要个人访问令牌而不是密码来登录。

### 已知问题

- 某些官方镜像的扫描结果未出现。

## 2019-10-02

### 增强

- 您现在可以直接从[组织页面](https://hub.docker.com/orgs)管理团队和成员。每个组织页面现在分为以下选项卡：
  - **新：** Members（成员）- 直接从此页面管理您的成员（删除、添加或打开他们的团队）
  - **新：** Teams（团队）- 按团队或用户名搜索，并打开任何团队页面来管理团队
  - **新：** Invitees（受邀者）（条件选项卡，仅当存在邀请时）- 从此选项卡重新发送或删除邀请
  - Repositories（仓库）
  - Settings（设置）
  - Billing（账单）

### 错误修复

- 修复了 Kinematic 无法连接和登录 Docker Hub 的问题。

### 已知问题

- 某些官方镜像的扫描结果未出现。

## 2019-09-19

### 新功能

- 您现在可以在 Docker Hub 中[创建个人访问令牌](/security/access-tokens/personal-access-tokens)，并使用它们从 Docker CLI 进行身份验证。在您的账户设置中的新**[安全](https://hub.docker.com/settings/security)**部分中找到它们。

### 已知问题

- 某些官方镜像的扫描结果未出现。

## 2019-09-16

### 增强

- 个人账户的[账单页面](/subscription-billing/plans/docker)已更新。您可以在其新 URL 访问该页面：[https://hub.docker.com/billing/plan](https://hub.docker.com/billing/plan)。

### 已知问题

- 某些官方镜像的扫描结果未出现。

## 2019-09-05

### 增强

- 镜像页面上的 `Tags` 选项卡现在为每个标签提供额外的信息：
  - 与标签关联的摘要列表
  - 构建它的架构
  - 操作系统
  - 最近更新特定标签的镜像的用户
- Docker 官方镜像的安全扫描摘要已更新。

### 已知问题

- 某些官方镜像的扫描结果未出现。
