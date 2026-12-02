---
title: 访问令牌参考
description: 个人访问令牌权限、云沙盒访问权限、组织访问令牌范围以及组织访问令牌可以调用的 Docker Hub API 端点。
---

# 访问令牌参考

查找访问令牌允许执行的操作。您在创建令牌时选择权限或一组范围。

## 个人访问令牌权限

个人访问令牌（PAT）有两个独立的访问设置：仓库权限和云沙盒访问权限。您在[创建令牌](/security/access-tokens/personal-access-tokens#create)时设置这两者。至少选择一个权限。

### 仓库权限

仓库权限适用于您的账户可以访问的每个仓库。您不能将令牌限制为单个仓库。当令牌不应访问仓库时，选择**无仓库访问**。

- **仓库公共只读：** 查看、搜索和拉取公共仓库中的镜像。这是默认值。
- **仓库只读：** 查看、搜索和拉取公共仓库以及您有权访问的私有仓库中的镜像。
- **仓库读写：** **仓库只读**中的所有功能，加上将镜像推送到您的账户管理的任何仓库。
- **仓库读、写、删除：** **仓库读写**中的所有功能，加上删除镜像和管理您的仓库。

选择涵盖令牌需要执行的操作的最低仓库权限。例如，仅拉取私有基础镜像的 CI 作业需要**仓库只读**。如果 PAT 处于活动或不活动状态（但未过期），您可以随时更改 PAT 权限。

### 云沙盒访问权限

云沙盒访问权限与仓库权限分开。

- **允许云沙盒访问：** 在 Docker Home 中选择此项以允许令牌创建和使用 Docker 云沙盒。您可以将其添加到列表中的任何仓库权限，或与**无仓库访问**一起使用。
- `sandbox:use`：PAT 向云沙盒进行身份验证所需的范围。选择**允许云沙盒访问**会将此范围添加到令牌。请参阅[云沙盒身份验证](/ai/sandboxes-api/authentication)。

## 组织访问令牌范围

范围控制组织访问令牌（OAT）可以执行的操作。您在[创建](/security/access-tokens/organization-access-tokens#create-an-organization-access-token)或[编辑](/security/access-tokens/organization-access-tokens#update-deactivate-or-delete)令牌时选择它们。在 Docker Home 中，每个范围显示其名称和简短描述，而表中的值是令牌携带的内容。如果 OAT 处于活动或不活动状态（但未过期），您可以随时更改 OAT 范围。

在一组相关操作中，选择功能更强的范围也会授予功能较弱的范围。例如：

- **镜像删除**包括**镜像推送**
- **镜像推送**包括**镜像拉取**

如果您选择**镜像删除**，则不需要选择其他两个。授予列注明每个包含关系。

### 仓库范围

仓库范围适用于您添加的每个仓库，或者如果您选择**所有 `<组织>` 仓库**，则适用于组织中的所有仓库。

| 范围 | 值 | 授予 |
| --- | --- | --- |
| 镜像拉取 | `scope-image-pull` | 拉取镜像 |
| 镜像推送 | `scope-image-push` | 推送镜像。包括镜像拉取 |
| 镜像删除 | `scope-image-delete` | 通过注册表端点删除镜像和标签。包括镜像推送 |
| 仓库读取 | `scope-repository-read` | 读取仓库元数据、Dockerfile 和星标 |
| 仓库编辑 | `scope-repository-edit` | 编辑隐私、类别、Dockerfile、描述和星标。包括仓库读取 |
| 仓库管理 | `scope-repository-admin` | 删除仓库。包括仓库编辑 |
| 标签读取 | `scope-tag-read` | 列出和读取标签、镜像列表、证明和组合文件 |
| 标签管理 | `scope-tag-admin` | 删除标签。包括标签读取 |
| Webhook 读取 | `scope-webhook-read` | 列出 webhook 管道和交付历史 |
| Webhook 编辑 | `scope-webhook-edit` | 创建 webhook 管道。包括 Webhook 读取 |
| Webhook 管理 | `scope-webhook-admin` | 删除 webhook 管道。包括 Webhook 编辑 |
| 仓库组读取 | `scope-repo-group-read` | 列出和读取仓库组分配 |
| 仓库组编辑 | `scope-repo-group-edit` | 创建和更新仓库组分配。包括仓库组读取 |
| 仓库组管理 | `scope-repo-group-admin` | 删除仓库组分配。包括仓库组编辑 |
| 仓库设置管理 | `scope-repository-settings-admin` | 配置不可变标签规则 |

### 组织范围

组织范围适用于整个组织。

| 范围 | 值 | 授予 |
| --- | --- | --- |
| 成员读取 | `scope-member-read` | 读取组织成员 |
| 成员编辑 | `scope-member-edit` | 编辑组织成员。包括成员读取 |
| 邀请读取 | `scope-invite-read` | 读取邀请 |
| 邀请编辑 | `scope-invite-edit` | 编辑邀请。包括邀请读取 |
| 组读取 | `scope-group-read` | 读取组织的组（团队） |
| 组编辑 | `scope-group-edit` | 编辑组织的组（团队）。包括组读取 |
| 审计日志读取 | `scope-activity-read` | 读取组织的活动日志 |
| SIEM 凭证读取 | `scope-siem_credentials-read` | 读取 SIEM 目标设置，包括凭证 |
| 注册表访问管理读取 | `scope-ram-read` | 读取注册表访问管理设置 |
| 注册表访问管理编辑 | `scope-ram-write` | 编辑注册表访问管理设置。包括注册表访问管理读取 |
| 报告读取 | `scope-report-read` | 下载组织使用报告 |
| 仓库创建 | `scope-repository-create` | 在组织命名空间中创建仓库 |
| 仓库列表 | `scope-repository-list` | 列出命名空间中的所有仓库，包括私有仓库 |
| 注册表使用读取 | `scope-registry-usage-read` | 读取命名空间级别的注册表使用指标 |

创建仓库需要组织级别的**仓库创建**范围。任何仓库范围都不会授予它，即使是现有仓库上的**仓库管理**也不会。

### 产品范围

这些部分与令牌资源中的**仓库**和**组织**一起出现。

| 部分 | 范围 | 值 | 授予 |
| --- | --- | --- | --- |
| Docker Build Cloud | 云连接 | `scope-cloud-connect` | 连接到、使用构建和在 Docker Build Cloud 上运行 |
| Docker Governance | 审计事件读取 | `scope-audit_events-read` | 读取治理审计事件 |
| Docker Governance | 治理策略读取 | `scope-governance-policy-read` | 读取治理策略 |
| Docker Governance | 治理策略写入 | `scope-governance-policy-write` | 写入治理策略。包括治理策略读取 |

## Docker Hub API

OAT 可以对 `/v2/namespaces/{namespace}/repositories/` 下的大多数 Docker Hub API 端点进行身份验证。首先[创建 OAT](/security/access-tokens/organization-access-tokens#create-an-organization-access-token)，然后使用[创建访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/AuthCreateAccessToken/) API 将其交换为短期承载令牌。使用您的组织名称作为标识符，并使用 OAT 作为密钥：

```console
$ TOKEN=$(curl -s -X POST "https://hub.docker.com/v2/auth/token" \
    -H "Content-Type: application/json" \
    -d '{"identifier": "<您的组织名称>", "secret": "<您的 OAT>"}' \
    | jq -r .access_token)
```

在 `Authorization` 头中传递承载令牌：

```console
$ curl -s -H "Authorization: Bearer $TOKEN" \
    "https://hub.docker.com/v2/namespaces/<您的组织名称>/repositories"
```

### 支持的端点

以下端点组接受 OAT 身份验证：

- 仓库：列出、创建、获取、更新和删除
- 标签：列出、获取和删除；获取标签镜像、证明和组合文件
- Dockerfile：获取和更新仓库的链接 Dockerfile
- 仓库组：列出、获取、创建、更新和删除分配
- 星标：列出、计数、添加和删除
- 不可变标签：更新和验证策略
- 仓库类别、隐私和 webhook 管道设置
- 命名空间指标

### 列表行为

`GET /v2/namespaces/{namespace}/repositories` 根据令牌的范围过滤结果：

- 使用**仓库列表**（`scope-repository-list`），响应包括每个仓库，包括私有仓库。
- 没有它，响应仅包括公共仓库。

过滤是静默的。响应是正常的 `200`，没有任何迹象表明私有仓库被排除。

### 不支持的旧版端点

OAT 仅适用于上述命名空间范围的路由。以下旧版路径拒绝每个 OAT，无论其范围如何，并显示 `403 token issued from organization access token is not allowed`。请改用替代端点：

- `GET /v2/repositories/{namespace}/{repository}`：使用[获取仓库](https://docs.docker.com/reference/api/hub/latest/operations/GetRepository/)
- `GET /v2/repositories/{namespace}`：使用[列出仓库](https://docs.docker.com/reference/api/hub/latest/operations/listNamespaceRepositories/)
- `GET /v2/users/{username}/repositories`：使用[列出仓库](https://docs.docker.com/reference/api/hub/latest/operations/listNamespaceRepositories/)

## 下一步

- [创建 PAT](/security/access-tokens/personal-access-tokens#create)
- [创建 OAT](/security/access-tokens/organization-access-tokens#create-an-organization-access-token)
- [选择 PAT 或 OAT](/security/access-tokens/)
