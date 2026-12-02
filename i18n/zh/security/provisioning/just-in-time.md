---
title: 即时配置
description: 了解即时（JIT）配置如何在 SSO 登录期间创建和更新 Docker 账户并分配团队，以及如何关闭或重新启用它。
---

# 即时配置

> **订阅：** Business  
> **适用于：** 管理员

即时（JIT）配置在 SSO 身份验证期间创建和更新用户账户。JIT 验证用户是否属于该组织，并根据您的身份提供商（IdP）配置将其分配给团队。

## 工作原理

JIT 适合希望为用户提供最快访问路径的组织。JIT 授予用户在首次使用 SSO 登录时的访问权限，而无需邀请。

下图显示了带有和不带有 JIT 的 SSO 登录：

```mermaid [使用和不使用 JIT 配置的 SSO 身份验证]
---
config:
  themeVariables:
    fontSize: 14px
  flowchart:
    wrappingWidth: 80
    nodeSpacing: 14
    rankSpacing: 22
    padding: 5
    curve: linear
    subGraphTitleMargin:
      top: 4
      bottom: 12
---
flowchart LR
  start(["使用 SSO 登录"]) --> invite["接受待处理的邀请"]
  invite --> jit{"JIT 已启用？"}
  jit -->|是| map{"IdP 组映射？"}
  map -->|是| assign
  map -->|否| default
  subgraph jitbox["JIT 配置"]
    assign["从 IdP 添加到组织和团队"]
    default["添加到默认组织和团队"]
  end
  assign --> ok(["SSO 成功"])
  default --> ok
  jit -->|否| member{"组织成员？"}
  member -->|是| ok
  member -->|否| denied(["访问被拒绝"])

  classDef success fill:#22c55e22,stroke:#22c55e
  classDef failure fill:#ef444422,stroke:#ef4444
  class ok success
  class denied failure
  style jitbox fill:#3b82f622,stroke:#3b82f6
```

当用户使用 SSO 登录时，Docker 会查找具有您的 IdP 发送的电子邮件地址的 Docker 账户。如果不存在，Docker 会创建一个并从用户的电子邮件、姓名和随机数字生成唯一的用户名。如果存在，Docker 会在全名更改时更新用户的全名。

如果禁用 JIT，则只有组织成员和具有待处理邀请的用户才能成功登录，Docker 会在登录时接受邀请。其他所有人都会看到 `Access denied` 错误，必须向管理员请求邀请。

## 设置

当您创建 SSO 连接时，Docker 默认会启用 JIT 配置。要设置 JIT 配置：

1. 为您的组织设置 [SSO 连接](/security/authentication/single-sign-on/connect)。
1. 设置 Docker 用于没有 IdP 组映射的登录用户的默认组织和团队。您在创建 SSO 连接时设置这些。
1. 可选。设置[组映射](/security/provisioning/scim/group-mapping#configure-group-mapping-with-sso)以从您的 IdP 将用户分配给组织和团队。
1. 让您的用户使用 SSO 登录。

JIT 不会在用户离开您的 IdP 时删除用户，因此您必须手动删除他们。要自动删除用户，请使用 SCIM。

## 禁用

> [!WARNING]
>
> 禁用 JIT 配置可能会中断用户的访问和工作流程。禁用 JIT 后，只有现有组织成员和具有待处理邀请的用户才能使用 SSO 登录。

SSO 连接必须至少保持一种配置方法启用：JIT、SCIM 或两者。只有在[启用 SCIM](/security/provisioning/scim/provision-scim#enable-scim-in-docker) 时才能禁用 JIT，并且只有在启用 JIT 时才能禁用 SCIM。在添加 SCIM 之前，请查看 [SCIM 如何与 JIT 配合工作](/security/provisioning/scim/#choose-how-scim-works-with-jit)。如果您希望 SCIM 成为配置的真实来源，请禁用 JIT。

要禁用 JIT 配置：

1. 转到 [Docker Home](https://app.docker.com/) 并从左上角的账户下拉菜单中选择您的组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 **SSO connections** 表中，选择 **Actions** 图标，然后选择 **Disable JIT provisioning**。
1. 选择 **Disable** 以确认。

## 重新启用

如果您禁用了 JIT 配置，可以重新启用它：

1. 转到 [Docker Home](https://app.docker.com/) 并从左上角的账户下拉菜单中选择您的组织。
1. 选择 **Identity & auth**，然后选择 **SSO and SCIM**。
1. 在 **SSO connections** 表中，选择 **Actions** 图标，然后选择 **Enable JIT provisioning**。
1. 选择 **Enable** 以确认。

## 后续步骤

- 设置[组映射](/security/provisioning/scim/group-mapping)以自动将用户分配给团队。
- 查看[配置故障排除](/security/provisioning/troubleshoot-provisioning)。
