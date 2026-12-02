---
title: 停用组织
description: 了解如何停用 Docker 组织以及所需的前提步骤。
---

# 停用组织

> **适用对象：** 管理员

了解如何停用 Docker 组织，包括所需的前提步骤。有关停用用户账户的信息，请参阅[停用 Docker 账户](/accounts/individual/deactivate-user-account)。

> [!WARNING]
>
> 停用组织后，所有使用此组织的 Docker 产品和服务都将无法访问。您的个人 Docker 账户保持活跃。

## 前提条件

在停用组织之前，您必须完成以下所有步骤：

- 下载您想要保留的任何镜像和标签。使用 `docker pull -a <image>` 拉取所有标签，或使用 `docker pull <image>:<tag>` 拉取特定标签。
- 如果您有活动的 Docker 订阅，请[将其降级为基本组织账户](/subscription-billing/plans/docker#cancel-a-docker-plan)。
- 删除组织内的所有其他成员。
- 取消链接您的 [GitHub 和 Bitbucket 账户](/docker-hub/repos/manage/builds/link-source#unlink-a-github-user-account)。
- 对于 Business 组织，请[删除您的 SSO 连接](/security/authentication/single-sign-on/manage#delete-a-connection)。

## 停用

> [!WARNING]
>
> 停用组织是永久性的，无法撤销。在停用之前，请确保您已收集所有需要的数据。

1. 登录到 [Docker Home](https://app.docker.com) 并选择要停用的组织。
1. 选择 **Organization settings**（组织设置），然后选择 **Deactivate**（停用）。如果 **Deactivate**（停用）按钮不可用，请确认您已完成所有[前提条件](#prerequisites)。
1. 输入组织名称以确认停用。
1. 选择 **Deactivate organization**（停用组织）。
