---
title: 单点登录概述
description: Docker 单点登录如何为 Business 组织和公司工作，以及配置域、IdP 连接和可选强制执行的步骤。
---

# 单点登录概述

> **订阅：** Business  
> **适用于：** 管理员

单点登录 (SSO) 允许用户通过您的身份提供商 (IdP) 进行身份验证来访问 Docker。Docker 支持任何 SAML 2.0 身份提供商，以及用于 OpenID Connect (OIDC) 的 Microsoft Entra ID（以前称为 Azure AD）。您可以为整个公司（包括所有关联的组织）配置 SSO，也可以为单个组织配置 SSO。SSO 需要 Docker Business 订阅或
[AI Governance](/accounts/organization/manage/manage-licenses)
许可证。

## SSO 如何工作

当用户登录 Docker Desktop 或 Docker Hub 时，Docker 将他们发送到您的 IdP 的登录页面。IdP 接受或拒绝登录。

```mermaid [当 IdP 接受用户时的登录过程]
sequenceDiagram
  actor User
  participant App as Docker Desktop<br/>或<br/>Docker Hub
  participant Login as Docker 登录
  participant IdP as 您的 IdP

  User->>App: 打开应用
  App->>Login: 开始身份验证
  Login->>IdP: 将用户发送到您的 IdP
  IdP->>User: 提示输入凭据
  User->>IdP: 输入凭据
  IdP->>Login: 确认用户
  Login->>App: 将用户返回到应用
```

## 设置 SSO

设置 SSO 是一个多步骤过程，需要在 Docker 和您的 IdP 之间切换。

```mermaid [SSO 设置流程]
flowchart LR
  %% Link the columns to each other. A link into a step inside a
  %% column makes that column run left to right.
  subgraph configure["配置 SSO"]
    direction TB
    A["1. 添加域"] --> B["2. 验证您的域"]
    B --> C["3. 在 Docker 中创建 SSO 连接"]
    C --> D{{"4. 在您的 IdP 中创建 SSO 连接"}}
    D --> E["5. 将 Docker 连接到您的 IdP"]
    E --> F["6. 测试连接"]
  end

  subgraph post["设置后"]
    direction TB
    G["配置用户"]
    H["可选：强制执行 SSO / Desktop 登录"]
    I["管理 SSO 配置"]
    G --> H --> I
  end

  configure -->|"连接工作后"| post

  classDef step fill:#ffffff,stroke:#6b7280,color:#111827
  class A,B,C,D,E,F,G,H,I step
  style configure fill:#dbeafe,stroke:#2563eb,stroke-width:2px
  style post fill:#fef9c3,stroke:#ca8a04,stroke-width:2px
```

完成设置后，用户可以使用他们的公司电子邮件地址登录 Docker 服务。当
[Just-in-Time 配置](/security/provisioning/just-in-time)
开启时（这是 SSO 连接的默认设置），Docker 会在用户首次登录时将其添加到您的组织和团队。

> [!IMPORTANT]
>
> 当强制执行 SSO 时，Docker CLI 会拒绝密码登录。请使用
> 个人访问令牌 (PAT) 登录到 CLI。

## 下一步

- 开始[配置 SSO](/security/authentication/single-sign-on/connect)。
- 阅读[常见问题解答](/faqs/security)。
- [排查 SSO 问题](/security/authentication/single-sign-on/troubleshoot-sso)。
