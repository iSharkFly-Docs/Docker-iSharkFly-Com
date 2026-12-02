---
title: 规划和维护用户访问
description: 确定 Docker 用户、选择角色和配置方法，并审查整个组织的访问和采用情况。
---

# 规划和维护用户访问

使用此工作流程来决定谁需要访问您的 Docker 组织、分配适当的权限，并保持成员资格与不断变化的职责保持一致。它链接到入职、配置和监控的程序，以便您可以应用这些决策。

## 在 Docker 中设置角色和权限

### 确定您的 Docker 用户和账户

清点需要 Docker 访问权限的人员、他们从事的项目以及所需的资源。使用设备管理记录或询问开发团队以识别现有的 Docker Desktop 用户。要求用户为其 Docker 账户使用企业电子邮件。

按照[组织入职](/accounts/organization/setup/onboard)进行识别程序和席位规划。将此清单作为访问审查的起点。

### 战略性地分配角色

选择每个人需要的最低权限。将内置的成员、编辑者和所有者角色与[角色和权限](/security/roles-and-permissions/)进行比较。如果您需要内置角色不提供的权限组合，请考虑自定义角色，这需要 Docker Business。

#### 使用团队增强

按项目、部门或共享仓库需求对成员进行分组。成员的角色决定组织范围的访问权限，而团队权限适用于特定的仓库。避免仅仅因为开发人员需要访问项目的仓库而授予管理角色。

使用[创建和管理团队](/accounts/organization/manage/manage-a-team)将仓库权限应用于成员组。在项目或职责发生变化时审查团队成员资格。

## 在 Docker 中入职和管理角色和权限

### 邀请所有者

决定谁需要管理成员资格、设置和账单。额外的所有者可以分担这些责任，并在另一个所有者不可用时提供连续性。在分配角色之前审查权限。

### 邀请成员并分配角色

使用您的访问清单分配角色和团队。按照[Docker 组织入职](/accounts/organization/setup/onboard)进行初始设置，按照[管理组织成员](/accounts/organization/manage/members)进行邀请和成员资格更改。

### 选择配置方法 {#future-proof-user-management}

决定谁将在人员加入、在团队之间移动或离开时维护成员资格。手动邀请可以适合小型组织。对于使用身份提供商的 Docker Business 组织，在选择如何自动化成员资格之前，请比较[配置方法](/security/provisioning/)。

#### 使用单点登录（SSO）保护用户身份验证

[SSO](/security/authentication/single-sign-on/) 通过您的身份提供商对用户进行身份验证。与配置一起规划它，配置控制账户的创建、更新和删除。

#### 使用 SCIM 和 JIT 配置自动化入职

根据您需要管理的用户生命周期选择方法：

- [即时（JIT）配置](/security/provisioning/just-in-time)在 SSO 登录期间创建和更新账户。它不会取消配置用户，因此请规划如何在用户离开时删除访问权限。
- [SCIM](/security/provisioning/scim/) 与您的身份提供商同步用户并支持取消配置。如果您启用 SCIM，请选择它如何与 JIT 一起工作，以便预期的来源管理用户属性。

在依赖整个组织的自动配置之前，测试添加用户、更改他们的团队和删除访问权限。

#### 使用组映射简化访问

使用[组映射](/security/provisioning/scim/group-mapping)将身份提供商组分配给 Docker 组织和团队。组映射适用于 SAML SSO 或 SCIM。对于 Microsoft Entra ID OIDC 连接，使用 SCIM 同步组。在您的身份提供商组更改时审查映射。

## 监控和洞察

与组织所有者和团队负责人安排访问审查。将成员资格与您的访问清单进行比较，删除不再需要访问的用户，并在职责发生变化时调整角色和团队。

### 活动日志

使用[活动日志](/accounts/organization/activity-logs)审查组织和仓库更改，包括仓库隐私更改和订阅席位更改。检查谁进行了意外更改以及何时发生。Docker Home 保留日志 90 天；如果您的审计流程需要更长的历史记录，请规划导出。

### 洞察

如果您的组织满足订阅和配置要求，请使用[洞察](/accounts/organization/insights)审查 Docker Desktop 采用情况、版本、构建和容器使用情况。活跃用户计数仅包括发送分析的用户。在决定是否更改访问或订阅席位之前，将使用情况与您的成员资格清单进行比较。

### 后续步骤

- 定期审查[成员](/accounts/organization/manage/members)和[团队](/accounts/organization/manage/manage-a-team)。
- 在部署对 Docker Desktop 设置或登录要求的更改之前，使用[推出规划](/accounts/organization/setup/rollout)。
