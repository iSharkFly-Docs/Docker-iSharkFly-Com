---
title: 管理 Docker 产品的使用和访问
description: 控制组织成员可以使用哪些 Docker 产品，并了解在哪里检查使用情况
outline:
  - 2
  - 2
---

# 管理 Docker 产品的使用和访问

> **订阅：** Team、Business  
> **适用对象：** 管理员

使用此页面了解如何控制和监控组织成员的产品访问和使用情况。

## 产品访问和使用的工作原理

成员通过席位、许可证和您配置的控制来获得产品访问权限：

- 成员在 Docker Team 或 Business [订阅](/subscription-billing/plans/)上使用一个席位。该席位包括计划中的产品，例如 Docker Desktop 和 Docker Hub。
- 某些产品需要您分配给团队或成员的单独[许可证](/accounts/organization/manage/manage-licenses)。
- 在成员拥有席位或许可证后，此页面上的控制设置他们在每个产品中可以执行的操作，例如他们可以拉取哪些 Hub 镜像、Scout 分析哪些仓库，或者 Docker Offload v1 是否在 Docker Desktop 中可用。

当产品有使用配额时，**Usage**（使用情况）部分显示在哪里检查组织使用了多少配额。产品以不同的单位衡量该配额，例如构建分钟数、Hub 拉取次数或运行时分钟数。

此页面涵盖产品访问，但不涵盖访问令牌。有关组织访问令牌，请参阅[访问令牌](/security/access-tokens/)。

## Docker Desktop

有关设置和配置，请参阅 [Docker Desktop 手册](/desktop/)。

### 访问

要管理 Docker Desktop 访问：

1. [强制登录](/desktop/enterprise/enforce-sign-in/)。
1. [手动](/accounts/organization/manage/members)管理成员或使用[配置](/security/provisioning/)。

启用强制登录后，只有您的组织成员在登录后才能使用 Docker Desktop。

Image Access（镜像访问）和 Registry Access（注册表访问）是 Docker Desktop 控制。镜像访问限制成员可以从 Docker Hub 拉取哪些镜像。注册表访问限制 Docker Desktop 可以访问哪些注册表。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织，然后选择 **Docker Desktop**。
1. 选择 **Registry Access**（注册表访问）以配置[注册表访问管理](/desktop/enterprise/hardened-desktop/registry-access-management)。
1. 选择 **Image Access**（镜像访问）以控制[镜像访问管理](/desktop/enterprise/hardened-desktop/image-access-management)。

### 使用情况

桌面洞察显示成员如何使用 Docker Desktop，包括活跃用户、构建、容器、镜像和扩展。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Docker Desktop**，然后选择[**Desktop insights**（桌面洞察）](/accounts/organization/insights)。

## Docker Hub

有关设置和配置，请参阅 [Docker Hub 手册](/docker-hub/)。

### 使用情况

Hub 使用情况统计成员拉取镜像的次数以及组织仓库占用的空间。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Go to Hub**（转到 Hub）。
1. 选择 **Usage**（使用情况），然后选择 **Pulls**（拉取）或 **Storage**（存储）。例如，`https://hub.docker.com/orgs/{namespace}/usage`。

## Docker Build Cloud

有关设置和配置，请参阅 [Docker Build Cloud 手册](/build-cloud/)。

### 访问

要设置 Docker Build Cloud，请登录到 [Docker Build Cloud](https://app.docker.com/build) 并按照屏幕上的说明操作。

要管理 Docker Build Cloud 访问：

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Build Cloud**，然后选择 **Account settings**（账户设置）。
1. 选择 **Lock access to Docker Build Account**（锁定对 Docker Build 账户的访问）。

> [!WARNING]
>
> **Lock access to Docker Build Account**（锁定对 Docker Build 账户的访问）会删除使用云构建器或构建分钟数的能力，并清除构建数据。

### 使用情况

构建分钟数是您的组织在云构建上花费的时间。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Build Cloud**，然后选择 **Build minutes**（构建分钟数）。

## Docker Scout

有关设置和配置，请参阅 [Docker Scout 手册](/scout/)。

### 访问

要设置 Docker Scout，请登录到 [Docker Scout](https://scout.docker.com/) 并按照屏幕上的说明操作。

要管理 Docker Scout 访问：

1. 登录到 [Docker Home](https://app.docker.com/)，然后选择 [Docker Scout](https://scout.docker.com/)。
1. 选择您的组织，然后选择 **Settings**（设置）。
1. 要管理 Docker Scout 分析哪些仓库，请选择 **Repository settings**（仓库设置）。请参阅[仓库设置](/scout/explore/dashboard#repository-settings)。
1. 要管理 Docker Desktop 中本地镜像的 Docker Scout，请使用[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)并将 **SBOM indexing**（SBOM 索引）（`sbomIndexing`）设置为 **Enabled**（启用）、**Disabled**（禁用）或 **User defined**（用户定义）。**Enabled**（启用）会在 Docker Desktop 中检查镜像或使用 Docker Scout CLI 命令时索引镜像。

### 使用情况

[仓库设置](/scout/explore/dashboard#repository-settings)列出 Docker Scout 分析的仓库。按照上面的访问步骤操作并选择 **Repository settings**（仓库设置）。

## Testcontainers Cloud

有关设置和配置，请参阅[Testcontainers Cloud 入门](https://testcontainers.com/cloud/docs/#getting-started)。

### 访问

要设置 Testcontainers Cloud，请登录到 [Testcontainers Cloud](https://app.testcontainers.cloud/) 并按照屏幕上的说明操作。

要管理对 Testcontainers Cloud 的访问：

1. 登录到 [Testcontainers Cloud](https://app.testcontainers.cloud/)，然后选择菜单图标。
1. 选择 **Account**（账户），然后选择 **Settings**（设置）。
1. 选择 **Lock access to Testcontainers Cloud**（锁定对 Testcontainers Cloud 的访问）。

### 使用情况

账单显示您的订阅中包含的 Testcontainers Cloud 运行时分钟数。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Go to Testcontainers Cloud**（转到 Testcontainers Cloud）。
1. 选择菜单图标，然后选择 [**Billing**（账单）](https://app.testcontainers.cloud/dashboard/billing)。

## Docker Offload v1

有关设置和配置，请参阅 [Docker Offload v1 手册](/offload/v1/)。

Docker Offload v1 使用自己的[许可证](/accounts/organization/manage/manage-licenses)。将其分配给团队或成员，或启用自动分配，以便成员在首次使用 Docker Offload v1 时获得许可证。

### 访问

**Offload access**（Offload 访问）为组织启用或禁用 Docker Offload v1。**Disabled**（禁用）会删除组织中任何人（包括 CI/CD）使用 Offload 资源或消耗 Offload 分钟数的能力。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Docker Offload**，然后选择 **Offload access**（Offload 访问）。
1. 将 **Enable Docker Offload**（启用 Docker Offload）设置为 **Enabled**（启用）或 **Disabled**（禁用）。
1. 当 Offload 启用时，选择 **Allow GPU access**（允许 GPU 访问）以让成员在云模式下运行 GPU 工作负载。

要在 Docker Desktop 内设置 Docker Offload v1 默认值，请使用[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)：

1. 选择 **Docker Desktop**，然后选择 **Settings Management**（设置管理）。
1. 将 **Enable Docker Offload**（启用 Docker Offload）设置为以下配置之一：
   - **Always enabled**（始终启用）：Offload 保持开启，成员无法关闭它。
   - **Enabled**（启用）：Offload 默认开启，成员可以关闭它。
   - **Disabled**（禁用）：Offload 默认关闭，成员可以开启它。
   - **Always disabled**（始终禁用）：Offload 保持关闭，成员无法开启它。
   - **User defined**（用户定义）：Docker Desktop 不强制执行默认值。成员选择是否开启 Offload。
1. 选择 **Save**（保存）。

有关设置管理的更多详细信息，请参阅[设置参考](/desktop/enterprise/hardened-desktop/settings-management/settings-reference#enable-docker-offload)。

### 使用情况

[Offload 活动](/offload/v1/usage)显示 Docker Offload v1 会话，包括它们运行的时间以及使用的镜像。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择 **Docker Offload**，然后选择 **Offload activity**（Offload 活动）。

## AI 治理

有关设置和配置，请参阅 [Docker Sandboxes](/ai/sandboxes/) 和 [AI 治理](/ai/governance/)。

AI 治理是单独的付费订阅，为 [Docker Sandboxes](/ai/sandboxes/) 添加组织级控制：成员本地沙箱可以在网络上访问什么、从文件系统挂载什么或通过 MCP 调用什么的策略，以及登录强制和审计日志。

### 访问

组织策略仅管理持有 AI 治理许可证的成员。

- [管理许可证](/accounts/organization/manage/manage-licenses)：将 AI 治理许可证分配给团队或成员，或启用 **Automatic license assignment**（自动许可证分配），以便成员在运行 `sbx login` 时获得许可证。
- [组织策略](/ai/governance/organization/policies/create-manage)：在 Docker Home 的 **AI Platform**（AI 平台）下创建网络、文件系统和 MCP 策略，并将它们的范围限定为整个组织或特定团队。
- [登录强制](/ai/governance/organization/sign-in-enforcement)：通过您的端点管理工具部署配置，以便 `sbx login` 仅对您的组织成员成功。

### 使用情况

- [查看许可证](/accounts/organization/manage/manage-licenses#view-licenses)：**Licenses**（许可证）页面显示您有多少 AI 治理许可证、分配了多少，以及分配是给团队还是给个人成员。
- [查看和导出审计事件](/ai/governance/organization/audit/view-export)：**AI Platform**（AI 平台）> **Audit logs**（审计日志）显示 Docker 为成员沙箱记录的策略决策，包括谁发出了请求、目标是哪个资源，以及 Docker 是允许还是拒绝了它。

## 后续步骤

- [管理订阅席位](/accounts/organization/manage/manage-seats)以添加席位，以及[管理许可证](/accounts/organization/manage/manage-licenses)以分配产品许可证。
- [邀请和管理组织成员](/accounts/organization/manage/members)以邀请人员并分配角色。
- [规划和维护用户访问](/accounts/organization/manage/user-access)以选择角色、配置以及如何审查访问。
