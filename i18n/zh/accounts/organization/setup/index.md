---
title: 设置 Docker 组织
description: 在一个命名空间和订阅下创建、转换或加入 Docker 组织。
---

# 设置 Docker 组织

组织将成员和团队分组在一个命名空间和一个订阅下。任何拥有 [Docker ID](/accounts/) 的人都可以创建组织或将个人账户转换为组织。

您首先创建新组织或转换个人账户。创建或转换后，您可以为组织入职。

## 名称与命名空间

创建组织时，您需要设置两个值：

- 组织命名空间是组织的永久唯一标识符。它成为您推送的每个镜像名称的第一部分，如 `namespace/image:tag`。创建组织后，您无法更改它。
  - Docker ID 和组织命名空间必须是唯一的。
  - 如果 Docker ID 是 `acme`，则没有组织可以使用 `acme` 作为其命名空间。
- 组织名称是显示在组织 Docker 个人资料上的显示名称。您可以随时更改它。请参阅[更改组织信息](/accounts/organization/manage/general-settings)。

## 选择如何设置

创建和转换之间的区别在于现有仓库会发生什么。

- 创建组织：选择新的命名空间。您现有的仓库保留在您的个人 Docker ID 下。
- 转换您的账户：您的 Docker ID 成为组织的命名空间。您的仓库和镜像名称保持不变，因此任何拉取您镜像的人都可以继续使用其现有的镜像引用。

## 后续步骤

- [规划您的推出](/accounts/organization/setup/rollout)：协调设置、试点测试和部署。
- [创建您的组织](/accounts/organization/setup/orgs)：选择新的命名空间和订阅。
- [转换您的账户](/accounts/organization/setup/convert-account)：保留现有的 Docker ID 作为组织命名空间。
- [组织入职](/accounts/organization/setup/onboard)：邀请成员并配置登录。
- [管理您的组织](/accounts/organization/manage/)：设置后添加成员、团队、许可证和席位。
- [安全](/security/)：配置单点登录、配置和访问管理。
