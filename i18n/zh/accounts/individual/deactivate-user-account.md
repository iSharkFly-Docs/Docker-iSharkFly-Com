---
title: 停用 Docker 账户
description: 停用个人 Docker 账户的前提条件和步骤
---

# 停用 Docker 账户

当您停用个人 Docker 账户时，Docker 会删除您的所有公共和私有仓库。停用后，所有使用您的 Docker 账户的 Docker 产品和服务都将无法访问。

> [!NOTE]
>
> Docker 支持不提供批量停用账户的方法。每个用户需要自己停用自己的账户。

> [!WARNING]
>
> 在继续之前，请备份任何重要数据。停用您的账户是永久性的，无法撤销。

## 停用之前

在停用您的 Docker 账户之前，请完成以下要求：

- 如果您是组织或公司所有者，您必须在停用 Docker 账户之前[离开您的组织或公司](/accounts/organization/setup/convert-account#leave-an-existing-organization)。
- 如果您有活动的 Docker 订阅，请[将其降级为 Docker Personal 订阅](/subscription-billing/plans/docker#cancel-a-docker-plan)。这包括付费的 Docker Scout 和 Docker Build Cloud 计划。
- 拉取您想要保留的任何镜像和标签。
- 如果您链接了 GitHub 或 Bitbucket 账户以进行自动构建，请取消链接。请参阅[取消链接 GitHub 用户账户](/docker-hub/repos/manage/builds/link-source#unlink-a-github-user-account)或[取消链接 Bitbucket 用户账户](/docker-hub/repos/manage/builds/link-source#unlink-a-bitbucket-user-account)。

## 停用

在您完成停用要求之前，**Deactivate account**（停用账户）按钮将保持不可用状态。

1. 登录到 [Docker Home](https://app.docker.com/login)。
1. 选择您的头像以打开下拉菜单。
1. 选择 **Account settings**（账户设置）。
1. 选择 **Deactivate**（停用）。
1. 在 **User account**（用户账户）字段中输入您的用户名。
1. 选择 **Deactivate account**（停用账户）。

在停用您的账户后，Docker 会将您登出。

## 删除个人数据

停用您的账户不会删除您的个人数据。要请求删除个人数据，请填写 Docker 的[隐私请求表单](https://preferences.docker.com/)。
