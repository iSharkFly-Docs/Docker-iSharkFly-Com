---
title: 公司账户
description: 为什么 Docker 公司将组织分组，以及公司所有者管理什么。
---

# 公司账户

> **订阅：** Business  
> **适用对象：** 管理员

公司是您为多个 Docker 组织配置登录和管理的地方。

> [!TIP]
>
> 拥有 Docker Business 订阅的组织所有者可以在
> [Docker Home](https://app.docker.com/) 中
> [创建公司](/accounts/company/new-company)。

## 公司结构

公司位于其组织之上，授予公司所有者对公司中每个组织的完全管理访问权限。

以下图表显示了该层次结构：

```mermaid [公司结构]
flowchart TB
  co(("公司所有者")) -.->|"管理"| C
  subgraph C["公司"]
    direction TB
    subgraph O1["组织 A"]
      direction TB
      m1(("成员"))
      r1[("仓库")]
    end
    subgraph O2["组织 B"]
      direction TB
      m2(("成员"))
      r2[("仓库")]
    end
    O1 ~~~ O2
  end
  style C fill:#3b82f622,stroke:#3b82f6
```

## 公司让您能做什么

创建公司后，您可以：

- 从一个地方管理公司中的每个组织。
- 为公司中的每个组织一次性配置单点登录（SSO）和跨域身份管理系统（SCIM）。
- 在公司级别一次性验证您的域，而不是在每个组织中验证。当您为域启用自动配置时，您可以选择新用户加入哪个组织。
- 在一个列表中查看每个组织的成员和邀请，并将该列表导出为 CSV。

您可以分配最多 10 个公司所有者。公司所有者仅在他们也是组织成员时才占用购买的席位。不是组织成员的公司所有者不占用席位。

## 后续步骤

设置公司，然后从以下页面管理成员和访问权限。

- [设置公司](/accounts/company/new-company)：创建公司、邀请成员、添加组织和管理所有者。
- [管理您的公司](/accounts/company/manage)：更改角色、删除用户和导出成员列表。
- [配置 SSO 和 SCIM](/security/authentication/single-sign-on/)：为您的公司设置单点登录和 SCIM 配置。
- [域管理](/security/provisioning/domain-management)：添加和验证您公司的域。
- [常见问题](/faqs/accounts)：探索有关公司的常见问题。
