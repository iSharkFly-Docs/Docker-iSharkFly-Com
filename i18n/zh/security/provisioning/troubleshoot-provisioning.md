---
title: 配置故障排除
description: 解决 SCIM 和即时配置中的常见用户配置问题
outline:
  - 2
  - 2
---

# 配置故障排除

本页帮助解决常见的用户配置问题，包括使用 SCIM 和即时（JIT）配置时的用户角色、属性和意外账户行为。

## 登录后全名或团队成员资格发生变化

### 错误消息

这种情况通常不会在 Docker 或您的 IdP 中产生错误消息。用户的全名在登录后发生变化，或团队成员资格在 SCIM 同步后消失，并在下次登录时返回。

### 原因

JIT 和 SCIM 都已启用：

- 每次 SSO 登录都会将 SSO 断言中的全名写入 Docker 账户，替换 SCIM 设置的名称。下一次 SCIM 同步可以将其设置回来。
- 登录时，JIT 将用户添加到 SSO 断言列出的团队。SCIM 组同步使每个映射组的成员资格与 IdP 组完全匹配。如果 IdP 组不包含该用户，则下一次同步会删除 JIT 添加的团队，而下一次登录会将其添加回来。

角色不受影响。JIT 仅在首次添加用户时设置组织角色。稍后的 SCIM 更新可以更改该角色，下一次登录会保留 SCIM 角色。

### 受影响的环境

在 JIT 仍然启用时使用 SCIM 的 Docker 组织。

### 重现步骤

1. 为您的 Docker 组织启用 SSO。JIT 默认启用。
1. 通过 SSO 登录，使用其断言包含团队的用户。
1. 启用 SCIM 并同步不包含该团队的组。
1. 来自登录的团队成员资格被删除。再次登录会将其添加回来。

### 解决方案

#### 关闭 JIT 配置（推荐）

只有在启用 SCIM 时才能关闭 JIT。请按照[禁用 JIT 配置](/security/provisioning/just-in-time#disable)操作。

关闭 JIT 后，SCIM 是用户创建、配置文件更新和组成员资格的来源。

#### 保持 JIT 启用

如果保持 JIT 启用：

- 在 SSO 断言和 SCIM 之间精确匹配每个用户的电子邮件地址。
- 在 SSO 断言中发送与 SCIM 组映射同步的相同团队成员资格。
- 预期每次登录都会从 SSO 断言更新全名。

在 JIT 启用时，您仍然在 IdP 中将用户分配给 Docker 应用程序并维护组映射。在保持两者都启用之前，请查看 [SCIM 如何与 JIT 配合工作](/security/provisioning/scim/#choose-how-scim-works-with-jit)。

## SCIM 同步后用户被停用

### 原因

用户未在 IdP 中分配给 Docker 应用程序。在下一次同步时，Docker 会停用 Docker 账户。从映射的组中删除用户只会从团队中删除该用户。

### 解决方案

1. 在您的 IdP 中将用户分配给 Docker 应用程序。
1. 在 SSO 断言和 SCIM 之间精确匹配用户的电子邮件地址。
1. 在您的 IdP 中触发 SCIM 同步。
1. 确认账户处于活动状态并且用户属于预期的团队。

要使用一个配置源，请在 SCIM 正常工作后关闭 JIT。只有在启用 SCIM 时才能关闭 JIT。在更改配置之前，请查看 [SCIM 如何与 JIT 配合工作](/security/provisioning/scim/#choose-how-scim-works-with-jit)。

## SCIM 更新不适用于现有用户

### 原因

SCIM 可以更新任何电子邮件域在 SSO 连接上已验证的组织成员，包括通过 JIT 创建或手动添加的用户。当该域未在连接上验证时，或者当 IdP 中的电子邮件地址与账户不同时，Docker 账户保持不变。

### 解决方案

1. 确认用户的电子邮件域在 SSO 连接上已验证。
1. 将 IdP 中的电子邮件地址与 Docker 账户匹配。
1. 将用户分配给 Docker 应用程序并触发配置。
1. 在 [Docker Home](https://app.docker.com) 中，打开 **Members** 并确认用户。

如果账户仍未关联，请删除该用户并再次配置他们。

> [!WARNING]
>
> 删除用户会删除他们的资源所有权，例如存储库。在删除用户之前转移所有权。
