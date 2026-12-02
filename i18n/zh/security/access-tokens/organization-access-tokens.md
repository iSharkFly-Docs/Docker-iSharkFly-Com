---
title: 创建和管理组织访问令牌
description: 创建组织访问令牌，选择其仓库和组织范围，并在 CI/CD 和 Docker Hub API 中使用它。
---

# 创建和管理组织访问令牌

> **订阅：** Team、Business  
> **适用对象：** 管理员

组织访问令牌（OAT）允许自动化系统以您的组织而不是个人身份登录到 Docker Hub。在 CI/CD 流水线、部署作业和其他必须在人员加入或离开组织时继续工作的自动化中使用 OAT。

与个人访问令牌（PAT）不同，OAT 属于组织。任何组织所有者都可以查看、编辑、停用或删除它。每个令牌都有自己的范围，因此它只能访问您选择的仓库和组织设置。

> [!WARNING]
>
> OAT 不能与 Docker Desktop 或镜像访问管理配合使用。对于这些功能，请改用 [PAT](/security/access-tokens/personal-access-tokens)。

## 最佳实践

- 设置过期日期并按计划轮换令牌
- 仅授予每个作业所需的仓库和范围
- 查看**上次使用**列以查找未使用或可疑的令牌
- 将令牌存储在凭证管理器中，永远不要以纯文本或源代码形式存储
- 一旦令牌被泄露或不再需要，立即停用或删除

## 先决条件

要创建和管理 OAT，您需要：

- Docker Team 或 Docker Business 订阅
- 组织中的以下角色之一：
  - 组织所有者
  - 公司所有者，适用于属于公司的组织
  - 包含**管理组织访问令牌**权限的[自定义角色](/security/roles-and-permissions/custom-roles/permissions-reference)

## 创建组织访问令牌

> [!IMPORTANT]
>
> 像对待密码一样对待访问令牌并保证其安全。将令牌存储在凭证管理器中，永远不要将它们提交到源代码。

要创建 OAT：

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择**身份与认证**，然后选择**访问令牌**。
1. 选择**生成访问令牌**。
1. 配置令牌：
   - **标签：** 描述令牌用途的名称。此字段为必填项。
   - **访问令牌描述：** 可选。最多 200 个字符。
   - **过期日期：** 选择 **30 天**、**90 天**或**自定义**。使用**自定义**时，选择从今天起最多一年的日期和时间。默认值**无**将创建一个不会过期的令牌。创建令牌后无法更改过期日期。
1. 在**资源**中，展开**仓库**以选择令牌可以访问哪些仓库：
   - 可选。选择**读取公共仓库**以允许令牌从任何公共仓库拉取。
   - 选择**添加仓库**，然后从下拉列表中选择仓库或**所有 `<组织>` 仓库**。
   - 为该仓库选择一个或多个范围。请参阅[仓库范围](/security/access-tokens/reference#repository-scopes)。
   - 对最多 50 个仓库重复此操作。每个仓库都有自己的范围。
1. 可选。展开**组织**并选择令牌需要的组织级范围，例如读取成员或创建仓库。请参阅[组织范围](/security/access-tokens/reference#organization-scopes)。
1. 可选。展开 **Docker Build Cloud** 或 **Docker Governance** 以授予对这些产品的访问权限。请参阅[产品范围](/security/access-tokens/reference#product-scopes)。
1. 选择**生成令牌**。复制令牌并保存。Docker 只显示一次令牌且不存储它。离开页面后无法检索它。

## 登录

使用您的组织名称作为用户名运行 `docker login`。当 CLI 要求输入密码时，粘贴 OAT。

```console
$ docker login --username <您的组织名称>
Password: [在此粘贴您的 OAT]
```

## 更新、停用或删除

您可以重命名令牌、更改其描述或范围、停用它、再次激活它或删除它。

1. 登录到 [Docker Home](https://app.docker.com/) 并选择您的组织。
1. 选择**身份与认证**，然后选择**访问令牌**。

   列表显示每个令牌的标签、状态、创建者、创建时间、上次使用时间和过期时间。

1. 选择令牌行末尾的操作菜单，然后选择**停用**、**激活**、**编辑**或**删除**。

   停用的令牌将停止工作，直到您再次激活它。过期的令牌只能被删除。删除令牌是永久性的。

1. 如果您选择了**编辑**，请更改标签、描述或资源，然后选择**更新令牌**。

## 令牌限制

每个组织可以拥有有限数量的令牌：

- Docker Team：最多 10 个令牌
- Docker Business：最多 100 个令牌

过期和停用的令牌会计入限制，直到您删除它们。当您达到限制时，**生成访问令牌**按钮将被禁用，直到您删除一个令牌。

## 下一步

- [选择 PAT 或 OAT](/security/access-tokens/)
- [查找范围和 Docker Hub API 支持](/security/access-tokens/reference)
- [创建 PAT](/security/access-tokens/personal-access-tokens)
- [为 GitHub Actions 设置 OIDC 连接](/security/authentication/oidc-connections/)
- [查看自定义角色权限](/security/roles-and-permissions/custom-roles/permissions-reference)
