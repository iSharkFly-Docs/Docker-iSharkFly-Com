---
title: Docker Hub API 更新日志
description: Docker Hub API 更新日志
outline:
  - 2
  - 2
---

# Docker Hub API 更新日志

在这里你可以了解 Docker 服务 API 的最新变更、新功能、错误修复和已知问题。

---

## 2026-10-15

### 更新

- 在[创建个人访问令牌](https://docs.docker.com/reference/api/hub/latest/operations/postV2AccessTokens/)中为个人访问令牌范围添加 `sandbox:use`。
  请求可以单独发送 `sandbox:use`，或者将 `sandbox:use` 与一个仓库范围（`repo:admin`、`repo:write`、`repo:read` 或 `repo:public_read`）一起发送。
- 在 Docker Home 中，**允许云沙箱访问**与**仓库权限**是分开的。该复选框授予 `sandbox:use` 权限。
  **无仓库访问**使令牌没有仓库范围。

---

## 2026-09-01

### 更新

- 记录[更新组织成员（角色）](/reference/api/hub/latest/#tag-orgs)在 `role` 中接受自定义角色名称。
- 记录[更新组织群组的某些详情](/reference/api/hub/latest/#tag-groups)上的 `role` 字段。
- 在[组织成员](/reference/api/hub/latest/#tag-orgs)的 `org_member.role` 中添加 `Editor`。

---

## 2026-08-27

### 更新

- 记录组织访问令牌（OAT）对[仓库管理](/reference/api/hub/latest/#tag-repositories)端点的支持、
  [列出仓库](https://docs.docker.com/reference/api/hub/latest/operations/listNamespaceRepositories/)的范围依赖行为，
  以及不支持 OAT 的旧路径。

---

## 2025-11-21

### 更新

- 在 [PAT 管理](/reference/api/hub/latest/#tag-access-tokens)端点上添加缺失的 `expires_at` 字段。

## 2025-09-25

### 更新

- 修复[分配仓库群组](https://docs.docker.com/reference/api/hub/latest/operations/CreateRepositoryGroup/)端点的请求/响应

---

## 2025-09-19

### 新增

- 为给定的 `namespace` 添加[创建仓库](https://docs.docker.com/reference/api/hub/latest/operations/CreateRepository/)端点。
- 为给定的 `namespace` 添加[获取仓库](https://docs.docker.com/reference/api/hub/latest/operations/GetRepository/)端点。
- 为给定的 `namespace` 添加[检查仓库](https://docs.docker.com/reference/api/hub/latest/operations/CheckRepository/)端点。

### 弃用

- [弃用 POST /v2/repositories](/reference/api/hub/deprecated#deprecate-legacy-createrepository-and-getrepository)
- [弃用 POST /v2/repositories/{namespace}](/reference/api/hub/deprecated#deprecate-legacy-createrepository-and-getrepository)
- [弃用 GET /v2/repositories/{namespace}/{repository}](/reference/api/hub/deprecated#deprecate-legacy-createrepository-and-getrepository)
- [弃用 HEAD /v2/repositories/{namespace}/{repository}](/reference/api/hub/deprecated#deprecate-legacy-createrepository-and-getrepository)

---

## 2025-07-29

### 新增

- 为给定的 `namespace` 和 `repository` 添加[更新仓库不可变标签设置](https://docs.docker.com/reference/api/hub/latest/operations/UpdateRepositoryImmutableTags/)端点。
- 为给定的 `namespace` 和 `repository` 添加[验证仓库不可变标签](https://docs.docker.com/reference/api/hub/latest/operations/VerifyRepositoryImmutableTags/)端点。

---

## 2025-06-27

### 新增

- 为给定的 `namespace` 添加[列出仓库](https://docs.docker.com/reference/api/hub/latest/operations/listNamespaceRepositories/)端点。

### 弃用

- [弃用 /v2/repositories/{namespace}](/reference/api/hub/deprecated#deprecate-legacy-listnamespacerepositories)

---

## 2025-03-25

### 新增

- 添加用于组织访问令牌（OAT）管理的 [API](/reference/api/hub/latest/#tag-org-access-tokens)。

---

## 2025-03-18

### 新增

- 为组织访问令牌添加对[审计日志](/reference/api/hub/latest/#tag-audit-logs)的访问。
