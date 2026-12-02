---
title: 账户和管理发布说明
description: 了解 Docker 账户和管理功能的新功能、错误修复和重大更改，
  包括 Docker Home、计费、安全和订阅。
---

# 账户和管理发布说明

本页列出了 Docker 账户和管理功能的新功能、增强功能、已知问题和错误修复，包括 Docker Home、计费、安全和订阅。

## 2026-11-03

### 新功能

- [Docker Offload](/offload/) 现在包含在个人账户的
  [Docker Agentic Platform](/subscription-billing/plans/docker-agentic-platform)
  订阅中。您需要为云沙箱运行的时间付费。组织仍可以订阅
  [Docker Offload v1](/offload/v1/)。

## 2026-11-02

### 错误修复和增强功能

- [将用户账户转换为组织](/accounts/organization/setup/convert-account)
  会通过电子邮件通知新所有者。

## 2026-10-29

### 错误修复和增强功能

- [支持请求表单](https://app.docker.com/support/contact)上的严重程度选择使用更长的
  标签来描述每个级别的影响。
- 支持请求表单**法律**主题包括 **DMCA 下架请求**。

## 2026-10-28

### 错误修复和增强功能

- 您可以
  [为团队分配许可证](/accounts/organization/manage/manage-licenses#teams)，
  只要您有足够的许可证供尚未持有许可证的所有团队成员使用。Docker 仅为
  尚未拥有许可证的成员分配许可证。
- 如果您在没有存档街道地址的情况下添加席位，Docker 会打开
  地址表单并要求您添加，而不是返回一般错误。
- [计费详细信息](/subscription-billing/manage/details)
  显示没有城市的地址。

## 2026-10-26

### 错误修复和增强功能

- 支持案例显示**待处理支持**和**待处理客户**，而不是
  **打开**和**需要操作**。

## 2026-10-22

### 错误修复和增强功能

- 访问令牌撤销电子邮件包括撤销日期。
  组织访问令牌电子邮件还包括组织名称。

## 2026-10-16

### 错误修复和增强功能

- 拥有包含**管理仓库**和
  **管理组织访问令牌**权限的自定义角色的用户可以
  [创建组织访问令牌](/security/access-tokens/organization-access-tokens#create-an-organization-access-token)，
  范围为组织中的所有仓库。仅具有**查看
  仓库**权限的角色则不能。

## 2026-10-15

### 新功能

- 自定义角色现在包括
  [管理许可证](/security/roles-and-permissions/custom-roles/permissions-reference#licensing)
  权限，因此所有者可以委派分配和撤销成员
  许可证以及管理自动分配。该权限不
  包括通过购买更多、删除一些或以其他方式调整池来更改组织的许可证数量。
- 您现在可以创建
  [个人访问令牌](/security/access-tokens/personal-access-tokens#create)，
  单独使用 **允许云沙箱访问** (`sandbox:use`)，或
  与一个仓库权限一起使用。当令牌不应访问仓库时，选择**无仓库访问**。

## 2026-09-30

### 错误修复和增强功能

- 已经拥有云沙箱的账户跳过
  [Docker Agentic Platform](/subscription-billing/plans/docker-agentic-platform)
  结账。

## 2026-09-29

### 新功能

- 组织所有者现在可以
  [为团队分配许可证](/accounts/organization/manage/manage-licenses#teams)。
  团队的每个成员都会收到许可证，包括以后加入团队的人。每个成员每个产品使用一个许可证。
- Docker Home 中的
  [许可证页面](/accounts/organization/manage/manage-licenses#view-licenses)
  显示有多少许可证可用以及它们是
  分配给团队还是个人成员。

## 2026-09-28

### 错误修复和增强功能

- 在 Docker Home 中[创建团队](/accounts/organization/manage/manage-a-team#create-a-team)
  会打开该团队的页面。
- 当组织至少有一个活动许可证池时，
  [成员列表 CSV](/accounts/organization/manage/members#export-a-member-list-csv)
  包括**许可证**列。该列列出了每个成员分配的许可证。

## 2026-09-24

### 新功能

- 您现在可以使用个人账户订阅
  [Docker Agentic Platform](/subscription-billing/plans/docker-agentic-platform)
  按需付费计划，在云沙箱中运行代理。计算按沙箱运行时的秒数计费。

### 错误修复和增强功能

- [支持请求表单](https://app.docker.com/support/contact) **法律**
  主题包括 **PII/敏感信息**、**服务滥用**和
  **商标下架**。

## 2026-09-14

### 新功能

- 组织所有者现在可以
  [导出成员列表](/accounts/organization/manage/members#export-a-member-list-csv)，
  从 Docker Home 接收 CSV。Docker 异步生成文件
  并通过电子邮件向所有者发送下载链接。

## 2026-08-20

### 新功能

- [Docker Verified Publisher](/subscription-billing/plans/docker-verified-publisher)
  Starter 和 Growth 计划现在可以通过自助服务获得。组织
  可以在不联系销售人员的情况下申请和订阅。

## 2026-08-14

### 新功能

- 管理员现在可以
  [在邀请成员时选择产品许可证](/accounts/organization/manage/manage-licenses#licenses-and-invites)。
  当受邀者接受时，Docker 会分配许可证。

## 2026-07-31

### 新功能

- 管理员现在可以创建
  [OIDC 连接](/security/authentication/oidc-connections/)，
  以便 GitHub Actions 工作流使用短期令牌向 Docker 进行身份验证，
  而不是存储的个人或组织访问令牌。适用于
  Docker Team、Docker Business、Docker Hardened Images 和 Docker Sponsored
  Open Source 组织。

## 2026-06-18

### 新功能

- 自定义角色现在包括
  [AI 治理权限](/security/roles-and-permissions/custom-roles/permissions-reference#ai-governance)，
  因此所有者可以将策略管理委派给其他用户和团队。

## 2026-06-02

### 新功能

- 管理员现在可以通过
  [许可证](/accounts/organization/manage/manage-licenses)为组织成员提供产品。
  许可证是随 AI 治理引入的。所有者可以从成员页面分配或撤销
  许可证，或在成员首次使用受支持的产品时启用自动分配。

## 2026-05-19

### 新功能

- 您现在可以从 Docker Home 的计费门户为个人账户购买
  [Gordon Plus、Max 和 Ultra 计划](/ai/gordon/usage-limits)。
- 组织现在可以通过
  Docker Home 的计费门户自助购买
  [DHI Select](/subscription-billing/plans/dhi) 仓库。

## 2026-05-12

### 新功能

- [AI 治理](/subscription-billing/plans/ai-governance)
  现已推出。管理员可以通过销售购买许可证，
  [将其分配给成员](/accounts/organization/manage/manage-licenses)，
  并从 Docker Home 为 Docker AI 产品强制执行
  [组织策略](/ai/governance/organization/policies/)。

## 2026-03-03

### 新功能

- [DHI Select](/subscription-billing/plans/dhi) 现已作为
  需要有 SLA 支持的补丁和合规就绪镜像的组织的 Docker Hardened Images 计划提供。

## 2026-02-18

### 新功能

- 管理员现在可以在管理控制台中
  [配置 DVP 分析设置](/docker-hub/repos/manage/trusted-content/insights-analytics#configure-dvp-analytics-settings)，
  用于消费域和基准报告分配。

## 2026-02-13

### 新功能

- 管理员现在可以通过
  [命名空间访问控制](/desktop/enterprise/hardened-desktop/namespace-access)
  控制组织成员是否可以将内容推送到 Docker Hub 上的个人命名空间。
- 管理员现在可以使用
  [禁用公共仓库](/docker-hub/settings#disable-creation-of-public-repos)
  设置防止在组织命名空间内创建公共仓库。

## 2026-01-27

### 新功能

- 管理员现在可以在
  [镜像访问管理](/desktop/enterprise/hardened-desktop/image-access-management)
  中使用允许列表来批准绕过镜像访问控制的特定仓库。

## 2025-11-04

### 新功能

- 所有者现在可以创建
  [自定义角色](/security/roles-and-permissions/custom-roles/)
  并将其分配给成员和团队。

## 2025-10-28

### 新功能

- Docker Business 订阅者现在可以添加
  [高级支持](/support/#paid-subscription-support)，
  具有更快的响应时间和 24/7 可用性。

## 2025-10-22

### 新功能

- 组织现在可以
  [通过发票付款](/subscription-billing/manage/payment-method#pay-by-invoice)。

## 2025-10-14

### 错误修复和增强功能

- Docker Home 现在保留
  [活动日志](/accounts/organization/activity-logs#access-activity-logs)
  30 天。使用 Docker Hub API 检索较旧的事件。

## 2025-10-07

### 错误修复和增强功能

- 组织管理已从 Docker Hub 移出。在 Docker Home 中管理组织。

## 2025-06-30

### 新功能

- 组织所有者现在可以从 Insights 中
  [导出 Docker Desktop 用户数据](/accounts/organization/insights#export-docker-desktop-user-data)
  为 CSV 文件。

## 2025-06-23

### 错误修复和增强功能

- [组织访问令牌](/security/access-tokens/organization-access-tokens)
  现在可以与 Docker Scout 一起使用。

## 2025-06-18

### 新功能

- 组织所有者现在可以从成员页面
  [批量重新发送邀请](/accounts/organization/manage/members#manage-invitations)。

## 2025-06-10

### 错误修复和增强功能

- [活动日志](/accounts/organization/activity-logs)现在记录
  单点登录连接更改，以及 SCIM 和即时
  配置的更改。

## 2025-05-12

### 新功能

- 您现在可以将
  [多个身份提供商](/security/authentication/single-sign-on/connect#configure-multiple-idps)
  连接到单点登录域。用户在使用
  SSO 登录时选择提供商。

## 2025-04-30

### 新功能

- 您现在可以使用
  [已验证的美国银行账户](/subscription-billing/manage/payment-method#verify-a-bank-account)支付订阅费用。

## 2025-04-22

### 错误修复和增强功能

- 当您[将用户账户转换为组织](/accounts/organization/setup/convert-account)时，
  [个人访问令牌](/security/access-tokens/personal-access-tokens)
  现在会转移给组织所有者。

## 2025-04-08

### 新功能

- 组织所有者现在可以在 Docker Home 中通过
  [引导式设置](/accounts/organization/setup/onboard#onboard-with-guided-setup)
  加入组织。

## 2025-04-01

### 新功能

- [组织访问令牌](/security/access-tokens/organization-access-tokens)
  现已正式推出。
- 单点登录现在支持
  [`dockerSessionMinutes` 属性](/security/authentication/single-sign-on/connect#sso-attributes)，
  因此会话可以遵循身份提供商超时。
- 管理员现在可以从 Docker Home（早期访问）
  [跟踪用户是否遵守 Docker Desktop 设置策略](/desktop/enterprise/hardened-desktop/settings-management/compliance-reporting)。
  合规状态由 Docker Desktop 4.40 及更高版本报告。

## 2025-03-12

### 新功能

- 您现在可以从账户设置中
  [断开关联的 Google 或 GitHub 账户](/accounts/individual/manage-account#manage-connected-accounts)。

## 2025-03-11

### 新功能

- [组织访问令牌](/security/access-tokens/reference#organization-access-token-scopes)
  现在包括仓库范围和用于成员、
  邀请和组的组织管理范围。

## 2025-02-21

### 错误修复和增强功能

- 组织访问令牌现在可以与 Docker Build Cloud 和 Docker
  Hub API 一起使用。公司所有者可以管理它们。

## 2025-02-11

### 新功能

- Docker Home 和 Docker 管理控制台现已正式推出。

## 2025-01-31

### 错误修复和增强功能

- Docker 从 2025 年 3 月 1 日开始为所有欧洲国家征收增值税。请参阅
  [销售税豁免和增值税](/subscription-billing/manage/tax-certificate)。

## 2025-01-30

### 新功能

- 通过 PKG 安装程序安装 Docker Desktop 现已正式推出。
- 通过配置文件强制登录现已正式推出。

## 2025-01-10

### 错误修复和增强功能

- [活动日志](/accounts/organization/activity-logs)现在记录
  创建、更新、删除或转移设置策略的时间。

## 2024-12-10

### 新功能

- 新的 Docker 订阅现已推出。有关更多信息，请参阅
  [Docker 订阅和功能](https://www.docker.com/pricing?ref=Docs&refAction=DocsPlatformReleaseNotes)
  和
  [宣布升级的 Docker 计划：更简单、更有价值、更好的开发和生产力](https://www.docker.com/blog/november-2024-updated-plans-announcement/)。

## 2024-11-18

### 新功能

- 管理员现在可以：
  - 使用
    [配置文件](/desktop/enterprise/enforce-sign-in/methods#configuration-profiles-method-mac-only)
    强制登录（早期访问）。
  - 一次为多个组织强制登录（早期访问）。
  - 使用
    [PKG 安装程序](/desktop/enterprise/enterprise-deployment/pkg-install-and-configure)
    批量部署 Docker Desktop for Mac（早期访问）。
  - [通过 Docker 管理控制台使用桌面设置管理](/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console)
    （早期访问）。

### 错误修复和增强功能

- 增强容器隔离 (ECI) 已改进为：
  - 允许管理员
    [关闭 Docker 套接字挂载限制](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/config#allowing-all-containers-to-mount-the-docker-socket)。
  - 在使用
    [`allowedDerivedImages` 设置](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/config#docker-socket-mount-permissions-for-derived-images)时支持通配符标签。

## 2024-11-11

### 新功能

- [个人访问令牌](/security/access-tokens/personal-access-tokens)
  (PAT) 现在支持过期日期。

## 2024-10-15

### 新功能

- 测试版：您现在可以在 Docker 管理控制台中创建
  [组织访问令牌](/security/access-tokens/organization-access-tokens)
  (OAT)，以增强组织的安全性并简化组织的访问
  管理。

## 2024-08-29

### 新功能

- 通过
  [MSI 安装程序](/desktop/enterprise/enterprise-deployment/msi-install-and-configure)
  部署 Docker Desktop 现已正式推出。
- [强制登录](/desktop/enterprise/enforce-sign-in/)
  的两种新方法（Windows 注册表键和 `.plist` 文件）现已正式推出。

## 2024-08-24

### 新功能

- 管理员现在可以查看
  [组织 Insights](/accounts/organization/insights)。

## 2024-07-17

### 新功能

- 您现在可以在
  [Docker Home](https://app.docker.com) 中集中访问和管理 Docker 产品。
