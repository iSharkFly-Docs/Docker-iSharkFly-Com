---
title: 自定义角色权限参考
description: Docker 自定义角色可用的权限，涵盖组织管理、Docker Hub、计费、许可、AI 治理、Docker 加固镜像、Docker Offload 和 Docker Cloud Sandboxes。
---

# 自定义角色权限参考

> **订阅：** Business  
> **适用于：** 管理员

自定义角色使用来自组织管理、Docker Hub、计费、许可、AI 治理、Docker 加固镜像、Docker Offload 和 Docker Cloud Sandboxes 的权限。使用以下表格来[创建或编辑自定义角色](/security/roles-and-permissions/custom-roles/manage)。

## 组织管理

| 权限 | 描述 |
| :--------- | :---------- |
| View teams | 查看团队和团队成员 |
| Manage teams | 创建、更新和删除团队和团队成员 |
| Manage registry access | 控制成员可以访问哪些注册表 |
| Manage image access | 为成员可以拉取和使用的镜像设置策略 |
| Update organization information | 更新组织信息，如名称和位置 |
| Member management | 管理组织成员、邀请和角色 |
| View custom roles | 查看现有的自定义角色及其权限 |
| Manage custom roles | 对自定义角色管理和分配的完全访问权限 |
| Manage organization access tokens | 创建、更新和删除组织访问令牌 |
| View activity logs | 访问组织审计日志和活动历史记录 |
| View usage reports | 下载组织使用报告（拉取、存储） |
| View domains | 查看域和域审计设置 |
| Manage domains | 管理已验证的域和域审计设置 |
| View SSO and SCIM | 查看单点登录和用户配置设置 |
| Manage SSO and SCIM | 对 SSO 和 SCIM 管理的完全访问权限 |
| Manage Desktop settings | 配置 Docker Desktop 设置策略并查看使用报告 |
| View OIDC connections | 查看 OIDC 连接及其配置 |
| Manage OIDC connections | 查看、创建、编辑和删除 OIDC 连接 |

## Docker Hub

| 权限 | 描述 |
| :--------- | :---------- |
| View repositories | 查看仓库详细信息和内容 |
| Manage repositories | 完整的仓库管理，包括设置、webhooks、隐私、Dockerfile、不可变标签。 |
| Manage repository team permissions | 向仓库添加和删除团队，并管理团队访问级别 |

## 计费

| 权限 | 描述 |
| :--------- | :---------- |
| View billing | 查看组织计费信息 |
| Manage billing | 完全访问权限以管理组织计费 |

## 许可

| 权限 | 描述 |
| :--------- | :---------- |
| Manage licenses | 为成员分配和撤销许可证，并管理自动分配规则。不包括购买或更改许可证数量。 |

## AI 治理

| 权限 | 描述 |
| :--------- | :---------- |
| View policies | 查看现有的 AI 治理策略及其规则 |
| Manage policies | 对 AI 治理策略管理的完全访问权限 |
| View audit logs | 查看组织的审计事件 |
| Manage audit settings | 更新组织的审计配置 |

## DHI（Docker 加固镜像）

| 权限 | 描述 |
| :--------- | :---------- |
| Create DHI mirrors | 创建 Docker 加固镜像镜像仓库 |
| Manage customizations | 创建、更新和删除 Docker 加固镜像自定义 |

## Docker Offload

| 权限 | 描述 |
| :--------- | :---------- |
| Offload Read-Only | 查看 Offload 账户状态、租约和区域 |

## Cloud Sandboxes

| 权限 | 描述 |
| :--------- | :---------- |
| Use Cloud Sandboxes | 创建和使用 Docker Cloud Sandboxes |

## 下一步

- [管理自定义角色](/security/roles-and-permissions/custom-roles/manage)：创建、分配和删除自定义角色
- [核心角色和权限](/security/roles-and-permissions/core-roles)：比较内置的成员、编辑者和所有者权限
