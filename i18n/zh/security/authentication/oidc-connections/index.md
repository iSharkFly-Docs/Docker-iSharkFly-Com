---
title: OIDC 连接概览
description: 使用短期的 OpenID Connect 令牌对 GitHub Actions 到 Docker 进行身份验证
---

# OIDC 连接概览

> **订阅：** Team、Business  
> **适用于：** 管理员

OIDC 连接在 Docker 和受信任的第三方之间创建信任关系，这样你就无需维护长期凭据。当你创建一个 OIDC 连接时，Docker 会与另一个供应商交换短期令牌，从而授予对你的 Docker 资源的细粒度访问权限。

## OIDC 连接如何工作

OIDC 连接遵循 OpenID Connect (OIDC) 标准。建立信任关系包括创建连接、配置工作流和测试。连接是 Docker Home 中指向工作流的命名信任关系。例如，Docker 和 GitHub 之间的信任关系遵循以下步骤：

- GitHub 为工作流运行发出 JWT ID 令牌。
- 在身份验证期间，Docker：
  - 根据 GitHub 的公钥注册表验证令牌
  - 将主题声明与在 [Docker Home](https://app.docker.com/) 中创建的规则集进行匹配
- Docker 返回一个访问令牌，以便 GitHub Action 可以登录 Docker 并访问资源。

在 OIDC 工作流期间创建和交换的所有令牌都是短期的，并且是基于每个工作流发出的。

有关 OIDC 连接与组织访问令牌的比较，请参阅[访问令牌](/security/access-tokens/)。

## 连接限制

组织可以拥有的 OIDC 连接数量取决于其订阅：

| 订阅 | 最大 OIDC 连接数 |
| :----------- | :----------------------- |
| Team         | 10                       |
| [Docker 赞助的开源软件](/docker-hub/repos/manage/trusted-content/dsos-program) | 10 |
| Business     | 100                      |

活跃和停用的连接都计入限制，但已删除的连接不计入。当你的组织达到限制时，**创建 OIDC 连接**按钮将被禁用。要创建另一个连接，请删除一个不再需要的连接。

每个连接最多可以有五个规则集。请参阅[规则集](/security/authentication/oidc-connections/rulesets-claims#rulesets)。

## 下一步

- [创建 OIDC 连接](/security/authentication/oidc-connections/create-manage)
- [OIDC 规则集和主题声明](/security/authentication/oidc-connections/rulesets-claims)
- [OIDC 连接故障排除](/security/authentication/oidc-connections/troubleshoot)
