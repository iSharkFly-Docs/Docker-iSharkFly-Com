---
title: Docker Hub API 2-beta
description: Docker Hub HTTP API 参考，版本 2-beta。
---

# Docker Hub API 2-beta

Docker Hub 是 Docker 提供的一项服务，用于与你的团队查找和共享容器镜像。

它是世界上最大的容器镜像库和社区。

除了 [Docker Hub UI](/docker-hub/) 和 [Docker Hub CLI 工具](https://github.com/docker/hub-tool#readme)（目前为实验性功能）之外，Docker 还提供了一个允许你与 Docker Hub 交互的 API。

浏览 Docker Hub API 文档以探索支持的端点。

## 服务器

- `https://hub.docker.com`：Docker Hub API

## 操作

完整的请求和响应详情见 [docs.docker.com](/reference/api/hub/latest/)。

### 访问令牌（access-tokens）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/access-tokens` | [列出个人访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/getV2AccessTokens/) |
| `POST` | `/v2/access-tokens` | [创建个人访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/postV2AccessTokens/) |
| `GET` | `/v2/access-tokens/{uuid}` | [获取个人访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/getV2AccessTokensByUuid/) |
| `DELETE` | `/v2/access-tokens/{uuid}` | [删除个人访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/deleteV2AccessTokensByUuid/) |
| `PATCH` | `/v2/access-tokens/{uuid}` | [更新个人访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/patchV2AccessTokensByUuid/) |

### 审计日志（audit-logs）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/auditlogs/{account}` | [列出审计日志事件](https://docs.docker.com/reference/api/hub/latest/operations/AuditLogs_ListAuditLogs/) |
| `GET` | `/v2/auditlogs/{account}/actions` | [列出审计日志操作](https://docs.docker.com/reference/api/hub/latest/operations/AuditLogs_ListAuditActions/) |

### 认证 API（authentication-api）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `POST` | `/v2/auth/token` | [创建访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/AuthCreateAccessToken/) |
| `POST` | `/v2/users/2fa-login` | [第二因素认证](https://docs.docker.com/reference/api/hub/latest/operations/PostUsers2FALogin/) |
| `POST` | `/v2/users/login` | [创建认证令牌](https://docs.docker.com/reference/api/hub/latest/operations/PostUsersLogin/) |

### 邀请（invites）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `POST` | `/v2/invites/bulk` | [批量创建邀请](https://docs.docker.com/reference/api/hub/latest/operations/postV2InvitesBulk/) |
| `DELETE` | `/v2/invites/{id}` | [取消邀请](https://docs.docker.com/reference/api/hub/latest/operations/deleteV2InvitesById/) |
| `PATCH` | `/v2/invites/{id}/resend` | [重新发送邀请](https://docs.docker.com/reference/api/hub/latest/operations/patchV2InvitesByIdResend/) |
| `GET` | `/v2/orgs/{org_name}/invites` | [列出组织邀请](https://docs.docker.com/reference/api/hub/latest/operations/getV2OrgsByOrgNameInvites/) |

### 仓库（repositories）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/namespaces/{namespace}/repositories` | [列出命名空间中的仓库](https://docs.docker.com/reference/api/hub/latest/operations/listNamespaceRepositories/) |
| `POST` | `/v2/namespaces/{namespace}/repositories` | [创建新仓库](https://docs.docker.com/reference/api/hub/latest/operations/CreateRepository/) |
| `GET` | `/v2/namespaces/{namespace}/repositories/{repository}` | [获取命名空间中的仓库](https://docs.docker.com/reference/api/hub/latest/operations/GetRepository/) |
| `HEAD` | `/v2/namespaces/{namespace}/repositories/{repository}` | [检查命名空间中的仓库](https://docs.docker.com/reference/api/hub/latest/operations/CheckRepository/) |
| `PATCH` | `/v2/namespaces/{namespace}/repositories/{repository}/immutabletags` | [更新仓库不可变标签](https://docs.docker.com/reference/api/hub/latest/operations/UpdateRepositoryImmutableTags/) |
| `POST` | `/v2/namespaces/{namespace}/repositories/{repository}/immutabletags/verify` | [验证仓库不可变标签](https://docs.docker.com/reference/api/hub/latest/operations/VerifyRepositoryImmutableTags/) |
| `GET` | `/v2/namespaces/{namespace}/repositories/{repository}/tags` | [列出仓库标签](https://docs.docker.com/reference/api/hub/latest/operations/ListRepositoryTags/) |
| `HEAD` | `/v2/namespaces/{namespace}/repositories/{repository}/tags` | [检查仓库标签](https://docs.docker.com/reference/api/hub/latest/operations/headV2NamespacesByNamespaceRepositoriesByRepositoryTags/) |
| `GET` | `/v2/namespaces/{namespace}/repositories/{repository}/tags/{tag}` | [读取仓库标签](https://docs.docker.com/reference/api/hub/latest/operations/GetRepositoryTag/) |
| `HEAD` | `/v2/namespaces/{namespace}/repositories/{repository}/tags/{tag}` | [检查仓库标签](https://docs.docker.com/reference/api/hub/latest/operations/headV2NamespacesByNamespaceRepositoriesByRepositoryTagsByTag/) |
| `POST` | `/v2/repositories/{namespace}/{repository}/groups` | [为访问权限分配群组（团队）到仓库](https://docs.docker.com/reference/api/hub/latest/operations/CreateRepositoryGroup/) |

### 组织访问令牌（org-access-tokens）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/orgs/{org_name}/access-tokens` | [列出访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/getV2OrgsByNameAccessTokens/) |
| `POST` | `/v2/orgs/{org_name}/access-tokens` | [创建访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/postV2OrgsByNameAccessTokens/) |
| `GET` | `/v2/orgs/{org_name}/access-tokens/{access_token_id}` | [获取访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/getV2OrgsByOrgNameAccessTokensByAccessTokenId/) |
| `DELETE` | `/v2/orgs/{org_name}/access-tokens/{access_token_id}` | [删除访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/deleteV2OrgsByOrgNameAccessTokensByAccessTokenId/) |
| `PATCH` | `/v2/orgs/{org_name}/access-tokens/{access_token_id}` | [更新访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/patchV2OrgsByOrgNameAccessTokensByAccessTokenId/) |

### 群组（groups）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/orgs/{org_name}/groups` | [获取组织的群组](https://docs.docker.com/reference/api/hub/latest/operations/getV2OrgsByOrgNameGroups/) |
| `POST` | `/v2/orgs/{org_name}/groups` | [创建新群组](https://docs.docker.com/reference/api/hub/latest/operations/postV2OrgsByOrgNameGroups/) |
| `GET` | `/v2/orgs/{org_name}/groups/{group_name}` | [获取组织的群组](https://docs.docker.com/reference/api/hub/latest/operations/getV2OrgsByOrgNameGroupsByGroupName/) |
| `PUT` | `/v2/orgs/{org_name}/groups/{group_name}` | [更新组织群组的详情](https://docs.docker.com/reference/api/hub/latest/operations/putV2OrgsByOrgNameGroupsByGroupName/) |
| `DELETE` | `/v2/orgs/{org_name}/groups/{group_name}` | [删除组织群组](https://docs.docker.com/reference/api/hub/latest/operations/deleteV2OrgsByOrgNameGroupsByGroupName/) |
| `PATCH` | `/v2/orgs/{org_name}/groups/{group_name}` | [更新组织群组的某些详情](https://docs.docker.com/reference/api/hub/latest/operations/patchV2OrgsByOrgNameGroupsByGroupName/) |
| `GET` | `/v2/orgs/{org_name}/groups/{group_name}/members` | [列出群组成员](https://docs.docker.com/reference/api/hub/latest/operations/getV2OrgsByOrgNameGroupsByGroupNameMembers/) |
| `POST` | `/v2/orgs/{org_name}/groups/{group_name}/members` | [向群组添加成员](https://docs.docker.com/reference/api/hub/latest/operations/postV2OrgsByOrgNameGroupsByGroupNameMembers/) |
| `DELETE` | `/v2/orgs/{org_name}/groups/{group_name}/members/{username}` | [从群组中删除用户](https://docs.docker.com/reference/api/hub/latest/operations/deleteV2OrgsByOrgNameGroupsByGroupNameMembersByUsername/) |

### 组织（orgs）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/orgs/{org_name}/members` | [列出组织成员](https://docs.docker.com/reference/api/hub/latest/operations/getV2OrgsByOrgNameMembers/) |
| `GET` | `/v2/orgs/{org_name}/members/export` | [导出组织成员 CSV](https://docs.docker.com/reference/api/hub/latest/operations/getV2OrgsByOrgNameMembersExport/) |
| `PUT` | `/v2/orgs/{org_name}/members/{username}` | [更新组织成员（角色）](https://docs.docker.com/reference/api/hub/latest/operations/putV2OrgsByOrgNameMembersByUsername/) |
| `DELETE` | `/v2/orgs/{org_name}/members/{username}` | [从组织中删除成员](https://docs.docker.com/reference/api/hub/latest/operations/deleteV2OrgsByOrgNameMembersByUsername/) |

### 组织设置（org-settings）

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/orgs/{org_name}/settings` | [获取组织设置](https://docs.docker.com/reference/api/hub/latest/operations/getV2OrgsByNameSettings/) |
| `PUT` | `/v2/orgs/{org_name}/settings` | [更新组织设置](https://docs.docker.com/reference/api/hub/latest/operations/putV2OrgsByNameSettings/) |

### SCIM

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v2/scim/2.0/ResourceTypes` | [列出资源类型](https://docs.docker.com/reference/api/hub/latest/operations/getV2Scim20ResourceTypes/) |
| `GET` | `/v2/scim/2.0/ResourceTypes/{name}` | [获取资源类型](https://docs.docker.com/reference/api/hub/latest/operations/getV2Scim20ResourceTypesByName/) |
| `GET` | `/v2/scim/2.0/Schemas` | [列出模式](https://docs.docker.com/reference/api/hub/latest/operations/getV2Scim20Schemas/) |
| `GET` | `/v2/scim/2.0/Schemas/{id}` | [获取模式](https://docs.docker.com/reference/api/hub/latest/operations/getV2Scim20SchemasById/) |
| `GET` | `/v2/scim/2.0/ServiceProviderConfig` | [获取服务提供商配置](https://docs.docker.com/reference/api/hub/latest/operations/getV2Scim20ServiceProviderConfig/) |
| `GET` | `/v2/scim/2.0/Users` | [列出用户](https://docs.docker.com/reference/api/hub/latest/operations/getV2Scim20Users/) |
| `POST` | `/v2/scim/2.0/Users` | [创建用户](https://docs.docker.com/reference/api/hub/latest/operations/postV2Scim20Users/) |
| `GET` | `/v2/scim/2.0/Users/{id}` | [获取用户](https://docs.docker.com/reference/api/hub/latest/operations/getV2Scim20UsersById/) |
| `PUT` | `/v2/scim/2.0/Users/{id}` | [更新用户](https://docs.docker.com/reference/api/hub/latest/operations/putV2Scim20UsersById/) |
