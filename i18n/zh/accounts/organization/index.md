---
title: 组织账户
description: Docker 组织如何与成员、团队和仓库相关联。
---

# 组织账户

Docker 组织是一个命名空间下成员和仓库的共享工作空间。组织所有者管理成员资格、访问权限和安全性。

## 组织结构

组织所有者管理包含成员、仓库和团队的组织，团队将组织内的成员分组。

以下图表显示了该层次结构：

```mermaid [组织结构]
flowchart TB
  oo(("组织所有者")) -.->|"管理"| org
  subgraph org["组织"]
    direction TB
    m(("成员"))
    subgraph t["团队（可选）"]
      tm(("成员"))
    end
    r[("仓库")]
  end
  style org fill:#3b82f622,stroke:#3b82f6
  style t stroke-dasharray: 5 5
```

### 所有者

组织所有者管理组织。他们邀请成员、分配角色并管理团队和仓库。

一个组织可以有多个所有者。所有所有者共享相同的预定义权限。有关其他角色及其权限，请参阅[角色和权限](/security/roles-and-permissions/)。

### 成员

成员是受邀加入组织的 Docker 用户。组织所有者为每个成员分配角色，该角色设置组织范围的访问权限。

### 团队

团队是可选的。它们对成员进行分组，以便您可以同时向多人授予仓库访问权限。当多个成员需要相同的仓库时，请使用团队。成员可以属于组织而不加入团队。

对于整个组织的部署，请从[规划和推出 Docker](/accounts/organization/setup/rollout) 开始。对于持续的成员资格和权限决策，请使用[规划和维护用户访问](/accounts/organization/manage/user-access)。

## 后续步骤

在以下部分中了解如何管理组织。

- [设置您的组织](/accounts/organization/setup/)：创建、加入和配置您的组织。
- [管理您的组织](/accounts/organization/manage/)：管理成员、团队、席位和产品访问。
- [活动日志](/accounts/organization/activity-logs)：查看您的组织和仓库中的成员活动。
- [洞察](/accounts/organization/insights)：查看您的组织中的人员如何使用 Docker。
- [安全](/security/)：探索管理员的安全功能。
