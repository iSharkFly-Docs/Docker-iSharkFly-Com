---
title: 规划和推出 Docker
description: 协调利益相关者、定义 Docker Desktop 设置、与试点组进行测试，并在整个组织中推出 Docker。
---

# 规划和推出 Docker

使用此工作流程规划整个组织的 Docker 推出、使用试点组测试其设置，并与您的 IT 团队协调部署。有关邀请和登录配置，请遵循 [Docker 组织入职](/accounts/organization/setup/onboard)。

## 需要参与的人员

确定负责推出各部分的人员：

- 组织所有者管理成员资格和组织设置
- DNS 和身份提供商团队验证域并配置单点登录（SSO）
- IT 和移动设备管理（MDM）团队分发 Docker Desktop 和配置文件
- 开发负责人和安全代表就设置和安全要求达成一致
- 一小组开发人员在更广泛部署之前测试配置

## 沟通和信息收集

### 与开发人员和 IT 团队沟通

在更改版本、设置或登录要求之前，通知现有的 Docker Desktop 用户。解释他们应该期望哪些更改、试点和更广泛推出何时发生，以及在哪里报告问题。要求用户为其 Docker 账户使用企业电子邮件。

尽早与您的 MDM 团队接触，以了解部署要求和前置时间。就如何为您选择的部署方法分发配置文件、注册表键或 `.plist` 文件达成一致。

### 识别 Docker 组织

调查团队以查找现有的 Docker 组织，并决定哪些应该成为推出的一部分。如果您需要一起管理多个组织，请考虑 [Docker 公司](/accounts/company/)。公司将 Docker 组织分组；它与部署 Docker Desktop 的业务是分开的。

### 收集需求

与组织所有者、开发负责人和安全代表合作，定义支持开发工作流程和公司政策的基线。就以下事项达成一致：

- Docker Desktop 版本和更新策略
- 开发人员可以更改的设置和管理员必须控制的设置
- 登录要求、身份提供商集成和用户配置
- 批准的镜像来源和注册表
- 您的团队需要的额外 Docker 产品及其所需的订阅

查看[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)和[强化 Docker Desktop](/desktop/enterprise/hardened-desktop/) 以选择您的订阅可用的控制。

## 完成计划并开始设置

### 将最终设置文件发送给 MDM 团队

记录商定的基线，并通过 [Docker Home](/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console) 或 [`admin-settings.json` 文件](/desktop/enterprise/hardened-desktop/settings-management/configure-json-file)进行配置，以适合您的订阅和部署方法。与您的 MDM 团队协调准备配置和您选择的[强制执行登录](/desktop/enterprise/enforce-sign-in/)方法。在更广泛地应用设置之前，先部署到试点组。

### 开始设置

按照[组织入职](/accounts/organization/setup/onboard)识别用户、邀请所有者和成员，并配置登录和配置。SSO 和 SCIM 需要 Docker Business。一起规划身份验证和配置：SSO 对用户进行身份验证，而配置控制如何添加、更新和删除用户。

选择支持的 Docker Desktop 版本，并与 IT 就用户如何通过 MDM、软件门户或直接安装接收它达成一致。请参阅 [Docker Desktop 部署](/desktop/enterprise/enterprise-deployment/)。

如果您的推出包括其他 Docker 产品，请在试点之前确认访问权限并完成其设置。例如，遵循 [Docker Build Cloud](https://docs.docker.com/build-cloud/setup/)、[Docker Scout](/scout/quickstart) 或 [Docker 强化镜像](/dhi/get-started)的设置文档。

## 测试

### SSO 和 SCIM 测试

如果您配置了 SSO 或 SCIM，请使用试点账户测试登录、配置、角色分配和团队成员资格。包括用户加入组织和用户离开组织的情况。遵循您选择的方法的[配置文档](/security/provisioning/)。除了 Docker Desktop 和浏览器登录外，还要检查 CLI 身份验证。

### 测试注册表访问管理和镜像访问管理

如果您的订阅和推出包括[注册表访问管理](/desktop/enterprise/hardened-desktop/registry-access-management)或[镜像访问管理](/desktop/enterprise/hardened-desktop/image-access-management)，请验证试点用户可以拉取批准的镜像，并且配置的限制会阻止不允许的来源。在测试这些限制之前，告知试点用户。

### 将设置和强制登录部署到测试组

将基线设置和登录要求应用于试点组。让开发人员在 Docker Desktop 和 Docker Hub 上运行他们的正常项目。确认所需的设置已应用，并且开发人员仍然可以构建、拉取和运行他们需要的容器。

对于推出中的每个额外产品，让一名试点开发人员完成一项代表性任务：使用云构建器构建、查看 Scout 结果或拉取强化镜像。记录问题并在更广泛部署之前调整基线。

## 部署您的 Docker 设置

向用户传达推出计划和预期的更改。确认 IT 和 MDM 团队已准备好分发经过测试的配置并支持遇到问题的用户。

### 强制执行 SSO

如果您的计划包括 SSO 强制执行，请在强制执行之前验证您的身份提供商配置涵盖所有预期用户。遵循[配置 SSO](/security/authentication/single-sign-on/connect) 进行设置和强制执行。强制执行 SSO 和强制执行 Docker Desktop 登录是单独的控制。

### 将配置设置和强制登录部署给用户

让 MDM 团队将经过测试的 Docker 配置分发给其余用户。提供登录说明和支持联系方式。在扩展推出之前，在每个部署组之后查看反馈。

### 后续步骤

- 如果您的订阅可用，请查看[组织洞察](/accounts/organization/insights)以跟踪 Docker Desktop 采用情况和版本。
- 使用[用户访问工作流](/accounts/organization/manage/user-access)在推出后审查成员资格和权限。
- 监控您配置了 Scout 的仓库的 [Docker Scout 发现](/scout/explore/analysis)。
